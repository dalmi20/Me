---
name: unsupervised-validation
description: Validation plan for the unsupervised evidence identification without ground truth - conservation, logical/ontology consistency, repeatability, stability, sensitivity, ablation, reader dependence and model fit, metamorphic tests, traceability, coverage, constructed synthetic references. Use when planning or reporting validation.
---
# Validation without ground truth

## Four levels (never mix them in a report)
1. Technical: tests pass; conservation; schema; repeatability (identical output on re-run).
2. Logical: reasoner results follow the axioms; no evidence class without its signal; exclusions respected.
3. Internal consistency: reader agreement, model fit (observed vs implied vote patterns), dependence diagnostics,
   stability under resampling (bootstrap), sensitivity to every declared parameter, ablation of each reader.
4. Empirical correctness: requires a reference. Without one, say so. A synthetic corpus with injected evidence is a
   constructed reference: report it as such, with its construction bias.

## Additional checks
Metamorphic tests (same content in xlsx/csv/pdf ⇒ same evidence; row order and file name changes ⇒ no change);
robustness to missing context; coverage (units read / units linked; signals without cues); processing time.

## Forbidden
Precision/recall/F1/accuracy without a justified reference; "agreement proves correctness".
