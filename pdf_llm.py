"""Simulateur de LLM qui « lit » un fichier PDF.

Aucun vrai modèle de langage n'est appelé : le module extrait le texte du PDF,
le découpe en passages, puis répond aux questions en retrouvant les passages
les plus pertinents (score TF-IDF) et en formulant une réponse façon chatbot.

Utilisation en Python :

    from pdf_llm import SimulatedPDFLLM

    llm = SimulatedPDFLLM()
    llm.load_pdf("rapport.pdf")
    print(llm.ask("Quel est le budget du projet ?"))
    print(llm.summarize())

Utilisation en ligne de commande :

    python pdf_llm.py rapport.pdf                 # mode conversation
    python pdf_llm.py rapport.pdf -q "Question ?" # une seule question
    python pdf_llm.py rapport.pdf --summary       # résumé du document
"""

from __future__ import annotations

import argparse
import math
import random
import re
import sys
import time
import unicodedata
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterator

from pypdf import PdfReader

STOP_WORDS = set(
    """
    a au aux avec ce ces dans de des du elle en et eux il ils je la le les leur lui
    ma mais me meme mes moi mon ne nos notre nous on ou par pas pour qu que qui sa se
    ses son sur ta te tes toi ton tu un une vos votre vous c d j l m n s t y est sont
    etre avoir ont a ete cette cet quel quelle quels quelles comment pourquoi quoi
    combien quand dont ou plus tres aussi donc alors
    the a an and or of to in on for with is are was were be been by at as it this
    that these those what which who whom how why when where do does did from
    """.split()
)


def _normalize(word: str) -> str:
    """Minuscules et suppression des accents (« Équipe » -> « equipe »)."""
    word = unicodedata.normalize("NFKD", word.lower())
    return "".join(c for c in word if not unicodedata.combining(c))


def tokenize(text: str) -> list[str]:
    """Découpe un texte en mots normalisés, sans les mots vides."""
    words = (_normalize(w) for w in re.findall(r"\w+", text))
    return [w for w in words if w not in STOP_WORDS and len(w) > 1]


def split_sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[.!?])\s+", text)
    return [p.strip() for p in parts if p.strip()]


@dataclass
class Chunk:
    """Un passage du document, avec la page d'où il vient."""

    text: str
    page: int
    tokens: list[str] = field(default_factory=list)


class SimulatedPDFLLM:
    """Faux LLM qui répond à des questions sur un PDF.

    Paramètres :
        chunk_size : nombre approximatif de mots par passage.
        top_k      : nombre de passages utilisés pour répondre.
        seed       : graine aléatoire (pour les formulations variées).
    """

    INTROS = [
        "D'après le document, ",
        "Selon le PDF, ",
        "Voici ce que j'ai trouvé : ",
        "Le document indique que ",
    ]

    def __init__(self, chunk_size: int = 80, top_k: int = 2, seed: int | None = None):
        self.chunk_size = chunk_size
        self.top_k = top_k
        self.rng = random.Random(seed)
        self.chunks: list[Chunk] = []
        self.idf: dict[str, float] = {}
        self.source: str | None = None
        self.num_pages = 0
        self.history: list[tuple[str, str]] = []

    # ------------------------------------------------------------------ lecture
    def load_pdf(self, path: str | Path) -> str:
        """Lit le PDF, le découpe en passages et prépare l'index de recherche."""
        path = Path(path)
        reader = PdfReader(str(path))
        pages = [(i + 1, page.extract_text() or "") for i, page in enumerate(reader.pages)]
        self.load_text_pages(pages)
        self.source = path.name
        return (
            f"J'ai lu « {path.name} » : {self.num_pages} page(s), "
            f"{len(self.chunks)} passage(s) indexé(s). Posez-moi vos questions !"
        )

    def load_text_pages(self, pages: list[tuple[int, str]]) -> None:
        """Indexe des pages déjà extraites, sous forme [(numéro, texte), ...]."""
        self.chunks = []
        self.history = []
        self.num_pages = len(pages)
        for page_num, text in pages:
            self.chunks.extend(self._chunk_page(page_num, text))
        self._build_idf()

    def _chunk_page(self, page_num: int, text: str) -> list[Chunk]:
        text = re.sub(r"\s+", " ", text).strip()
        chunks, current, count = [], [], 0
        for sentence in split_sentences(text):
            current.append(sentence)
            count += len(sentence.split())
            if count >= self.chunk_size:
                chunks.append(" ".join(current))
                current, count = [], 0
        if current:
            chunks.append(" ".join(current))
        return [Chunk(c, page_num, tokenize(c)) for c in chunks]

    def _build_idf(self) -> None:
        n = len(self.chunks) or 1
        df = Counter()
        for chunk in self.chunks:
            df.update(set(chunk.tokens))
        self.idf = {w: math.log((n + 1) / (d + 1)) + 1 for w, d in df.items()}

    # --------------------------------------------------------------- recherche
    def _score(self, query_tokens: list[str], tokens: list[str]) -> float:
        if not tokens:
            return 0.0
        tf = Counter(tokens)
        score = sum(tf[w] * self.idf.get(w, 0.0) for w in set(query_tokens))
        return score / math.sqrt(len(tokens))

    def retrieve(self, question: str, k: int | None = None) -> list[tuple[float, Chunk]]:
        """Renvoie les k passages les plus pertinents, avec leur score."""
        q = tokenize(question)
        scored = [(self._score(q, c.tokens), c) for c in self.chunks]
        scored = [s for s in scored if s[0] > 0]
        scored.sort(key=lambda s: s[0], reverse=True)
        return scored[: k or self.top_k]

    # --------------------------------------------------------------- réponses
    def ask(self, question: str) -> str:
        """Répond à une question en citant les passages pertinents du PDF."""
        if not self.chunks:
            return "Je n'ai encore lu aucun document. Chargez d'abord un PDF avec load_pdf()."

        q_tokens = tokenize(question)
        if q_tokens and set(q_tokens) <= {"resume", "resumer", "summary", "summarize", "synthese"}:
            answer = self.summarize()
        else:
            hits = self.retrieve(question)
            if not hits:
                answer = (
                    "Je n'ai rien trouvé dans le document qui réponde à cette question. "
                    "Essayez de la reformuler avec d'autres mots-clés."
                )
            else:
                sentences = []
                for _, chunk in hits:
                    best = self._best_sentence(q_tokens, chunk.text)
                    sentences.append(f"{best} (page {chunk.page})")
                intro = self.rng.choice(self.INTROS)
                body = " ".join(sentences)
                if not intro.endswith(": "):  # « Selon le PDF, le budget… »
                    body = body[:1].lower() + body[1:]
                answer = intro + body

        self.history.append((question, answer))
        return answer

    def _best_sentence(self, q_tokens: list[str], text: str) -> str:
        sentences = split_sentences(text) or [text]
        return max(sentences, key=lambda s: self._score(q_tokens, tokenize(s)))

    def summarize(self, max_sentences: int = 3) -> str:
        """Résumé extractif : les phrases contenant les mots les plus fréquents."""
        if not self.chunks:
            return "Aucun document chargé."
        freq = Counter(w for c in self.chunks for w in c.tokens)
        candidates = []  # (score, ordre d'apparition, phrase)
        for chunk in self.chunks:
            for sentence in split_sentences(chunk.text):
                toks = tokenize(sentence)
                if len(toks) >= 3:
                    score = sum(freq[t] for t in toks) / len(toks)
                    candidates.append((score, len(candidates), sentence))
        top = sorted(candidates, reverse=True)[:max_sentences]
        top.sort(key=lambda c: c[1])  # on remet les phrases dans l'ordre du texte
        name = self.source or "le document"
        return f"En résumé, {name} traite des points suivants : " + " ".join(c[2] for c in top)

    def stream(self, question: str, delay: float = 0.03) -> Iterator[str]:
        """Comme ask(), mais renvoie la réponse mot par mot, comme un vrai LLM."""
        for word in self.ask(question).split(" "):
            if delay:
                time.sleep(delay)
            yield word + " "


# --------------------------------------------------------------------- CLI
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Simulateur de LLM qui lit un PDF.")
    parser.add_argument("pdf", help="chemin du fichier PDF")
    parser.add_argument("-q", "--question", help="poser une seule question puis quitter")
    parser.add_argument("--summary", action="store_true", help="afficher un résumé")
    parser.add_argument("--no-stream", action="store_true", help="afficher la réponse d'un coup")
    args = parser.parse_args(argv)

    llm = SimulatedPDFLLM()
    print(llm.load_pdf(args.pdf))
    delay = 0 if args.no_stream else 0.03

    def reply(question: str) -> None:
        print("🤖 ", end="")
        for piece in llm.stream(question, delay=delay):
            print(piece, end="", flush=True)
        print()

    if args.summary:
        reply("résumé")
    if args.question:
        reply(args.question)
    if args.summary or args.question:
        return 0

    print("(tapez « quitter » pour sortir)")
    while True:
        try:
            question = input("\nVous : ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if question.lower() in {"quitter", "exit", "quit"}:
            break
        if question:
            reply(question)
    return 0


if __name__ == "__main__":
    sys.exit(main())
