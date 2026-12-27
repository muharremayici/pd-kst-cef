# ERM Knowledge & Reasoning Contracts v1.0

**Date:** 2026-10-05  
**Status:** A4 ERM COMPANION SPECIFICATION CANDIDATE — NOT HUMAN-SEALED

## 1. Knowledge Contract

A Knowledge Contract describes the admissibility and bounded use of a knowledge claim. It SHOULD record:

- claim identifier and statement;
- evidence/source identifiers;
- provenance chain;
- scope/applicability;
- uncertainty / confidence representation;
- validity conditions;
- usage limits;
- freshness / expiry;
- contradiction state;
- supersession relation;
- validation/review status.

A stale, contradicted or superseded claim MAY remain historically important but SHALL NOT silently retain current admissibility.

## 2. Reasoning Contract

A Reasoning Contract SHOULD record:

- reasoning task/purpose;
- permitted method or method class;
- assumptions;
- alternatives considered;
- evidence/knowledge references;
- uncertainty handling;
- constraints and policy limits;
- risk treatment where relevant;
- validation/check status;
- trace from rationale to Decision;
- unresolved disagreement or missing evidence.

## 3. Core distinction

Knowledge Contract governs what may be treated as warranted/usable knowledge under stated conditions.

Reasoning Contract governs how that knowledge and other admissible inputs are used to compare alternatives or infer conclusions.

Neither contract is itself the canonical Knowledge or Reason role. They are ERM assurance mechanisms surrounding those role occurrences.

## 4. Failure conditions

Examples of non-conformance include:

- claim without provenance in a context requiring provenance;
- expired evidence used without explicit exception;
- hidden assumption materially affecting Decision;
- reasoning method outside authorized constraints;
- conclusion with no trace to evidence/assumptions;
- contradiction suppressed rather than represented;
- uncertainty collapsed into false certainty.
