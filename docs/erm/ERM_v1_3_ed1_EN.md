# Engineering Reference Model

## From a finding to a working engineering practice

Muharrem AYICI · 27 December 2026  
Editorial companion v1.3-ed.1 · Published edition

A team installs a check on a measurement workstation. The next shift can explain the change but cannot open the reference record. A maintenance engineer can open it. Did the service carry out the check? Could it repeat the check tomorrow?

### Abstract

The Engineering Reference Model (ERM) specializes the Purpose-Driven Knowledge System Reference Model (PD-KSRM) for engineering. It connects inquiry, evidence and formalization to the design, operation and adaptation of a system. A separate governed view sets out how an organization evaluates, authorizes, adopts and activates a proposed change.

This article follows a fictional measurement service from a disputed classification to a later shift. It identifies which finding informed a particular obligation, who had permission to carry it out and which records would show that the obligation reached practice. Technical validation, organizational adoption, activation and subsequent performance can each have a different answer.

The accompanying tables trace seventeen architectural responsibilities and fifteen functional dependencies. Two historical declaration checks are examined with retained and deliberately altered examples. These examples test the reach of the checks. The effect of using ERM on engineering outcomes remains an empirical question.

> **Reading guide.** For the full architecture, start with §§1–6. For the governed view, use §§7–13. For a concrete engineering review, start with §14 and compare the two job histories. Appendices A–D supply questions, traces, checks and sources.

**Basis.** [PD-KST v1.10.29](https://github.com/muharremayici/pd-kst-cef/releases/tag/v1.10.29) · [PD-KSRM v1.3-ed.2](https://muharremayici.github.io/pd-kst-cef/pd-ksrm/) · ERM reference contract v1.0.

## 1. What did delivery establish?

A team delivers a tool, obtains approval and announces an improved service. An engineer investigating the announcement needs to know what the approval covered. It may have covered a pilot station during one shift. The delivered tool may require a reference object that a second station lacks. The service may even have improved for a different reason.

ERM helps a reviewer locate which part of the account needs evidence. Finding that a procedure changed sends the reviewer to the job history. Finding that it never changed sends the reviewer back to the decision and the attempted edit. The distinction matters when the two diagnoses suggest different remedies.

## 2. Three sources of engineering obligations

Purpose-Driven Knowledge System Theory (PD-KST) provides the explanatory claims. CEF identifies the functional roles and dependencies. PD-KSRM organizes the architectural responsibilities. ERM specializes those responsibilities while leaving the discipline, technology and staffing choices open. [T §4, R §11, E §§1–2]

| Scope | Question for the reader |
|---|---|
| Full Engineering Reference Model | How does an engineering system develop knowledge, model work, operate, specialize and preserve its inherited constraints? |
| Governed Engineering Capability Evolution View | How does a proposed change move through authorization, evaluation and institutional adoption? |
| Companion contracts | Which permissions, time limits, evidence and recovery paths apply to a particular governed claim? |

A team can use the full model to locate a missing design responsibility without claiming compliance with the governed view. Conversely, an adoption record accounts for only a small part of an engineering architecture. A claim about the full model must also address the foundations, knowledge and execution structures, domain specialization and conformance. [E §§3–8, G, C]

## Where engineering enters the architecture

![Figure 1. Engineering specialization and the two architectural structures.](figures/03_ERM_SPECIALIZATION_POSITION_VIEW_v2_1_REVIEWED.png)

**Figure 1.** The approved position view places engineering knowledge and execution side by side. The callout to the governed view identifies a narrower subject. The engineering domain specification is the next specialization in this branch. [V]

Read the arrows within each structure as architectural relationships. A test can expose a design mistake while the team is still developing the procedure. An inquiry can continue after a service has begun operating. The figure allows both situations.

The source retains the status line it carried at review. A later decision accepted this exact version and its associated rendering. The more detailed governed diagram has its own source and authority, discussed in §8.

## 3. Fifteen functions in a measurement service

The following example allocates work within one service. A provider can contribute to several functions. One function can span a person, a record system and another team. Each row points to a different question about the same work. [T §5, R §§4–8]

| Role | What to look for at the station |
|---|---|
| Reality | The actual fixture, item, configuration and working conditions. |
| Purpose | Defensible classifications within the agreed scope and time. |
| Observation | Acquire the readings and context of the disputed job. |
| Representation | Encode the job, fixture, reference and time in a record. |
| Meaning | Determine whether the field identifies a fixture or a reference. |
| Knowledge | Assess which conclusion the records warrant under these conditions. |
| Intent | Make the identity check usable on the next shift. |
| Reason | Compare a display change, a revised procedure and assisted access. |
| Decision | Choose a limited pilot, defer rollout or decline the change. |
| Action | Deliberately change the pilot display under the chosen plan. |
| Result | The display now shows the reference identity at that station. |
| Feedback | Send information on the observed change to the review team. |
| Learning | Retain a revised rule after interpreting the job evidence. |
| Capability | Repeat the required check in time across comparable eligible jobs. |
| System | Coordinate access, review and handoff across people and tools. |

When the service returns to Reality it encounters conditions that may have changed. The repeated occurrence keeps the same role identity. The two observations in the governed diagram likewise refer to different occasions. No extra roles are introduced.

**Scope of System.** The coordination function can fail even when each shift completes its own local task. The workstation service is the entity under review. Its profile is the account the reviewer gives of it. Keep the function, entity and account distinguishable. [T §5.15, A]

## 4. Set the boundary before assessing the claim

The system under review includes two stations, their reference records, operator practice, maintenance support and the review process. An external laboratory supplies a reference object. The service depends on that interface even when the laboratory lies outside the organizational boundary.

**Reality** concerns the actual bounded conditions and consequences at the time in question. A station can have the wrong fixture while its record shows the right one. **Shared Reality** provides the wider context in which the laboratory and the service can refer to the same object and disagree about its condition. A common reference allows disagreement. [T §3.2, E §6.1]

### Four judgments about the same case

| Judgment | Evidence that would bear on it |
|---|---|
| Eligibility for study | An identified purpose, consequential conditions and a process within the declared scope of inquiry. |
| Maturity of adaptation | How the service revises its practice, retains the change and responds when conditions change again. |
| Architectural conformance | Evidence for every role and dependency claimed at this boundary. A full claim covers all fifteen of each. |
| Compliance with policy | The applicable rule, the actual intervention, valid permissions and any authorized exception. |

These questions can have different answers. An unauthorized edit may reveal an effective intervention and a breach. A historical fit rating cannot certify the current architecture. The five tests for comparing a specialization with its parent address another question, discussed in §16. [T §3.3, R §10]

**Evidence gaps.** If the laboratory log is inaccessible, request its signed job record or another independent trace. Record the uncertainty that remains. A verified break in the interface warrants a different finding from a missing file. When the boundary changes, register a new claim and preserve the earlier assessment.

## 5. How engineering knowledge develops

A reference item receives different classifications after a fixture change. Before attributing the difference to handling, the team needs a way to distinguish a changed fixture from changed software, a changed reference or a recording error. The ERM knowledge architecture assigns seven responsibilities to this inquiry. [E §3, R §6]

| PD-KSRM | Engineering responsibility | Work in this case |
|---|---|---|
| Purpose | Purpose | Define a defensible classification and the cost of rework. |
| Inquiry | Research | Compare possible explanations after a fixture change. |
| Evidence | Evidence | Keep readings, reference identities and relevant configurations. |
| Knowledge Synthesis | Knowledge Synthesis | Assess whether the apparent pattern survives comparison. |
| Knowledge Corpus | Engineering Knowledge Corpus | Retain findings, exceptions and reasons for revision. |
| Theory | Engineering Theory | Explain how setup could affect the classification in this range. |
| Formalization | Engineering Formalization | State a checkable rule and the conditions for its use. |

The middle column follows the ERM contract. Pairing its terms with the parent responsibilities is an editorial interpretation. Research here covers the investigation needed for this decision. An engineering theory can be a local explanation limited to the station and interval studied.

A later inspection might show that the reference object was replaced. Preserve the earlier observation and the reason it once supported the claim. Mark the claim for review before using it with the replacement. This keeps the original investigation intelligible while stopping an expired assumption from entering a new decision unnoticed.

The same report can contain an observation, an interpretation and a rule. The reviewer must be able to recover which lines do which work. Retaining a report alone cannot show whether the team still accepts its conclusion.

## 6. From a design to actual work

The execution architecture connects four model responsibilities with six operational responsibilities. The same people may contribute to both regions. [E §4, R §§7–8]

| PD-KSRM | ERM | Evidence to inspect |
|---|---|---|
| Agent Model | Organization Model | Allocate review, execution, access and accountability. |
| Knowledge System Model | Engineering System Model | Model the stations, reference store and external interface. |
| Outcome Model | Deliverable Model | Specify the required record and acceptance conditions. |
| Design Model | Engineering Design | Choose a display and a path for assisted verification. |
| Enactment | Implementation | Install the selected change and identify its version. |
| Operation | Operation | Follow an actual job at the station. |
| Observation | Observation | Acquire a reading and the conditions under which it arose. |
| Feedback | Feedback | Return the matched report to the responsible team. |
| Learning | Learning | Retain the revised practice after review. |
| Capability Evolution | Capability Evolution | Establish what the service can sustain across shifts. |

**Two easy mistakes.** The Deliverable Model specifies the intended classification record. A particular intervention may produce an unexpected result, including a failed configuration change. Inspect the actual station as well as its specification. Implementation is one place an Action may occur. A deliberate operational check or a rollback can also constitute Action.

An Organization Model may identify a supplier while leaving the grant for a particular operator unspecified. Resolve authority at the boundary where the intervention occurred. These seventeen pairings help locate responsibilities. The parent registry retains its forty many-to-many role associations. Neither table alone establishes execution.

## 7. Which knowledge can the team use?

The team has two records. One identifies the reference object and the station configuration. The other compares possible responses. Both may be stored in a single document. They answer different questions. [C · Knowledge and Reasoning Contracts]

### Knowledge Contract

A claim is usable within conditions that support it. Record the claim, sources, provenance, scope, uncertainty, limitations, validity period and review status. Identify contradictory evidence and any superseding claim. A new configuration may invalidate a conclusion even when the archived data remain accurate.

For example, the station record supports a finding that a fixture identifier was omitted on one job. That finding leaves open whether handling caused the inconsistent classification. The team can justify making the identifier visible while continuing to investigate the classification.

### Reasoning Contract

Record the task, admissible inputs, assumptions, alternatives, constraints, method, risks, uncertainty and checks. Connect the reasoning to the course eventually selected. Here the team compares requiring a reference check, changing the display, revising the procedure or collecting more observations.

| Question | Evidence it calls for |
|---|---|
| What supports the finding? | The station record, independent reference and scope of the comparison. |
| Why prefer this option? | The alternatives, their limitations and a reason for accepting the trade-off. |
| Who could authorize it? | A relevant grant in force for this provider, operation and boundary. |

An AI tool may propose an interpretation. A repeatable rule may classify the same input consistently. The reviewer still needs the source of the input, the assumptions behind the rule and the identity of the person or system that adopted the conclusion.

## 8. Who can act, who may act and who answers?

Read the companion diagram *Governed Engineering Capability Evolution View v1.0* (Figure G in the supplement) alongside Figure 1. Its solid arrows identify the principal transformations. Dashed arrows show constraints, context, governance or a return to the lifecycle. Actual histories may contain overlapping activities and repeated reviews.

In the governed view, **Agency** concerns a provider’s participation in purpose, judgment and intervention. **Authority** concerns standing or permission to perform a defined operation. **Accountability** concerns who must answer for a specified object, effect or obligation. These conditions cut across the fifteen functions. [G, C · Applied Conformance Bridge]

| Claim in a governed review | What the reviewer must connect |
|---|---|
| Purpose, Decision and Action | The provider, the relevant grant, its source, permission, scope, status, evidence and accountable owner. |
| Validation and adoption | Separate grounds and decisions for technical acceptance and institutional commitment. A provider may hold both permissions. |
| Institutionalization and activation | An owner for the capability change, an authorized transition and responsibility for version and recovery. |
| Emergency route | An agreed trigger, authorized provider, permitted intervention, scope, expiry, preserved evidence, later review and applicable recovery authority. |

In the original diagram, Purpose, Decision and Action carry qualifications about legitimate authority. Those labels describe the governed path. In the theory, Decision selects a course. Action carries out an intentional intervention. If someone deliberately edits a rule outside the permitted scope, retain the edit in the history and separately record the breach. A valid grant without an edit leaves execution open. [T §§5.9–5.10, 6.3, R §8.4]

A provider’s ability to alter the tool conveys no permission by itself. Trace delegated authority to its source. Check whether it was in force at the time of use and who must address any consequence. The governance envelope also covers observation, risk, rights, applicable constraints and auditability, including points beyond the arrows highlighted in the figure.

## 9. What happens during a hold?

A review board chooses to wait for the reference history before changing the classification procedure across both stations. That choice is a Decision. The deferred intervention has yet to occur. A separate deliberate inspection during the wait can itself be an Action with its own scope and result. [G, C · Hold / Monitor, T §§5.9–5.11]

### A hold that can be reviewed

| Field | Fictional record WK-D01 |
|---|---|
| Object and rationale | Defer general rollout because the record for the second station is incomplete. |
| Owner and scope | The review coordinator monitors both stations. Only the board can release the hold under this example’s policy. |
| Start and trigger | At the first review, request the reference history. Reopen when it arrives or at the next shift handoff, whichever comes first. |
| Response | Check for changed conditions and evidence expiry. Escalate an unresolved gap to the board. Record its disposition. |

The operating environment may change while a decision is on hold. Another actor may replace the fixture, or evidence may expire. Each event can alter the grounds for the next choice. At a deadline the team records an outcome, including a renewed hold with authority, escalation, further inquiry or closure.

The diagram highlights a return to Observation. The companion also allows a return to Reason or Decision as appropriate. Under this governed procedure, resuming the held intervention requires a decision that authorizes it. If an operator proceeds without permission, record the Action and the breach while retaining the hold in the decision history. A justified indefinite monitoring policy still needs explicit review conditions. The record should connect the original decision, monitoring evidence and eventual re-entry or closure.

## 10. Follow the immediate effect and the later evidence

The pilot changes a station’s configuration. Its immediate Result is the changed configuration. The change ticket describes what someone recorded. A later classification belongs to another operation. The distinctions matter because an update can succeed while the later classification remains wrong. [T §§5.10–5.12, R Appendix D]

### Read the detailed view in two passes

1. **Before intervention.** Observation acquires a signal. Representation stores the reference identifier and its time. Meaning establishes which physical object the identifier denotes. A reviewer assesses the evidence and considers alternatives.
2. **After intervention.** The service encounters a changed state. A second observation samples it. A corresponding record is structured and interpreted. Selected information returns to those who can use it. These are fresh occurrences of the same functions. [G]

The observed state can reflect a maintenance change as well as the pilot. Record the observer, source, permission where applicable, boundary, sampling method, coverage, blind spots, event and observation times, latency and freshness. Preserve the raw reference, structured record and interpretation separately enough to inspect their relationship. [C · Post-Action Observation]

**E11 in practice.** A message that concerns the other station can be useful background. It leaves the claim about this pilot’s result unresolved. Link the returned information to the relevant intervention and version before using it as evidence for that claim.

### What follows from feedback?

Evaluation compares the information with the standing purpose, local intent, process and stakeholder effects. It may reveal an alternative cause. For a claim of Learning, identify a lasting revision and a later check on retention. A team can retain a mistaken revision, so its accuracy and its persistence need separate evidence.

## 11. When does a proposal become a commitment?

A review team revises its understanding of the fixture problem. Sometimes the revision is enough. If the team proposes a maintained practice across stations, it has a Candidate Capability Change. Specify the originating finding, intended change, boundary, affected versions, owner, dependencies, expected benefit and risk, evidence validity and possible reversal. [C · Candidate Capability Lifecycle §§1–4]

### Validation Gate

A reviewer asks whether the evidence warrants the candidate in the stated conditions. A local pilot might support a second trial while leaving a general rollout unsupported. The reviewer can validate a narrower proposal, return the formulation for revision, request new evidence or reject the claim on epistemic grounds. Preserve which version passed and the limits of that judgment.

### Adoption Gate

An authorized body considers the validated candidate against priorities, resources, policy, risk and the costs of reversing course. A positive judgment creates an organizational commitment. One person may participate at both gates if properly authorized. Preserve each decision and its grounds separately.

| Disposition | What has been decided? | Where does it go next? |
|---|---|---|
| Validated Candidate Backlog | Evidence accepted. Adoption pending. | Return to adoption review. Check evidence freshness. |
| Capability Debt | Adoption recorded. Implementation deferred. | Review readiness for institutionalization and the cost of delay. |
| Adopted for immediate work | The organization commits to making the change. | Establish the carrier, verify readiness and identify the activation authority. |

**Diagnostic question.** A proposal has been waiting for a month. Ask for the adoption record. Waiting time cannot distinguish backlog from debt. If the record is unavailable, preserve the uncertainty while seeking the decision.

## 12. Which version was actually active?

Institutionalization gives an adopted change a durable carrier. Depending on the case, the carrier might be a maintained procedure, training, tooling, a test, a policy or several of these together. Identify who keeps it usable. Incomplete preparation at one station limits a claim about both. [G, C · System / Reality Version Semantics]

The operational index *t* identifies a bounded cycle. The version index *k* identifies the active system. A new measurement, external change or shift handoff can advance *t* while *k* stays fixed. The following numbers illustrate one version history.

| Cycle | Evidence for the declared service | Active binding at the close |
|---|---|---|
| 40 | Version 13 is a target. One station lacks its reference link. | 12 |
| 41 | Both stations are prepared. The first activation attempt fails. | 12 |
| 42 | A second authorized attempt succeeds for both stations. | 13 |
| 43 | A later job exposes a stale reference. Its effect is under review. | 13 pending a further disposition |

Only successful activation advances the current binding to the prepared target. Preserve the prior version, target, attempt, authority, evidence, effective time and any recovery target. Report partial deployment against its own boundary. A change of notation after a successful activation must preserve the actual history.

**What activation establishes.** The governed view uses activation to identify the system in operation for the next cycle. An engineer’s switch-over operation can be analyzed as an Action at a deployment boundary. A later successful classification needs its own Action and Result at the service boundary. Entry into operation cannot supply that result.

After a version change, identify the assumptions, observations and permissions that need a fresh check. Old evidence can remain useful for explaining the preceding decision.

## 13. Where do interrupted changes return?

A governed account needs a way to revisit a proposal, decline it, repair incomplete work and respond to later invalidation. The full diagram shows selected paths. The lifecycle companion supplies additional return conditions. [G, C · Candidate Capability Lifecycle §§5–11]

| State or event | What to keep and what to do |
|---|---|
| Validated backlog | Owner, priority, trigger, supersession and freshness. Revalidate expired evidence or record an explicit bounded exception before adoption. |
| Capability Debt | Record adoption, owning authority, rationale, prerequisites, review date and exposure during delay. Return through readiness review. |
| Rejection | Identify the gate and reason. Insufficient evidence, cost, conflict, invalid scope and lack of authority call for different responses. Explain an additional typed reason explicitly. |
| Incomplete institutionalization | Identify what is partial, failed, cancelled or superseded. Preserve remaining work before declaring readiness. |
| Failed or aborted activation | Retain the prior active binding and the attempted target. Trace any partial effects and resulting obligations. |
| Later invalidation | Preserve contradictory evidence. Begin reassessment, restriction, rollback, disablement, supersession or retirement. |

### Rollback and retirement

Suppose version 13 is withdrawn after a later check. A rollback may restore the earlier configuration. Preserve the failed use, the authority for reversal, affected components, remaining effects and the verification after restoration.

Retirement intentionally removes a capability. Identify dependent functions, migration arrangements, residual obligations and the responsible owner. The history must still explain why a once-supported practice was withdrawn.

## 14. A classification under review

### 14.1 Two questions about a single incident

The workstation case is fictional. It extends the earlier ERM example to examine the finding, the revision and the next job separately. It supplies no plant data or operating instructions. [H, T §7, R §9]

After a fixture change at station A, the same object receives inconsistent classifications. The review raises two questions. What explains the variation? What prompted the team to change its recording rule? A missing identifier can explain the revision even if the physical cause of the variation remains unknown.

### 14.2 The first review

| Record | What it contains |
|---|---|
| WK-K01 | The record for event A lacks a fixture identifier. Handling, software configuration, the reference object and other changes remain possible explanations for the variation. |
| WK-D01 | General rollout is on hold. The coordinator seeks the reference history. A new decision may permit a pilot within a narrower boundary. |
| WK-A01 | Under a separate pilot decision, an engineer changes how station A displays the reference. The direct result is a changed display configuration. |
| WK-E01 | A later review finds fewer disagreements in the observed examples. A maintenance change overlapped the pilot. Its contribution remains unresolved. |

**A check on attribution.** Align maintenance times, object identity, station settings and observation windows. Seek comparable observations where the changes can be distinguished. If both changes always coincide in the record, preserve the competing explanation. Record what additional evidence could separate them.

A pilot authorization covers the pilot. The hold on general rollout stays in force until a separate disposition addresses it. Two valid decisions can coexist when their scopes differ.

## 14.3 Which finding informed the rule?

The review records *a*, the missing fixture identifier in event A, and *b*, a separate gap in maintenance ownership. Revision 4 contains two duties. **P** requires a check of the fixture and reference identity before classification. **Q** requires assignment of a maintenance owner.

For this event and this version of P, let X contain findings shown to describe A. Let Y contain findings shown to have informed the amendment to P. A **common witness** is a finding in both sets. Compare complete histories first. [T §7.1, R §9.1]

| History | Findings about A | Grounds for P | Judgment |
|---|---|---|---|
| I | a | a | The same finding supports both links. |
| II | a | b | Both local questions have answers. The path from A through a to P fails. |
| III | a | Minutes name the meeting only | Reliance remains unresolved. The surviving record may omit a relevant link. |

For a combined finding, identify which part of it the team relied on. A common identifier for the meeting cannot distinguish responsibility for P from responsibility for Q. A documented rationale supports the stated reason. Whether the organization would have changed P without that finding remains a separate causal question.

### 14.4 What was adopted?

Continue with history I. The team retains the revised instruction through a later review. WK-C01 proposes a maintained practice at both stations. Suppose the evidence eventually supports that bounded candidate. It enters backlog while responsibility for resources remains unresolved. A separate adoption decision, followed by a delay in preparation, creates debt.

WK-V01 records the two activation attempts in §12. At the close of cycle 42, system version 13 carries instruction revision 4 at both stations. These numbers identify different objects. A later update to the software could keep the same instruction. Match the effective instruction and its duties to the next job before assessing performance.

## 14.5 Did the same duty reach the next shift?

Job J starts after the successful activation. Both P and Q apply under instruction revision 4. The rationale links *a* only to P and *b* only to Q. The incoming operator recalls P but lacks direct access. The service allows an authorized colleague to check both identifiers and communicate the answer in time. Compare four alternative records for J. [T §§7.1–7.2, R §9 and Appendix E]

| Later record | Judgment for the route from a through P |
|---|---|
| A colleague verifies both identifiers for J at 09.08. The operator uses that answer before classifying at 09.10. | P reached practice through the service. The operator’s direct access still failed. |
| Only Q is completed. A complete log shows classification before any verification. | The maintenance owner was assigned. The path through P failed on J. |
| A combined paragraph contains P and Q. The entry records one duty under that paragraph. | The log leaves the applied duty unresolved. Preserve both possible histories. |
| An operator completes the check using a prohibited route. The result is used in time. | The check occurred. The route breached the applicable permission rule. Do not count it as authorized delivery. |

### What would establish a loss?

Date the revision, its transfer and the retention check. Compare repeated eligible jobs for the same unit under comparable demands. Determine whether any permitted route remained workable in time. A service that never gave the second shift a viable route has an initial provision gap. If earlier performance is unknown, the onset remains open.

The worked record in the data supplement implements these alternatives as finite teaching cases. Its verdicts concern the specified path and job. They give no estimate of reliability.

## 15. A software branch and a program example

An engineering domain introduces its terminology, architecture, constraints, evidence, capability model and validation rules. It identifies the parent whose obligations it inherits. Software is one such branch. [E §5, R §11]

| Level | What becomes specific |
|---|---|
| Software Engineering Domain Model (SEDM) | Software artifacts, change controls and evidence for the software domain. |
| Software Product Architecture | Reusable family choices when an intermediate architecture is useful. A domain can also lead directly to a system specification. |
| Concrete system specification | A chosen parent, operating boundary, providers, interfaces, obligations and acceptance conditions. |
| Implementation and runtime | A particular program, its collaborators and records of their actual work. |

### Nexora SAGE

The author developed both the theory and [Nexora SAGE](https://github.com/muharremayici/nexora-sage). Work on the software began before the theory. The recorded system specification v1.0 uses the product architecture as its parent. Another implementation may follow a different branch. [R §14, S]

For the [reviewed software v1.4.0](https://github.com/muharremayici/nexora-sage/tree/9aecd7827682bbcc82230c085b1f29c4fc6ae772), the retained source-checkout build record supports **build_verified** at the software-provider boundary. The composed human, AI, software and target-repository system has a **declared_mapping**. Actual authority, intervention, learning and sustained practice across those providers need separate evidence.

This example uses the stored record. It adds no new execution result, claim about later code or independent test of the theory. An implementation may illustrate feasibility while leaving organizational benefit open.

## 16. What must a specialization preserve?

Identify the parent version and boundary at every step. A child can introduce new mechanisms and terms. A claim of architectural conformance needs all five dimensions below within its stated scope. [E §6, IV §§3–8, R §10]

| Dimension | Discriminating question | A defect to investigate |
|---|---|---|
| Concept | Where is each required function realized? | Feedback has no account in a full profile. |
| Semantic | What does the local term mean? | Every stored file counts as Knowledge. |
| Dependency | Which identified result informed the review? | The return concerns a different job. |
| Invariant | Which constraints survive specialization? | Shared Reality replaces Reality. |
| Traceability | Can the actual parent chain be followed? | A design silently bypasses its declared parent. |

**Seven master invariants.** Canonical Identity preserves the inherited roles. Canonical Abstraction preserves the order of specialization. Canonical Semantics protects meaning. Canonical Dependency preserves what each relation asserts. Canonical Traceability keeps the lineage recoverable. Canonical Stability keeps routine variation downstream. Boundary Preservation prevents a specialization from silently widening applicability.

### How strong is the declaration?

A **descriptive** profile records arrangements. A **governed_partial** profile specifies selected governed mechanisms and its limits. An **erm_governed_applied** claim invokes the bridge requirements for active grants, accountability, separate gates, provenance, provider identity and a preserved boundary. A governed declaration and a complete account of all CEF dependencies require different checks. [C · Applied Conformance Bridge §§4–6]

An implementation claim should identify the exact specification, build and operating evidence. Each statement must keep the scope of the record that supports it.

## 17. Where ERM overlaps with existing practice

A team may already have a requirements register, a validation process, an incident history and release decisions. Its records might preserve every distinction used in this article. In that case the first task is to inspect the links already available and identify what a second representation would add.

### Three different questions about acceptance

| Question | Example in the measurement service |
|---|---|
| Does the delivered product meet specified requirements? | A check compares the implementation with the required display behavior. |
| Does the product support the intended use? | An evaluation examines the users’ expectations and the actual operating environment. |
| Should the service institutionalize this change? | An authorized owner considers the validated proposal, resources, competing priorities and exposure. |

The first two questions reflect the distinction between product verification and product validation in the NASA Systems Engineering Handbook [E1, E2]. ERM’s Validation Gate concerns evidence for a proposed capability change. Its Adoption Gate asks the third question. The product checks can supply evidence to the gates. The terminology does not establish a one-to-one mapping.

Leveson’s work on systems thinking and STAMP provides a precedent for examining controls and relationships across a sociotechnical system [E3]. ERM likewise draws attention to interactions. The account here neither reproduces a STAMP analysis nor supports a safety certification.

### What would count as added value?

Compare the review with an existing process that already links the finding, decision, job and actual check. Record which diagnosis or remedy changes, whether a false finding appears and the time spent. An existing process that reaches the same defensible conclusion at lower cost is a substantive alternative. These are comparison questions. This article reports no such study.

## 18. Which observation would change the diagnosis?

Start with one contested claim. Ask what evidence would change the next engineering decision. An unavailable record can leave several explanations open. Preserve them until an observation separates them. [T §8, R §12]

| Current observation | Discriminating evidence | Consequence for review |
|---|---|---|
| The procedure was edited. | The dated rationale for this version and this duty. | Verify the finding that prompted the edit. |
| The operator was denied access. | Evidence of another permitted route, its timing and its use on J. | Separate direct access from service performance. |
| The board accepted the evidence. | A distinct organizational adoption record. | Separate backlog from debt. |
| Both stations were prepared. | The activation result for the whole declared boundary. | Identify which version was active. |
| Disagreements fell after the pilot. | Records that distinguish the pilot from the maintenance change. | Narrow or retain the attribution uncertainty. |

More than one problem can survive the same review. The station may have used a stale reference and the night shift may also lack the required permission. Repairing the reference does not settle the access question. Check each surviving claim against its own evidence.

## 19. What the model leaves open

ERM offers an engineering interpretation of the parent architecture and a governed account of capability change. Whether fifteen roles are needed in every useful analysis remains open. A simpler model may preserve the distinctions important to a particular decision. This example establishes neither general effectiveness nor a universal sequence of engineering work.

For the station, the most useful next record is the one that connects the right duty to a later job. Only repeated opportunities can establish what the service can sustain.

## Appendix A. A review a second person can repeat

Start by writing down the claim someone might contest. For example, “After revision 4, both shifts could verify the reference in time.” A useful record names the evidence that would support or defeat each part of the sentence.

| Field | Record to retain |
|---|---|
| Unit of analysis | Service, station, shift, operating interval, conditions, external support and limits of the claim. |
| Claim and alternative | Proposed explanation, plausible rival, missing evidence and a check that distinguishes them. |
| Finding and reliance | Event, observation, finding, accepted rationale, amendment version and precise duty. |
| Authority | Provider, governing source, permission, scope, validity interval, relevant decision and accountable object. |
| Action and direct effect | Intended course, actual intervention, resulting state and its independently inspectable record. |
| Later evidence | Event and observation times, source identity, interpretation, competing changes and recipients. |
| Durable change | Retained revision, owner, transfer, accessible routes, comparable opportunities, observed use and reasons for any exception. |
| Institutional path | Candidate and gate records, current disposition, preparation, activation attempt, active version, review trigger and recovery plan. |

A small team can retain these links in a short log. A larger operation may keep them across systems. Preserve the distinction between absent evidence, evidence of absence and a condition outside the claim.

The example file uses short identifiers and minutes after midnight for one fictional job. It illustrates the decision about one route. It deliberately omits many of the fields a real investigation could require. This worksheet is an editorial aid. The source contracts determine the obligations of a governed profile.

## Appendix B. Trace a dependency through engineering work

Each row starts with a relation in the published theory. The middle column carries the example locations from PD-KSRM Appendix D into the engineering responsibilities in §§5–6. The right column supplies a new test question for the station. These locations are illustrative. A role can draw on several elements. [T §6.1, R Appendices C–D]

| Dependency | Where to inspect | What would connect them? |
|---|---|---|
| E01 · Reality → Purpose | Operation → Purpose | Which actual constraints bound a defensible classification? |
| E02 · Purpose → Observation | Purpose → Observation | Why select the reference identity as well as the reading? |
| E03 · Observation → Representation | Observation → Evidence | Does the stored record belong to the observed station and job? |
| E04 · Representation → Meaning | Evidence → Knowledge Synthesis | Which definition governed that field at the time? |
| E05 · Meaning → Knowledge | Knowledge Synthesis → Engineering Knowledge Corpus | Does independent reference evidence support this interpretation? |
| E06 · Knowledge → Intent | Engineering Knowledge Corpus → Engineering Design | What local change did the accepted finding motivate? |
| E07 · Intent → Reason | Engineering Design → Research | Which alternatives address that same intent? |
| E08 · Reason → Decision | Research → Organization Model | Which comparison informed the actual choice? |

**What the locations mean.** The Organization Model can identify a decision maker. An actual decision still needs an occurrence. Research may contain the comparison of available options even if the inquiry began before the local intent was recorded. Trace the reasoning used for the particular decision.

## Appendix B. From the selected course to continued operation

| Dependency | Where to inspect | What would connect them? |
|---|---|---|
| E09 · Decision → Action | Organization Model → Implementation | Was the selected edit carried out? Check permission separately. |
| E10 · Action → Result | Implementation → Deliverable Model | Which configuration actually changed when the edit ran? |
| E11 · Result → Feedback | Deliverable Model → Feedback | Did information about that same result reach review? |
| E12 · Feedback → Learning | Feedback → Learning | Which dated revision persisted because of that information? |
| E13 · Learning → Capability | Learning → Capability Evolution | Can the service repeat the revised check on eligible jobs? |
| E14 · Capability → System | Capability Evolution → Operation | How does the service keep the verification route available? |
| E15 · System → Reality | Operation → Operation | Which actual conditions confront the next coordinated cycle? |

The Deliverable Model locates the specification against which an outcome can be checked. For E10 and E11, compare it with the actual consequence and the information returned about that consequence. For E13, a service can also acquire an ability by obtaining support from another provider. For E15, returning to Reality does not entail that the service caused every change.

### Other proposed relations

R01 connects Feedback to Observation, R02 Learning to Representation, R03 Capability to Observation, R04 Knowledge to Purpose and R05 Result to Intent. These five returns retain candidate status. C01 locates Reality in the context of Shared Reality. The more detailed arrows of the governed view do not promote a candidate to a core dependency. [R Appendix D, A]

The fifteen checks describe different kinds of support. A sequence of timestamps alone cannot establish that a finding supplied a reason for a decision or that one revision changed future capability.

## Appendix C. What the historical tools can miss

We repeated seven C9 governed-profile cases and ten lifecycle companion cases with their original schemas. Both positive inputs passed. All fifteen negative inputs failed as expected. We then changed one field at a time in each positive input. The original programs accepted all eight additional declarations below. [X]

| Probe | Changed declaration | What the additional check flags |
|---|---|---|
| G1 | The operator is named as decision provider. | The cited decision grant belongs to the engineering team. |
| G2 | The engineering team is named at validation. | The referenced grant names the validation panel. |
| G3 | Activation cites the engineering grant. | The cited grant lacks activation permission. An unrelated grant still supplies it elsewhere. |
| G4 | Activation cites only the purpose owner. | The local links to activation and version accountability disappear. |
| L1 | Backlog returns directly to readiness. | The recorded adoption review has been bypassed. |
| L2 | Debt returns only to the adoption gate. | The adopted change lacks its readiness route. |
| L3 | A rejection uses the additional typed category. | Its explicit rationale is missing. |
| L4 | Active version 12 advances to target 12. | The identifiers fail to distinguish a successor in this example. |

The additional checks flagged each altered input while accepting both originals. These are targeted checks of known declarations. A differently encoded equivalent route, an authorized delegation or a different version scheme requires a fresh interpretation. No success rate for unknown cases follows.

The results file describes each change. Historical tools and fixtures remain internal. The public job example tests a different question about reliance and use. It cannot certify a governed deployment.

## Appendix D. Version and authority record

**[T] and [R].** The reading anchors are [PD-KST v1.10.29](https://github.com/muharremayici/pd-kst-cef/releases/tag/v1.10.29) and [PD-KSRM v1.3-ed.2](https://muharremayici.github.io/pd-kst-cef/pd-ksrm/). Their judgments on role identity, authorization and evidence guide this reading. Earlier role and dependency registries remain fixed for the historical checks.

**[E], [P] and [IV].** The full ERM and PD-KSRM reference contracts are v1.0. The core decision of 6 October 2026 accepted those exact documents. The separately approved reconstruction of ERM Part IV dated 5 October supplies the current companion on constraints. The historical RC1 original remains unrecovered. Preserve any future recovery separately.

**[G] and [V].** The Governed Engineering Capability Evolution View v1.0 was approved on 16 July 2026. Its Mermaid text governs the detailed view. The original validation used a copy containing that exact text. The position diagram in Figure 1 belongs to the separate v2.1 decision of 6 October. The original labels and source files retain their historical wording.

**[C] and [A].** The lifecycle decision of 6 October identifies the agency contract, applied bridge, six companion specifications and two schemas by digest. The earlier open-work lists predate this decision. Its scope covers these specifications. It grants no implementation certification. Separate records govern the core, role interpretation, candidate promotion and diagrams.

**[H], [X] and [S].** The prior ERM reading v1.2 used a theory v1.5 clarification set. This edition revisits its nineteen topics using the published anchors. Appendix C uses the original declarations and tools. The software discussion uses the retained P2 evidence addendum v1.1.

The source list covers public files. The reading copies of the full model, Part IV and the applied bridge omit internal identifiers and archive checksums. The original validation records remain private. Historical decisions apply only to their stated versions. The author approved this editorial companion and its supporting material for publication on 27 December 2026.

## References, disclosures and use

### Targeted external references

**[E1]** National Aeronautics and Space Administration. [5.3 Product Verification](https://www.nasa.gov/reference/5-3-product-verification/). *NASA Systems Engineering Handbook*, online reference.

**[E2]** National Aeronautics and Space Administration. [5.4 Product Validation](https://www.nasa.gov/reference/5-4-product-validation/). *NASA Systems Engineering Handbook*, online reference.

**[E3]** Leveson, N. G. (2012). [Engineering a Safer World](https://mitpress.mit.edu/9780262016629/engineering-a-safer-world/). *Systems Thinking Applied to Safety*. MIT Press. ISBN 9780262016629.

These three references were checked on 27 December 2026. For E3 the publisher’s description and bibliographic record were used. This targeted comparison addresses terminology and related work. It supplies no independent assessment of ERM.

### Authorship and interests

ChatGPT assisted with drafting, comparison, examples, document preparation and technical checks under the author’s direction. The author’s [theory disclosures](https://github.com/muharremayici/pd-kst-cef/blob/v1.10.29/DISCLOSURES.md) describe self-funding and a potential commercial interest in Nexora SAGE. The program and the theory share an author. Section 15 distinguishes the program’s recorded evidence from the behavior of the composed system.

### How to identify this copy

Ayıcı, M. (2026). *Engineering Reference Model*. Editorial companion v1.3-ed.1, published edition. Identify the section, the pinned theory release and the edition of the parent reference model. The governed view has its own v1.0 identity.

**Companion material.** The collection includes two diagrams, the reference contracts, source inventory, alignment tables, a fictional job and its structural checks. The archived compatibility tests have a separate scope. No product code or field records are needed to follow the example.
