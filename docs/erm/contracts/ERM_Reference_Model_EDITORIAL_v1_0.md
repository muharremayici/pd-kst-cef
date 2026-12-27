# Engineering Reference Model — EDITORIAL v1.0

> **Public reading copy.** Internal record identifiers and archive checksums are omitted. The original governs historical validation. The requirements below are unchanged. See [the edition notes](../README.md).

**Date:** 2026-10-05  
**Status:** CURRENT EDITORIAL CANDIDATE — NOT YET HUMAN-SEALED AS A CONSOLIDATED FULL-MODEL EDITION  
**Source lineage:** ERM RC1 Parts I–III + human-sealed reconstructed Part IV + PD-KSRM/PD-KST inheritance contracts.  
**Important scope rule:** The human-sealed `ERM — Governed Engineering Capability Evolution View v1.0` is a named scoped view of ERM, not automatically the full ERM model.

## 1. Core contract

ERM is the engineering specialization of PD-KSRM.

ERM SHALL:

- preserve inherited PD-KST/CEF semantics;
- preserve PD-KSRM architectural contracts;
- specialize the reference architecture for engineering systems;
- remain implementation-independent at the ERM layer;
- define engineering-specific knowledge/execution architecture and specialization rules.

ERM SHALL NOT prescribe a particular engineering discipline or technology stack.

## 2. Position

```text
PD-KST / CEF
→ PD-KSRM
→ ERM
→ Engineering Domain Specification
→ System Specification
→ Implementation
```

PD-KST explains/constrains semantics. PD-KSRM realizes a general reference architecture. ERM specializes that architecture for engineering. Engineering domains specialize ERM further.

## 3. Engineering Knowledge Loop

```text
Purpose
→ Research
→ Evidence
→ Knowledge Synthesis
→ Engineering Knowledge Corpus
→ Engineering Theory
→ Engineering Formalization
```

This is the engineering specialization of the PD-KSRM knowledge-evolution architecture.

It does not replace CEF canonical roles; it must remain traceable to inherited semantics.

## 4. Engineering Execution Architecture

The inherited engineering execution architecture is:

```text
Organization Model
→ Engineering System Model
→ Deliverable Model
→ Engineering Design
→ Implementation
→ Operation
→ Observation
→ Feedback
→ Learning
→ Capability Evolution
```

This is a semantic/architectural structure, not a mandatory single-threaded project lifecycle.

## 5. Engineering-domain specialization

Every engineering domain SHALL:

- inherit ERM;
- preserve inherited semantics and canonical dependency;
- preserve master invariants;
- preserve traceability;
- define domain terminology;
- define domain architecture;
- define domain constraints;
- define domain evidence;
- define a domain capability model;
- define domain validation rules.

Domain-specific naming MAY refine an inherited concept only when inherited semantic identity remains explicit.

## 6. Engineering constraints and conformance

The current ERM Part IV authority is the human-sealed reconstructed companion accepted on 5 October 2026.

A conforming ERM specialization SHALL preserve:

- canonical identity;
- canonical abstraction;
- canonical semantics;
- canonical dependency;
- canonical traceability;
- canonical stability;
- boundary preservation;
- the knowledge/execution distinction;
- the model/operational distinction inherited from PD-KSRM;
- implementation independence at the ERM level.

Five conformance levels apply:

1. Concept Conformance
2. Semantic Conformance
3. Dependency Conformance
4. Invariant Conformance
5. Traceability Conformance

### 6.1 Reality / Shared Reality constraint

- canonical CEF grounding/closure role: **Reality**;
- upper common referential/consequential envelope: **Shared Reality**;
- ERM/domain specializations SHALL NOT substitute Shared Reality for the canonical Reality role;
- observations, results, evidence and feedback SHALL remain traceable to relevant operational Reality boundaries.

## 7. Explicit non-conformance examples

Examples include:

- redefining inherited concepts while retaining their names;
- collapsing Feedback, Learning and Capability without preserving distinct semantics;
- treating implementation/project order as canonical dependency;
- bypassing the immediate parent abstraction;
- inserting discipline-specific technology into ERM as if it were canonical engineering semantics;
- losing traceability to PD-KSRM/PD-KST;
- silently broadening theory applicability;
- replacing canonical Reality with Shared Reality.

## 8. Governed Engineering Capability Evolution View — scoped relation

The human-sealed `ERM — Governed Engineering Capability Evolution View v1.0` is a stable ERM reference view concerned with:

- Governance & Assurance;
- authorization;
- Knowledge and Reasoning Contracts;
- Hold / Monitor;
- evaluation;
- Validation and Adoption Gates;
- candidate/backlog/debt/rejected lifecycle states;
- institutionalization;
- activation / entry into operation;
- capability/system version evolution.

The view preserves CEF role identity and adds engineering mechanisms. These mechanisms are not new CEF canonical roles.

The sealed view's normative Mermaid source governs that **view**. It does not replace the full ERM foundation, knowledge/execution, domain-specialization or conformance contracts consolidated here.

## 9. Historical Part IV boundary

The original historical Part IV body remains unrecovered.

The current reconstructed Part IV is human-sealed as a current companion and SHALL be preserved separately from any future recovered historical original.

## 10. Open ERM companion/formalization work

The current consolidation does not close:

- Hold / Monitor lifecycle detail;
- Backlog/Debt re-entry;
- rejection reason typing;
- institutionalization failure/rollback;
- capability retirement;
- post-adoption invalidation;
- Observation₂ actor/provenance contracts;
- time/system-version synchronization;
- executable conformance tooling;
- worked engineering-domain mapping examples.

These are future extensions/companions, not evidence that the current scoped ERM view is invalid.
