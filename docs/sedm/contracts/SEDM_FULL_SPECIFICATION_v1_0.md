# Software Engineering Domain Model (SEDM) — Full Specification v1.0

**Date:** 2026-10-06  
**Status:** CURRENT DOMAIN SPECIFICATION CANDIDATE — NOT HUMAN-SEALED  
**Immediate parent:** Engineering Reference Model (ERM)  
**Lineage:** PD-KST → PD-KSRM → ERM → SEDM  
**Purpose:** Provide the implementation-independent software-engineering domain specialization of the human-sealed PD-KST / PD-KSRM / ERM baseline.

## 1. Core contract

SEDM specializes ERM for software engineering.

SEDM SHALL:
- preserve inherited PD-KST / CEF semantics;
- preserve PD-KSRM architectural contracts;
- preserve ERM engineering semantics and applicable engineering constraints;
- preserve the fifteen canonical CEF role identities;
- preserve canonical dependency, master invariants and traceability;
- remain implementation-independent at the domain-model level;
- provide reusable software-engineering architecture for downstream product, system and implementation specializations.

SEDM SHALL NOT:
- redefine CEF roles;
- replace canonical Action with software implementation;
- treat a framework, language, build tool or repository topology as canonical software-engineering semantics;
- claim that one software delivery process is universally required;
- collapse architecture conformance into implementation quality.

## 2. Position in the layered architecture

```text
PD-KST / CEF
→ PD-KSRM
→ ERM
→ SEDM
→ 0..n Intermediate Software Specializations
→ Concrete Software System Specification
→ Implementation / Runtime
```

Examples of optional intermediate specializations include:
- Software Product Architecture;
- platform-family architecture;
- regulated-software specialization;
- enterprise deployment profile;
- product-family specialization.

These are optional specializations, not new mandatory canonical layers.

## 3. Domain scope

SEDM applies to software-engineering systems whose work includes purposeful construction, modification, operation or evolution of software-intensive systems.

The domain may include:
- software organizations and teams;
- source code and generated artifacts;
- architecture and design models;
- requirements/specifications;
- build/release/deployment mechanisms;
- production/runtime environments;
- testing and verification systems;
- observability/telemetry;
- incident and defect management;
- engineering knowledge and documentation;
- automated and AI-assisted engineering agents;
- governance/assurance mechanisms;
- capability-development mechanisms.

SEDM does not assume that all software systems are mature, adaptive or full PD-KST members. Boundary Analysis remains separate.

## 4. Reality / Shared Reality boundary

### 4.1 Software Operational Reality

The canonical `Reality` role at software-domain level denotes the actual bounded operational conditions in which the software-engineering system exists and faces consequences.

Software Operational Reality may include:
- actual repository state;
- actual runtime state;
- deployed versions;
- users and usage;
- dependencies and platforms;
- infrastructure;
- incidents/failures;
- regulatory or contractual constraints;
- security/safety constraints;
- resource limitations;
- organizational operating conditions.

Reality is not equivalent to:
- a source model;
- an architecture diagram;
- a requirements document;
- a monitoring dashboard;
- a database snapshot;
- an issue tracker.

Those are representations or evidence about Reality.

### 4.2 Shared Reality

`Shared Reality` remains the upper common referential and consequential context across:
- users;
- engineering teams;
- organizations;
- external systems;
- regulators;
- suppliers;
- operational environments.

It is not a canonical CEF role and does not mean consensus.

## 5. CEF inheritance

SEDM inherits the canonical role identity unchanged:

```text
Reality
→ Purpose
→ Observation
→ Representation
→ Meaning
→ Knowledge
→ Intent
→ Reason
→ Decision
→ Action
→ Result
→ Feedback
→ Learning
→ Capability
→ System
→ Reality
```

The closing Reality occurrence is the same role at closure.

Canonical dependency is semantic rather than mandatory wall-clock sequence.

Software realizations MAY be:
- concurrent;
- recursive;
- asynchronous;
- distributed;
- automated;
- human-in-the-loop;
- multi-agent;
- multi-repository;
- multi-runtime.

## 6. Software role-realization contract

| Canonical role | Software-engineering specialization / realization examples |
|---|---|
| Reality | codebase/runtime state, users, infrastructure, dependencies, production conditions, incidents, constraints |
| Purpose | software purpose, product/engineering objective, requirement intent, reliability/safety objective |
| Observation | repository inspection, telemetry, tests, monitoring, user/incident signals, measurements |
| Representation | source/AST/schema/model, requirements, architecture model, issue/test record, metrics |
| Meaning | interpreted defect, architectural implication, domain interpretation, diagnostic meaning |
| Knowledge | accepted engineering knowledge, validated constraints, documented evidence, proven/qualified claims |
| Intent | scoped engineering change intent, remediation commitment, product/architecture change direction |
| Reason | diagnosis, alternatives, trade-off analysis, risk/constraint reasoning |
| Decision | authorized engineering/product/operational decision |
| Action | code/configuration change, migration, deployment, operational intervention, policy/process/documentation change |
| Result | produced artifact/state/effect caused by Action |
| Feedback | returned evidence about result, process or operational environment |
| Learning | persistent revision of knowledge, rules, models, standards or practices |
| Capability | durable engineering/system ability enabled or changed through learning/institutionalization |
| System | organized socio-technical software-engineering whole coordinating providers, artifacts and processes |

A realization MAY support several roles. A role MAY be distributed across several mechanisms/providers.

## 7. Critical non-collapse distinctions

SEDM SHALL preserve at minimum:

```text
Reality ≠ Representation
Observation ≠ Representation
Representation ≠ Meaning
Meaning ≠ Knowledge
Purpose ≠ Intent
Knowledge ≠ Reason
Reason ≠ Decision
Decision ≠ Action
Action ≠ Result
Result ≠ Feedback
Feedback ≠ Learning
Learning ≠ Capability
Capability ≠ System
```

Software-specific implications include:

- Implementation is an Action realization, not Action itself.
- Test execution may realize Observation and generate Feedback; it is not definitionally either role.
- Telemetry is an observation mechanism/representation source, not Reality itself.
- A repository is part of operational Reality and also contains representations/artifacts; these identities must not be conflated.
- A passing quality gate is not equivalent to Knowledge unless its evidence/meaning/acceptance conditions justify that claim.
- A recorded lesson is not Capability until durable ability is changed.

## 8. Software Knowledge Architecture

SEDM specializes the inherited engineering knowledge loop as:

```text
Software Purpose
→ Software Inquiry / Research
→ Software Evidence
→ Software Knowledge Synthesis
→ Software Engineering Knowledge Corpus
→ Software Engineering Theory / Doctrine
→ Software Formalization
```

### 8.1 Software Inquiry / Research

May include:
- problem investigation;
- incident analysis;
- architecture research;
- technology evaluation;
- experiment;
- benchmark;
- user/operational research;
- security/reliability analysis.

### 8.2 Software Evidence

May include:
- source facts;
- test results;
- runtime traces;
- metrics;
- incidents;
- user evidence;
- benchmark results;
- formal/static analysis;
- external standards/research;
- verified architecture facts.

Evidence SHALL retain provenance and scope.

### 8.3 Software Knowledge Synthesis

Transforms evidence into defensible engineering knowledge through:
- comparison;
- triangulation;
- interpretation;
- conflict resolution;
- assumption testing;
- uncertainty qualification;
- scope qualification.

### 8.4 Software Engineering Knowledge Corpus

May include:
- architecture knowledge;
- design rationale;
- constraints;
- known failure modes;
- operational lessons;
- patterns;
- standards;
- decisions;
- validated technical claims;
- domain doctrine.

A corpus is not automatically Knowledge merely because data is stored. Epistemic acceptance remains necessary.

### 8.5 Software Theory / Doctrine

Captures reusable explanatory or prescriptive engineering knowledge at an appropriate scope.

It SHALL distinguish:
- evidence;
- interpretation;
- hypothesis;
- policy/doctrine;
- recommendation.

### 8.6 Software Formalization

May express knowledge as:
- specifications;
- schemas;
- contracts;
- invariants;
- models;
- policies;
- testable rules;
- executable validators;
- architecture constraints.

Formalization does not guarantee truth; it makes semantics explicit and testable.

## 9. Software Model Architecture

SEDM defines an implementation-independent model region including:

### 9.1 Software Organization Model
Represents relevant ownership, roles, decision rights, responsibilities and organizational boundaries.

### 9.2 Software System Model
Represents software/system boundaries, major elements, relationships, states and dependencies.

### 9.3 Software Artifact Model
Represents persistent software-engineering artifacts such as:
- source;
- schemas;
- configuration;
- packages;
- tests;
- documents;
- generated assets;
- model outputs.

### 9.4 Architecture / Design Model
Represents intended structure, interfaces, constraints and design decisions.

Model elements are not CEF roles. They are architectural structures that may realize or support several canonical roles.

## 10. Software Operational Architecture

The operational region may contain:

```text
Change / Implementation
→ Build / Integration
→ Release / Deployment
→ Operation
→ Observation
→ Feedback
→ Learning
→ Capability Evolution
```

This is not a mandatory temporal pipeline.

### 10.1 Change / Implementation

Software Action may be realized through:
- code modification;
- configuration;
- data/schema migration;
- infrastructure change;
- deployment;
- rollback;
- documentation/policy change;
- operational intervention.

### 10.2 Build / Integration

Build/integration mechanisms translate and compose artifacts. They are operational mechanisms and evidence producers, not new canonical roles.

### 10.3 Release / Deployment

Release/deployment changes which software/system state becomes available or active. It may be governed by authority, validation, adoption and activation rules.

### 10.4 Operation

Operation is where the software system participates in bounded Reality and produces consequences.

### 10.5 Observation

Operational/repository/system observation may use:
- logs;
- traces;
- metrics;
- tests;
- inspection;
- monitoring;
- probes;
- user signals.

### 10.6 Feedback

Feedback returns selected evidence about:
- Action;
- Result;
- process;
- environment;
- stakeholder effect.

### 10.7 Learning

Learning is persistent revision of:
- engineering knowledge;
- models;
- rules;
- tests;
- standards;
- architecture assumptions;
- processes;
- policies.

### 10.8 Capability Evolution

Capability evolution converts validated learning into durable capacity through:
- code/system changes;
- tooling;
- automation;
- tests;
- training;
- standards;
- process;
- documentation;
- governance integration.

## 11. Software evidence and validation

A software-domain claim SHOULD identify:
- claim;
- source/evidence;
- scope;
- version;
- uncertainty;
- validation status;
- expiry/freshness where relevant.

Evidence families may include:
- unit/integration/system tests;
- static analysis;
- formal analysis;
- architecture conformance;
- benchmark;
- runtime telemetry;
- incident evidence;
- security/safety evidence;
- user/operational evidence;
- manual expert review.

No one evidence type is universally sufficient.

## 12. Governance and assurance

SEDM inherits ERM governance/lifecycle semantics where a governed software profile is claimed.

Cross-cutting concerns may include:
- authority;
- accountability;
- security;
- privacy;
- safety;
- compliance;
- risk;
- provenance;
- auditability;
- change approval;
- deployment/activation rights.

Agency, Authority and Accountability remain cross-cutting rather than new CEF roles.

Capability does not imply authority.

## 13. Validation vs adoption

Software engineering SHALL distinguish:

- epistemic/technical validation: “is the candidate sufficiently supported/acceptable on evidence?”
- organizational adoption: “should we adopt it under priority, risk, cost and authority constraints?”

A technically validated change may remain:
- backlog;
- debt;
- rejected for non-epistemic reasons;
- pending adoption.

## 14. Hold / Monitor

A governed software process MAY choose Hold / Monitor rather than Action.

Hold is not Action, but during Hold:
- Reality may change;
- evidence may expire;
- risk/opportunity may change;
- new triggers may require re-observation or escalation.

Hold SHOULD identify owner, trigger, timeout and escalation.

## 15. Software capability lifecycle

Candidate software capability changes may be:
- validated;
- adopted;
- deferred;
- institutionalized;
- activated;
- rolled back;
- retired;
- invalidated.

Persistent lineage SHOULD preserve:
- reason;
- evidence;
- authority;
- version;
- affected system/capability;
- state transitions.

## 16. Domain specialization contract

A downstream software specialization SHALL:

1. name SEDM as immediate parent or identify an explicit intermediate specialization whose lineage reaches SEDM;
2. preserve the fifteen CEF role identities for a full-core claim;
3. preserve Reality grounding/closure;
4. keep Shared Reality as upper context;
5. preserve Action/Result/Feedback/Learning/Capability distinctions;
6. preserve role ≠ architecture element ≠ implementation component;
7. preserve semantic dependency without requiring a waterfall;
8. map all new local architecture elements to inherited semantics;
9. define evidence/validation expectations appropriate to the specialization;
10. preserve complete lineage and version/provenance.

## 17. System Specification handoff

A concrete software system SHALL be specified through the generic System Specification contract.

SEDM therefore delegates system-specific concerns such as:
- exact system boundary;
- exact providers;
- exact interfaces;
- exact implementation acceptance criteria;
- exact architecture element IDs;
- exact deviations

to the System Specification layer.

SEDM itself remains reusable and implementation-independent.

## 18. Implementation handoff

Implementation/runtime conformance belongs below System Specification.

A live software implementation SHALL NOT be treated as conformant merely because its documentation claims SEDM lineage.

Strong implementation conformance requires evidence against a pinned System Specification through:
- mapping;
- build/test evidence;
- configuration/deployment identity;
- runtime evidence where claimed;
- deviations.

## 19. Conformance

SEDM inherits the five conformance levels:

1. Concept Conformance
2. Semantic Conformance
3. Dependency Conformance
4. Invariant Conformance
5. Traceability Conformance

For a downstream full-conformance claim:
- inherited roles SHALL be represented;
- inherited canonical dependencies SHALL not be broken;
- local elements SHALL be traceable;
- parent/version pins SHALL be identifiable;
- inherited semantics SHALL not be redefined.

Passing declarative conformance does not prove implementation behavior.

## 20. Evolution and versioning

SEDM evolves through explicit domain-model revision.

A revision SHALL record:
- changed concepts;
- changed role realizations;
- changed constraints;
- changed evidence requirements;
- changed specialization rules;
- compatibility impact;
- parent/upstream changes that motivated revision.

Routine product/system variation belongs downstream.

## 21. Non-goals

SEDM does not prescribe:
- one software lifecycle;
- one programming language;
- one architecture style;
- one CI/CD model;
- one cloud/runtime topology;
- one company structure;
- one agent framework;
- one testing stack;
- one repository layout.

## 22. Examples of conforming refinement

### Example A — Static analysis platform
A repository parser may realize Observation and Representation while generated architectural findings contribute to Meaning/Knowledge. It does not become a new canonical role.

### Example B — Deployment system
A deployment mechanism may realize Action/Activation under governance and produce Result; telemetry then supports post-action Observation and Feedback.

### Example C — AI-assisted engineering
An AI agent may supply portions of Observation, Meaning, Reason or Action, while Purpose/Authority/Accountability remain distributed across human and organizational providers.

## 23. Counterexamples / non-conformance

### Counterexample A
“Implementation replaces Action in software.”

**Non-conforming:** mechanism substituted for inherited role.

### Counterexample B
“Telemetry is Reality.”

**Non-conforming:** representation/observation mechanism confused with actual operational state.

### Counterexample C
“The system passed tests, therefore Learning and Capability exist.”

**Non-conforming:** test evidence does not itself establish persistent learning or durable capability.

### Counterexample D
“A product architecture is mandatory for every software system.”

**Non-conforming:** Product Architecture is an optional intermediate specialization.

## 24. Current authority boundary

This v1.0 full specification is a current SEDM domain-model candidate built from:
- the existing SEDM editorial foundation;
- the human-sealed PD-KST / PD-KSRM / ERM baselines;
- the v2.0 CEF formalization;
- the layered architecture and generic System/Implementation contracts.

It is not yet human-sealed.

A later human seal would establish versioned domain-model authority; it would not prove empirical software-engineering effectiveness or C11 scientific validity.
