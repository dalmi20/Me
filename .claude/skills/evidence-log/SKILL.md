---
name: evidence-log
description: Schema, provenance and validation rules for the evidence log (etape5_preuves.xlsx/.pkl - sheets Preuves, Par mois, Documents, Lecteurs, Raisons, Ce que dit l'ontologie, A propos) and its proposed extensions. Use when changing the log, adding formats, or checking traceability.
---
# Evidence log (Step 5.2 output)

## Existing "Preuves" columns (verified)
processus, indicateur, fichier, où, unité, date, source de la date, mois, de → à, types de document, réponse de,
classes sans signal, pourquoi pas interentreprises, signaux lus, classes de preuve possibles,
probabilité par classe de preuve, probabilité d'être une preuve, texte.

## Proposed additions (need approval; keep existing columns and order)
evidence_id (stable hash of unit id + indicator + process), unit id and fingerprint, format and reading method,
measurement requirement / formula operand, raw reader outputs (scores, not only votes), posterior uncertainty,
evidence status (supported / not found / not readable / context missing), ontology version + hash, run manifest id.

## Validation
Every row resolves to a journal unit and a source location; no row without provenance; numeric columns typed
(no "" mixed with floats — use NaN/None with an explicit status); totals in "Par mois" equal the sum of rows.
