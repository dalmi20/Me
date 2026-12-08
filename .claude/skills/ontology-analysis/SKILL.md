---
name: ontology-analysis
description: Read-only analysis of the AIMM OWL ontology - version check, indicators and their process contexts, evidence nature, signals (definition, cues, exclusions, role), required document types and sending direction, participants, measurement specifications and formula operands, OWL 2 RL evidence rules. Use for any ontology, indicator, formula-requirement or reasoner question.
---
# Ontology analysis

## Procedure
1. Locate the `.owl` under `$AIMM_SRC`; run `python .claude/skills/ontology-analysis/ontology_profile.py <file.owl>`
   (version, hash, counts, indicators with specifications, signals, rules, document-type directions, gaps).
2. For one indicator × process: read the context (`concernsIndicator` + `concernsProcess`), `hasEvidenceNature`,
   signals (`isSignalOf`, `signalRole`, `skos:definition`, `skos:hiddenLabel`, `signalWord`, `excludesSignal`),
   `requiresDocumentType`, participants (BFO_0000057), `hasMeasurementSpecification` → `measurementFormula`, `valueUnit`.
3. Formula requirements: identify the operands (what must be counted, over which population, per which period)
   and map each operand to an ontology class or mark it "not represented". Never compute a value.
4. Reasoner behaviour: build a minimal individual (kind, sender, recipient, document type, reply, signal) on a COPY
   of the graph, run `owlrl.DeductiveClosure(owlrl.OWLRL_Semantics)`, report the classes and the axioms responsible.

## Constraints
The ontology file is never modified (a hook blocks it). Gaps are reported, not fixed.
Always state the version actually used vs the version the researcher asked for.
