---
name: document-reading
description: Method for designing and reviewing a format-specific reader (Excel validated; CSV, e-mail .eml/.msg, Word .docx, digital PDF, scanned PDF, images, JSON) that turns a document into units of the unified unit journal, with location, metadata, dates, actors and a conservation check. Use when adding or changing support for a document format.
---
# Document reading (Step 5.1)

## Principle
Format-specific reading, common representation. Each reader returns units with the existing journal columns
(`COLONNES` in `cellules/03.py`) and the common completion (`completer()`): dates read, markers, organizations, revision, fingerprint.

## Procedure for a new format (write the note, get approval, then implement)
1. Structure inventory on real-like samples: containers (pages, sections, MIME parts, tables, forms, annotations).
2. Unit kinds: the smallest piece that can carry a dated fact (message, paragraph, table row, form field, comment,
   tracked change, OCR line/block). Parent links (thread, table, page).
3. Location (`où`) precise enough to find the unit again: sheet!cell, page + bbox, paragraph index, MIME part, region.
4. Metadata: author, recipients, own date and its source (header, comment date, file properties = low reliability).
5. Extraction technique and its known failure modes; for OCR, the per-unit confidence.
6. Conservation check with an independent reader (skill `information-conservation`).
7. Fabricated test files covering each point, plus regression on all existing tests.

## Candidate libraries (verify licence and offline use before proposing)
e-mail: stdlib `email` (.eml); .msg needs a parser (extract-msg is GPL-3.0). Word: python-docx (MIT) + raw XML for
comments/tracked changes. PDF: pdfplumber (MIT) / pypdf (BSD); PyMuPDF is AGPL. OCR: Tesseract (Apache-2.0) via
pytesseract, TSV output for boxes and confidences. Never send documents to external services.

## Constraints
Do not change the validated Excel method except for a verified bug (surgical fix + test). Never drop information
at reading time: filtering is decided later, per indicator.
