---
name: evidence-identification
description: Ontology-guided procedure that, for each indicator x process, derives what must be found (requirements from the ontology and the formula operands), selects the linked documents, matches unit content to ontology vocabulary beyond exact keywords, lets the reasoner infer the evidence class, and distinguishes extracted from inferred evidence. Use when analyzing or extending what counts as evidence for an indicator.
---
# Evidence identification

## Procedure
1. Requirements (skill `ontology-analysis`): evidence nature, signals, document types, participants, formula operands.
2. Documents: the files linked by Step 4.8 for this indicator × process. `EN_Document` indicators (e.g. IND_021):
   presence of the linked document of a required type is the evidence; the document is not opened.
3. Units: all units of those files from the journal (no top-k, no filter by default).
4. Context: skill `contextualization`; reasoner profile without signal.
5. Semantic reading: readers over the ontology vocabulary — definitions, prefLabel/altLabel/hiddenLabel, signalWord,
   in all available languages. Exact cue matching is one reader, never the only one.
6. Evidence class: the most specific class the reasoner adds when the unit carries the signal — never a hand list.
7. Record extracted facts (what the text says) separately from inferred facts (class, direction, month).

## Constraints
No indicator-specific code; no manually chosen thresholds; no indicator value is computed.
Absence of a signal in a unit is "no evidence found", not "evidence of absence".
