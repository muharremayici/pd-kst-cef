**Historical reading copy.** Internal paths in parentheses refer to the v1.10.24 selection. Wording and section references follow the original edition.

# Hold-out & Replication Sampling Protocol v1.0

**Date:** 2026-10-05  
**Status:** PREREGISTRATION CANDIDATE — CASES NOT YET FROZEN

## 1. Objective

Prevent retrospective theory-fit cases from being mislabeled as independent hold-outs.

## 2. Case classes

### Replication
A case/domain already used substantively in original research, Canonical Role Justification, Boundary Analysis, calibration, or theory formation.

### True hold-out
A case not materially used to derive, justify, calibrate, or revise the model before its selection and evidence freeze.

### Prospective
A case where predictions are frozen before target outcomes are observed.

## 3. Contamination audit

For every candidate hold-out, search the pre-freeze corpus and classify prior exposure:

- `none`;
- `incidental_mention`;
- `illustrative_example`;
- `substantive_mapping`;
- `formal_boundary_case`;
- `theory_forming_evidence`.

Admission rule:

- `none` and, with explicit rationale, `incidental_mention` may qualify;
- `illustrative_example` requires conservative review and usually belongs in replication;
- `substantive_mapping`, `formal_boundary_case`, and `theory_forming_evidence` are excluded from true hold-out.

## 4. Sampling matrix

The final study should cover heterogeneous system conditions rather than choosing only obvious positive controls. Strata SHOULD include:

- high vs low formal governance;
- centralized vs distributed agency;
- physical vs information-dominant operation;
- stable vs rapidly changing environment;
- human-dominant vs automation-rich realization;
- strong vs weak feedback/learning closure;
- positive, ambiguous, and plausible negative-control cases.

## 5. Candidate-domain discovery

Potential domains may be drawn from emergency response, journalism, ecological management, humanitarian operations, public infrastructure operations, scientific institutions, creative production, human–AI organizations, and other domains **only after** contamination audit. This list is not itself a frozen hold-out sample.

## 6. Sample lock

Before primary ratings:

- case IDs and strata are frozen;
- inclusion/exclusion rationale is recorded;
- contamination audit is preserved;
- evidence packets are hash-pinned;
- replacement rules for unusable cases are preregistered.

## 7. No outcome-driven substitution

A difficult, ambiguous, or theory-inconsistent case SHALL NOT be replaced merely because it reduces agreement or fit.
