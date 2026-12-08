---
name: contextualization
description: Rules for situating each unit before reasoning - kind (ExchangeMessage / DocumentRecord), sender and recipient organizations, document types and their sending direction, replies (isFollowedBy), external persons, and the date that places the unit in a month. Use when changing or extending situer()/date_retenue() or adding a format with actors.
---
# Contextualization (Step 5.2 b)

## Existing rules (cellules/21.py)
- Message/comment/reply → ExchangeMessage; row/field → DocumentRecord.
- Sender = organization of the author (external persons do not count). Recipient = organization of written
  recipients; all in the sender's organization ⇒ internal; no written recipient (shared-file comment) ⇒ the other
  participant of the process when there are exactly two.
- Document rows: direction from the document types (`isSentBy` / `isSentTo`) given by Step 4.8.
- Reply from another organization ⇒ `isFollowedBy`.
- Date: own date; else earliest written date; else file version date; else "sans date" (choice NOT validated:
  a planned date can move a unit to a future month).
- `raison` explains why a unit cannot be inter-company.

## Rules for changes
Context knowledge not in the ontology belongs here (methodological layer) and must be explicit, generic and tested.
Every unit keeps its `raison` when context is missing: missing context ≠ negative evidence.
