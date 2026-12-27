# Software Engineering Domain Model

## Which version did the next shift use?

Muharrem AYICI · 27 December 2026  
Editorial companion v1.2-ed.1 · Published edition

The software passed its tests. The release manager sent it to both stations. On the evening shift, a classification went ahead without the expected identity check. Which part of the service should the team investigate first?

### Abstract

The Software Engineering Domain Model (SEDM) specializes the Engineering Reference Model for the construction, operation and evolution of software. It describes how a team develops knowledge, models a system and changes an operating service. A concrete specification assigns duties to providers. Records from a particular implementation show what happened.

This article follows one verification rule from a disputed measurement to a change in software. It separates the grounds for the rule, the build that could enforce it, the configuration that selected it and the receipt actually used for one job. Sixteen fictional histories keep the build result fixed while the evidence changes. A second exercise examines what a declaration checker can establish about a chosen inventory.

> **Reading guide.** The diagram is on page 3. For the incident, read pages 12–14 together. For the relationship between the domain and a particular program, see pages 15–16. Appendices A–C contain the dependency questions, the inventory exercise and the source record.

**Basis.** [PD-KST v1.10.29](https://github.com/muharremayici/pd-kst-cef/releases/tag/v1.10.29) · [PD-KSRM v1.3-ed.2](https://muharremayici.github.io/pd-kst-cef/pd-ksrm/) · [ERM v1.3-ed.1](https://muharremayici.github.io/pd-kst-cef/erm/) · SEDM full specification v1.0.

## 1. A successful build and an unexplained job

Two stations report the same release number. At station A, the verification feature is active. At station B, a local setting leaves it dormant. A test of the release package can pass for both. The difference appears when we ask which configuration governed a particular job.

SEDM gives a team a way to locate these questions before choosing a language, a repository arrangement, a development process or a deployment platform. Its scope includes changes to configuration, documentation, tests, interfaces and operating arrangements as well as code. [S §§1–3, 21]

## 2. Where the domain sits

| Layer | What it contributes here |
|---|---|
| PD-KST and CEF | The meaning of the functions and the relations a full account must preserve. |
| PD-KSRM | Architectural responsibilities for developing knowledge, modelling work and operating a system. |
| ERM | Engineering responsibilities, evidence and, where claimed, a governed path for evaluating and adopting a change. |
| SEDM | Software artifacts, mechanisms, evidence and constraints that specialize those responsibilities. |
| Optional intermediate models | Reusable family or platform choices when several systems share them. |
| System specification | A concrete boundary, providers, interfaces, departures and acceptance conditions. |
| Implementation and runtime | The particular artifacts and records against which those conditions can be tested. |

An individual service may go directly from SEDM to its system specification. Another may inherit one or more intermediate models. Both must identify the actual parent at each step. [T §4, R §11, E §15, S §§2, 16–18]

## Where the software responsibilities sit

![Figure 1. Software knowledge, models and operations, with direct and intermediate paths to a concrete system. ](figures/05_SEDM_DOMAIN_VIEW_v2_1_REVIEWED.png)

**Figure 1.** The domain view groups seven knowledge items, four models and eight operational items. The four models frame the work. Experience in operation may change later models or practices. The diagram shows both routes to a concrete system specification. [V]

Treat the arrows as architectural relations. A team can investigate a failure while another group prepares a rollback. A configuration change may require no new compilation. The original source includes layout instructions for positioning elements. These carry no added dependency.

The figure retains its historical draft label. A subsequent decision approved this exact view and its rendering. Appendix C records the distinction.

## 3. Fifteen roles in a software service

The service here includes two stations, their operators, a maintenance colleague and a team that supplies a verification feature. The table follows a change to that feature. A role identifies what the system accomplishes. Several providers can contribute to one row. [T §5, E §3, S §§5–7]

| Function | What a reviewer could examine |
|---|---|
| Reality | The fixture in place, the running build and the active setting. |
| Purpose | Keep each classification attributable to the correct setup. |
| Observation | Read the station identifier and the receipt for the job. |
| Representation | Store the pair, time, job and instruction revision. |
| Meaning | Determine which physical setup the two identifiers denote. |
| Knowledge | Accept a bounded explanation after checking rival accounts. |
| Intent | Make revision 4 usable for jobs on the incoming shift. |
| Reason | Compare an automatic check, an assisted route and a hold. |
| Decision | Select an assisted check for the pilot. |
| Action | Enable the receipt comparison for the selected station. |
| Result | The station now runs with the selected setting. |
| Feedback | A matched trace of that state returns to the review group. |
| Learning | The team retains a revised rule for verifying active settings. |
| Capability | The service can repeat the check on comparable jobs in time. |
| System | Coordinate release, access, verification and handover. |

**Scope of System.** The service under study is the whole arrangement. System names the work of coordinating it over time. A profile describes that arrangement. When the next job begins, the actual conditions may have changed. The return to Reality retains the same role identity.

## 4. What was actually running?

A repository contains a configuration file that enables verification. A service still uses a previous setting. The file is real, and the claim it makes about the live service can be wrong. [T §§3.1–3.3, E §4, S §4]

| Object | Question to resolve |
|---|---|
| Operational Reality | Which process, package and setting actually handled the job? Which fixture was fitted? |
| Observation | Who inspected the station, by what method and at what time? |
| Representation | Which version and setting did the trace record? Which event does it describe? |
| Meaning | Does “enabled” describe a default, a requested change or the effective setting? |
| Shared Reality | Can the station team and the external maintainer refer to the same equipment and event even if their reports disagree? |

### Choose a unit before rating it

The operator may lack direct access to the reference record. A colleague may be able to check it in time. Record the operator’s access problem and evaluate the wider service separately. Identify the interface, allowed provider, response time and evidence of use. Distribution alone tells us little about the strength of the provision.

### Preserve four judgments

A purposeful service may be eligible for study even when it rarely revises its practice. Assess adaptation over time, the architecture it claims and its compliance with applicable rules individually. An observed policy breach can coexist with a well documented history of the event. An incomplete history can leave the breach unresolved.

## 5. From a discrepancy to a rule

A review finds a missing fixture identifier in a record. A second finding concerns maintenance ownership. Before changing the software, the team needs a reason to think the proposed check addresses the first problem. [R §§5–6, E §§5, 7, S §8]

| ERM responsibility | Software specialization | An example of work |
|---|---|---|
| Purpose | Software Purpose | Make a classification answerable to the right job. |
| Research | Software Inquiry / Research | Investigate how the wrong fixture could be accepted. |
| Evidence | Software Evidence | Retain input pairs, times and comparable runs. |
| Knowledge Synthesis | Software Knowledge Synthesis | Compare a stale display with an incorrect lookup. |
| Engineering Knowledge Corpus | Software Engineering Knowledge Corpus | Keep the finding with its limits and alternatives. |
| Engineering Theory | Software Engineering Theory / Doctrine | State when reuse of a receipt is unsafe for this example. |
| Engineering Formalization | Software Formalization | Express the accepted condition as a checkable rule. |

### Qualify the claim

The missing identifier establishes a gap in the record. It leaves open whether handling, the fixture itself or an overlapping maintenance change caused the inconsistent classification. Compare the original event, independent readings and any changes to the setup before accepting a physical explanation.

An engineering corpus can preserve a raw trace, an interpretation, a hypothesis and a recommendation side by side. Keep the basis, owner, scope, validity period and unresolved alternatives visible. An executable check makes one interpretation precise. Whether it is the right rule for other stations still requires evidence.

## 6. Four views of the design

The station team wants to accept a timely answer from a colleague. A design review must describe more than a button labelled “verified”. The following four models make different commitments explicit. [R §7, E §6, S §9]

| ERM responsibility | Software specialization | An example of work |
|---|---|---|
| Organization Model | Software Organization Model | Identify who may configure the route and who reviews it. |
| Engineering System Model | Software System Model | Locate the station, receipt store and consuming service. |
| Deliverable Model | Software Artifact Model | Distinguish source, package, configuration and receipt. |
| Engineering Design | Architecture / Design Model | Design the interface and the response to missing evidence. |

### The interface as a test of the design

The organization model identifies who can verify a pair and who must respond to a discrepancy. The system model shows where an answer crosses a boundary. The artifact model specifies the receipt that persists. The design model describes which answer the station can consume.

Suppose two shifts reuse a job number. A reply can arrive in time and contain the expected pair yet belong to a prior shift. A concrete design must choose an identity that distinguishes those opportunities. The teaching case assumes that job identifiers are unique within the declared system version and time window. A service without that guarantee needs a stronger identifier.

**Review question.** If the colleague’s service is unavailable, who can hold the job or select another permitted route? The diagram cannot assign that decision to a real person. The system specification must state it.

## 7. From a change to an operating service

The table gives one reading of the eight operational items in SEDM. It distinguishes three aspects of implementation that can be investigated separately. The source permits other arrangements. [R §8, E §6, S §10]

| ERM responsibility | Software mechanism | An example of work |
|---|---|---|
| Implementation | Change / Implementation | Implement the comparison and its failure response. |
| Implementation | Build / Integration | Compose the executable and record the tested build. |
| Implementation | Release / Deployment | Identify which target received it and which setting was active. |
| Operation | Operation | Run the classification job under that setting. |
| Observation | Observation | Capture the job, result, input origin and configuration. |
| Feedback | Feedback | Return the matched observation to the responsible group. |
| Learning | Learning | Retain a justified correction to the check or its use. |
| Capability Evolution | Capability Evolution | Maintain a viable route for future eligible jobs. |

The first three rows refine a single parent responsibility for this example. The middle row concerns how artifacts are combined. The next asks where the result became available. Effective activation requires evidence about what ran. This table makes no claim that a build, deployment and activation occur together.

**Across the three regions.** Seven knowledge items, four models and eight operational items give nineteen entries. Together they illustrate all seventeen parent responsibilities. These counts describe the selected architecture. They impose no count of programs, workers, approvals or chronological phases.

## 8. Which evidence answers which question?

The release manager shows a successful test run. The operator shows a missing receipt. Both observations may be accurate. Begin with the claim and identify the object that the evidence covers. [S §§10–11, 18]

| Evidence | What it can support | A question left open |
|---|---|---|
| Source inspection | A comparison exists in a specified revision. | Was that revision included in the tested artifact? |
| Build and test record | A specified package passed specified checks in the recorded environment. | Did the station receive that package? |
| Delivery record | A target received or could obtain an artifact. | Which package and setting were effective? |
| Active configuration | An identified running service selected a feature at a given time. | Did the relevant job reach it? |
| Matched job trace | An answer was available and used in a particular decision. | Was that use permitted? Can the service repeat it? |
| Repeated observations | Performance over stated opportunities and demands. | Does performance extend to other sites or workloads? |

A reproducible comparison keeps the source and build identities, configuration, target, job, observation window and exceptions. Record whether the trace captures a request, a response, a successful comparison or use of the answer. Where two exports describe one job, count one opportunity.

**Failure of observation.** A missing trace can result from a failed collector. Establish coverage before treating silence as proof that no check ran. Where a complete record excludes a timely check, preserve the negative finding.

## 9. Who chose the intervention?

The original domain table illustrates Decision with an authorized decision. The governed ERM view similarly qualifies the permitted path. Under the current theory, the reviewer must still record an actual choice or intentional intervention when the provider exceeded a grant. [T §§5.7–5.10, 6.3, E §§8–9, S §§6, 12–14]

### A hold and a pilot

The review board holds general deployment while it seeks missing station records. A separate decision allows a pilot on one station. Record the held object, owner, trigger, review date, expiry and escalation. A test during the hold can itself be an intervention. It does not release the hold.

| Question | Record for the pilot |
|---|---|
| Agency | Who proposed the comparison, supplied the evidence, selected the setting and operated the station? |
| Authority | Which grant covered that person, target, operation and time? Which exception, if any, applied? |
| Accountability | Who answers for activation, the resulting state, exceptions and any recovery? |

### Validation and adoption

A technical review can support a bounded candidate. A separate authorized decision commits the organization to adopting it. A validated proposal still awaiting that choice belongs in the backlog. A proposal already adopted but deferred for implementation creates capability debt. Identify the decision record before assigning either status. Validation alone leaves adoption open. [E §11]

## 10. A release can be present but inactive

The service in ERM §14 uses instruction revision 4 under system version 13. The software team introduces a separate package identifier, B7. Each number answers a different question. [E §§12–14, S §§10, 15, 20]

| Object | What its version identifies |
|---|---|
| SEDM v1.0 | The reference contract for the domain. |
| System version 13 | The active arrangement of people, procedures and tools at the stated boundary. |
| Instruction revision 4 | The duties in force for the example job. |
| Build B7 | The package that can compare the electronic verification receipt. |
| Effective setting | Whether the selected process used that feature at the relevant time. |

### Which binding changed?

A failed activation leaves the previous binding in place for the unaffected scope. Retain the target, attempt, partial effects and recovery decision. A successful activation at one station establishes only that station’s new binding. A later operating cycle can start while the version stays fixed.

A service may receive a new library or acquire a capability from another provider. Establish what it can now sustain and what, if anything, it learned locally. Conversely, a team may retain a better rule after losing the only available verification route.

**Retirement.** If the new route is withdrawn, identify who authorized the change, which dependants remain, how the prior configuration was restored and which obligations survive. Preserve the original reasons and the evidence that later challenged them.

## 11. Which finding informed the software rule?

In the measurement service of ERM §14, event A has no recorded fixture identity. Finding *a* describes that gap. Finding *b* concerns maintenance ownership elsewhere. Instruction revision 4 includes two duties.

- **P** requires the fixture and reference identity to be checked before classification.
- **Q** requires the service to assign a maintenance owner.

For event A and this version of P, collect the findings about A and the findings the review used to amend P. A common witness is a finding in both sets. The precise duty matters even if P and Q share one paragraph. [T §7.1, R §9, E §14.3]

| History | Surviving grounds for P | Assessment |
|---|---|---|
| 01 | The record names *a* as a reason for P. | The same finding describes A and informed the change to P. |
| 02 | A complete record names only *b*. | A is documented. P has a recorded reason. The link between them fails. |
| 03 | The surviving minutes identify only the meeting. | The missing link remains open. |

The later job succeeds in all three histories. Observing an effective verification on that job cannot determine which history produced the rule. Conversely, minutes explaining a sound reason for P do not establish that the check ran.

**Scope of the inference.** A stated reason supports a documentary account of reliance. A causal claim about what the team would have done without *a* requires additional evidence. The physical cause of the original discrepancy can remain unknown.

## 12. Did the check reach job J?

Continue with history 01. At station A, system 13 uses instruction 4. The running service has selected build B7 with verification enabled. An authorized colleague can answer for the incoming operator. A receipt records the colleague’s answer. [E §14.5]

| Time | Fictional observation |
|---|---|
| 09.05 | Job J opens. Its expected fixture is F7 and its reference is R2. |
| 09.08 | The colleague checks the pair for J and returns the answer under P. |
| 09.09 | The consuming service uses that answer for J. |
| 09.10 | The operator classifies the item. |

### Which alternatives survive?

A receipt for K might arrive at exactly the same minute. Compare its job identifier. A receipt for an earlier revision of P might name both correct identifiers. Compare the effective instruction. An assignment of an owner under Q could reach the same operator. Compare the duty itself.

If the service used the right pair through a prohibited route, record a timely use and a permission breach. If the record is incomplete, look for a separate time-stamped trace at the point of use.

**One service, several routes.** This electronic route could fail while another allowed procedure succeeds. A negative judgment on the B7 route alone cannot establish that the service failed the job or lost an ability. Check other permitted routes, the earlier level of provision and comparable opportunities. [T §§5.13–5.15, 7.2]

## 13. Sixteen records with the same build result

The accompanying script reads fictional records. It asks four questions to show where evidence runs out. Was there a common finding? Was B7 selected and enabled? Did the route use a matching verification in time? Was that use permitted?

| Cases | Change from history 01 | What follows |
|---|---|---|
| 01–03 | Alter the recorded grounds for P. | Reliance is supported, contradicted or open. Later use stays fixed. |
| 04–06 | Select B6, disable B7 or omit the operating record. | Two histories exclude the B7 route. One leaves it open. |
| 07–09 | Substitute job K, revision 3 or duty Q. | The receipt does not establish P for J under revision 4. |
| 10–11 | Substitute a fixture or a reference. | Recording two values is insufficient if either is wrong. |
| 12–14 | Use the answer at classification, before verification or under system 12. | The time or version fails the declared condition. |
| 15 | Use the correct pair through a prohibited route. | Timely use is recorded. Permitted use fails. |
| 16 | Lose the job trace while B7 is known to be active. | Selection is established. Use and permission remain open. |

The input assumes at most one candidate receipt per job. It treats the declared permission, completeness and timestamps as evidence supplied to the exercise. In the last column, “no” means that no qualifying permitted use occurred on this route. Case 15 has separate evidence of actual use.

All sixteen records gave the stated results. These examples test distinctions in a reader of supplied records. No release was deployed and no physical measurement was verified by this exercise.

## 14. A specification another team can inspect

Suppose a team specifies a small station service directly under SEDM. It can name a different parent when it uses a family architecture. In that case preserve every link back to SEDM. The following excerpt shows what a concrete handoff might contain. [E §§15–16, S §§16–18]

| Item | Example obligation and evidence |
|---|---|
| SYS-1 · Boundary | Identify station, operator, colleague, consuming service, receipt store and external reference supplier. Name the active system and instruction. |
| IF-1 · Interface | Carry job, system, duty, revision, fixture, reference and times across the boundary. Define who may issue a receipt. |
| AC-1 · Acceptance | For the chosen electronic path, demonstrate a matching timely receipt and distinguish a reply for another job. Inspect the running setting and trace of use. |
| AC-2 · Governance | Record the applicable grant and the decision about a breach. Preserve evidence of actions outside permission. |
| EV-1 · Implementation | Identify source, tested package, target, configuration, observation window and job evidence. Keep the link between each pair. |
| DV-1 · Departure | If a route is unavailable, state the affected obligation, severity, authority, duration, review trigger and permitted alternative. |

A complete system specification would also allocate the claimed roles and dependencies, name providers and accountable owners, describe state and evidence surfaces, and record deviations and evolution. A blocking unresolved departure prevents a full claim. This excerpt illustrates a handoff for one duty.

The implementation team can now ask whether a build test covers AC-1. It might verify comparison logic while leaving the active setting and use on J unobserved.

## 15. One program on the software branch

A software product architecture can factor out family decisions shared across products. A concrete specification still identifies the actual providers and operating boundary. An implementation supplies the artifacts and evidence for that specification. [S §§2, 16–18, 22, E §15]

### Nexora SAGE

[Nexora SAGE](https://github.com/muharremayici/nexora-sage) illustrates the program level. Development of the software preceded the theory. The author of the theory also develops the program. Its recorded system specification v1.0 names Software Product Architecture as its immediate parent. Other systems may specialize SEDM directly.

| Subject of the record | Extent of the claim |
|---|---|
| [Software v1.4.0 at the reviewed commit](https://github.com/muharremayici/nexora-sage/tree/9aecd7827682bbcc82230c085b1f29c4fc6ae772) | The retained checks support **build_verified** for the software provider in the recorded source-checkout environment. |
| Composed system | The human, AI, software and target repository have a **declared_mapping**. Actual decisions, permissions, changes and effects require evidence from the relevant providers. |
| Continuing practice | The retained build record alone cannot establish transfer, learning or sustained performance in operation. |

The teaching program in §13 reads synthetic records about a measurement service. It does not execute SAGE. This article uses the existing bounded software record described in [PD-KSRM §14](https://muharremayici.github.io/pd-kst-cef/pd-ksrm/#p15) and [ERM §15](https://muharremayici.github.io/pd-kst-cef/erm/#p18). It adds no parity claim about a newer build.

**Other examples.** A parser can collect observations and generate representations. An agent may propose a diagnosis. A deployment service can carry out an intervention. For each, locate the decision and the evidence that connect these functions.

## 16. What would defeat a conformance claim?

A full claim gives an account of all fifteen functions and dependencies within a stated boundary. A partial account names its omissions. For a specialization, inspect five dimensions. [T §3.3, R §10, E §16, S §§19–23]

| Dimension | Counterexample to investigate |
|---|---|
| Concept | A service claims the full architecture but gives no account of Feedback. |
| Semantics | A team counts any successful build as Learning or defines all Action as code implementation. |
| Dependency | A production claim cites the test result of a different package. |
| Invariant | A shared dashboard is allowed to replace the operational state it seeks to describe. |
| Traceability | A system claims to inherit a product family while omitting its actual parent, version or exceptions. |

### What belongs in a revision?

If a domain obligation changes, record the affected concepts, role realizations, constraints, evidence, parent changes and compatibility consequences. A new packaging tool or a workstation setting usually changes a downstream arrangement. Preserve the prior account so that an earlier release remains interpretable.

### What these examples leave open

Ordinary release records and a good incident investigation may already recover the relevant links. The question for comparison is whether explicitly tracing the same finding, duty and job changes a diagnosis when the underlying evidence is held constant. Useful outcomes would include correct localization, justified uncertainty and review effort. The present examples establish no comparative advantage, field reliability or universal requirement for nineteen entries.

## Appendix A. From actual conditions to choice

Each row asks what would connect two roles in this example. The middle column carries the corresponding engineering locations from ERM Appendix B into one software arrangement. Other providers may realize the same functions. [T §6, R Appendix D, E Appendix B]

| Relation | Where to inspect | Evidence question |
|---|---|---|
| E01 · Reality → Purpose | Operation → Software Purpose | Which actual operating constraints shape the aim? |
| E02 · Purpose → Observation | Software Purpose → Observation | Why read this station’s receipt rather than an overall count? |
| E03 · Observation → Representation | Observation → Software Evidence | Was the input recorded for the job that produced it? |
| E04 · Representation → Meaning | Software Evidence → Software Knowledge Synthesis | Which version of the identifier scheme gives the pair meaning? |
| E05 · Meaning → Knowledge | Software Knowledge Synthesis → Software Engineering Knowledge Corpus | Which comparison supports the diagnosis and its limits? |
| E06 · Knowledge → Intent | Software Engineering Knowledge Corpus → Architecture / Design Model | Which accepted finding motivated this specific change? |
| E07 · Intent → Reason | Architecture / Design Model → Software Inquiry / Research | Which options address the same shift and deadline? |
| E08 · Reason → Decision | Software Inquiry / Research → Software Organization Model | Which comparison informed the pilot choice? |

For E03, a reading from the right sensor can still be filed under the wrong job. For E08, an accurate comparison may have been ignored. Evidence about each end of a relation leaves the link itself to be examined.

## Appendix A. From intervention to the next job

| Relation | Where to inspect | Evidence question |
|---|---|---|
| E09 · Decision → Action | Software Organization Model → Release / Deployment | Did an operator enable the selected route for that station? |
| E10 · Action → Result | Release / Deployment → Software Artifact Model | Which effective setting resulted from the intervention? |
| E11 · Result → Feedback | Software Artifact Model → Feedback | Did the reviewer receive evidence of that same setting? |
| E12 · Feedback → Learning | Feedback → Learning | Which part of that evidence informed the lasting amendment? |
| E13 · Learning → Capability | Learning → Capability Evolution | Can an eligible shift now satisfy the revised duty repeatedly? |
| E14 · Capability → System | Capability Evolution → Operation | Who maintains access and keeps the route available? |
| E15 · System → Reality | Operation → Operation | Which station state does the coordinated service encounter next? |

The release location in E09–E10 refers to enabling the chosen route. A different case could involve an edit or a rollback. A deliverable model describes evidence to seek. The effective setting must be established separately.

### Other proposed relations

R01 links Feedback to Observation, R02 Learning to Representation, R03 Capability to Observation, R04 Knowledge to Purpose and R05 Result to Intent. These retain candidate status. C01 concerns Shared Reality as context for Reality. The table keeps these entries outside the fifteen principal relations. Parallel work and repeated observations remain possible.

## Appendix B. What a declaration can miss

An earlier declaration example contains four model entries and six operational entries. Its role and dependency lists are separate. That example predates the full specification and was never a test of every item in Figure 1. The seven retained declaration cases reproduced their expected outcomes. [R Appendix F]

For a new exercise, add separate build and deployment entries, each traced to Enactment. Declare four model entries and eight operational entries as the chosen inventory. Keep the element list and traces fixed. Vary only the lists assigning these entries to regions.

| Input | Historical checker | Comparison with this inventory |
|---|---|---|
| Selected inventory | Accepted | Match |
| Reverse the order of operations | Accepted | Match |
| Omit build from the operational list | Accepted | Difference |
| Omit deployment from that list | Accepted | Difference |
| Also list build among the models | Accepted | Difference |
| Move operation to the model list | Accepted | Difference |
| Empty the model list | Accepted | Difference |
| Empty the operational list | Accepted | Difference |

The historical check asks whether listed members are declared. It can accept a shorter list. The additional comparison asks whether each list has the selected members regardless of order. Neither check establishes execution or the adequacy of the design.

The eight-item choice belongs to this exercise. A different service may combine mechanisms or distribute them differently. It must still account for the obligations it claims. The supplement reports outcomes. The historical checker and its original inputs remain separate.

## Appendix C. Versions, decisions and interests

### Reading anchors

- **[T]** [Purpose-Driven Knowledge System Theory v1.10.29](https://github.com/muharremayici/pd-kst-cef/releases/tag/v1.10.29). Sections 3–8 supply the judgments, functions, dependencies and tests of reliance.
- **[R]** [Purpose-Driven Knowledge System Reference Model v1.3-ed.2](https://muharremayici.github.io/pd-kst-cef/pd-ksrm/). The general architecture and its worked examples.
- **[E]** [Engineering Reference Model v1.3-ed.1](https://muharremayici.github.io/pd-kst-cef/erm/). The direct parent reading, including the measurement service and governance distinctions.
- **[S]** Software Engineering Domain Model, full specification v1.0. The decision of 6 October 2026 accepted that exact text. The original header and §24 describe its earlier drafting status.
- **[V]** Software domain view v2.1. A separate decision of 6 October covered the exact diagram source and render in this collection.

### What this edition changes

A 7 October v1.1 candidate clarified distributed provision, permission, the nature of the relations and the five dimensions of conformance. Its status remains separate from the approved v1.0. This companion interprets the existing model alongside current publications. It adds a role example, an architectural comparison, a receipt exercise and an inventory comparison. The author approved this editorial companion and its supporting material for publication on 27 December 2026.

### Authorship and scope

ChatGPT assisted with preparation, comparison and technical checks under the author’s direction. The author’s [disclosures](https://github.com/muharremayici/pd-kst-cef/blob/v1.10.29/DISCLOSURES.md) include self-funding and a potential commercial interest in Nexora SAGE. This is an internal analysis with fictional examples. The public source table identifies the reading materials. The underlying internal review and product records remain separate.

**Suggested citation.** Ayıcı, M. (2026). *Software Engineering Domain Model*. Editorial companion v1.2-ed.1, published edition.
