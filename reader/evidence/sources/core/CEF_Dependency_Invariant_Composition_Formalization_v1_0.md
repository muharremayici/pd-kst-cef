**Historical reading copy.** Internal paths in parentheses refer to the v1.10.24 selection. Wording and section references follow the original edition.

> **S4 · Reading note for v1.8.3, 18 December 2026.** This is the historical typed formalization. Use S14 for E09, E11 and current role descriptions. A decision does not itself establish permission. Its formal invariants operate at a different level from the seven master rules in Appendix B. Registries v1.0, schemas, tests and software mentioned below are outside this selection.
> S13 clarifies the role 15 interpretation left open in §12. Its necessity and any additional connections remain open.
> See S14 (../amendments/PUBLICATION_CORRECTIONS_v1_3_3.md). The source body is preserved byte for byte.

<!-- RETAINED_SOURCE_BODY_START -->
# CEF Dependency, Invariant and Composition Formalization v1.0

**Date:** 2026-10-05  
**Status:** CURRENT EDITORIAL FORMALIZATION CANDIDATE — NOT HUMAN-SEALED  
**Scope:** Machine-checkable formalization of the current 15-role CEF baseline  
**Authority boundary:** This document formalizes already-governed role identity and canonical-flow semantics. It does not claim mathematical completeness, independent validation, or historical recovery of a lost exact graph.

## 1. Formalization objective

CEF is represented as a **typed semantic dependency architecture**, not a temporal workflow.

The formalization separates five things that older prose/diagrams sometimes mixed:

1. canonical role identity;
2. canonical semantic dependencies;
3. optional/recursive/contextual candidate relations;
4. runtime realization and provisioning;
5. cross-cutting metadata such as agency, authority, provenance and time.

## 2. Canonical role set

The unique canonical role identities are exactly:

```text
Reality
Purpose
Observation
Representation
Meaning
Knowledge
Intent
Reason
Decision
Action
Result
Feedback
Learning
Capability
System
```

The second occurrence of Reality in the canonical loop is closure of the same role identity, not a sixteenth role.

`Shared Reality` is not a canonical role. It is typed as an external/upper referential and consequential context.

## 3. Canonical spine

The current governed canonical dependency spine is:

```text
Reality → Purpose → Observation → Representation → Meaning → Knowledge
→ Intent → Reason → Decision → Action → Result → Feedback
→ Learning → Capability → System → Reality
```

Each arrow is interpreted as a **semantic dependency relation**. It does not require the runtime to execute once, serially, synchronously, centrally, or in that clock order.

For a profile claiming **full-core CEF conformance**, every canonical spine relation SHALL be traceably realized either directly or through an explicitly documented distributed/composed realization.

## 4. Edge classes

### 4.1 `canonical_dependency`

Human-governed current spine dependency. Required for a full-core conformance claim as a semantic relation.

### 4.2 `recursive_candidate`

Evidence-supported re-entry or refinement relation observed in the research corpus, but not promoted here to mandatory canonical dependency.

Examples retained as candidates include:

- Feedback → Observation;
- Learning → Representation;
- Capability → Observation;
- Knowledge → Purpose refinement;
- Result → Intent revision.

### 4.3 `integration_candidate`

System-level conditioning/integration relations. Historical research says System integrates and conditions roles, but exact directed edge semantics remain open. These relations are therefore typed as candidate integration relations, not mandatory spine edges.

### 4.4 `contextual`

Relation from a non-role context to a role/system state. `Shared Reality → Reality` is the primary current contextual relation: the bounded operational Reality is situated within the broader common referential/consequential envelope.

### 4.5 `governance_or_constraint`

Cross-cutting authority, safety, ethics, resource, provenance or policy constraints. These do not create new CEF roles.

## 5. Role / realization separation

A canonical role is a semantic identity, not a component, person, file, service, model, organization or process step.

Realization is many-to-many:

- one mechanism MAY realize several roles;
- one role MAY be distributed across several mechanisms/actors;
- one role MAY have repeated concurrent instances;
- a role MAY be externally provisioned if the dependency and provenance remain explicit.

A specialization SHALL NOT silently rename a mechanism as though it replaced a canonical role. Example: `Implementation` may realize Action but is not definitionally identical to Action.

## 6. Occurrence and instance semantics

The formal model distinguishes:

- **role identity** — one of the 15 canonical semantic identities;
- **role occurrence** — an occurrence of that role within a cycle/context;
- **role instance/provider** — actor/component/mechanism supplying that occurrence.

Multiple Observation, Representation, Meaning, Reason, Action or Feedback occurrences may coexist. This does not expand the canonical role set.

## 7. Temporal semantics

Canonical dependency is independent of wall-clock order.

Runtime traces MAY be:

- sequential;
- concurrent;
- asynchronous;
- recursive;
- distributed;
- multi-rate;
- nested across scales.

A runtime evidence record SHOULD preserve when applicable:

- source/event time;
- observation time;
- representation/model version;
- decision time;
- action time;
- result time;
- feedback arrival time;
- learning/revision version;
- freshness/expiry conditions.

Temporal delay or asynchronous execution does not itself violate canonical dependency. Loss of the semantic dependency or untraceable stale evidence may.

## 8. Composition semantics

### 8.1 Full-core profile

A system/profile may claim **full-core CEF conformance** only when all 15 role identities and all 15 canonical spine relations are traceably provisioned at the claimed system boundary.

This is an architectural conformance rule, not a claim that every role must be equally strong, local, synchronous or separately implemented.

### 8.2 Partial profile

A subset may be modeled as a **partial CEF profile** for analysis, component mapping or local workflow description. A partial profile SHALL NOT be labeled a full-core conformant CEF system solely because it uses some roles.

### 8.3 Composed/distributed profile

A composed system MAY provision canonical roles across multiple actors/subsystems. The aggregate may claim full-core conformance only if:

- each required role is traceably provisioned;
- canonical dependencies remain representable across provider boundaries;
- role identity is not lost at interfaces;
- provenance identifies external/distributed provisioning.

### 8.4 Nested scale

A role occurrence at one scale does not automatically satisfy the same role at another scale. Organization-level Learning and individual Learning, for example, require explicit traceability if one is claimed to realize the other.

## 9. Membership versus conformance

This formalization deliberately separates **architectural conformance** from **Boundary Analysis membership/maturity classification**.

It does not seal a minimum sufficient membership set. Historical research explicitly leaves open whether some roles may be latent, distributed or externally supplied and whether Learning is membership-critical versus maturity-critical.

Therefore:

- `full_core` means full architectural provisioning of the current canonical role/dependency set;
- `partial` means a bounded subset/profile;
- Boundary Analysis remains the authority for empirical membership/maturity interpretation.

## 10. Cross-cutting conditions

Agency, governance, authority, accountability, safety, ethics, resources, trust and provenance are not promoted to canonical roles by this formalization.

They MAY be represented as metadata/constraints on roles, edges, providers or system boundaries.

Agency remains explicitly cross-cutting and unresolved as a complete operational contract.

## 11. Invariants

The machine-checkable baseline implements the following invariants:

### INV-01 — Canonical Role Identity
Exactly the governed 15 role identities are valid canonical role IDs.

### INV-02 — Reality Boundary
Reality is the canonical grounding and closure role. Shared Reality SHALL NOT be encoded as a canonical role.

### INV-03 — Closure Identity
The closing Reality occurrence does not create an additional role identity.

### INV-04 — Full-Core Role Coverage
A `full_core` profile SHALL provision all 15 canonical roles.

### INV-05 — Canonical Spine Coverage
A `full_core` profile SHALL provide all canonical spine semantic dependencies.

### INV-06 — Role/Mechanism Separation
A domain/local realization may map to a role but SHALL NOT create a new canonical role by renaming a mechanism.

### INV-07 — No Forced Temporal Waterfall
Conformance SHALL NOT require wall-clock serial execution merely because the canonical spine is ordered semantically.

### INV-08 — Traceable External Provisioning
Externally or distributively provisioned roles SHALL identify their provider/boundary in a conformance profile.

### INV-09 — Partial-Profile Honesty
A partial profile SHALL NOT claim `full_core` conformance.

### INV-10 — Context Separation
Shared Reality and other cross-cutting contexts are typed outside the canonical role set.

## 12. Non-sealed / open areas

This v1.0 candidate does **not** settle:

- mathematical completeness of the 15-role set;
- independent necessity of every spine edge under all domains;
- a universal minimal membership set;
- final System role/meta-role interpretation;
- final Agency operational contract;
- complete synchronization rules;
- universal quantitative role-strength thresholds;
- final subset taxonomy beyond the conservative full/partial/composed distinction.

These remain falsifiable research/formalization targets.

## 13. Machine-readable package

This workstream includes:

- `cef_role_registry_v1_0.json`;
- `cef_edge_registry_v1_0.json`;
- `cef_profile.schema.json`;
- `validate_cef_profile.py`;
- positive and negative fixtures;
- `C6_VALIDATION_REPORT_v1_0.md`.

The machine package is a conformance aid for this editorial candidate. It is not a substitute for human scientific judgment or a human seal.
