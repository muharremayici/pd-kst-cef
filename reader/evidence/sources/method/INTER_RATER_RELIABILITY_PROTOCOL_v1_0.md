**Historical reading copy.** Internal paths in parentheses refer to the v1.10.24 selection. Wording and section references follow the original edition.

# Boundary Analysis — Inter-Rater Reliability Protocol v1.0

**Date:** 2026-10-05  
**Status:** PROTOCOL CANDIDATE — NO EMPIRICAL RELIABILITY CLAIM YET

## 1. Objective

Measure whether independent evaluators apply the Boundary Analysis definitions consistently. The protocol evaluates the method/evaluator agreement; it does not validate PD-KST by itself.

## 2. Evidence freeze

All raters for a case SHALL receive the same evidence packet version/hash. Additional evidence introduced later creates a new evaluation round.

## 3. Independence

Before first submission, raters SHALL NOT see one another's role scores, confidence values, classification or rationale.

## 4. Required statistics

For two raters over a multi-case set, report at least:

- per-role exact agreement;
- overall exact agreement across scorable role/case pairs;
- per-role linear-weighted Cohen's kappa where enough non-missing variation exists;
- boundary-class exact agreement;
- unweighted Cohen's kappa for boundary class where estimable;
- unresolved/abstention rate;
- mean absolute confidence difference.

Do not hide undefined kappa caused by zero variance; report it as `NA` and retain raw agreement.

## 5. Reliability interpretation

This protocol does not seal universal numeric acceptance thresholds. A future empirical calibration study should establish thresholds before using reliability as a formal release gate.

Until then, statistics are descriptive and disagreements are audit evidence.

## 6. Disagreement taxonomy

Adjudication SHALL classify material disagreements as one or more of:

- `boundary_definition` — raters used different system/case boundaries;
- `evidence_interpretation` — same evidence, different interpretation;
- `role_definition` — canonical role definition applied differently;
- `evidence_sufficiency` — one rater judged evidence inadequate;
- `agency_or_purpose_ownership` — disagreement about delegated/owned agency/purpose;
- `membership_vs_maturity` — disagreement caused by conflation of applicability and adaptive maturity;
- `other` — with explanation.

## 7. Adjudication

Adjudication creates a third record; it SHALL NOT overwrite original independent ratings. The adjudicated record identifies participants, changed fields and rationale.

## 8. Publication rule

Do not report “high inter-rater reliability” unless the actual study corpus, raters, statistics and uncertainty are disclosed. Synthetic fixtures validate tooling only.
