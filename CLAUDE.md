# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Scientific research project (not a web application): **ontology-guided, unsupervised evidence identification** for
measuring organizational interoperability with the AIMM maturity model, between two partner organizations.
Pipeline: Step 4 classification (done, separate notebook) → **Step 5.1** read the linked documents into a unified unit
journal → **Step 5.2** identify and analyze evidence per indicator × process → evidence log. **Step 5.3 (indicator
measurement) is out of scope**: formulas may be read to know what information is needed, never executed.

Current status, findings and the proposal awaiting approval: `docs/phase1_analysis_report.md` (local only, git-ignored: not published).

## Language

- Talk to the researcher in **French** (informal "tu", short and direct).
- Code, identifiers, documentation, agent and skill definitions, scientific terms: **English**, except the notebook
  cells, which stay in French for consistency with the existing pipeline.

## Confidentiality — this GitHub repository is PUBLIC

- Never commit documents, the ontology, notebooks (they contain executed outputs), Step 4.8 outputs, unit journals,
  evidence logs, caches, or any organization/person/document name. `.gitignore` excludes them; check
  `git diff --cached --name-only` before every commit.
- The pipeline sources live outside git in `aimm_local/AIMM_mesure_sources/` (or `$AIMM_SRC`).
- Never send documents to external OCR/AI services. No generative LLM in the operational pipeline (a local one only
  after explicit approval). Claude Code is a development assistant, not the evidence engine.

## Commands

```bash
scripts/run_tests.sh            # regression tests: Step 5.1 (37) + Step 5.2 (58), fake NLI + fake embeddings, synthetic inputs
scripts/run_tests.sh T.py       # stop after the Step 5.1 Excel tests
cd "$AIMM_SRC" && H_NLI=faux python outils/harnais.py tests/entrees /tmp/out 24.py   # full run without Jupyter
python outils/assembler.py cellules AIMM_mesure_v1.11.ipynb                         # rebuild the notebook from cells
python .claude/skills/ontology-analysis/ontology_profile.py <ontology.owl>          # read-only ontology profile
```
Windows: `.\scripts\run_tests.ps1`. Setup: `python -m venv .venv` then `pip install -r requirements.txt`.
`H_NLI=faux` / `H_EMB=faux` = deterministic fake NLI / fake embeddings; unset = that reader abstains. The real NLI model
(`MoritzLaurer/bge-m3-zeroshot-v2.0`) cannot be downloaded from the development sandbox: verify it on Kaggle or locally.
There is no single-test selector: tests are cells (`T.py`, `T2.py`) that assert and stop the run on failure.

## Architecture (in `$AIMM_SRC`)

- The notebook `AIMM_mesure_v1.11.ipynb` is **assembled** from `cellules/*.py` (one file per cell; `00.md` intro).
  Edit the cells, never the notebook. Cells run in one shared namespace, in this order:
  `02` settings + loading (ontology, documents, Step 4.8 links found by content) → `03` common tools, journal columns
  `COLONNES` → `05` Excel method (.xlsx/.xlsm/.xls/.xlsb/.csv) → `06` format dispatcher (`METHODE_DU_FORMAT`, `A_VENIR`)
  → `07` conservation check → `T` tests → `10` read linked files → `etape5_journal` → `13` conservation report →
  `20` what the ontology says per indicator × process → `21` situate units + OWL 2 RL reasoning per profile → `22` readers
  and Dawid–Skene agreement → `22e` semantic layer (row structure, structural surprise, ontology anchors, reader R4
  by sentence embeddings) → `23` deduce evidence class and probability → `T2` tests → `24` evidence log
  `etape5_preuves.xlsx` → `11`/`12` viewers.
- Format-specific code ends at the journal; everything from `20` on is format-agnostic. New formats = new readers
  returning the same columns, each with its own conservation check and tests.
- Evidence classes are **inferred by the reasoner** from the ontology's rules (most specific class added when a unit
  carries a signal); they are never listed in code.

## Mandatory methodological decisions

- **Ontology used as it is** (currently `AIMM_classification_v2.19.owl`; the brief says "v1.19" — unresolved, see the
  report). No new classes/properties/axioms; no ontology knowledge hard-coded; gaps go to the methodological layer.
  A hook blocks writes to `*.owl`.
- **Unsupervised**: no labelled data, no hand-set thresholds, weights or indicator-specific rules. Every parameter is
  derived from data/theory or declared and sensitivity-tested. Agreement-model outputs are posteriors, **not
  calibrated probabilities**; no precision/recall/F1 without a justified reference.
- **Generic**: nothing specific to a document, indicator, organization or case; defaults process and display
  everything (`PROCESSUS="tous"`, `CHOIX="tous"`); filters only as optional inspection aids.
- **IND_021**: evidence = presence of its linked document (by document type); the document is not opened. Do not generalize.
- Never fabricate evidence; keep extracted vs inferred facts apart; absence of evidence ≠ evidence of absence.
- **Methodology before implementation**: analyze → limitations → alternatives → justify → present → implement only
  after the researcher approves → test → document. Surgical corrections, no rewrites. Do not approve by default:
  state weaknesses plainly.

## Working rules

- Run `scripts/run_tests.sh` before and after any change (a PostToolUse hook re-runs it after edits to
  `cellules/*.py` / `outils/*.py`); deliver only when all tests pass; add a test for each fix or new behaviour.
- Preserve the validated Excel method and its fixes (e.g. `texte_de()` keeps `0`/`False`; "²" and "S." are not weeks).
- Original documents and validated outputs are read-only (hook-enforced for `tests/entrees/`, `aimm-dataset/`, `etape4/`).
- Label findings as verified / reported-validated / reported-unverified / assumption / hypothesis / proposal / limitation.
- Agents (`.claude/agents/`): methodology-scientist, ontology-reasoning-expert, document-reading-engineer,
  evidence-analyst, software-engineer, validation-engineer, critical-reviewer (independent review of every proposal
  and substantial change), security-reproducibility-officer (before every push). Skills: `.claude/skills/`.
