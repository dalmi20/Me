---
name: reader-agreement
description: Method for the readers (R1 NLI-definition, R2 NLI-cues, R3 written cues, and any approved new reader) and the unsupervised agreement model (Dawid-Skene with abstentions and shrinkage) that yields evidence probabilities - assumptions, identifiability, dependence diagnostics, calibration wording. Use for any change to readers, the agreement model or probability estimation.
---
# Readers and agreement model (Step 5.2 c)

## Existing method (verified in cellules/22.py)
- Readers vote 1/0/None per unit × signal. NLI vote = argmax is "entailment". R3 = whole-word cue match (accent/case-insensitive).
- Dawid–Skene, two parameters per reader (sensitivity, specificity), per signal, EM from majority vote; smoothing with
  2 pseudo-votes per reader centred on its pooled reliability; label-flip if readers worse than chance;
  ≥3 active readers required, otherwise mean of votes flagged "non calibrée".
- Exclusive signals (`excludesSignal`) share probability mass pro rata (cellules/23.py).

## Known limitations (to address only through approved proposals)
R1 and R2 share one model (dependence ⇒ over-confidence); R2 and R3 both derive from the cue list; 3 binary readers ⇒
the 2-parameter model is just-identified (7 parameters, 7 free cell frequencies); the pseudo-count 2 is a hand-set
constant; small signals are unstable; argmax discards the NLI score.

## Procedure for a change
1. State the conditional-independence assumption for each reader pair. With 3 readers the model is saturated: fit and
   dependence cannot be tested; such diagnostics need ≥4 readers. R2 depends on R1 (same model) AND on R3 (same cues).
2. Prefer adding readers with different evidence sources (e.g. embedding similarity to ontology definitions,
   structural/contextual reader) over re-using the same model.
3. Derive any prior strength from data (empirical Bayes / marginal likelihood) or run a sensitivity analysis.
4. Report posterior uncertainty (e.g. bootstrap over units) next to each probability.
5. Wording: "agreement-model posterior", never "calibrated probability" unless calibration is shown against a reference.
