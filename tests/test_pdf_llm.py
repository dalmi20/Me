"""Tests du simulateur de LLM. Les PDF de test sont générés à la main (sans dépendance)."""

from pathlib import Path

import pytest

from pdf_llm import SimulatedPDFLLM, tokenize


def make_pdf(path: Path, pages: list[list[str]]) -> Path:
    """Écrit un PDF minimal : une liste de pages, chaque page une liste de lignes ASCII."""
    objects = ["<< /Type /Catalog /Pages 2 0 R >>", None,
               "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"]
    kids = []
    for lines in pages:
        esc = [l.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)") for l in lines]
        stream = "BT /F1 11 Tf 14 TL 50 780 Td " + " ".join(f"({l}) Tj T*" for l in esc) + " ET"
        objects.append(f"<< /Length {len(stream)} >>\nstream\n{stream}\nendstream")
        content_id = len(objects)
        objects.append(f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] "
                       f"/Resources << /Font << /F1 3 0 R >> >> /Contents {content_id} 0 R >>")
        kids.append(f"{len(objects)} 0 R")
    objects[1] = f"<< /Type /Pages /Kids [{' '.join(kids)}] /Count {len(kids)} >>"

    out, offsets = "%PDF-1.4\n", []
    for i, obj in enumerate(objects, 1):
        offsets.append(len(out))
        out += f"{i} 0 obj\n{obj}\nendobj\n"
    xref = len(out)
    out += f"xref\n0 {len(objects) + 1}\n0000000000 65535 f \n"
    out += "".join(f"{o:010d} 00000 n \n" for o in offsets)
    out += f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n"
    path.write_bytes(out.encode("latin-1"))
    return path


@pytest.fixture
def llm(tmp_path):
    pdf = make_pdf(tmp_path / "projet.pdf", [
        ["Le projet Atlas vise a moderniser le systeme informatique.",
         "Le budget total du projet est de 250 000 euros."],
        ["L equipe est composee de cinq developpeurs et une cheffe de projet.",
         "La livraison finale est prevue pour juin 2027."],
    ])
    model = SimulatedPDFLLM(seed=0)
    model.load_pdf(pdf)
    return model


def test_load_reports_pages(tmp_path):
    pdf = make_pdf(tmp_path / "doc.pdf", [["Bonjour."], ["Au revoir."]])
    msg = SimulatedPDFLLM().load_pdf(pdf)
    assert "doc.pdf" in msg and "2 page(s)" in msg


def test_answer_cites_right_page(llm):
    answer = llm.ask("Quel est le budget du projet ?")
    assert "250 000 euros" in answer and "(page 1)" in answer


def test_answer_from_second_page(llm):
    answer = llm.ask("Quand est prevue la livraison ?")
    assert "juin 2027" in answer and "(page 2)" in answer


def test_accents_in_question_are_ignored(llm):
    assert "juin 2027" in llm.ask("Quand la livraison est-elle prévue ?")


def test_unknown_question(llm):
    assert "rien trouvé" in llm.ask("Quelle est la couleur du ciel martien ?")


def test_summary(llm):
    assert llm.ask("résumé").startswith("En résumé, projet.pdf")


def test_stream_matches_words(llm):
    text = "".join(llm.stream("budget", delay=0))
    assert "250 000 euros" in text


def test_no_document_loaded():
    assert "aucun document" in SimulatedPDFLLM().ask("budget ?").lower()


def test_history(llm):
    llm.ask("budget ?")
    assert llm.history[0][0] == "budget ?"


def test_tokenize_removes_stop_words_and_accents():
    assert tokenize("Quel est le Développeur ?") == ["developpeur"]
