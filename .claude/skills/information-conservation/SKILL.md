---
name: information-conservation
description: Design and run the information conservation check (nothing lost, nothing invented) for a document reader using an independent reader, and its OCR-specific counterpart (confidence and agreement, not conservation). Use after any change to a reader and for every new format.
---
# Information conservation

## Existing check (validated for Excel, cellules/07.py + 13.py)
An independent reader without the method's logic lists every non-empty cell; each must be found in the journal
(row value, column name, title, or deliberately discarded) else it is LOST; each journal value must exist in the file
else it is INVENTED. Result per file: conservation % and the lists of lost / invented values.

## Extension principle per format
- e-mail: every header and every text/plain or text/html part (after HTML-to-text) maps to units; attachments listed.
- Word: every paragraph, table cell, comment, header/footer and tracked change from the raw XML maps to units.
- Digital PDF: every word of a second extractor (e.g. pypdf vs pdfplumber) maps to units on the same page.
- OCR: conservation cannot be proven (no reference text). Report per-unit confidence, and agreement between two
  independent OCR passes/configurations; mark low-agreement regions; never present OCR text as exact.

## Validation
The check itself is tested: a removed value must be detected as lost; an added value as invented.
