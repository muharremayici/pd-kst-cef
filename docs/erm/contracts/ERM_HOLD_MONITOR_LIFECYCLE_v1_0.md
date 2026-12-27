# ERM Hold / Monitor Lifecycle v1.0

**Date:** 2026-10-05  
**Status:** A4 ERM COMPANION SPECIFICATION CANDIDATE — NOT HUMAN-SEALED

## 1. Semantic position

`Hold / Monitor` is an ERM lifecycle mechanism reached from Decision when intervention is deferred or controlled inaction is selected.

**Hold is not canonical Action.** Choosing Hold does not imply that Reality stops changing.

## 2. Required hold record

Every governed Hold SHOULD identify:

- hold ID;
- triggering Decision and rationale;
- owner;
- scope/object under hold;
- start time;
- monitoring plan;
- evidence/signal threshold;
- timeout/expiry;
- escalation rule;
- authorized re-entry routes;
- accountability record.

## 3. Consequence semantics

During Hold:

- opportunity cost may accumulate;
- evidence may become stale;
- external conditions may drift;
- risk may increase or decrease;
- deadlines/rights/constraints may expire;
- other actors may change Reality.

These are not reclassified as the held system's Action. They become part of later Reality/Observation evidence and may force renewed reasoning or governance review.

## 4. Re-entry routes

A Hold may re-enter through:

- `Observation` when new signals/evidence are required;
- `Reason` when evidence changed but intent remains;
- `Decision` when the prior decision is ready for reconsideration;
- `Action` only after an authorized decision permits intervention;
- closure/cancellation when the purpose/intent is withdrawn or the matter becomes obsolete.

## 5. Expiry and escalation

A hold without timeout or a justified indefinite-monitoring policy is incomplete.

At timeout/threshold, the lifecycle SHALL produce an explicit event such as:

- continue monitoring with renewed authority;
- escalate;
- reopen Reason/Decision;
- authorize Action;
- cancel/close;
- declare evidence insufficient/unresolved.

## 6. Trace invariant

The chain `Decision → Hold → monitoring evidence → re-entry/closure` SHALL remain reconstructable.
