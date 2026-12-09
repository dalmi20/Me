# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

- Install dependencies: `pip install -r requirements.txt` (only `pypdf`; tests also need `pytest`)
- Run all tests: `python -m pytest -q tests`
- Run a single test: `python -m pytest -q tests/test_pdf_llm.py::test_answer_cites_right_page`
- Run the CLI: `python pdf_llm.py file.pdf` (interactive), `-q "question"`, `--summary`, `--no-stream`

## Architecture

`pdf_llm.py` holds a simulated LLM (`SimulatedPDFLLM`) that "reads" a PDF without calling any real model:
1. `load_pdf` extracts text per page with pypdf, then `load_text_pages` splits it into sentence-based chunks tagged with their page number.
2. An IDF table is built over the chunks; `retrieve` scores chunks against a question with TF-IDF (accent-insensitive, French/English stop words removed).
3. `ask` picks the best sentence from the top chunks and wraps it in a chatbot-style phrase citing the page; `summarize` is an extractive summary by word frequency; `stream` yields the answer word by word.

Tests generate small PDFs by hand (`make_pdf` in `tests/test_pdf_llm.py`), so they need no extra PDF-writing library.
