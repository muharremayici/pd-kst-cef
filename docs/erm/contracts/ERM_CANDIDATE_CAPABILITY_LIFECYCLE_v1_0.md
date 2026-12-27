# ERM Candidate Capability Lifecycle v1.0

**Date:** 2026-10-05  
**Status:** A4 ERM COMPANION SPECIFICATION CANDIDATE — NOT HUMAN-SEALED

## 1. Core lifecycle

The sealed ERM view specializes capability evolution through:

```text
Learning
→ Candidate Capability Change
→ Validation Gate
→ Validated Candidate
→ Adoption Gate
→ Institutionalization
→ Institutionalized Capability
→ Prepared System
→ Activation
→ next active System version
```

Not every Learning occurrence produces a Candidate Capability Change.

## 2. Candidate state

A candidate SHOULD identify:

- source learning/evaluation evidence;
- intended capability change;
- scope;
- affected system/version;
- expected benefit/risk;
- owner;
- evidence freshness;
- dependencies;
- rollback/retirement considerations where relevant.

## 3. Validation Gate

Validation is epistemic/technical admissibility of the candidate under stated evidence and conditions.

Possible outcomes:

- validated;
- candidate formulation/scope revision;
- evidence/learning revision;
- epistemic rejection.

Validation SHALL NOT silently perform the organizational Adoption decision.

## 4. Adoption Gate

Adoption determines whether a validated candidate should be institutionally accepted under priorities, risk, resources, authority and policy.

Possible outcomes:

- adopted for institutionalization;
- `Capability Debt` — adopted but implementation/institutionalization deferred;
- `Validated Candidate Backlog` — validated but adoption decision pending;
- adoption rejection.

## 5. Backlog re-entry

`Validated Candidate Backlog → Adoption review`

A backlog record SHOULD retain:

- owner;
- review cadence/trigger;
- evidence freshness/expiry;
- priority/context;
- supersession relation;
- escalation/closure rule.

Expired evidence SHALL require revalidation or an explicit bounded exception before adoption.

## 6. Capability Debt re-entry

`Capability Debt → Institutionalization readiness review → Institutionalization`

Debt SHOULD retain:

- owning authority;
- reason for deferral;
- expected cost/risk of delay;
- target/review date;
- prerequisites;
- evidence freshness;
- escalation condition;
- retirement/closure rule.

## 7. Rejection reason typing

Rejected candidates SHALL preserve at least one typed reason:

- `epistemically_invalid`;
- `insufficient_evidence`;
- `scope_invalid`;
- `duplicate`;
- `conflicting`;
- `unauthorized`;
- `unacceptable_risk`;
- `cost_priority`;
- `obsolete`;
- `superseded`;
- `other_typed` with explicit rationale.

Epistemic rejection and organizational refusal SHALL remain distinguishable.

## 8. Institutionalization outcomes

Institutionalization may be:

- complete;
- partial;
- failed;
- cancelled;
- superseded before activation.

Partial/failed institutionalization SHALL NOT silently appear as a ready Prepared System.

## 9. Activation outcomes

Activation may be:

- successful;
- failed;
- aborted;
- rolled back;
- emergency-disabled after activation.

The active system-version binding advances only after successful activation.

## 10. Post-adoption invalidation

A previously validated/adopted/institutionalized capability may become invalid because of:

- contradictory evidence;
- changed Reality/constraints;
- discovered harm or unacceptable risk;
- invalid assumptions;
- dependency/version change;
- policy/legal change;
- observed failure.

Invalidation SHALL trigger an explicit path to reassessment, restriction, rollback, disablement, supersession or retirement. Historical evidence remains preserved.

## 11. Capability retirement

Retirement removes or deactivates an existing capability intentionally. A retirement record SHOULD include authority, rationale, affected versions, migration/rollback plan, residual obligations, and verification that dependent functions are handled.

Retirement is a capability lifecycle change, not deletion of historical provenance.
