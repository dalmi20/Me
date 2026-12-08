---
name: methodology-review
description: Structured critical review of a methodological proposal or decision for the AIMM evidence identification (assumptions, identifiability, hidden supervision, hand-tuned parameters, calibration claims, ontology duplication). Use before presenting any methodology to the researcher and when a decision is challenged.
---
# Methodology review

## Procedure (follow CLAUDE.md "methodology before implementation")
1. Restate the problem and the decision under review in one paragraph.
2. List the assumptions (statistical, linguistic, ontological, contextual). For each: can it be checked on our data? how?
3. Check the mandatory decisions: unsupervised; generic; ontology unchanged; no generative LLM; no measurement; IND_021 presence rule.
4. Inventory every parameter: value, origin (data / theory / convention / hand-set). Hand-set ⇒ flag; propose a derivation or a sensitivity analysis.
5. Compare ≥2 alternatives in a table (assumptions, identifiability, explainability, cost, data needs, risks).
6. State what the validation can and cannot show without ground truth.
7. Verdict: accept / revise / reject, with the decisions that need the researcher's approval.

## Output
A review note (Markdown), findings labelled by severity. Use the `critical-reviewer` agent for an independent second review.
