# Purpose-Driven Knowledge System Reference Model

## From a finding to a working procedure

**Muharrem AYICI** · Independent Researcher  
Editorial companion v1.3-ed.2 · 27 December 2026

### Abstract

A team changes a rule after an incident. A month later, an operator can explain the rule but cannot open the record required to follow it. What would an architect have to specify to distinguish an inaccessible record, an unassigned duty and a failure to act? The Purpose-Driven Knowledge System Reference Model (PD-KSRM) organizes this question around three responsibilities. The Knowledge Loop identifies what the team accepted and why. The Model Zone describes the intended arrangement. The Operational Zone identifies who did what under actual conditions. Across these regions the model traces the fifteen functional roles of Purpose-Driven Knowledge System Theory to architectural elements and their providers.

We follow a reporting service across shifts, map a second example in education and examine the limits of existing software evidence. In the reporting case, proof that staff performed one duty can mask a failure to carry out another. A shorter record can preserve the decisive links. Whether the reference model improves diagnosis enough to justify its cost remains open.

**Keywords** · reference architecture, organizational learning, traceability, specialization, system boundaries

> **Scope of this edition**  
> This edition interprets the approved PD-KSRM v1.0 baseline [N1, N3] alongside PD-KST working paper v1.10.29 [T]. The model and its tools retain their existing versions. The reporting and education cases are hypothetical.

**Reading guide.** For the architecture, start with §5. For a worked decision, use §9. For the limits of an evidence claim, see §§12–14. Appendix A is a review worksheet. Appendix B identifies sources and their authority. Appendix C maps the elements. Appendices D–F trace the dependencies, work through a handoff and identify exactly what was checked.

## 1. Who can perform the check?

A reporting service promises complete reports by noon. Minutes before delivery a dashboard warns that an input is missing. An engineer checks the inputs in today’s report against a separately maintained list and traces the alert to yesterday’s run. The report goes out on time. The team learns that the dashboard shows when the display was refreshed but omits the identifier of the run behind the warning. It requires operators to identify that run and its input snapshot before ordering a rerun. [T, §§1, 7]

A month later, an operator on another shift can explain the rule. Her request for the alert history is denied. She orders a rerun. We do not know whether an authorized colleague checked the warning in time. A design that records only the operator’s access would miss that possibility. A design that records only completion of the procedure would leave the performed duty unknown.

An architect needs to specify where the reason for the change is kept, who can meet the new duty and how a later reviewer can tell which route was used. These are separable design choices. A single incident log could support all three. Section 9 asks what information even that short log would need.

## 2. What the model contributes

Purpose-Driven Knowledge System Theory (PD-KST) proposes an account of action and learning. Its functional core, CEF, identifies roles and their dependencies. PD-KSRM organizes the responsibilities that let an architect trace those functions through a design. A domain model introduces local constraints. A concrete specification names providers and interfaces. Each step narrows the claim. An implementation supplies a separate occasion to check it. [T, §4 and Appendix B] [N1, N2]

The unit in the opening case is the service across shifts. A software component, a single operator and the whole service could each be a legitimate subject of study. Evidence about one of them answers a question about another only if the connection is established.

We retain the project name *Reference Model*. In its approved specification PD-KSRM functions as an implementation-independent reference architecture. OASIS distinguishes shared concepts, abstract realizations and concrete architectures [L1]. We use that distinction to locate our proposal. The scope of ISO/IEC/IEEE 42010 also helps separate the architecture from a description of it [L2]. We make no claim of conformity to either standard.

## 3. What is inherited?

The project owner approved specific editions of PD-KST, PD-KSRM and ERM [N3]. Their preserved headers predate the decision. An inherited obligation comes from the approved contracts. An interpretation explains that obligation. The registry in Appendix C offers one way to map it. Examples illustrate a possible design. Only the first of these has the force of the approved contract.

The later decisions govern the System interpretation, how a candidate relation may be promoted and the exact reviewed diagrams [G]. Relations R01–R05 remain candidates. A future change in inherited meaning requires an explicit revision. The historical reading set [AL] explains the difference between the editorial text and the frozen tools.

## 4. The inherited semantic core

A full profile traces fifteen roles and the fifteen relations on this spine. [N2, N4] [T, §§4, 6.1]

```text
Reality → Purpose → Observation → Representation → Meaning → Knowledge
→ Intent → Reason → Decision → Action → Result → Feedback
→ Learning → Capability → System → Reality
```

The second occurrence of Reality closes the path. Each arrow has a particular meaning. Purpose directs attention, an intervention can produce an unintended Result, and Feedback about that result requires the right link back to it. A distributed system can operate concurrently and a dependency can be examined in either direction. A diagram does not guarantee that each transition succeeds. [T, §§5–6]

### 4.1 Grounding and interpretation

**Reality** includes the actual run and its inputs. **Purpose** sets the commitment to timely and complete delivery. **Observation** obtains the timestamp. **Representation** gives it a field and a value. **Meaning** concerns what that field dates. **Knowledge** includes the judgment that the warning concerns yesterday’s run. The history supports this attribution. The separate list lets the engineer check today’s completeness. The timestamp alone supports neither conclusion. [N2, T §5]

### 4.2 Choice and consequence

**Intent** specifies the local change sought, such as reducing unnecessary reruns. **Reason** weighs a new display against a procedural check. **Decision** selects the check. **Action** is the intentional edit to the rule. **Result** includes the changed procedure. **Feedback** returns information that may concern that edit, another event or the conditions of work. Permission, occurrence and compliance each require their own support. [N2, N4, AL]

### 4.3 Adaptation and continuity

**Learning** requires a persistent revision through interpreted experience. A mistaken lesson can persist. **Capability** concerns reliable performance under specified conditions. A new tool can increase it without a new local lesson. **System** concerns coordination and continuity. In this example, someone has to keep the warning, the verification and the delivery attached to the same job across shifts. That work may be distributed. A roster alone cannot show that it happened. A description of the system, the actual service and this integrative function are distinct. [G, T §§5.13–5.15]

### 4.4 Where the loop closes

**Shared Reality** is the wider context in which different systems encounter consequences. They can disagree about the same equipment. The bounded **Reality** includes the actual conditions at the next job, including who has access by then. System → Reality returns the analysis to those conditions. No sixteenth role or agreement among observers is required. The arrow alone says nothing about whether the intervention worked. [N7, T §5]

## 5. Three regions, seventeen elements

One role can have several providers. One architectural element can support several roles. The Knowledge Loop works alongside two zones. They can change at different rates. A service can use one design while the next is under review. [N1, N5]

| Region | Retained architectural elements | Principal review question |
|---|---|---|
| Knowledge Loop | Purpose, Inquiry, Evidence, Knowledge Synthesis, Knowledge Corpus, Theory, Formalization | How does inquiry become qualified, reusable understanding? |
| Model Zone | Agent Model, Knowledge System Model, Outcome Model, Design Model | What is being organized, represented, sought, and designed? |
| Operational Zone | Enactment, Operation, Observation, Feedback, Learning, Capability Evolution | How does the system act, encounter consequences, and change its future ability? |

For example, the Outcome Model describes a target. A Result concerns what actually happened. An evidence record can support several judgments about a result. Its existence alone cannot settle any of them. Appendix C shows where the proposed associations overlap.

### Reading the reference architecture

![Figure 1. PD-KSRM reference architecture, reviewed view 02.](figures/02_PDKSRM_REFERENCE_ARCHITECTURE_VIEW_v2_1_REVIEWED.png)

**Figure 1.** The original v2.1 view [G] shows the Knowledge Loop at left, the Operational Zone in the centre and the Model Zone at right. The domain specification takes its constraints from the reference architecture. The view shows selected relations among architectural elements. Section 4 and Appendix D show the fifteen semantic dependencies. The source’s earlier status line predates the scoped decision for this view.

**Read from the case.** The finding about the missing run identifier enters the body of knowledge. The new duty changes the design. To determine whether the service checked a later warning, follow the actual operation back to the version of the rule in force. A line pointing from a design toward operation cannot supply that evidence.

**A useful boundary.** If the question is limited to identifying yesterday’s run, the alert history and the independent list may be enough. The other regions become relevant when the claim extends to the design of the remedy or its survival across shifts.

## 6. How a finding becomes reusable

The Knowledge Loop distinguishes seven elements. The example below follows one investigation. It does not impose a workflow on other domains. [N1, N5]

### 6.1 Purpose and Inquiry

The purpose is to deliver a complete report by noon. The question is whether a warning gives the team reason to rerun today’s job. What observation would reverse the engineer’s initial judgment? A history tying the warning to the current snapshot, or a required item absent from the report, would warrant further investigation.

Inquiry brings a question, a way to acquire information and a reason for selecting that approach into contact. One person can perform these tasks. The design still has to make them recoverable if the service claims it can reconstruct the decision.

### 6.2 Evidence and Knowledge Synthesis

The log supplies a run identifier. The field definition explains what the timestamp dates. The list identifies expected inputs. An investigator can accept all three records yet dispute the conclusion if the list belongs to another delivery. The synthesis depends on establishing a common subject and relevant versions. [T, §§1, 7.1]

### 6.3 Knowledge Corpus

Preserve the accepted finding, the records on which it rests and the limits of the conclusion. This incident shows a display problem. It leaves open how often warnings are stale. A corpus that retains that distinction lets another shift reuse the finding without treating every warning as harmless.

### 6.4 Theory and Formalization

A local explanation is that operators may mistake display time for run time when a warning lacks an identifier. *Theory* here denotes a reusable explanation within the domain. The local explanation is open to challenge even if the team has already adopted a remedy.

A specification might require a run identifier and input snapshot before ordering a rerun. It can name alternative ways to verify them. This formalizes an obligation. A populated field may still refer to the wrong job. The model therefore keeps the explanation, the requirement and the evidence of compliance separately traceable.

## 7. Four design questions

The Model Zone describes intended arrangements. Its elements can share a document or be distributed across several providers. Each answers a different question about what the system is expected to do. [N1, N5]

### 7.1 Agent Model

Identify who may participate, the work each can supply and the limits of that work. An agent can be a person, an organization or a technical actor.

For the reporting service, distinguish the operator who may order a rerun, a colleague who may verify the warning and a maintainer who can change the display. A colleague may have permission and still be unreachable before the operator must decide.

### 7.2 Knowledge System Model

Describe how records acquire a status, who can revise that status and how later work finds the applicable version. The model describes the arrangements for using knowledge. A storage service may support only part of them.

The model should explain which list counts as independent, how the history links a warning to an input snapshot and which version of a finding governed an amendment. Access to the repository gives a person an opportunity to inspect the evidence. Acceptance of an interpretation is a further judgment.

### 7.3 Outcome Model

Specify the effects of interest and how the team will assess them. A target, a measured result and an explanation of what caused it are three distinct claims. [N5]

On-time delivery and completeness are two commitments about the same report. A timely delivery on Monday and a complete delivery on Tuesday do not jointly meet that requirement. In education, lesson completion can likewise leave understanding unresolved. [T, §5.15]

### 7.4 Design Model

Set out the intended arrangement, alternatives, constraints and the reasons for the chosen interfaces. [N5]

A design may allow direct inspection or an authorized colleague’s timely check. Specify the information that must cross the handoff and what the operator can do if neither route is available. The next question is whether the service put that arrangement into operation.

> **Review question**  
> Could two providers each meet their local obligation while the service still misses its purpose? Record the job, time and version that make their contributions comparable.

## 8. From design to operation

The Operational Zone covers what the system puts into effect, what follows and what can be carried into later work. The names identify architectural responsibilities. They do not require a separate provider for each one. [N1, N5]

### 8.1 Enactment and Operation

**Enactment** puts an arrangement into effect. Publishing a revised procedure changes the controlled document. Deploying a new access rule can change permissions. A blocked interface can still prevent use. These may happen on different dates, under different authorities.

**Operation** concerns the service under actual conditions. During a shift, the operator can read the procedure yet be unable to open the history. Check whether access changed and whether a colleague could have verified the run and snapshot before the order. A design diagram cannot answer these questions about a specific morning.

### 8.2 Observation and Feedback

An access record can establish that a request failed. Whether the design team ever receives that information depends on the return path. If it arrives without the job identifier, the team may learn about access restrictions while remaining unable to tell which delivery was affected. [T, §§5.12, 6]

### 8.3 Learning and Capability Evolution

Date the amendment, its transfer to the shift and a later check on retention. A team can reject feedback for good reasons. If it claims to have learned, specify which understanding, practice or rule changed and how long the change lasted.

Assess durable ability over comparable opportunities and across the authorized routes available to the same unit. A gap present from the beginning calls for a different explanation from a loss after reliable use. If earlier performance is unknown, the date of onset remains open. [T, §§5.13–5.14, 7.2]

### 8.4 Where provision occurs

Local, distributed and external provision describe where work is done. They say little about the strength of the evidence. A colleague’s signed, job-specific record can support a stronger claim than a local field marked complete. Either record can be wrong. An action can also occur without permission. A governed profile needs evidence for the authorization it requires. [AL]

## 9. Which part of the remedy reached practice?

Keep two events apart. Yesterday’s run produced a warning. Event A is its appearance on this morning’s display. The alternatives below extend the fictional case in [T, §7.1]. The operator’s route in §1 remains open.

### 9.1 Preserve the reason for the change

Finding *a* describes A. The display omitted the run identifier. Finding *b* concerns a separate maintenance gap. The dated rationale links *a* only to P, the duty to identify the run and snapshot before ordering a rerun. It links *b* only to Q, the duty to name a dashboard owner.

For this version of P, *a* is a **common witness**. It describes A and informed the amendment to P. A meeting that mentioned both findings would leave reliance open. If a complete rationale named *b* alone for P, the route from A would fail. A recorded reason leaves open whether P would have been adopted without it.

### 9.2 Follow the same duty

Both duties apply to the later job. Keep their meaning and scope fixed when comparing revisions, translations or a combined paragraph.

| Evidence for the later job | What follows for *a* through P? |
|---|---|
| An authorized colleague verifies both identifiers for the right warning under P and relays the result before the order. The operator relies on it. | The service used P through a permitted route. The operator’s direct request could still have failed. |
| A complete record shows Q alone. The operator orders the rerun before anyone verifies both identifiers. | The owner was appointed. The route from *a* through P failed on this job. Q supplies no waiver. |
| Staff performed a duty in paragraph 4, which contains P and Q. The surviving entry says nothing more. | Either duty fits. The record leaves use of P unresolved. |

### 9.3 The shortest useful account

A short log can preserve the event, finding, rationale, version, duty, job and actual use. Include identity, time and authority where they affect the judgment. The immediate release question in [T, §8.2] uses a different pair of records. Appendix E shows the distinction. Neither a single order nor a single successful check establishes durable capacity.

## 10. Five questions for a specialization

Conformance is assessed against a named parent and a declared scope. Each dimension can expose a different defect in a description. [N1, N2]

| Dimension | Review question | Example of a problem |
|---|---|---|
| Concept Conformance | Are inherited concepts identifiable? | A full-core profile has no account of Feedback. |
| Semantic Conformance | Do those concepts retain their inherited meaning? | A database is declared to be Knowledge regardless of acceptance. |
| Dependency Conformance | Are the canonical relations traceably realized? | A claim links feedback to a different result. |
| Invariant Conformance | Are the applicable parent constraints preserved? | Shared Reality is introduced as an extra canonical role. |
| Traceability Conformance | Can the immediate parent and full lineage be reconstructed? | A product claims inheritance from an unspecified, changing model. |

### 10.1 What a profile covers

Full-core coverage requires all fifteen roles and fifteen dependencies. A partial profile names the subset and limits. In a composed system, identify providers, external contributions and provenance. Trace the dependencies across interfaces without losing role identity. Evidence at one scale needs a link to support a claim at another. [N4, AL]

Seven master invariants guide specialization. *Canonical Identity* keeps inherited roles identifiable. *Canonical Abstraction* preserves the sequence of specialization. *Canonical Semantics* protects meaning, and *Canonical Dependency* preserves the relations. *Canonical Traceability* preserves the parent chain. *Canonical Stability* keeps routine variation downstream. *Boundary Preservation* keeps applicability explicit. [T, Appendix B]

### 10.2 What the checker inspects

The retained C7 report records two accepted examples and five expected rejections. One negative example redefines Action. Another leaves a local element without a parent trace. C7 checks a structured declaration. A label asserting that meaning was preserved remains open to human challenge. [N6]

With source files supplied, C7 compares their digests. Check that the schema ran. Four additional examples in Appendix F show how an accepted declaration can still mislead. The later evidence verifier has a separate input contract. [N9, RB02]

## 11. From a reference model to a specific system

A domain specification inherits PD-KSRM and identifies its parent. It introduces terminology, constraints, evidence, capability models and validation rules. Preserve the parent’s semantics, invariants, dependencies and explicit lineage. Trace any added concept to its role in the specialization. [N1, §6]

| Responsibility | What becomes more specific | What must be preserved |
|---|---|---|
| Theory · PD-KST/CEF | Semantic roles and inherited relationships | Canonical meaning and applicability limits |
| Reference · PD-KSRM | Reusable knowledge, model, and operational responsibilities | The inherited role/dependency core |
| Domain specialization | Domain vocabulary, constraints, evidence, validation | Parent identity, semantics, and traceability |
| Optional intermediate specialization | A reusable family or narrower profile | The parent's applicable obligations |
| Concrete System Specification | Named boundary, providers, interfaces, acceptance obligations | Upstream semantic lineage |
| Implementation and operation | Code, procedures, people, equipment, configuration | The pinned system obligations being claimed |

### 11.1 One software branch

The Engineering Reference Model (ERM) specializes PD-KSRM for engineering. The Software Engineering Domain Model (SEDM) narrows that branch to software. A family may use a Software Product Architecture between SEDM and its system specification. Other branches can go directly from a domain model to a specific system or use several intermediate specializations. Identify each actual parent. The governed evolution view covers part of ERM. A family model can be optional in general and still be the named parent of a particular system. [T §4, N11, S]

### 11.2 What the handoff must preserve

A specification for an alert service names the responsible parties, versions, times, allowable alternatives and the interfaces that carry evidence of a check. A software component might supply a run identifier. A colleague might have authority to verify it. The specification should say who can act if no verifier is available and how an exception is recorded.

For automated checking, a reviewer translates relevant obligations into a structured representation. Compare that representation with the source specification. A checker can accept every field while the translation has omitted the most important duty. [N9]

## 12. What can each record support?

Name the version, providers, environment and claim ceiling. Each higher level requires the earlier evidence for its scope. A laboratory episode supports a laboratory claim. [N8, N9]

| Claim | What to inspect | What remains open |
|---|---|---|
| `declared_mapping` | Named providers, parent obligations and bound documents | Whether the provider does the work |
| `build_verified` | Pinned build, tests and configuration for software, qualification for other providers | What happens when people, external services and target systems interact |
| `runtime_evidenced` | Activation and scoped operational evidence for every provider, including applicable authority | Durability, reliability outside those conditions and causal explanations |

### 12.1 Provenance

W3C PROV-DM describes entities, activities, agents and relationships such as derivation [L3]. A team can use provenance records to recover which operator read which document and which version was edited. A sufficiently detailed record can also encode which finding informed the edit. Inspect the content and the reason for reliance before drawing that conclusion.

Consider a record that says the dashboard was refreshed at 11:52. Its origin and integrity can be known exactly while the run behind the displayed warning remains unknown. Adding a reliable run identifier would answer a different question from collecting a second copy of the timestamp.

### 12.2 Missing or outside scope?

A runtime receipt may be outside the scope of a declaration-only claim. If a reviewer asks whether the service verified a particular warning, the relevant job record becomes material. An unavailable record can leave the question open. A complete record excluding a check supports a different conclusion. Record which situation applies.

### 12.3 Versions and timing

Use the rule in force when the operator made the decision. Permission granted after the order cannot establish earlier authority. Separate the time of the event, observation, choice, intervention, return of evidence and revision. A late observation may still clarify an earlier event. This timing distinction matters even when all files come from the same repository.

## 13. A teaching team as a system

This fictional design exercise follows the educational example in [R]. No students, teachers or institutions took part.

### 13.1 Choose a boundary

A science team asks why students say a heavier object must fall faster in a vacuum. The immediate task is to interpret their answers. The longer-term aim is to help students distinguish the effect of mass from that of air resistance. The bounded system includes teachers, learners, questions, the assessment platform, classroom resources and review meetings.

Student understanding and classroom conditions belong to Reality. The scores and explanations are evidence about them. The team’s own learning is a further question. A class can perform better while the teaching team retains an ineffective practice. The team may also improve its diagnosis before any change appears in student responses.

### 13.2 Place the responsibilities

**Knowledge Loop.** A teacher compares explanations, including answers that conflict with the preferred explanation of the misconception. The team considers whether a question’s wording caused the difficulty. It records which interpretation it accepts, which alternatives remain and what a new item could discriminate.

**Model Zone.** The Agent Model identifies the teacher, students and reviewers. The Knowledge System Model distinguishes raw answers from accepted interpretations. The Outcome Model describes transfer to a new situation. The Design Model specifies a comparison task and a later check.

**Operational Zone.** The teacher implements the chosen task. The team receives the later responses and reviews the explanations. If it revises its diagnostic practice, a reviewer can check whether that practice survives the next teaching cycle and whether another teacher can carry it out.

> **A boundary test**  
> Restrict the subject to the quiz platform. It can deliver questions and store answers. Whether anyone reconsidered a diagnosis is now a question about providers outside that boundary. Bringing the teachers back into scope changes the claim and the evidence it needs.

### 13.3 A possible mapping for the teaching team

The mapping below concerns the whole arrangement. The examples describe what a reviewer might look for. No successful outcome is assumed.

| CEF role | Possible realization in this design |
|---|---|
| Reality | Students’ actual understanding and the classroom conditions |
| Purpose | Enable students to explain unfamiliar falling-body cases |
| Observation | A teacher elicits explanations from the class |
| Representation | Anonymized answers and the marking rubric |
| Meaning | A phrase is interpreted in the context of the question |
| Knowledge | The team’s qualified account of a recurring misconception |
| Intent | Improve this class’s distinction between mass and drag |
| Reason | Compare a revised prompt, a demonstration and paired tasks |
| Decision | The team selects paired tasks for the next lesson |
| Action | The teacher conducts the comparison |
| Result | The task elicits a set of explanations, possibly including the original misconception |
| Feedback | The next review receives the answers linked to the task |
| Learning | A revised diagnostic rule persists in the team’s practice |
| Capability | The team can apply the diagnostic approach reliably in later classes |
| System | Teachers coordinate materials, timing, responsibility and review across classes |

### 13.4 Check the stronger claims

Identify the rule before and after the review. Look at a later teaching cycle to test retention. Compare eligible occasions, resources and providers to assess capability. A persistent revision can be mistaken. Its accuracy and effects require separate evidence.

### 13.5 A counterexample

Suppose a platform refresh is labelled Learning and installation is labelled Capability. Neither gives evidence of the claimed team behavior. Find the providers and records that support the claim, narrow the scope or leave the judgment open. Adding labels cannot resolve the gap.

## 14. A software example at the implementation layer

Any program offered as an example must be distinguished from the system in which it operates. Consider the author’s own program, [Nexora SAGE](https://github.com/muharremayici/nexora-sage). The wider arrangement includes people, AI, software and a target repository. The evidence addendum fixes the software at [Nexora SAGE v1.4.0](https://github.com/muharremayici/nexora-sage/tree/9aecd7827682bbcc82230c085b1f29c4fc6ae772), commit `9aecd7827682bbcc82230c085b1f29c4fc6ae772`. The distinction between that component and the larger arrangement changes the verdict. [N8]

| Subject | Strongest claim in the retained record |
|---|---|
| SAGE software at the pinned commit | Build verification covers the retained source installation, selected tests, configuration and bounded initialization checks. |
| Composed system in the specification | A declared mapping assigns the roles and dependencies to providers. |
| Complete operational episode | The evidence does not establish a continuous account of authority, intervention, outcome, learning and durable ability. |

Build evidence cannot establish what a user did. The author developed the theory and the software. Work on the software began before the theory [T, disclosures]. Another implementation could occupy the same position. The example illustrates scope and supplies no independent test, new run or claim about later versions.

## 15. When is a larger description worth its cost?

Start with the shortest account that can answer the question. For §9, ask a second reviewer which finding informed P and which duty was performed. If the short record gives the same defensible judgment at lower cost, there is little reason to expand it for that task. [T, §§8.2, 10.1]

The architectural account makes a further proposal. When several providers can meet the duty, mapping responsibility and access might change a decision about what to repair. If a colleague verified the right run in time, an access denial alone does not warrant retraining the operator. If all routes were unavailable, repeating the rule leaves the obstacle in place.

Compare missed duties, unsupported conclusions, justified deferrals, disagreement and time at equal access to evidence. Keep both endpoints fixed when comparing search directions. This architectural question differs from Study D on closing instructions and from adding CEF to an existing combination of tools (arm D versus B). No benefit is assumed. [T, §§8.2, 10.3]

## 16. Limits of the proposal

### 16.1 Architecture and evidence

PD-KSRM is an implementation-independent reference architecture. Its domain independence is a design intention. Adequacy in a new setting depends on local interpretation and evidence. The two fictional cases illustrate reasoning. A retained software case supplies a bounded observation. None establishes that the fifteen roles are universally necessary or that the architecture is minimal.

The mapping in Appendix C is open to challenge. One reviewer might assign a function to a provider that another treats as part of the environment. Two reviewers might draw the same boundary yet disagree about whether records show a persistent change. Preserve their reasons before attempting to reconcile the judgments.

### 16.2 What could change the account?

A shorter description may preserve the same diagnoses, or the effort of separating responsibilities may exceed the benefit. The System role deserves particular scrutiny if relations among providers capture coordination just as well. A rejected mapping may expose a local design defect, a poor description or a problem in the reference model itself. The remedy depends on which explanation survives inspection. [T, §§5.15, 10.2]

The approved contract allows revision when a verified inconsistency, an upstream change, a loss of architectural adequacy or relevant contrary evidence warrants it. Record the affected elements, rationale, evidence, versions and compatibility impact. Routine variation belongs downstream. The separate independent assessment programme remains pending. Internal approvals and tool checks cannot settle these empirical questions. [N1, N10, V]

## 17. Conclusion

In the opening case, the service changed its procedure and an operator remembered it. We still cannot tell whether the service checked the next warning. To resolve that question, identify the duty in force, the routes available before the order and the route actually used. To claim a loss of capability, establish earlier reliable performance by the same unit under comparable conditions.

PD-KSRM gives an architect a place to specify each part of that account. The Knowledge Loop preserves the reason for the change. The Model Zone specifies how the duty is assigned. The Operational Zone makes its execution and later survival open to inspection. The practical test is whether those distinctions lead a reviewer to a better decision than the simplest adequate record would support.

## Appendix A. A review worksheet

Begin with one claim. For each answer retain the source, provider, time, relevant version and any disagreement. These prompts offer one way of using the reference model. They add no mandatory schema.

| Review item | Record or question to make explicit |
|---|---|
| Subject and purpose | Before examining outcomes, fix the unit, purpose, providers, interfaces and observation window. Preserve eligible failures. |
| Parent identity | Which exact reference/domain/system versions are being inherited? |
| Reality boundary | Which conditions are actual, and which are observations or models of them? |
| Knowledge Loop | Where do inquiry, synthesis, acceptance, reuse, and formalization occur? |
| Model Zone | How are the agent, knowledge-system, outcome, and design responsibilities described? |
| Operational Zone | What realizes enactment, operation, observation, feedback, learning, and capability evolution? |
| Role and dependency map | Which local or external providers account for the claimed semantic core? |
| Authority and interfaces | Who may commit or intervene, and what crosses provider boundaries? |
| Evidence and uncertainty | What is declared, checked, observed, missing, stale, or not applicable? |
| Revision | What finding would require changing the design, mapping, or parent baseline? |

### Follow one disputed change

- **Reason.** Identify the event, finding and precise amendment. Which record shows why the change was made?
- **Duty.** Which part of the amendment applied to this later job? Who could perform it in time? Was an exception authorized?
- **Performance.** What shows which route was actually used? Does the evidence exclude other accounts or merely omit them?
- **Continuity.** What persisted, for whom and for how long? What earlier observations support a claim about a loss of capability?

**Report the narrowest defensible conclusion.** In §1, the operator recalled the rule and her own access request failed. The service’s use of another route remains unresolved. A job-specific verification record could change that judgment without changing the model.

## Appendix B. Sources and authority

### B.1 Primary documents

**[T]** Ayıcı, M. (2026). [*Purpose-Driven Knowledge System Theory*](https://github.com/muharremayici/pd-kst-cef/blob/v1.10.29/reader/manuscript/PD-KST_Theory_v1_10_29.md). [Working paper v1.10.29](https://github.com/muharremayici/pd-kst-cef/releases/tag/v1.10.29), 27 December. The case and its alternative histories draw on §§1, 7 and 8. Sections 4–6 and Appendices A–B supply the current exposition of roles, dependencies and invariants.

**[R]** Ayıcı, M. (2026). *Purpose-Driven Knowledge System Reference Model*. Editorial reading copy v1.2, 7 October. Predecessor of this manuscript, including the education example, worksheet and reference apparatus.

**[N1]** Ayıcı, M. (2026). *PD-KSRM Canonical Reference Model*. Editorial v1.0, §§1–10. The five conformance dimensions and the domain handoff derive from this artifact.

**[N2]** Ayıcı, M. (2026). *PD-KST Canonical Core*. Editorial v1.0, §§1–8. Internal baseline for the inherited semantics.

**[N3]** DEC-CANONICAL-CORE-SEAL-001. Approval of the three exact v1.0 reference texts [N1, N2, N11]. The historical headers remain unchanged.

**[N4]** *CEF Dependency, Invariant and Composition Formalization* v1.0 and DEC-CEF-FORMALIZATION-SEAL-001. The decision distinguishes the canonical spine from candidate relations.

**[N5]** *PD-KSRM Architectural Mapping Registry* v1.0. Editorial many-to-many associations. Appendix C transcribes the registry by region.

**[N6]** *PD-KSRM Executable Conformance Kit* v1.0 and *C7 Validation Report* v1.0. The report concerns example declarations and negative fixtures at the recorded versions.

**[N7]** DEC-CEF-REALITY-001. Distinction between Reality and Shared Reality and the interpretation of closure.

**[N8]** *Concrete System Specification* v1.0 for Nexora SAGE software v1.4.0 and *P2 SAGE Evidence Binding Addendum* v1.1. The latter qualifies the scope of the earlier evidence.

**[N9]** Implementation / Runtime Conformance Contract v1.1 inside the package selected by RB01 (GEV-C143-e8699ea2). The identically numbered alternative is excluded.

### Development and interests

ChatGPT assisted with drafting, revision and technical checks under the author’s direction. The [theory disclosures](https://github.com/muharremayici/pd-kst-cef/blob/v1.10.29/DISCLOSURES.md) cover self-funding and a potential commercial interest in SAGE. Earlier approvals cover only the identified sources. The author approved this editorial edition for publication on 27 December 2026.

### B.2 Companion records

**[N10]** *Current Canonical Index* v2.4 and *Scientific Claim Registry* v2.4. Historical snapshots. Later decisions [G] govern the specific items they address.

**[N11]** Ayıcı, M. (2026). *Engineering Reference Model*. Editorial v1.0. Its named governed-evolution view has a narrower scope.

**[G]** The three RB03 decisions on candidate-edge promotion, the integrative interpretation of System and the reviewed diagram sources and renders. Figure 1 uses the exact PNG of view 02 in the v2.1 manifest. The layout here is a new presentation.

**[S]** *Layered Architecture and Specialization Specification* v1.0, SEDM and Software Product Architecture v1.0, with DEC-SEDM-SEAL-001 and DEC-SOFTWARE-PRODUCT-ARCH-SEAL-001. The latter two decisions concern specific baselines.

**[V]** *Independent Validation Programme* v1.0 and its protocol decision. The independent testing discussed in [T, §10.3] remains prospective.

**[RB02]** RB02 source–claim matrix and RB01 variant comparison. These record the earlier review and the selection of tools.

**[AL]** *Downstream Alignment Interpretation* v1.0, layered reading set and version map, 7 October 2026. These identify the earlier Theory v1.5 anchor. This edition uses [T] for its working-paper cross-references and keeps [N1] as its reference contract.

### B.3 External references

[L1] MacKenzie, C. M., Laskey, K., McCabe, F., Brown, P. F., & Metz, R. (Eds.). (2006). *Reference Model for Service Oriented Architecture 1.0*. OASIS Standard, 12 October 2006. Sections 1.1–1.2. https://docs.oasis-open.org/soa-rm/v1.0/soa-rm.html

[L2] ISO/IEC/IEEE. (2022). *ISO/IEC/IEEE 42010:2022: Software, systems and enterprise — Architecture description*. Edition 2. Scope statement only. https://www.iso.org/standard/74393.html

[L3] Moreau, L., & Missier, P. (Eds.). (2013). *PROV-DM: The PROV Data Model*. W3C Recommendation, 30 April 2013. Abstract and sections 2 and 5. https://www.w3.org/TR/2013/REC-prov-dm-20130430/

The three public references were checked on 27 December 2026, using the public scope statement for [L2]. The references clarify terminology and provenance. They provide no independent test of this architecture.

## Appendix C. How the elements overlap

This transcription of [N5] preserves the registry’s role sets. Its 17 rows contain 40 associations. Row labels abbreviate the Knowledge Loop, Model Zone and Operational Zone. Direct and Realization denote the registry’s strong direct and strong realization links. Candidate denotes its proposed many-to-many links.

| Region | Architectural element | CEF roles associated in the registry | Link |
|---|---|---|---|
| Knowledge | Purpose | Purpose | Direct |
| Knowledge | Inquiry | Purpose, Observation, Reason | Candidate |
| Knowledge | Evidence | Observation, Representation | Candidate |
| Knowledge | Knowledge Synthesis | Meaning, Knowledge, Reason | Candidate |
| Knowledge | Knowledge Corpus | Representation, Knowledge | Candidate |
| Knowledge | Theory | Representation, Knowledge, Meaning | Candidate |
| Knowledge | Formalization | Representation, Knowledge | Candidate |
| Model | Agent Model | System, Purpose, Intent, Decision, Action | Candidate |
| Model | Knowledge System Model | Representation, Knowledge, System | Candidate |
| Model | Outcome Model | Purpose, Representation, Result | Candidate |
| Model | Design Model | Representation, Intent, Reason | Candidate |
| Operation | Enactment | Action | Realization |
| Operation | Operation | Action, System, Reality | Candidate |
| Operation | Observation | Observation | Direct |
| Operation | Feedback | Feedback | Direct |
| Operation | Learning | Learning | Direct |
| Operation | Capability Evolution | Learning, Capability, System | Candidate |

**Read in either direction.** Evidence can involve both Observation and Representation. Representation also appears in several model elements. The repetition is deliberate. A document can carry multiple functions and a function can draw on several documents or people.

The registry lists associations between elements and roles. It leaves the allocation to actual providers and the proof of each dependency to the specialization under review. The labels describe the kind of association proposed. Operational evidence needs its own assessment.

## Appendix D. Where to look for each dependency

A claim about a function needs a provider. A claim about a link also needs evidence of how the two functions connect. These are illustrative pairs of elements from Appendix C. Their arrows indicate where to look in this case. They add no required connections to Figure 1. [T, §§5–6]

### D.1 From conditions to choice

| Dependency | Where to look and what to check | Possible error |
|---|---|---|
| E01 · Reality → Purpose | **Operation → Purpose.** Identify deadline, required inputs and available time for this delivery. | A deadline alone leaves completeness unspecified. |
| E02 · Purpose → Observation | **Purpose → Observation.** Use both commitments to select a report and a separately maintained list. | The dashboard is the only source checked. |
| E03 · Observation → Representation | **Observation → Evidence.** Bind each observation to a job, run, snapshot and observation time. | Export drops the run identifier. |
| E04 · Representation → Meaning | **Evidence → Knowledge Synthesis.** Read the timestamp using the definition of the displayed field. | A refresh time is read as run time. |
| E05 · Meaning → Knowledge | **Knowledge Synthesis → Knowledge Corpus.** Check alert history and compare today’s report with the applicable list before recording the conclusion. | The list concerns another delivery. |
| E06 · Knowledge → Intent | **Knowledge Corpus → Design Model.** Use the stale warning finding to target avoidable reruns while retaining completeness. | A general aim hides the particular change sought. |
| E07 · Intent → Reason | **Design Model → Inquiry.** Compare display repair and a manual check against time and access constraints. | The comparison assumes that all shifts have access. |
| E08 · Reason → Decision | **Inquiry → Agent Model.** Record who selected the check and which reasons informed the choice. | A proposal is mistaken for a commitment. |

**Example.** An operator might read the field correctly (E04) and still lack grounds to release the report (E05). Recover the matching history and independent list before revising the instructions about timestamps.

### D.2 From choice to future work

| Dependency | Where to look and what to check | Possible error |
|---|---|---|
| E09 · Decision → Action | **Agent Model → Enactment.** Link the chosen change to the actual edit. Check the editor’s permission separately. | The decision is recorded but the edit is missing. |
| E10 · Action → Result | **Enactment → Outcome Model.** Compare the intended duty with the effective text produced by the edit. | A later rerun is attributed to the edit on timing alone. |
| E11 · Result → Feedback | **Outcome Model → Feedback.** Match the returned review to the version the edit produced. Inspect the actual text alongside the target. | A message concerns an earlier version. |
| E12 · Feedback → Learning | **Feedback → Learning.** Trace interpreted review comments to a revision that persists at a later check. | Receipt or a temporary edit is treated as retention. |
| E13 · Learning → Capability | **Learning → Capability Evolution.** Trace how retained practice could support repeated checks under specified access conditions. | Recall is used as the sole evidence of reliable use. |
| E14 · Capability → System | **Capability Evolution → Operation.** Determine how staffing and handoffs keep a verification route available for the same job. | Separate shifts meet different parts on different jobs. |
| E15 · System → Reality | **Operation → Operation.** Establish actual access and constraints at the next job, including external changes. | The planned roster substitutes for the conditions encountered. |

A decision to wait can stand without an intervention. For E10 and E11 the Outcome Model specifies what to compare. Obtain the actual consequence from operation. For E15 the two occurrences of Operation direct attention to coordination and the resulting conditions respectively.

### D.3 Other relations

Five returns remain proposals. R01 connects Feedback to Observation, R02 Learning to Representation, R03 Capability to Observation, R04 Knowledge to Purpose and R05 Result to Intent. C01 situates Reality within Shared Reality. The scoped promotion protocol requires evidence review and a separate human decision. It is contextual. No return or context relation extends the fifteen-link obligation. [G, N4, T §6.2]

## Appendix E. Two decisions and a handoff

The following constructed records extend §9. The identifiers and times serve only to distinguish the claims. They are illustrative entries in a log that a service could keep. [T, §§6.2, 7–8]

### E.1 May we release today’s report?

| Record | Content at the first job |
|---|---|
| Delivery J1 | Report v3, run R7, snapshot S2. All inputs required by list L4 appear in v3. L4 applies to J1. |
| Warning W1 | Displayed at 11:52 on J1. The history identifies yesterday’s run R6 and snapshot S1. |

W1 does not identify a deficiency in R7. The independent check supports completeness. Check the display feed. If the run matched but the snapshot differed, inspect which input version the checker evaluated. If both matched, inspect the alert rule and the conditions at firing. One matching identifier with the other unknown leaves the match open. A confirmed missing input still calls for report repair.

### E.2 Was the new duty met on J2?

Hold the rationale *a* → P and *b* → Q fixed. P applies to J2 under rule v2. It permits an authorized colleague to verify and relay the result. The operator’s request fails at 11:48. She orders the rerun at 11:54.

| Alternative record on J2 | Judgment |
|---|---|
| Authorized checker links W2 to R9 and S5 and reports both under P at 11:52. The operator relies on this check. | P was used. The operator’s own access remained blocked. |
| The first eligible check arrives at 11:56. A complete record excludes any earlier verification. | The check was late even though delivery was due at noon. |
| Only the denial and the order survive. | Identify the other routes, any exception and authority to wait. Leave use open. |

An order does not establish that the job ran. A timely check on a different warning would also fail to establish this route. The first job and the later job have different units of evidence.

### E.3 Four judgments about the same service

Fix the service across shifts, including the coordinator, engineer, operators and checker. Identify suppliers as external. Specify the period before looking at outcomes. Preserve the original boundary and reason for any revision. [T, §§3, 6.3, 7.2]

| Question | Evidence and limit |
|---|---|
| Eligibility for study | An accountable service pursues timely, complete delivery and uses knowledge to decide. Retain the case even if adaptation fails. |
| Maturity in learning | Identify the amended rule, its transfer and the retention interval. One operator’s recall leaves the service’s persistence open. |
| Architectural conformance | Trace all roles and dependencies across the declared boundary for a full claim. Apply §10 when comparing a specialization with its parent. A historical fit rating cannot certify this. |
| Policy compliance | Identify the policy in force and any exception. An unauthorized edit still took place. Its occurrence and permissibility require separate judgments. |

**Keep the actors visible.** Who stewards the purpose (agency)? Who may decide, act or defer (authority)? Who answers for the result (accountability)? How are those constraints set and enforced (governance)? These conditions can affect every role.

### E.4 Choose the remedy

If the wrong version reached the shift, repair the handoff. If no permitted route worked in time, provide one or restore a lost one. Both problems may coexist. If the route worked and the check reached the operator, investigate why a rerun was ordered. The duty requires verification. The order itself does not establish a breach.

Compare repeated eligible jobs with similar task mix and access conditions. Record stops, missing observations and checks separately. A claim of loss needs evidence that the same unit previously performed reliably. An increase in errors under restricted access could also occur where the shift never had access. This example supplies no estimate of the access effect in H4. [T, §9]

**How to read the counts.** The seven master invariants in §10 govern specialization. The ten checks INV-01–10 in [N4, §11] spell out role identity, boundary and closure, full coverage, the distinction between mechanisms and roles, timing, external provision, partial claims and context. They are two lists with different scopes.

## Appendix F. What the checks establish

### F.1 Which version answers which question?

The approved reference contract is [N1]. Its §10 records the state of work at consolidation. Later tools addressed parts of that list. This edition uses the current exposition in [T] and preserves the historical inputs to C7. The [role and edge reading files](https://github.com/muharremayici/pd-kst-cef/tree/v1.10.29/reader/evidence/sources/amendments) retain their correction-candidate labels.

The older role registry folded permission into Decision and Action. The paper separates them. E09 links a selected course to possible execution. E11 concerns selected information about the particular result. The role identities, endpoints and closure stay fixed. A pass against the earlier inputs cannot certify those readings. [T, §§5–6] [N4, N6, AL]

### F.2 What an accepted declaration can hide

The seven retained examples reproduced the two acceptances and five expected rejections with the schema, source pins and comparison baseline where required. Four additional edits to the accepted SEDM example each also passed that checker. Each row describes a separate test.

| Single test | Additional review needed |
|---|---|
| A broken E01 row precedes a preserved E01 row. | Detect conflicting duplicates before selecting a status. |
| Reality has no provision or local realization in a full claim. | Establish a provider for every inherited function. |
| A local element points only to an unknown parent element. | Resolve the target against the named registry. |
| A consistent-looking chain substitutes an unknown branch for the retained lineage. | Compare the full chain to the identified source. |

The companion includes a separate, bounded check for these patterns. It uses a fictional example. The historical program and its seven examples stay unchanged. These checks can find defects in a declaration. They cannot establish semantic adequacy, empirical performance or the truth of a supplied record.

**Citation.** AYICI, M. (2026). *Purpose-Driven Knowledge System Reference Model*. Editorial companion v1.3-ed.2 to PD-KST v1.10.29. Cite the section and edition separately from the theory.
