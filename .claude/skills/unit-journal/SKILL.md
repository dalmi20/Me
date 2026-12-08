---
name: unit-journal
description: Rules for the unified unit journal (etape5_journal) shared by all document formats - columns, unit kinds, ids and parents, location, dates and their source, actors, fingerprint - and for proposing schema extensions. Use when reading, extending or validating the journal.
---
# Unit journal

## Current schema (verified in cellules/03.py)
fichier, format, méthode, unité, où, id, parent, date, source de la date, dates lues, de, entreprise de, à,
entreprises à, externe, objet, texte, champs, style, repères, version du fichier, révision, empreinte.
Unit kinds: feuille, tableau, ligne, champ, commentaire, réponse, message, illisible.

## Rules
- One journal for all formats; a column that does not apply stays empty (never invented).
- Keep everything that was read (hidden rows, struck text, cancelled lines) with a mark in `style`; decide later.
- `date` = the unit's own date; `source de la date` says where it comes from; dates written in the text go to `dates lues`.
- Extensions (page, bbox, paragraph, extraction confidence, extraction method version) are proposals: they need approval
  and must be added for all readers at once, with empty values where not applicable.

## Validation
Schema check (same columns, same order, types), unique ids, parents exist, every unit resolves to a location in its file.
