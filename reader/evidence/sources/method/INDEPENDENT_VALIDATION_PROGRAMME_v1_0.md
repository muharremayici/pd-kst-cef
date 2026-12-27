**Historical reading copy.** Internal paths in parentheses refer to the v1.10.24 selection. Wording and section references follow the original edition.

> **S12 · Reading note for v1.8.3, 18 December 2026.** Study designs only. The five companion protocols describe methods. Each study still requires a fixed sample, measures and an analysis plan. Published case labels are unsuitable for blinded ratings. The reporting case is fictional.
> See S14 (../amendments/PUBLICATION_CORRECTIONS_v1_3_3.md). The source body is preserved byte for byte.

> **Companion protocols** · A — Rater agreement (INTER_RATER_RELIABILITY_PROTOCOL_v1_0.md) · B — New cases (HOLDOUT_AND_REPLICATION_SAMPLING_PROTOCOL_v1_0.md) · C — Role removal (ROLE_ABLATION_PROTOCOL_v1_0.md) · D — Model comparison (COMPETING_MODEL_COMPARISON_PROTOCOL_v1_0.md) · E — Prospective prediction (PROSPECTIVE_PREDICTION_PROTOCOL_v1_0.md)

<!-- RETAINED_SOURCE_BODY_START -->
# PD-KST / CEF Independent Validation Programme v1.0

**Date:** 2026-10-05  
**Status:** EXECUTION-READY RESEARCH PROTOCOL — EMPIRICAL EXECUTION NOT STARTED  
**Authority:** A4 methodology candidate; does not constitute validation results.  
**Prerequisites:** V8 recovery closure; C1–C9 consolidation/formalization complete; Boundary Analysis evaluator package available.

## 1. Purpose

This programme defines how PD-KST/CEF shall be tested beyond internal consistency and author-led retrospective analysis.

The programme separates five distinct studies:

1. independent Boundary Analysis replication and inter-rater reliability;
2. true hold-out domain evaluation;
3. controlled canonical-role ablation;
4. competing-model comparison;
5. prospective predictive validation.

No study may be described as independent merely because a different AI model or a new chat generated an analysis. Primary independence requires evaluators who were not involved in creating the theory, canonical role set, case classification, or study outcomes.

## 2. Non-negotiable anti-circularity rules

- The theory author/project owner SHALL NOT provide primary blinded ratings.
- At least three independent evaluators SHOULD complete the primary Boundary Analysis study before adjudication.
- Evaluators SHALL receive a frozen handbook and frozen evidence packet for each case.
- Original PD-KST case labels, historical classifications, expected answers, and author commentary SHALL be hidden during primary rating.
- Evidence packets SHALL be hash-pinned before ratings begin.
- All exclusions, amendments, failed cases, abstentions, and missing evidence SHALL remain visible.
- `unresolved` SHALL remain a legitimate outcome.
- Competing models SHALL be defined from frozen source packets before comparative scoring.
- Statistical and qualitative analysis rules SHALL be preregistered before outcome inspection.
- Synthetic fixtures validate tooling only; they SHALL NOT count as empirical evidence.

## 3. Study A — independent replication / reliability

### Objective

Determine whether independent evaluators can apply the current Boundary Analysis definitions with reproducible agreement.

### Primary outcomes

- per-role ordinal agreement;
- boundary-class agreement;
- Purpose / Knowledge / Agency boundary agreement;
- disagreement taxonomy: evidence, boundary, definition, or judgment driven.

### Reliability metrics

Use metrics appropriate to the data and design, including:

- weighted Cohen's kappa for pairwise ordinal role ratings;
- Fleiss' kappa where appropriate for multiple raters and categorical outcomes;
- Krippendorff's alpha where missing/abstention handling or multiple raters makes it preferable;
- raw percent agreement as a descriptive supplement, never as the sole reliability statistic.

No universal pass threshold is sealed in advance. Interpretation SHALL report confidence intervals where feasible and role-level heterogeneity rather than reducing the entire study to one scalar.

## 4. Study B — true hold-out evaluation

Hold-out cases must not have materially contributed to role formation, canonical role justification, the original Boundary Analysis synthesis, or calibration of the evaluator handbook.

A domain merely being mentioned in prose is not automatically contamination. The contamination audit SHALL distinguish:

- incidental mention;
- illustrative example;
- substantive mapping;
- formal Boundary Analysis case;
- theory-forming evidence.

Only cases without substantive/formal/theory-forming use may be admitted to the true hold-out set.

## 5. Study C — role ablation

Ablation tests whether removing one canonical role causes measurable explanatory, diagnostic, traceability, or predictive loss relative to the full model.

The study SHALL NOT score an ablated model poorly merely because it violates the current canonical definition. It must evaluate information loss against case evidence using preregistered criteria.

Each of the 15 single-role ablations SHALL be tested. Pairwise ablations may be exploratory and SHALL be labeled separately.

## 6. Study D — competing-model comparison

CEF SHALL be compared against simpler or neighboring models using the same frozen cases and outcome rubric where possible.

Candidate comparison families include OODA, MAPE-K, DIKW, Knowledge-to-Action, Double-Loop Learning, generic lifecycle models, and simple input-process-output-feedback models. The final comparison set SHALL be frozen before scoring and each model SHALL have a source-grounded definition packet.

The question is not whether another framework contains the same words. The primary question is whether CEF's extra conceptual cost yields additional explanatory, diagnostic, traceability, boundary, or predictive value.

## 7. Study E — prospective predictive validation

Prospective validation is distinct from retrospective fit.

Before observing future outcomes, the study SHALL record predictions derived from a role/dependency profile, including failure modes expected if specified role/dependency weaknesses persist. Outcomes are then assessed after a predefined observation interval.

Examples of candidate prediction families already present in the research corpus include:

- weak Representation–Meaning integrity → contextually wrong but locally plausible decisions;
- weak Decision–Action bridge → approval/commitment backlog;
- strong Feedback with weak Learning → repeated incidents;
- strong Learning with weak Capability → lessons not translated into durable performance;
- strong Capability with weak Purpose alignment → efficient movement in the wrong direction;
- fragmented System integration → local success with global regression.

These are hypotheses to test, not validated laws.

## 8. Study separation

The programme SHALL maintain separate datasets and result records for:

- `replication` — cases already represented in theory-building or prior Boundary work;
- `holdout` — cases certified free of material theory-forming use;
- `prospective` — cases/events for which predictions are frozen before outcomes are known.

A case SHALL NOT change category after outcomes are inspected unless an amendment is logged and the original category remains preserved.

## 9. Minimum execution package

Before empirical execution, the study registry SHALL include:

- protocol version and hash;
- current CEF role/edge registry hashes;
- Boundary evaluator handbook hash;
- case-selection protocol;
- evaluator independence attestations;
- blinding plan;
- evidence-packet hashes;
- hypotheses and primary/secondary outcomes;
- analysis plan;
- exclusion rules;
- stopping rule;
- amendment policy;
- competing-model definitions where applicable.

## 10. Result authority

Possible result labels:

- `NOT_STARTED`;
- `DATA_COLLECTION_OPEN`;
- `ANALYSIS_LOCKED`;
- `RESULTS_AVAILABLE_NOT_ADJUDICATED`;
- `ADJUDICATED`;
- `REPLICATION_FAILED`;
- `INCONCLUSIVE`.

`PASS`/`PROVEN` SHALL NOT be used as global theory status merely because one study reports favorable outcomes.

## 11. Current boundary

C10 creates the execution-ready protocol and machine validation package. It does **not** supply independent human evaluators, real hold-out evidence packets, future outcomes, empirical reliability statistics, or prospective results. Those require actual external execution.
