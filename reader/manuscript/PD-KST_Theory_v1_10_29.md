---
title: "Purpose-Driven Knowledge System Theory"
author: "Muharrem AYICI"
affiliation: "Independent Researcher"
correspondence: "muharremayici@gmail.com"
date: "2026-12-27"
version: "Working paper v1.10.29"
---

# Abstract

A team may remember the rule for checking a warning yet lack access to the record it needs. Purpose-Driven Knowledge System Theory links a system’s commitments to its decisions and the evidence and resources needed to sustain a change in practice. We use CEF, its map of fifteen roles and their dependencies, to trace a hypothetical incident across two shifts. For teams that retain the rule, we predict that restricted access raises error risk more on tasks that need the record than on those that do not. Ordinary resource dependence could produce this pattern.

A review can prompt a change to one clause while the next shift applies another. We examined 135 possible records with two findings and two clauses. In 103, a relevant finding helped justify a change and staff used a clause with a documented reason. In eight of those 103, no relevant finding informed any clause they used. In a separate exercise, direct lookup and a search for matching links gave identical decisions on complete records. Whether the wider map improves the choice of remedy remains open.

# 1. Introduction

A service promises customers a complete report by noon. Minutes before delivery, its dashboard warns that an input is missing. An engineer compares today’s report with a list maintained separately from the dashboard. Every required input is present. A colleague suggests running the job again.

The engineer opens the alert history. The dashboard refreshed this morning, but the warning came from yesterday’s run. Repeating today’s job would put the noon deadline at risk. The team sends the report on time.

The review finds that the dashboard displays its last refresh time but omits the identifier of the run that produced the warning. The service adopts a rule. Before ordering a rerun, the operator must identify the run and the version of the input data that prompted the warning. The alert history records both the run identifier and the input snapshot.

A month later, during a routine handover, an operator on another shift explains the rule without prompting. Later that morning a warning appears. The access log shows that the system denied her request for the alert history. She orders another run.

What should the service change? Sending the operator the rule again would leave the access restriction in place. To understand why she proceeded, the investigator needs to know whether anyone else could have verified the warning in time, what the operator knew about that option and whether she had authority to wait.

In this hypothetical case the engineer met the deadline without sacrificing completeness. Verifying the source of a warning is now a duty on every shift. Had the service ever performed that check reliably across shifts? One refusal of access cannot tell us.

Our unit of analysis is the service across shifts. Purpose-Driven Knowledge System Theory (PD-KST) connects the purpose of the service to its choices and to what it can learn from their consequences. In the functional core, which we call CEF, fifteen roles and fifteen dependencies distinguish responsibilities that can fail separately.

What evidence would show that the service could sustain a practice after a handover? When would mapping these responsibilities help an investigator choose a better remedy? In some cases a short record may suffice.

# 2. What existing approaches can explain

We selected approaches that could explain the same incident or guide the same choice. Following Jaakkola (2020), we use each to identify a distinction already available to investigators and a question that remains open. Targeted English-language searches and checks of earlier references and later citations on 19 December 2026 included direct precedents as well as recent syntheses. Appendix D gives the paths to the search records. A follow-up on 21 December examined how traceability can support a competing account (§§2.2, 9.2). Coverage is selective and historical priority remains open.

## 2.1 Purpose, control and knowledge in use

Control theory provides an immediate response to a stale warning. Identify the process being controlled, the observation returned to the controller and the lag between them (Wiener, 1961/2019). An autonomic system can monitor, analyze, plan and execute using shared knowledge (Kephart & Chess, 2003; Manoel et al., 2005, Fig. 1-2). Its designer can retain the run identifier in that knowledge base. Weyns et al. (2021) examine ways to combine architectural adaptation, control and machine learning. An investigator equipped with this history could detect a stale warning without a new architecture.

Boyd’s account of orientation, decision and action also accommodates feedback (2018, corrected p. 384). A reviewer can reconsider an initial interpretation as new evidence arrives. In the example, competing explanations concern the age of the message, the completeness of the report and the reliability of the check. The point at issue is whether the next decision takes account of the revised interpretation.

A second question concerns whose problem the service is solving. A manager may treat punctual delivery as success while the recipient needs a verified report. Soft systems methodology allows inquiry from different worldviews (Checkland & Poulter, 2010). Haynes et al. (2020) explain how the use of knowledge within a system can reshape what that knowledge means in practice. A shared reporting rule can acquire different meanings on two shifts. A faster response could satisfy one of these aims while undermining another.

## 2.2 Event identity and meaning

A provenance model can relate entities, activities and agents (Moreau & Missier, 2013, §§5.1–5.3). Graph representations of event data can retain structural and temporal relationships across multiple entities (Esser & Fahland, 2021). Object-centric process mining permits an event to involve several objects (Berti & van der Aalst, 2023, §3.1). One warning could concern two reports. Forcing it into one report’s history could create the very error under investigation.

PROV-DM distinguishes using an input and generating an output from establishing derivation. Assuming that every output depends on every input can introduce false dependencies in scientific workflows (Bowers et al., 2018). For a decision, the analogous question is which finding supplied a reason. Its diagnostic value depends on the alternatives (Collier, 2011). A dated rationale could show that the meeting endorsed a change agreed earlier. A process analyst with the same rationale can test that alternative.

The problem also arises before analysis begins. Fahland et al. (2024) discuss ambiguities in interpreting combinations of event data. Pradhan et al. (2025) examine the exchange of expertise during preparation for process mining. The meaning of a local identifier may depend on the person who maintains the source system. Any comparison that gives that person’s knowledge to only one group confounds method with access.

Gotel and Finkelstein (1994) distinguish a requirement’s origins from its subsequent history. Intent specifications connect levels of rationale with design and verification information (Leveson, 2000, §§4.1–4.2). NASA (2023, §6.2) connects requirements to sources, change decisions and verification. The Jet Propulsion Laboratory (2012, lesson 6856) describes linking lessons to specific paragraphs in engineering standards and checking project compliance. A lesson can explain an existing requirement. To show that the lesson prompted a change, look for the decision that introduced or revised the requirement.

## 2.3 Learning, implementation and continuity

The service could correct the display. If its policy rewarded speed at the expense of accuracy, it could also question that policy (Argyris, 1977). Either decision gives staff new experience to interpret (Choo, 1996, pp. 338–339, Fig. 4). Turning what one engineer learned into a routine that colleagues on other shifts can follow requires work across levels of the organization (Crossan et al., 1999, Table 2, p. 525 and p. 529).

Who will check the next warning? Studies of incident investigation and resilience draw attention to what happens after a lesson is identified (Stemn et al., 2020; Evenseth et al., 2022). Examining how the work was organized (Macrae, 2026) might reveal that no shift had been assigned the check.

Jacobsson et al. (2012) assessed the learning cycle from reporting through follow-up using two years of incident records from six companies. A reviewer could use that approach to check implementation. We ask whether tracing the reason for a particular amendment changes the reviewer’s decision.

Assigning responsibility and passing on what the team learned can each go wrong. In Swedish rail safety, participants understood their duties to implement recommendations differently (Cedergren, 2013). At one plant, knowledge transfer between shifts was incomplete despite shared technology (Epple et al., 1991). Across 76 studies, Guan et al. (2024) group influences on incident learning by participants, inputs, process and context. Even if a team implements the remedy, its effects still need evaluation (Drupsteen et al., 2013, Fig. 1).

A routine may preserve a mistake (Levitt & March, 1988). Following an observation through action and monitoring helps establish whether a change lasts (Jackson, 2016, Fig. 1; UK Resilience Academy, 2025, paras. 72–81). NATO JALLC (2022, p. 21) requires improved capability or performance for a lesson learned. In §5.13 a lasting revision can count as learning even when it makes matters worse.

Staff may carry out only part of a remedy. Fidelity research asks which components they deliver (Carroll et al., 2007). FRAME records reasons for a change and its fidelity to an intervention. FRAME-IS documents changes to implementation strategies (Wiltsey Stirman et al., 2019; Miller et al., 2021). A specialist could use these records to trace the part that addressed the original finding.

The U.S. Department of Energy (2006, pp. 20, 24) asks whether the actions together resolved the problem. A service can pass the timeliness check on one delivery and the completeness check on another. The customer needs both on the same delivery (§5.15).

A second shift may have had no occasion to apply the rule. Opportunity, motivation and consideration of the knowledge can all affect transfer (Argote, 2024). To test whether the shift can handle unfamiliar warnings, distinguish retention from generalization (Ford et al., 2018) and record the frequency, variety and difficulty of the tasks it faced (Ford et al., 1992). This separates what people expect, what they implement and what the change achieves (Damschroder et al., 2022). The Knowledge-to-Action cycle offers a way to examine barriers and monitor, evaluate and sustain use (Graham et al., 2006, Fig. 1).

## 2.4 An integrated alternative

In their detailed results, Lane et al. (2026) describe 96 processes, models or tools for learning health systems across 168 documents. They connect knowledge to practice, practice to data and data to knowledge. Their account includes assessment of capacity, execution, monitoring and a decision about continuation. Governance and infrastructure support the cycle. This is a particularly demanding comparison because the approach already spans many of the functions under discussion.

A specialist could combine requirements tracing, fidelity checks and transfer assessment. The RCA² table already links a contributing cause to actions, a responsible person and a process or outcome measure (National Patient Safety Foundation, 2015, Appendix 7). A specialist could add the finding, clause version and a later shift’s test of that clause. The work required to prepare, maintain and use such a record belongs in the comparison. Lane et al. synthesized guidance. They did not test these alternatives.

Kelly and McDermid (2001) examine how changes affect an existing safety argument. This is a precedent for following consequences across linked claims. A later test could ask whether a new shift can still carry out the revised check. The argument and the performance record answer different questions.

## 2.5 A competing explanation for better decisions

Prompting alone could change decisions. Al-Khafaji et al. (2022) found mixed evidence on diagnostic checklists. In a randomized experiment with medical students, accuracy improved relative to control when the checklist contained the correct diagnosis. The researchers detected no corresponding effect on the amount or relevance of tests requested (Kämmer et al., 2021). Sibbald et al. (2019) found no significant overall advantage for either checklist in an ECG task. Designs that reduce overreliance on AI can also receive worse subjective ratings (Buçinca et al., 2021). These results motivate separate measures of search, judgment and effort.

These precedents narrow our proposed contribution. An investigator can already reconstruct an event, examine a decision and assess implementation. We bring the three inquiries together by specifying what must remain identifiable as a finding crosses them. Whether this helps investigators find decisive evidence they would otherwise miss is a separate empirical question.

# 3. Scope and assumptions

## 3.1 Selecting a system

We call a system purpose-driven when an investigator can identify an aim, an actor or organization responsible for it and evidence that knowledge guides a choice in pursuit of it. A mission statement alone leaves the third condition open. A forecasting service observes a storm and issues warnings. The service qualifies for consideration. Attributing its purpose to the storm would import the observers’ intentions into the phenomenon they study.

The unit, providers, external interfaces and observation period must be specified before examining the outcome. A service that uses an independent inventory to distinguish complete from incomplete reports may qualify even if it repeatedly fails to learn. Excluding it after seeing that failure would protect the account from an important challenge.

These criteria are provisional. When an investigator changes the boundary, the original judgment and the reason for changing it should remain available. Treating a product, its development team and its entire profession as one unit can conceal a failure of coordination. The historical assessments in §10.1 illustrate how a change of unit can affect the judgment about System [S5, S6].

## 3.2 Reality and Shared Reality

**Reality** denotes the actual conditions to which the bounded system is answerable. They include institutional obligations, available resources and the consequences of action. The service can omit a required input even when every display shows a complete report. Its observations and records are fallible ways of gaining access to those conditions.

**Shared Reality** is the wider context in which several systems can refer to overlapping conditions, act on them and experience consequences. Their accounts can disagree. A supplier and a customer may dispute whether an input arrived in time and still refer to the same delivery. Shared Reality sits outside the numbered roles. Reality appears at both ends of the diagram because the system continues to act in conditions it may have altered.

## 3.3 Four judgments about a case

Eligibility for study, maturity in learning, conformance to the proposed architecture and compliance with policy answer different questions. Full architectural conformance calls for evidence of all fifteen functions and dependencies within the stated scope. A particular attempt can still fail. A historical rating of Core Match indicates a judgment of fit under a boundary assessment [S5, S6]. It cannot certify every dependency or establish the frequency of successful adaptation.

Providers may sit outside a service’s legal organization. An inaccessible record leaves provision unresolved unless stronger evidence establishes its absence. A claim that a specialized model preserves its parent raises a further question. It requires continuity of concepts, meanings, dependencies, invariants and traceability across the two models [S1, §6 and Appendix B].

# 4. The proposed architecture

PD-KST explains how purposeful action and learning are connected. CEF identifies the functional distinctions and dependencies used in that explanation [S8, §4]. The Purpose-Driven Knowledge System Reference Model (PD-KSRM) organizes them into an architecture. The Engineering Reference Model (ERM) specializes it for engineering [S3, Part I, §10]. Figure 2 follows one branch from ERM to the Software Engineering Domain Model (SEDM). A system specification and an implementation make progressively more concrete choices.

At each level, several people and tools may provide a single function. Conversely, one person may observe a condition, interpret it and choose a response. What justifies two separate roles is the prospect that one function succeeds while the other fails, that different evidence would expose the failure and that the distinction could change the remedy [S3, Part I, §§6–7 and S8, §§5–7, 16]. The proposal is open to a simpler description that preserves these distinctions.

The procedure makes verification a condition for ordering a rerun. The alert history is one way to meet it. If the service accepts another source that identifies the same run and snapshot in time, losing access to the history need not prevent verification. The investigator must establish which routes were authorized, available and actually used.

**Grounding and direction.** The delivery deadline limits how long the operator can investigate. The obligation to supply every input makes a warning worth investigating even when delay is costly.

**From observation to knowledge.** A timestamp is evidence that something happened. The field definition tells the engineer whether it records a refresh or a run. The alert history and the independent list together allow the engineer to judge the report.

**From knowledge to intervention.** The team wants to prevent unnecessary reruns without releasing incomplete reports. It weighs a new display against a procedural check, chooses the check and revises the rule. The edit changes the procedure. The next operator’s decision is a later event.

**From consequences to future work.** A shift that cannot open the history might call an authorized colleague, wait for access or proceed without verification. Coordination determines which options remain available. The first could preserve the check, the second could delay delivery and the third could expose the service to an avoidable error.

```text
Reality → Purpose → Observation → Representation → Meaning → Knowledge
→ Intent → Reason → Decision → Action → Result → Feedback
→ Learning → Capability → System → Reality
```

The arrows express functional dependencies. An inquiry may begin with a warning and work back to the report it describes or follow its influence forward. Figure 1 in Appendix E gives the full cycle. Simon (1996) provides a broader context for studying designed systems. Appendix B records how specializations preserve inherited meanings [S1, S4].

# 5. The fifteen canonical roles

Each role identifies a function in an explanation. The person who notices an alert may also interpret it and choose a response. Conversely, several actors may share a single function. Appendix A summarizes what can go wrong at each point.

Consider the three questions raised by a warning. Did the finding reach the team? Did the team retain a change because of it? Could the next shift apply that change? A delivery receipt, a retained procedure and an observed test under working conditions support different answers. Combining Feedback, Learning and Capability in one entry works only if the entry preserves those distinctions [S3, Part I, §§7.9–7.10 and S8, §§5.3, 6.2]. Section 10.1 explains how far the project tested this rationale.

## 5.1 Reality — grounding and consequence

Reality supplies the conditions against which the system’s descriptions and interventions can succeed or fail. For a service, these include what was delivered, the time available and the obligations in force. A timestamp can provide evidence of delivery. The actual delivery and its description may diverge. Treating the record as conclusive would make the divergence difficult to detect.

## 5.2 Purpose — direction and evaluation

Purpose identifies what matters and supplies criteria for assessing results. Accountable actors may adopt an aim set outside their organization. A service might formally promise both timely and complete delivery while rewarding only speed. Its prior commitments, incentives and responses to earlier conflicts help distinguish a standing aim from the pressure of one approaching deadline.

## 5.3 Observation — selective contact with Reality

Observation obtains signals, measurements, testimony or other evidence. The choice of what to inspect limits what later reasoning can establish. An observer may check that a file arrived without inspecting its contents. A subsequent record of receipt can be perfectly accurate while revealing nothing about a missing measurement. The gap arose when the service chose what to inspect.

## 5.4 Representation — structured externalization

Representation puts observed or intended states into a form that others can store, inspect, communicate or transform. A conversion that encodes an unknown quantity as zero can erase a distinction that no amount of downstream analysis will restore from that field alone. Rowley (2007) discusses disagreements about transformations among data, information and knowledge. PD-KST treats the encoding choice as a separately examinable responsibility.

## 5.5 Meaning — contextual interpretation

Meaning connects a representation with the circumstances and purposes that make it significant. For one team, a blank field means an item is optional. For another, it means a required measurement is missing. Situation awareness and organizational sensemaking provide related accounts of interpretation (Endsley, 1995; Weick et al., 2005). The definition in force on the receiving shift determines how the blank bears on its decision.

## 5.6 Knowledge — warranted understanding for use

Knowledge is an understanding sufficiently grounded to support reasoning or action for the purpose at hand. Its warrant can be provisional and distributed across people, routines and documents. Accounts of knowledge creation and organizational memory examine how organizations develop, retain and retrieve what people know (Nonaka, 1994; Nonaka & Takeuchi, 1995, ch. 3; Walsh & Ungson, 1991). A plausible interpretation of the warning gains weight when the alert history independently identifies the run.

## 5.7 Intent — the change sought here

Intent specifies the change the system seeks under present conditions. Timely reporting is a standing purpose. Reducing unnecessary reruns this month is a local intent. The team could still automate a check, change the warning display or provide a way to escalate an exception. Pursuing an assigned goal alone leaves open whether a tool can adopt that goal in its own right.

## 5.8 Reason — inference and evaluation

Reason compares possible courses in light of knowledge, intent, constraints and risk. It includes diagnosis and the use of expertise under practical constraints (Simon, 1955; Klein, 1998). A team can establish that a proposed alert would arrive too late without having selected any alternative. A good explanation of a delay supplies grounds for a choice while leaving the choice itself open.

## 5.9 Decision — the course selected

Decision selects a course, including deliberate deferral, monitoring or escalation. A decision to change a rule fixes what the team has chosen. The identity of the person who may authorize the change and the person who will carry it out may still require investigation. A record can serve more than one of these purposes if the applicable policy gives it that force.

## 5.10 Action — intentional intervention

Action carries out a committed intervention intended to alter or maintain a state of affairs. An edit, a rollback or a deliberate check can each qualify. An unauthorized edit remains an action and raises a separate governance issue. A missing edit after an authorized decision points to a different problem. Evidence about what happened should survive either finding.

## 5.11 Result — immediate consequence

Result identifies what the intervention produced at the declared boundary. Editing the checker produces a configuration change. Running it later produces a check result. The edit may succeed even if the subsequent run fails. Here the accuracy of a record and the value of a change are separate judgments about the consequences of those actions.

## 5.12 Feedback — returned information

Feedback carries information about consequences, process behavior or relevant conditions back into possible use. A result can go unobserved, an observation can fail to reach the team and a delivered message can describe the wrong result. The more specific E11 claim requires a link to the particular result being discussed. A warning can influence a decision even when it misidentifies that result.

## 5.13 Learning — persistent revision

Learning is a lasting revision of knowledge, assumptions, models, rules or practice through interpreted experience. Huber (1991, p. 89) considers changes in what an entity might do. PD-KST adds an explicit persistence criterion. A group may retain a mistaken lesson or reasonably reject a proposed revision. Research on reflection, working practices and learning organizations gives reasons to examine what people do after an apparent agreement (Schön, 1983; Brown & Duguid, 1991; Senge, 1990; Wenger, 1998). The period and the test of retention depend on how often the work recurs.

## 5.14 Capability — durable capacity

Capability is the ability to perform purposeful work reliably under specified conditions. Teece et al. (1997, pp. 516, 518) examine how firms reconfigure competencies as circumstances change. This role also covers the ability to repeat an established task under stable conditions. A team may retain a rule while lacking the tool, access or skill to use it. Conversely, purchasing a working checker may improve capacity without demonstrating a new local lesson.

To establish a loss, first show that the same unit could do the work reliably under comparable demands. Then establish what it can still do, including through other authorized routes. If the incoming shift had no authorized route from the outset, the gap dates from implementation. Where earlier performance is unknown, we cannot tell when the gap arose. A single departure from the rule could also reflect a deliberate choice or an authorized exception.

## 5.15 System — integration and continuity

System denotes the work of coordinating functions over time. Distributed cognition and systems safety draw attention to interactions among people and artifacts (Hutchins, 1995; Leveson, 2012). One team might verify completeness for one delivery while another verifies timeliness for a different delivery. Both checks can pass without establishing that any one report met both commitments. Coordination keeps the checks attached to the same job and assigns responsibility when staff change. If relations among providers preserve these distinctions at lower cost, the case for a separate System role weakens [S13].

# 6. Functional dependencies and governance

## 6.1 What a dependency asserts

A dependency says what one function supplies, constrains or makes possible for another. These relationships differ in kind. An actual deadline constrains the aims a service can pursue. An action can produce a result. A revision may support a new capability, provided the team has the means to use it. Reading every arrow as a sufficient cause would give the wrong answer in all three examples.

| Dependency | Contribution to the account | Limits of the claim |
|---|---|---|
| E01: Reality → Purpose | Actual conditions limit and enable the aims a system can pursue. | Actual conditions can support more than one legitimate purpose. |
| E02: Purpose → Observation | Purpose supplies relevance and selection criteria. | A purpose can guide attention even when the observation was unplanned. |
| E03–E05: Observation → Representation → Meaning → Knowledge | Acquired content is structured, interpreted and assessed for warranted use. | A representation may draw on earlier records. An interpretation may be wrong. Prior knowledge can be reused. |
| E06: Knowledge → Intent | Usable understanding informs the local change being pursued. | The same knowledge can support different aims. It does not guarantee a sound choice of aim. |
| E07–E08: Intent → Reason → Decision | Intended change frames evaluation and commitment among alternatives. | One person can perform all three functions, which may overlap in time. |
| E09–E10: Decision → Action → Result | Match the intervention to the chosen course and trace its effect. Check any required authorization separately. | A decision alone establishes neither authority nor execution. Actions can have unintended effects. |
| E11: Result → Feedback | Selected information about a result is returned as feedback. | A result is distinct from its record and from the feedback it prompts. |
| E12: Feedback → Learning | Returned information supplies evidence for persistent revision. | Receipt of feedback alone does not establish that a revision occurred. |
| E13: Learning → Capability | A retained revision may change what the team can reliably do. | Recall alone does not establish capability. A team may gain a capability by securing outside help. |
| E14–E15: Capability → System → Reality | Capacity is sustained within an organized whole operating in consequential conditions. | A system may learn while retaining its identity. External events also shape what happens next. |

The table groups adjacent links for readability. E13, for instance, identifies a possible contribution. A revised rule and an access arrangement identify a means of putting it into practice. A successful check establishes use on one occasion. Evidence of durable capacity requires repeated opportunities under specified conditions. Several teams may realize these functions concurrently or return to an earlier one.

## 6.2 Following a claim through a graph

A reviewer tracing a claim identifies the unit, period, version and content of the finding. One document can carry several findings. Even one numbered clause can assign several duties. Follow the duty that changed for the stated reason. When identifiers change, compare the wording, scope and revision history, including any translation. A shared number or a nearby timestamp is a lead. If the records cannot distinguish the duties, leave the match open.

A graph of roles and a graph of recorded occurrences answer different questions. One functional dependency can have many instances. Two occurrences can instantiate the same role without being interchangeable. An investigator can follow records in either direction and revisit earlier observations. To compare the cost of starting at opposite ends, the claim and both endpoints must remain fixed.

The edge registry [S14] also records five proposed returns. Feedback can prompt Observation, Learning can revise Representation, Capability can change Observation, Knowledge can revise Purpose and Result can change Intent. These remain candidates R01–R05. The contextual relationship C01 in that registry situates Reality within Shared Reality. It has a different status from both the fifteen dependencies and the five candidate returns. Reachability alone cannot tell an investigator which path carried a particular change.

## 6.3 Who may do what?

**Agency** concerns which actor can adopt or steward a purpose and act on it. **Authority** concerns permission to decide and execute. **Accountability** locates answerability for a commitment, action, consequence or remedy. **Governance** establishes and enforces the applicable constraints. These conditions can affect every role [S1, S14].

A coordinator may approve a proposal in one organization and merely check the identity of the authorized person in another. The relevant policy is the one in force at the time. A signature can record both the choice and the authority to proceed, but only when that policy gives it both functions. The record of a choice alone cannot justify an intervention.

Organization theory and resilience engineering provide broader contexts for examining coordination and adaptation (March & Simon, 1958; Hollnagel et al., 2006). A safety analysis already examines these distinctions in important ways. Leveson (2012, pp. 80–81) separates inadequate control, execution failures and inadequate feedback. The STPA Handbook distinguishes controller behavior and feedback from problems along the control path (Leveson & Thomas, 2018, Figs. 2.18–2.19, pp. 44, 48–49). The reporting case asks what further evidence is needed to follow an intervention into later practice.

# 7. From a finding to a lasting change

## 7.1 Which finding prompted this amendment?

In §1 the warning came from yesterday’s run. Its appearance on the dashboard this morning is a separate event, A. The review team recorded a finding about A, labeled a below. The display omitted the identifier of the run that produced the warning. Suppose the same meeting also considered a finding b about a separate issue. Which finding gave the team a reason to change clause P?

Fix event A and the version of P adopted at the review meeting. Let X contain the findings shown to describe A and Y the findings shown to have informed that amendment to P. A finding in both sets is a **common witness**. Assume that each history gives both sets in full.

| History | Findings about A | Reasons for changing P | What follows |
|---|---|---|---|
| I | a | a | Finding a supports this route. |
| II | a | b | Finding a was not a reason for amending P. |

Each set contains a finding in both histories. Only the first history has a finding in common. This is ordinary composition of relations. An event graph or a linked incident record can implement the check (Esser & Fahland, 2021). If one entry compares two runs, the reviewer still needs to know which part of the comparison the decision relied on.

In history I, suppose finding b concerns a gap in maintenance responsibility. The dated rationale links a to verification clause P and b to clause Q, which requires the service to designate a dashboard owner. It records no other links. Citing the review as a whole would leave both links open (Bowers et al., 2018). Even a documented reason leaves open whether the team would have adopted P without that finding.

> a · Missing run identifier → P · Verify run and snapshot (unused)   /   b · Maintenance gap → Q · Assign responsibility (owner appointed)

Suppose both clauses apply to a later job. A complete record shows that the service appointed a dashboard owner under Q at the start of the job. The operator ordered a rerun before anyone, including any authorized colleague, had verified the run and snapshot. The service applied Q alone. Finding a informed only P, so no path connects a to the duty performed on this job.

Now combine both duties in paragraph 4 of the procedure. Suppose the only surviving log entry says that staff performed a duty under paragraph 4. That entry fits two histories equally well. Staff might have verified the warning without appointing an owner, or appointed an owner without verifying the warning. Only verification would carry finding a into practice. Without evidence of which duty staff performed, the answer is unresolved. Closing the case on that evidence alone would be premature.

## 7.2 What survives a change of shift?

The follow-up in §7.1 is hypothetical. In §1 the operator explained the rule and was denied direct access. Whether anyone else checked the warning remains open. The plant study by Epple et al. (1991) raises a further question. How does the work change when responsibility passes to another shift?

In COM-B, individual capability and external opportunity are distinct (Michie et al., 2011). For a service, the distribution of opportunity among its staff matters. A colleague with authority and access may preserve the service’s ability to check a warning. A restriction that affects every available route would have different consequences.

Date the revision and its transfer to the recipient. Assess recall separately from job performance. To assess capability, examine repeated eligible jobs under specified conditions. For a claim of loss, compare periods before and after the restriction and document which routes worked in time (Damschroder et al., 2022; Argote, 2024; Lane et al., 2026).

We expect a larger increase in error risk under restricted access on tasks that require the resource than on tasks that can proceed without it. A similar gap in both would favor general disruption at handover. A comparable gap on an established routine using the same resource would favor ordinary resource dependence. H4 makes no prediction about this last comparison.

Restoring access should narrow the gap. A comparison around restoration with matched periods for teams with stable access would test this additional prediction. Task mix within each hour matters, even when total workload and total hours stay fixed.

## 7.3 Why explicit questions might help a reviewer

A warning attracts attention to the visible error. An investigator with limited time may open the report first and never ask for the warning’s run identifier. Asking which result supplied the feedback could change the first request. That request can change the eventual decision if the reviewer would otherwise pursue a plausible but incorrect history.

A handoff can make evidence harder to recognize, but two teams can share an unambiguous register. One team can reuse a local identifier for different runs. The advantage of explicit questions over matched instructions that omit them should rise with search difficulty, even within a team, and shrink when all evidence is visible.

The prediction need not be confined to reports. Consider a laboratory investigating two sample batches tested on the same instrument. A technician documents a calibration change after one failed test. A quality officer checking the other batch finds both a failed test and a corrected instrument. To attribute the correction to the batch under review, the officer needs the sample identifiers and the maintenance decision. To predict whether a second laboratory can apply the change, the officer needs the calibration procedure and access to a compatible reference standard. If one record already binds the test to the work order and documents the required standard, extra questions may add little. This is a proposed transfer test, with no observed outcomes.

A general reminder could work equally well. A question naming a repair could even supply the answer (Kämmer et al., 2021). A preliminary check would withhold decisive facts and pair identical openings with different warranted actions to detect revealing cues. Evaluation would include time and errors as well as requests (Buçinca et al., 2021; Al-Khafaji et al., 2022).

# 8. Choosing a remedy in the reporting service

## 8.1 What evidence would change the diagnosis?

On the first morning the engineer had to decide whether to send the report. The later investigation concerns the service’s ability to sustain the safeguard it adopted. The service includes the coordinator, the engineer, shift operators and the automated checker. Suppliers lie outside the boundary.

The customer receives a report. The operator sees a warning that may concern a different job. The warning can influence a decision without supplying Feedback about the current run (E11). An investigator can also misattribute a warning when reconstructing the incident. The display at the time and the history recovered afterwards provide different evidence.

The second operator ordered a rerun. Whether the job ran and what it cost remain open. The first row below extends the evidence in §1. The other rows describe alternative cases in which the same order calls for a different response.

| Possible explanation | Evidence that distinguishes it | First response |
|---|---|---|
| The operator knew P but had no authorized way to check. | The earlier explanation, access log and availability of other routes. | Provide a route and verify that the check can be completed. |
| The handover supplied only the older instruction. | The version delivered, evidence of receipt and what the operator understood. | Correct the handover and check understanding. |
| An exception allowed a colleague to perform the check. | The terms in force and evidence that the colleague verified both identifiers in time. | Establish whether the delegated check satisfied P. |

If no authorized route worked in time, did one work previously? Restore a lost route or provide one for the first time. Check whether the operator could wait. Appointing an owner under Q gives no one permission to bypass P. A deliberate breach raises a governance question (§6.3). An obsolete instruction and a blocked account could coexist, leaving either repair alone insufficient.

## 8.2 How far can a short record take us?

For the immediate decision, two entries may suffice. The first identifies the report version due for release, its run and its input snapshot. It records which required inputs appear in the report, checked against the independent list in force at the time. The second identifies the warning, when it appeared and which run and snapshot produced it. A mismatch on either identifier rules out an exact match. If one identifier agrees and the other is missing, the match remains open.

If the warning came from a different run, inspect the display feed. If the run matches but the snapshots differ, check which version the alert system evaluated. Several runs can share a snapshot, and one run can use several snapshots. If both identifiers match and the report is complete, investigate the alert rule and the conditions when it fired. If a required input is missing from the report despite a green display, repair the report and investigate the signal.

Both a short record and CEF support this conditional rule. A dated change history and repeated checks under working conditions let either reviewer investigate retention and use. A specialist could extend the RCA² table in §2.4 in much the same way. The effort of adding and maintaining the links belongs in the comparison.

Starting with a warning and looking back to its source tests a different claim from following its influence forward. A comparison of search directions has to hold the claim and both endpoints fixed. Either reviewer may stop when a decisive mismatch rules out a route. Documenting a positive trace may require every link. The open question is which aid helps a reviewer seek decisive evidence in an unfamiliar case.

# 9. Predictions and grounds for revision

## 9.1 Six candidate hypotheses

These hypotheses predict associations. A causal interpretation would require a design that addresses competing explanations. Eligibility, predictors, sources, observation windows and thresholds must be set before the relevant outcomes are known. A failed attempt remains part of the selected population.

1. **H1. Interpretation.** For matched specifications, disagreement between independent readers before action predicts more contextual errors in the first eligible decision within 30 days. Agreement can also be wrong. A separate standard is needed. Input ambiguity, confirmed nondecisions and incomplete follow-up are recorded separately.
2. **H2. Handover.** Changes authorized with neither an assigned implementer nor an acknowledged handover should miss the original deadline more often than changes with both. Compare work of similar difficulty, authority and resources. Work never started is unfinished. Partial and unknown arrangements remain separate.
3. **H3. Recurrence.** Given comparable feedback and a feasible response, the same failure should recur more often per later opportunity when a warranted revision is absent than when an appropriate change has persisted to the start of follow-up. Justified nonrevision is a separate outcome.
4. **H4. Access.** Among teams retaining the change, error risk per eligible opportunity should rise under restricted access on tasks that require the resource. The increase should exceed the corresponding difference on independent tasks.
5. **H5. Alignment.** Where capacity is established, we predict that the proportion of eligible deliveries that beat a prespecified time but miss the completeness target will be higher under speed-only incentives than under balanced incentives. In each group, also report the total number of eligible orders and the proportion left undelivered.
6. **H6. Integration.** Within a fixed boundary, fragmented responsibility should predict more episodes in which local gains coincide with worse overall performance. Record ownership and interfaces before assessing outcomes. Give a rival using relations alone the same information.

H3 aligns eligibility, classification and the start of follow-up (Hernán et al., 2016). Only evidence available at that date determines status. An early flag counts once per change. Two exports may describe one later job. No opportunity to act and missing follow-up remain distinct.

For H4, D is the risk under restricted access minus the risk under open access on dependent tasks. I is the same difference on independent tasks. Both D and D − I must exceed their respective prespecified margins. Classify task dependence and access before work begins. Record which authorized alternatives can supply the information in time. Assess retention, handover and outcomes separately.

A safe stop counts as an eligible opportunity without an erroneous act. A precise finding of unchanged risk would count against H4 even if delays were costly. Missing observations can leave the question open. Report completions, stops, recovery and cost alongside errors. Even if both margins are met, the same pattern could arise where a shift never had access. Inferring a loss of capability requires evidence of earlier reliable performance (§5.14).

For H5, count each eligible delivery once. For H6, count each eligible episode within the defined system once. Use the date of occurrence in both analyses. Report each component and their joint distribution. Both individual rates can fall while their overlap grows. Restricting the comparison to faster deliveries or to local improvements can reverse it. Missing follow-up leaves the outcome open.

## 9.2 Does rechecking correspondence change a decision?

Study D concerns a specific instruction given to an investigator. Both groups receive the same opening, “Identify the clause prompted by the specified finding. Check which clause the receiving team tested at follow-up.” One group then reads “Recheck the evidence for both answers” (S2). The other reads “Recheck the correspondence between both answers” (L2).

The proposed comparison pairs readers by experience and randomizes the case and the final instruction. Each reader makes one first decision. Facts, request budgets, menu presentation, timing and correction rights are matched. A separate condition gives full access. A difference under request-only access would concern the last sentence. Testing the value of the two shared questions or the entire map requires different comparisons.

A sound action and its evidential support receive separate scores. Evidence must arrive within 300 seconds of opening and before commitment. A delay in delivery can change a score and compromise attribution to the wording. Related checks appear in fact verification (Thorne et al., 2018) and evidence removal experiments (Atanasova et al., 2022). Where every admissible rule requires retesting, the decision to retest may be justified even if the governing rule remains unknown.

Accuracy alone can conceal a change in harm. In a constructed example each group faces 384 cases requiring retesting and 384 requiring closure. False closures rise from 24 to 72 while unnecessary retests fall from 120 to 72. Accuracy stays at 81.25%. Each error therefore needs its own denominator and harm limit. Time, wrong targets, unwarranted deferrals and unsafe additions also matter.

Mäder and Egyed (2015) timed tasks with and without trace links and scored proposed solutions. Here an aid must also justify the effort of preparing and maintaining it. Appendix D identifies the schedule, matching and safety checks that govern the proposed comparisons.

# 10. Evidence, limits and research agenda

## 10.1 What the internal analyses establish

The engineering reports helped us choose the roles. We then asked what an investigator could find with different indexes, what two checks could miss and which errors a score could detect. The comparisons use familiar cases or constructed records. None measures performance by independent users.

### Where the distinctions came from

The founding collection contains 65 engineering reports and one research plan, DR-031 [S9, S10]. The retrospective coding helps locate examples. Its two lists of tags answer different questions. For instance, DR-001 lists the relation from Reason to Decision but omits Reason from its selected roles. Across 390 relation selections, only 159 have both endpoints in the same report’s role list. Treating the lists as complete graphs would manufacture gaps in the systems described. The reconstruction also leaves the exact order of discovery open.

A separate interpretive mapping of eighteen framework families [S7, §§1–5] drew attention to different parts of the reporting problem. Decision frameworks help explain why a team chose a rerun. Learning frameworks ask what changed after the team saw its effects. A reviewer can combine both.

Of 816 triples of framework families, 31 covered all fifteen functions under strong matches alone. Every one included Double-Loop Learning, the only row rated strong for Learning. Including partial matches (P and PS, excluding WP) raised coverage to 651 triples. Six families then covered all roles individually. These results depend on the coding. A list of functions says little about whether anyone used them together or carried a finding across a handover.

### Why retain fifteen roles?

The internal audit considered removing each of the fifteen roles. In each case it identified a distinction that would disappear or a responsibility another role would have to absorb [S3, S8]. Removing Learning, for example, leaves the analyst to explain within Feedback how a received warning differs from a lasting revision. Combining Learning and Capability can then conceal the team that kept the rule but lost access to the checker.

The audit examined nineteen of the 105 possible pairs, including the fifteen consecutive pairs around the cycle. It retained each distinction and recommended adding none of the twenty proposed roles. For example, it treated governance as a constraint spanning several functions. Among five simpler accounts, the four headings Purpose, Knowledge, Action and Feedback summarized the broad concerns but left the analyst to specify how to tell retention from use [S8, §§5–7, 16]. A wider reading identified 31 pairs in selected passages, including two using the historical Shared Reality label [S16]. Those textual contrasts have a different scope from the nineteen merger assessments.

We therefore retain the fifteen roles as distinct functions in this architecture. The audit cannot establish a minimum across possible architectures. A shorter record can preserve a distinction through a field or a relation. The test for an investigator is whether its loss changes the warranted remedy.

### What depends on the boundary?

The 23 historical boundary reports cover 21 topics. Across the eighteen labels of an earlier synthesis, sixteen agreed with every corresponding report. Mechanical Engineering had one agreement and one disagreement. Business differed from the synthesis [S5, S6]. The reason for the Business discrepancy remains unresolved.

The two Mechanical Engineering reports agreed on the first fourteen historical role ratings. Report 01-A treated professional practice as an integrated whole and rated System strong. Report 01-B questioned unity across the discipline and rated System partial. A project may coordinate several providers even where the discipline has no comparable arrangement. The choice of unit changes the claim. These are comparisons of texts. The first historical position was Shared Reality. The ratings cannot establish current conformance, independent agreement or failure rates.

### When does the index help?

An investigator with time to read four cards needs to know how often those four will suffice. A colleague who can keep reading may care more about the total effort. We used two questions in each of eighteen familiar development cases. Each question had two wordings and two targets among eight cards. We took the later target’s position under each wording and used the larger value as the reading depth.

With the base ranking, the fifteen-role index (CEF15) required 139 positions across 36 questions, a mean of 3.86. The four-heading index (PKAF4) required 152, a mean of 4.22. A four-card budget covered both targets under both wordings on 25 questions for CEF15, 24 for PKAF4 and 14 for text overlap alone. At six cards CEF15 led PKAF4 by 32 to 30.

Giving less weight to common sequences changes the result. CEF15 led 24 to 23 at four cards but trailed 30 to 31 at six. Its total depth was still lower, 142 against 154. Charging at most six positions per question gives 133 for CEF15 and 144 for PKAF4.

The extra hit for PKAF4 cost eleven positions. If each position costs one unit and all else is equal, PKAF4 is preferable when a miss costs more than eleven units. At eleven the two tie. We measured positions. Actual time and decision quality remain unknown. Appendix D examines how cases, labels, order and budget affect the result.

### What two local checks can miss

A reviewer may find a reason for changing a rule and evidence that staff followed part of it. Did they follow the part that changed for that reason? To trace finding a in §7.1, start with a alone. To ask whether any finding about the incident reached practice, start with all such findings.

With two findings and two clauses, there are three nonempty sets of relevant findings, fifteen nonempty relations linking findings to clauses and three nonempty sets of clauses used. Of 135 combinations, 103 pass both local checks. A relevant finding informed some clause, and a clause with a documented reason was used. In eight of those 103 the two checks have no link in common. The other 95 have at least one path. Appendix D shows how misreading the labels can preserve that total while changing individual answers. Field frequencies are unknown.

### What the diagnostic score can detect

In a separate exercise, a finding and an unambiguous mapping identify one of two authorized targets, T0 or T1. A register may name the wrong target. A later job may use the wrong one. If both name T0 when T1 is required, their agreement conceals two faults. Each mismatch calls for repair. These artificial alternatives are unrelated to the two duties P and Q in §7.1.

Each quartet crosses a change in the authorized mapping with a change in display color. The mapping changes the warranted action. The color does not. Two programmed rules each score 64/128. The rule that ignores the mapping change solves none of the 64 changed-link pairs and 32 of 64 color pairs. The color-sensitive rule solves 32 of the changed-link pairs and none of the color pairs. A pair receives credit only when both answers are correct.

**Table 1. Decisions computed from the same complete records.** Each input appears in two card orders. The rules receive the same fields in either order. The last column covers the subset with both faults.

| Rule with complete evidence | All variants | Both faults |
|---|---:|---:|
| Omit the second repair if both are required | 96/128 (75%) | 0/32 (0%) |
| Direct lookup on the common record | 128/128 (100%) | 32/32 (100%) |
| Join matching links on the same record | 128/128 (100%) | 32/32 (100%) |

Sixteen artificial families yield 32 quartets and 128 variants of 64 distinct full inputs. In eight families the recorded and used targets agree. Both can therefore be wrong together. These families account for all 32 double faults. In the other eight, exactly one target is wrong. The first rule completes 16 of 32 quartets. Counting each full input once gives 48/64 correct decisions overall and 0/16 with both faults.

The first rule starts with the correct answer and deliberately drops one repair when two are needed. Its overall score follows from the equal size of the four fault cells. The other rules receive the same two lists of links. One looks up the revision for the finding and then the target for that revision. The other searches the lists for matching entries. The one-to-one mappings give both rules the same answer. We did not compare the cost of assembling different records or test people, AI systems or deployed methods.

A separate nine-fact task imposed the same return path on all four project scripts. With six requests each reached the same ceiling of 256 complete diagnoses among 512 equally weighted files. Appendix D separates knowing that a path exists from knowing which clause warrants action.

## 10.2 What would change the account?

The project that developed the theory also selected examples and conducted the internal analyses. Some sources share cases or judgments. The original observation and coding history is incomplete. The literature comparison is selective. A simpler integrated alternative may explain the same failures. Appendix D identifies which calculations readers can check and where the evidence ends.

Repeated disagreement between independent reviewers could indicate ambiguous definitions. Persistent failure on eligible cases withheld from development would narrow the proposed scope. A negative control that fits as well as the intended cases would call the boundary criteria into question. If a smaller account preserves the explanations and decisions across diverse tests at lower cost, the case for retaining the full architecture weakens. Conversely, recurrent failures that require an additional function would challenge the present inventory. For example, if relations among providers preserve every prediction about coordination at lower cost, the need for a separate System role in that explanation would weaken even if coordination remained essential.

## 10.3 What independent studies could resolve

The five proposed studies [S12] examine different claims. The [protocol guide](../evidence/programme-11029.md) gives the checks that make each comparison interpretable. An independent team would set the case population, exclusions, assignment procedure, minimum useful benefit, harm limits and cost criteria before seeing outcomes. Choosing cases for their fit to CEF would compromise the test.

1. **Study A. Do reviewers agree?** Independent reviewers would judge functions and links in a bounded system. They could agree on each link while relying on different findings. Joint support within the same unit and for the same clause must therefore be assessed separately.
2. **Study B. Does the account travel?** A separate custodian would trace the origins of new cases, translations and shared sources. Cases descended from a development example stay together and outside the untouched set.
3. **Study C. Which distinction changes the remedy?** Cases cleared in Study B would support matched versions with a role or link replaced while the facts are preserved. Independent judges would compare the decisions and their grounds without rewarding the use of particular terms.
4. **Study D. Does the closing instruction matter?** The comparison in §9.2 varies the final sentence. Search, safe action, evidential support and effort are separate outcomes.
5. **Study E. Can the account predict later work?** Forecasters would receive the same evidence and record predictions for H1–H6 before the outcome. Checking identities across roles includes both H1 readers. The analysis would preserve missing forecasts, pending outcomes and jobs without an opportunity to act as distinct states.

### Does adding CEF improve an existing practice?

A separate four-arm comparison asks whether a working combination of specialist tools helps reviewers more when supplemented by CEF. The arm letters below are local to this proposed study.

| Arm | Aid | What is held or changed |
|---|---|---|
| A | One specialist tool | Preserve its usual use. |
| B | Existing combination | Verify prior joint use. |
| C | CEF aid | Let reviewers choose relevant links. |
| D | B’s tools with CEF | Retain B’s own map if present and add C’s map. |

The primary comparison is D against B without an added research reminder. It includes the prompts on the CEF map. Replacing an existing map would remove part of B while adding C. Where the original combination cannot be preserved, this comparison cannot isolate the addition. Without an established B, C against A would require separate registration.

### Which worksheet helps?

A further study would add either a compact record or a CEF map to the same B tools on fresh case families. The two worksheets share opening instructions, space and optional navigation. One repeats three links from a finding to a later job five times. The other presents fifteen different functional relationships. The cues, repetition and level of abstraction vary along with the layout. An observed difference would concern the worksheets as delivered. To isolate layout alone, both would have to present the same cues equally often.

In matched quartets, different readers would receive variants that differ in a decisive link, an irrelevant detail or both. The principal outcome is the proportion of quartets with four justified decisions, weighting families equally. A settled wrong decision rules out a successful quartet even if its supporting evidence remains disputed. Separate scores describe sensitivity to changed links and stability under irrelevant changes. Repeated states are allowed. Insufficient evidence requires a separate test of justified deferral.

A comparison must also report premature closure, joint faults and work required to prepare, maintain and use the aids. An interaction between two fault indicators can arise from requiring two independently correct checks for one point (Appendix D). Equivalence requires prespecified bounds and adequate power.

A separate follow-up concerns the first eligible job actually undertaken for a given revision. A schedule or log entry alone cannot establish execution. An unattempted job, no opportunity and an unknown outcome have different meanings. A later success cannot replace a missing first outcome. A job that would also have succeeded under the old practice provides little evidence of the value of the change.

# 11. Conclusion

On the first morning, the engineer checked the report against the list and traced the warning to yesterday’s run. The service delivered on time. A month later, an operator on another shift knew which check to make, but the system denied her request for the record.

PD-KST starts with the service’s commitment to deliver complete reports on time. That commitment determines which evidence matters. Acting on the evidence can change a procedure. Whether the change survives a handover depends in part on how the service distributes responsibility, access and the authority to act.

Appointing a dashboard owner does not establish that anyone verified the warning, even if both duties share a paragraph number. To follow the warning into practice, the investigator must identify which duty the finding prompted and whether anyone carried it out. To claim that the service lost the capacity to verify warnings, the investigator also needs evidence that the service once did so reliably. The error pattern predicted under restricted access could arise from ordinary resource dependence.

Direct lookup and a search for matching links gave the same decisions on our complete artificial records. In the reporting service, one question could change the remedy. Could an authorized colleague have checked the warning in time? The value of the wider CEF map depends on whether it helps investigators find and use evidence of that kind at an acceptable cost.

# Author and development disclosures

**Author:** Muharrem AYICI  
**Affiliation:** Independent Researcher  
**Correspondence:** muharremayici@gmail.com

## Human contribution and AI-assisted development

Muharrem AYICI originated the core ideas, framed the research question and directed the conceptual and architectural work. He used ChatGPT (OpenAI) as his primary research and drafting tool. ChatGPT carried out much of the literature search and synthesis, proposed conceptual distinctions and architectural alternatives, drafted and revised the manuscript, and contributed to formalization, code, diagrams and internal consistency checks. Comments from DeepSeek on v1.8.1 informed v1.8.2. ChatGPT also compared the author-supplied DeepSeek reports with the historical synthesis. Earlier judgments were available throughout.

For v1.10.29 ChatGPT revised the discussion of handover, capability and the identity of duties. It edited the abstract and results, tested how record labels affect the worked example and checked the reader files. The [development disclosures](../DISCLOSURES.md) describe the revision history and limits of these checks.

The author is responsible for the claims. The surviving records do not reliably attribute every individual idea to a person or a model. Records of model versions, settings and source checks are incomplete. These AI-assisted reviews do not constitute independent peer review or establish that the author personally verified every source and calculation.

## Funding

This work was self-funded by the author. No external sponsor or grant funding was received for this work.

## Related product interest and chronology

Nexora SAGE is the author’s own software project. Development began before PD-KST. As of 26 December 2026, the author has received no income from the project. He may commercialize it in the future and therefore has a potential financial interest. He reports no other financial interests relevant to this work. Early engineering reports on software tools may have influenced the examples and terminology. The paper draws no validation claim from product tests.

The retrospective engineering examples in the methods supplement come from UNOS, another software project developed by the author. Selection and analysis took place with knowledge of the outcomes. This shared development history limits the independence of the evidence [S15].

## Materials and sharing status

The author reports no known institutional or third-party restrictions on the jointly developed manuscript and diagrams. This reflects the author’s present knowledge. The reader package includes the paper, its source, figures, selected calculations and a preserved copy of the preceding reader archive, with a guide to its source material. Private coordinator files, conversations and other project records remain outside this selection. The examples and their derivatives are excluded from future independent tests.

# References

Al-Khafaji, J., Townsend, R. F., Townsend, W., Chopra, V., & Gupta, A. (2022). Checklists to reduce diagnostic error: A systematic review of the literature using a human factors framework. *BMJ Open, 12*(4), e058219. https://doi.org/10.1136/bmjopen-2021-058219

Argote, L. (2024). Knowledge transfer within organizations: Mechanisms, motivation, and consideration. *Annual Review of Psychology, 75*, 405–431. https://doi.org/10.1146/annurev-psych-022123-105424

Argyris, C. (1977, September). Double loop learning in organizations. *Harvard Business Review*. https://hbr.org/1977/09/double-loop-learning-in-organizations

Atanasova, P., Simonsen, J. G., Lioma, C., & Augenstein, I. (2022). Fact checking with insufficient evidence. *Transactions of the Association for Computational Linguistics, 10*, 746–763. https://doi.org/10.1162/tacl_a_00486

Berti, A., & van der Aalst, W. M. P. (2023). OC-PM: Analyzing object-centric event logs and process models. *International Journal on Software Tools for Technology Transfer, 25*, 1–17. https://doi.org/10.1007/s10009-022-00668-w

Bowers, S., McPhillips, T., & Ludäscher, B. (2018). Validation and inference of schema-level workflow data-dependency annotations. In *Provenance and annotation of data and processes* (pp. 128–141). Springer. https://doi.org/10.1007/978-3-319-98379-0_10

Boyd, J. R. (2018). *A discourse on winning and losing* (G. T. Hammond, Ed.). Air University Press. https://www.airuniversity.af.edu/AUPress/Display/Article/1528758/a-discourse-on-winning-and-losing/

Brown, J. S., & Duguid, P. (1991). Organizational learning and communities-of-practice: Toward a unified view of working, learning, and innovation. *Organization Science, 2*(1), 40–57. https://doi.org/10.1287/orsc.2.1.40

Buçinca, Z., Malaya, M. B., & Gajos, K. Z. (2021). To trust or to think: Cognitive forcing functions can reduce overreliance on AI in AI-assisted decision-making. *Proceedings of the ACM on Human-Computer Interaction, 5*(CSCW1), Article 188. https://doi.org/10.1145/3449287

Carroll, C., Patterson, M., Wood, S., Booth, A., Rick, J., & Balain, S. (2007). A conceptual framework for implementation fidelity. *Implementation Science, 2*, 40. https://doi.org/10.1186/1748-5908-2-40

Cedergren, A. (2013). Implementing recommendations from accident investigations: A case study of inter-organisational challenges. *Accident Analysis & Prevention, 53*, 133–141. https://doi.org/10.1016/j.aap.2013.01.010

Checkland, P., & Poulter, J. (2010). Soft systems methodology. In M. Reynolds & S. Holwell (Eds.), *Systems approaches to managing change: A practical guide* (pp. 191–242). Springer. https://doi.org/10.1007/978-1-84882-809-4_5

Choo, C. W. (1996). The knowing organization: How organizations use information to construct meaning, create knowledge and make decisions. *International Journal of Information Management, 16*(5), 329–340. https://doi.org/10.1016/0268-4012(96)00020-5

Collier, D. (2011). Understanding process tracing. *PS: Political Science & Politics, 44*(4), 823–830. https://doi.org/10.1017/S1049096511001429

Crossan, M. M., Lane, H. W., & White, R. E. (1999). An organizational learning framework: From intuition to institution. *Academy of Management Review, 24*(3), 522–537. https://doi.org/10.5465/amr.1999.2202135

Damschroder, L. J., Reardon, C. M., Opra Widerquist, M. A., & Lowery, J. (2022). Conceptualizing outcomes for use with the Consolidated Framework for Implementation Research (CFIR): The CFIR Outcomes Addendum. *Implementation Science, 17*, 7. https://doi.org/10.1186/s13012-021-01181-5

Drupsteen, L., Groeneweg, J., & Zwetsloot, G. I. J. M. (2013). Critical steps in learning from incidents: Using learning potential in the process from reporting an incident to accident prevention. *International Journal of Occupational Safety and Ergonomics, 19*(1), 63–77. https://doi.org/10.1080/10803548.2013.11076966

Endsley, M. R. (1995). Toward a theory of situation awareness in dynamic systems. *Human Factors, 37*(1), 32–64. https://doi.org/10.1518/001872095779049543

Epple, D., Argote, L., & Devadas, R. (1991). Organizational learning curves: A method for investigating intra-plant transfer of knowledge acquired through learning by doing. *Organization Science, 2*(1), 58–70. https://doi.org/10.1287/orsc.2.1.58

Esser, S., & Fahland, D. (2021). Multi-dimensional event data in graph databases. *Journal on Data Semantics, 10*, 109–141. https://doi.org/10.1007/s13740-021-00122-1

Evenseth, L. L., Sydnes, M., & Gausdal, A. H. (2022). Building organizational resilience through organizational learning: A systematic review. *Frontiers in Communication, 7*, 837386. https://doi.org/10.3389/fcomm.2022.837386

Fahland, D., Montali, M., Lebherz, J., van der Aalst, W. M. P., van Asseldonk, M., Blank, P., Bosmans, L., Brenscheidt, M., di Ciccio, C., Delgado, A., Calegari, D., Peeperkorn, J., Verbeek, E., Vugs, L., & Wynn, M. T. (2024). *Towards a simple and extensible standard for object-centric event data (OCED): Core model, design space, and lessons learned* [Preprint]. arXiv. https://doi.org/10.48550/arXiv.2410.14495

Ford, J. K., Baldwin, T. T., & Prasad, J. (2018). Transfer of training: The known and the unknown. *Annual Review of Organizational Psychology and Organizational Behavior, 5*, 201–225. https://doi.org/10.1146/annurev-orgpsych-032117-104443

Ford, J. K., Quiñones, M. A., Sego, D. J., & Sorra, J. S. (1992). Factors affecting the opportunity to perform trained tasks on the job. *Personnel Psychology, 45*(3), 511–527. https://doi.org/10.1111/j.1744-6570.1992.tb00858.x

Gotel, O. C. Z., & Finkelstein, A. C. W. (1994). An analysis of the requirements traceability problem. In *Proceedings of the First International Conference on Requirements Engineering* (pp. 94–101). IEEE. https://doi.org/10.1109/ICRE.1994.292398

Graham, I. D., Logan, J., Harrison, M. B., Straus, S. E., Tetroe, J., Caswell, W., & Robinson, N. (2006). Lost in knowledge translation: Time for a map? *Journal of Continuing Education in the Health Professions, 26*(1), 13–24. https://doi.org/10.1002/chp.47

Guan, J., Zixuan, Y., Chan, A. P. C., Choi, T., & Yang, Y. (2024). Factors affecting learning from incidents: A cross-industry review. *Journal of Loss Prevention in the Process Industries, 89*, 105297. https://doi.org/10.1016/j.jlp.2024.105297

Haynes, A., Rychetnik, L., Finegood, D., Irving, M., Freebairn, L., & Hawe, P. (2020). Applying systems thinking to knowledge mobilisation in public health. *Health Research Policy and Systems, 18*, 134. https://doi.org/10.1186/s12961-020-00600-1

Hernán, M. A., Sauer, B. C., Hernández-Díaz, S., Platt, R., & Shrier, I. (2016). Specifying a target trial prevents immortal time bias and other self-inflicted injuries in observational analyses. *Journal of Clinical Epidemiology, 79*, 70–75. https://doi.org/10.1016/j.jclinepi.2016.04.014

Hollnagel, E., Woods, D. D., & Leveson, N. (Eds.). (2006). *Resilience engineering: Concepts and precepts*. Ashgate.

Huber, G. P. (1991). Organizational learning: The contributing processes and the literatures. *Organization Science, 2*(1), 88–115. https://doi.org/10.1287/orsc.2.1.88

Hutchins, E. (1995). *Cognition in the wild*. MIT Press. https://doi.org/10.7551/mitpress/1885.001.0001

Jaakkola, E. (2020). Designing conceptual articles: Four approaches. *AMS Review, 10*, 18–26. https://doi.org/10.1007/s13162-020-00161-0

Jackson, L. M. (2016). The influence of organisational culture on learning lessons: Implementing a lessons management life cycle. *Australian Journal of Emergency Management, 31*(1), 18–23. https://knowledge.aidr.org.au/media/1344/ajem-31-01.pdf#page=18

Jacobsson, A., Ek, Å., & Akselsson, R. (2012). Learning from incidents – A method for assessing the effectiveness of the learning cycle. *Journal of Loss Prevention in the Process Industries, 25*(3), 561–570. https://doi.org/10.1016/j.jlp.2011.12.013

Jet Propulsion Laboratory. (2012, November 19). *Closed-loop infusion of lessons learned into center procedures & training* (Lesson 6856). NASA Lessons Learned Information System. https://llis.nasa.gov/lesson/6856

Kämmer, J. E., Schauber, S. K., Hautz, S. C., Stroben, F., & Hautz, W. E. (2021). Differential diagnosis checklists reduce diagnostic error differentially: A randomised experiment. *Medical Education, 55*(10), 1172–1182. https://doi.org/10.1111/medu.14596

Kelly, T. P., & McDermid, J. A. (2001). A systematic approach to safety case maintenance. *Reliability Engineering & System Safety, 71*(3), 271–284. https://doi.org/10.1016/S0951-8320(00)00079-X

Kephart, J. O., & Chess, D. M. (2003). The vision of autonomic computing. *Computer, 36*(1), 41–50. https://doi.org/10.1109/MC.2003.1160055

Klein, G. (1998). *Sources of power: How people make decisions*. MIT Press.

Lane, C., McCrabb, S., Turon, H., Bialek, C., Couper, L., Wilczynska, M., Gray, S., Barnes, C., Fee, M., Kuchenmüller, T., Marques Romao, D. M., & Wolfenden, L. (2026). Learning health system for implementation, scale-up, and sustainment: A systematic review to consolidate guidance for improvement. *Implementation Science, 21*, 13. https://doi.org/10.1186/s13012-025-01482-z

Leveson, N. G. (2000). Intent specifications: An approach to building human-centered specifications. *IEEE Transactions on Software Engineering, 26*(1), 15–35. https://doi.org/10.1109/32.825764

Leveson, N. G. (2012). *Engineering a safer world: Systems thinking applied to safety*. MIT Press.

Leveson, N. G., & Thomas, J. P. (2018). *STPA handbook*. Massachusetts Institute of Technology. https://psas.mit.edu/get_file.php?name=STPA_handbook.pdf

Levitt, B., & March, J. G. (1988). Organizational learning. *Annual Review of Sociology, 14*, 319–338. https://doi.org/10.1146/annurev.so.14.080188.001535

Macrae, C. (2026). Thinking and organising in systems: Reframing the long problem of learning from incidents. *BMJ Quality & Safety, 35*, 435–439. https://doi.org/10.1136/bmjqs-2025-019407

Mäder, P., & Egyed, A. (2015). Do developers benefit from requirements traceability when evolving and maintaining a software system? *Empirical Software Engineering, 20*(2), 413–441. https://doi.org/10.1007/s10664-014-9314-z

Manoel, E., Nielsen, M. J., Salahshour, A., Sampath, K. V. L., & Sudarshanan, S. (2005). *Problem determination using self-managing autonomic technology* (SG24-6665-00). IBM Redbooks. https://www.redbooks.ibm.com/abstracts/sg246665.html

March, J. G., & Simon, H. A. (1958). *Organizations*. Wiley.

Michie, S., van Stralen, M. M., & West, R. (2011). The behaviour change wheel: A new method for characterising and designing behaviour change interventions. *Implementation Science, 6*, 42. https://doi.org/10.1186/1748-5908-6-42

Miller, C. J., Barnett, M. L., Baumann, A. A., Gutner, C. A., & Wiltsey-Stirman, S. (2021). The FRAME-IS: A framework for documenting modifications to implementation strategies in healthcare. *Implementation Science, 16*, Article 36. https://doi.org/10.1186/s13012-021-01105-3

Moreau, L., & Missier, P. (Eds.). (2013). *PROV-DM: The PROV data model*. W3C Recommendation, 30 April. https://www.w3.org/TR/2013/REC-prov-dm-20130430/

NASA. (2023, July 26). *6.2 Requirements management*. NASA Systems Engineering Handbook. https://www.nasa.gov/reference/6-2-requirements-management/

National Patient Safety Foundation. (2015). *RCA²: Improving root cause analyses and actions to prevent harm*. https://www.ihi.org/library/tools/rca2-improving-root-cause-analyses-and-actions-prevent-harm

NATO Joint Analysis and Lessons Learned Centre. (2022). *The NATO lessons learned handbook* (4th ed.). https://www.jallc.nato.int/application/files/3716/5521/6526/JALLC_LL_Handbook_4th_Edition.pdf

Nonaka, I. (1994). A dynamic theory of organizational knowledge creation. *Organization Science, 5*(1), 14–37. https://doi.org/10.1287/orsc.5.1.14

Nonaka, I., & Takeuchi, H. (1995). *The knowledge-creating company: How Japanese companies create the dynamics of innovation*. Oxford University Press. https://doi.org/10.1093/oso/9780195092691.001.0001

Pradhan, S. K., Jans, M., & Martin, N. (2025). Process mining starts here: On expertise, exchange, and the gaps between. *Process Science, 2*, 25. https://doi.org/10.1007/s44311-025-00032-6

Rowley, J. (2007). The wisdom hierarchy: Representations of the DIKW hierarchy. *Journal of Information Science, 33*(2), 163–180. https://doi.org/10.1177/0165551506070706

Schön, D. A. (1983). *The reflective practitioner: How professionals think in action*. Basic Books.

Senge, P. M. (1990). *The fifth discipline: The art and practice of the learning organization*. Doubleday/Currency.

Sibbald, M., Sherbino, J., Ilgen, J. S., Zwaan, L., Blissett, S., Monteiro, S., & Norman, G. (2019). Debiasing versus knowledge retrieval checklists to reduce diagnostic error in ECG interpretation. *Advances in Health Sciences Education, 24*(3), 427–440. https://doi.org/10.1007/s10459-019-09875-8

Simon, H. A. (1955). A behavioral model of rational choice. *The Quarterly Journal of Economics, 69*(1), 99–118. https://doi.org/10.2307/1884852

Simon, H. A. (1996). *The sciences of the artificial* (3rd ed.). MIT Press.

Stemn, E., Hassall, M. E., & Bofinger, C. (2020). Planning and implementing remedial measures from incident investigations: A study of the Ghanaian mining industry. *Safety Science, 127*, 104735. https://doi.org/10.1016/j.ssci.2020.104735

Teece, D. J., Pisano, G., & Shuen, A. (1997). Dynamic capabilities and strategic management. *Strategic Management Journal, 18*(7), 509–533. https://doi.org/10.1002/%28SICI%291097-0266%28199708%2918%3A7%3C509%3A%3AAID-SMJ882%3E3.0.CO%3B2-Z

Thorne, J., Vlachos, A., Cocarascu, O., Christodoulopoulos, C., & Mittal, A. (2018). The Fact Extraction and VERification (FEVER) shared task. In *Proceedings of the First Workshop on Fact Extraction and VERification (FEVER)* (pp. 1–9). Association for Computational Linguistics. https://doi.org/10.18653/v1/W18-5501

UK Resilience Academy. (2025, February 6). *Lessons management best practice guidance*. GOV.UK. https://www.gov.uk/government/publications/lessons-management-best-practice-guidance/lessons-management-best-practice-guidance-html

U.S. Department of Energy. (2006, March 2). *Corrective action program guide* (DOE G 414.1-5, pp. 20, 24). https://www.energy.gov/documents/archivedoe-g-414-1-5corrective-action-program-guide2006-03-02pdf

Walsh, J. P., & Ungson, G. R. (1991). Organizational memory. *Academy of Management Review, 16*(1), 57–91. https://doi.org/10.5465/amr.1991.4278992

Weick, K. E., Sutcliffe, K. M., & Obstfeld, D. (2005). Organizing and the process of sensemaking. *Organization Science, 16*(4), 409–421. https://doi.org/10.1287/orsc.1050.0133

Wenger, E. (1998). *Communities of practice: Learning, meaning, and identity*. Cambridge University Press.

Weyns, D., Schmerl, B., Kishida, M., Leva, A., Litoiu, M., Ozay, N., Paterson, C., & Tei, K. (2021). Towards better adaptive systems by combining MAPE, control theory, and machine learning. In *2021 International Symposium on Software Engineering for Adaptive and Self-Managing Systems (SEAMS)* (pp. 217–223). IEEE. https://doi.org/10.1109/SEAMS51251.2021.00036

Wiener, N. (2019). *Cybernetics or control and communication in the animal and the machine* (Reissue of the 1961 second edition). MIT Press. https://doi.org/10.7551/mitpress/11810.001.0001

Wiltsey Stirman, S., Baumann, A. A., & Miller, C. J. (2019). The FRAME: An expanded framework for reporting adaptations and modifications to evidence-based interventions. *Implementation Science, 14*, Article 58. https://doi.org/10.1186/s13012-019-0898-y

# Appendix A. Compact role reference

The examples flag where to investigate. A failure may concern the role, its connection to the next function or the evidence available to the reviewer.

1. **Reality.** The delivery may be incomplete while the display reports success. Compare the record with the actual conditions.
2. **Purpose.** An on-time report may omit a required input. Identify the commitments by which the outcome is judged.
3. **Observation.** A missing measurement can go unnoticed. Determine what was inspected.
4. **Representation.** A complete observation can lose its run identifier during export.
5. **Meaning.** A preserved blank may be interpreted as optional when the input is required.
6. **Knowledge.** A plausible interpretation may lack the independent check needed to rely on it.
7. **Intent.** A standing commitment to reliable delivery leaves open which change the team currently seeks.
8. **Reason.** A preferred option may rest on an unexamined assumption about delay.
9. **Decision.** A proposal can circulate without anyone selecting a course. Permission and execution require separate evidence.
10. **Action.** A chosen configuration change may never be applied.
11. **Result.** An edit can take effect while the next run still produces a false warning.
12. **Feedback.** A delivered message can concern yesterday’s result.
13. **Learning.** A revision may disappear from the rule and practice before the retention check. A mistaken revision can persist.
14. **Capability.** An operator recalls the rule but cannot open the history. Other routes and repeated opportunities matter to any claim about the shift.
15. **System.** A checker can remain sound while responsibility for maintaining its inputs is lost at handover.

# Appendix B. Canonical invariants used in the current baseline

These seven invariants govern design and conformance within the project. They specify how a specialization preserves the baseline. Their adoption supplies no empirical evidence about systems outside it.

1. **Canonical Identity** - inherited semantic identity remains explicit.
2. **Canonical Abstraction** - specialization moves from general to more specific responsibility without bypassing the parent layer.
3. **Canonical Semantics** - contextual refinement does not silently redefine inherited meaning.
4. **Canonical Dependency** - semantic dependencies survive implementation-specific scheduling or distribution.
5. **Canonical Traceability** - the specialization chain remains reconstructable.
6. **Canonical Stability** - routine variation occurs downstream; core revision requires evidence-supported governance.
7. **Boundary Preservation** - applicability limits remain explicit and are not silently broadened.

# Appendix C. Internal evidence references

The paper uses the PD-KST/CEF consolidation baseline v2.0 with the clarifications in S14. The codes below refer to project records. C11 in earlier records names the five studies proposed in §10.3.

The [evidence guide](../evidence/reading-11029.md) gives paths and counting rules. For direct reading copies and the claim trace, open [evidence/sources/README.md](../evidence/sources/README.md). For the earlier source selection in v1.10.24, follow the archive sequence in [history/README.md](../history/README.md). The entries below identify the source records and the material available here. S1, S3, S7, S8 and S14 have reading copies. S4, S5 and S12 have selected material. S6 supplies a classification concordance. The claim trace summarizes S2, S9, S10, S11 and S13. S15 and S16 provide methods and selected tables.

**[S1]** `PD-KST_Canonical_Core_EDITORIAL_v1_0.md` - the project’s adopted theory and core definitions.  
**[S2]** `DEC-CANONICAL-CORE-SEAL-001.md` - authority decision for the consolidated PD-KST/PD-KSRM/ERM baseline.  
**[S3]** `Canonical_Role_Justification_Consolidated_EDITORIAL_v1_0.md` - normalized ten-part role-justification research synthesis.  
**[S4]** `CEF_Dependency_Invariant_Composition_Formalization_v1_0.md` defines the baseline. This edition uses S14 in place of the earlier registries.  
**[S5]** `Boundary_Analysis_Methodology_EDITORIAL_v1_1.md` and `BOUNDARY_ANALYSIS_EVALUATOR_HANDBOOK_v1_0.md` identify the earlier method. The method is included. The earlier handbook is omitted. Use S14 for rating guidance.  
**[S6]** `Boundary_Analysis_v2_Cross_Case_Synthesis_Matrix.md` — concordance v1.2 and a separate comparison of 23 report texts. Version lineage remains incomplete.  
**[S7]** `Cross_Framework_Synthesis_Report_v1.md` - interpretive cross-framework positioning for internal research.  
**[S8]** `CEF_Structural_Integrity_Irreducibility_NonExpansion_Audit_Report_EDITORIAL_v1_1.md` — internal structural audit in Turkish. An English summary is in the research notes. The historical expansion of the name CEF remains uncertain (S8, §4).
**[S9]** `Report_to_CEF_Derivation_Trace_v1_0_RECONSTRUCTED` - human-reviewed reconstructed candidate evidence trace, not exact historical derivation proof.  
**[S10]** `MASTER_MISSING_REGISTER_v8_HUMAN_SEALED_2026-10-05.md` - October recovery record. For the December identification of DR-031 as a plan, see §10.1 and the claim trace.  
**[S11]** `SCIENTIFIC_CLAIM_REGISTRY_v2_0.md` — historical claim register. Current limitations appear in Section 10.  
**[S12]** `INDEPENDENT_VALIDATION_PROGRAMME_v1_0.md` — study designs and five companion protocols. No study results are reported.  
**[S13]** `DEC-CEF-SYSTEM-INTERPRETATION-SEAL-001.md` — the author’s decision on the scope of the v1.1 System interpretation. It does not establish empirical necessity or promote candidate edges.

**[S14]** Publication corrections v1.3.3 collects the handbook (1.1), role definitions (1.1) and relations (1.2) used here. The notes guide this reading only. See §§5.9–5.10 and 6.3 for E09.

**[S15]** Internal exploratory reviews 05–07, 18 December 2026. The methods and tables summarize the internal review of role profiles, relation checks, the admission matrix, retrieval and retrospective project examples. The underlying records require a separate release decision.

**[S16]** Review 08, 18 December 2026. The role audit traces the distinctions in S3 and S8 and checks how the retrieval criterion responds to merging labels.

# Appendix D. Evidence and reproducibility

## Reading the diagnostic controls

For offline instructions, open [evidence/reading-11029.md](../evidence/reading-11029.md). In the 135 combinations (§10.1), mark the links from relevant findings and the links to clauses used. In eight combinations both markings occur but never on the same link.

We kept the underlying cases fixed and varied the labels. With one code for both duties, 117 records appeared to have a path, 22 more than the original 95. When we swapped P and Q only in the later record and ignored the change, we lost 22 matches and gained 22 others. The total stayed at 95 while 44 decisions changed. Renaming consistently throughout changed none. These are checks on record linkage, with one decision per original combination.

For Table 1, open `evidence/paired87.json`. In `projections`, the rows are `one_repair`, `compact` and `join`. Use `counts.success_confirmed` for complete decisions and `double_confirmed` for cases with both faults. The denominator for the latter is cell 11. The count of complete quartets is a different quantity, even though its denominator is also 32. The output gives all eight rules, including those that omit verification or cite the wrong finding. In the separate missing-link control, all 32 distinct packets warranted deferral. None supported a definite target.

For the three rules in Table 1, dropping the irrelevant color as well as card order leaves 32 underlying combinations. That reduction would be inappropriate for the color-sensitive rule. In the complete-data calculation every response carries an assumed positive support flag. The exercise checks answers against programmed keys. Independent grading of actual justifications remains pending.

In another constructed comparison, requiring both of two independent checks to succeed produces interactions of +8 and −24 percentage points in two examples with the same +30-point average difference. Likewise, a +25-point gain in overall correct decisions can coexist with either a 33.3-point rise or a 33.3-point fall in erroneous closure among ineligible files. The files are artificial. The examples explain the separate harm measures in §10.3.

## Partial information in a different task

The following sensitivity calculation fell outside the frozen acceptance criteria. In the nine-fact task, four cards disclosed two possible routes for each of two clauses. The version identifying the applicable clause remained hidden. Of sixteen visible patterns, nine showed an available route for either target, one showed no route for either and six gave different answers depending on the target. A short rule retained a conclusion only when the two possible targets agreed.

**Table 2. What the first four cards established.** The labels identify project scripts only. The four-arm study in §10.3 has yet to run.

| Project script | Path status known | Full diagnosis |
|---|---:|---:|
| Scripts A and B, each | 0/512 | 0/512 |
| Scripts C and D, each | 320/512 | 0/512 |
| Short agreement rule | 320/512 | 0/512 |

The 320 completions come from ten visible patterns. A route exists in 288 completions and needs to be restored in 32. Reversing the order of the two targets preserved the counts. No script could identify which clause warranted action at this point. With eight requests, revealing identity first permitted 384 full diagnoses, while revealing routes first still permitted none. With nine, both fixed orders permitted all 512. The adaptive six-request result in §10.1 uses another search policy.

See `evidence/reach-11023.json`, `unique_four_patterns` and `by_budget`. Compare `both_first`, `both_rev` and `target_first` at requests 4, 8 and 9. The evidence guide identifies the related programs. Counting completions of the same visible pattern as independent observations would overstate the evidence.

## Rechecking retrieval

The [rank table](../evidence/ranks.csv) contains two rows per source case. For each index take the larger depth across wordings. Removing one case at a time leaves total depth 8 to 17 positions lower for CEF15 than for PKAF4. At four cards CEF15 led in fifteen omissions, tied in two and trailed in one. Without V09 the counts were 23/34 and 24/34, respectively. These overlapping recalculations give no new observations.

With six shared cards per case and question one first, CEF15 and PKAF4 solved 14 and 11 cases respectively across two matched wordings, then nine each across all four combinations. When the analysts varied three CEF15 labels while holding PKAF4 fixed, 46 of 487,344 recodings favored PKAF4 on both depth and four-card success under both the base ranking by text overlap and a ranking that downweights common sequences. The count is conditional on those perturbations.

For the next comparison, “exact” gives priority to the requested role. The +1 and −2 orders then favor a role one step forward or two steps back. A hit requires both targets within four cards under both wordings.

| Orders that retrieved both targets | All questions | Both alternative roles present |
|---|---:|---:|
| All three | 24 | 6 |
| Exact and −2 only | 1 | 1 |
| +1 only | 2 | 1 |
| −2 only | 2 | 0 |
| None | 7 | 1 |
| Total | 36 | 9 |

With both alternative roles present, each order solved seven questions, six in common. Both −2 gains concerned Feedback. All five Feedback questions lacked a Learning card for +1. Equivalence remains open. Rebuilding priorities requires private inputs.

Many alternative cycles also reached 26 hits. This remained true when the successor role had the same six opportunities to retrieve a target as +1. A total alone offers little evidence about the direction of a dependency.

The first nine cases favored +1 (14/18). The second nine favored −2 (15/18). Each order scored 12/18 on the other set. Both sets were familiar to the investigators. The 24/36 total also occurs in the separate four-heading comparison.

Targets had adjacent source numbers in 30/36 questions. A post hoc rule selected cards 1–4 for the first question and 5–8 for the second. It tied +1 on questions (26/36) and solved both questions in 12/18 cases against 9/18 for +1. Selecting the matching role and its source-number neighbors reached 32/36 and 14/18. Source numbering can leak information about the targets.

| Questions at four cards | Position hit | Position miss |
|---|---:|---:|
| +1 hit | 17 | 9 |
| +1 miss | 9 | 1 |

The fifteen-label and four-heading indexes shared 21 successes and eight failures, with four and three unique successes. Three cases favored each and twelve tied. A fitted ten-label grouping preserved matches and rankings without establishing a minimum.

Many equal splits of the cases produced tied leaders. The reported split had a unique winner in each half. Both halves had already been seen.

Against exact priority, −2 reduced the required budget on four questions, increased it on seven and left 25 unchanged. Two gains and no losses crossed four cards. Reading time was unmeasured.

Two questions required the Capability to System link to reproduce the exact pattern of hits at four cards. At six cards, orders without that link could reproduce the pattern. The [order supplement](../evidence/order-sensitivity.md) gives the counts and conditions.

## Following a claim

Two allowed alternate codes can reverse the +1 versus exact comparison from 26–25 to 26–27. An order fitted to both rankings lost its advantage on held-out cases. In a separate case omission test, two tie rules gave 24 and 27 successes out of 36. These are reasons to specify coding and ties before testing.

In the reader package, see [evidence/programme-11029.md](../evidence/programme-11029.md) for study designs, [evidence/ranks.csv](../evidence/ranks.csv) for positions and [evidence/order-sensitivity.md](../evidence/order-sensitivity.md) for alternative orders. The search record is in evidence/literature.md. The table in evidence/reference-access.md distinguishes full texts, excerpts, abstracts and bibliographic checks.

# Appendix E. Historical conceptual figures

## Figure 1. CEF dependency spine

This earlier view of CEF shows the fifteen roles, their main dependencies and selected contextual and governance links. Read the arrows as functional dependencies. The wording in the original illustration predates the scope clarification in S14.

![Figure 1. The fifteen CEF roles and the dependencies linking them.](../figures/01_PDKST_CEF_THEORY_VIEW_v2_1_REVIEWED.svg)

## Figure 2. Progressive specialization

The Software Engineering Domain Model (SEDM) specializes the Engineering Reference Model (ERM) for software work. The product architecture is optional. These design layers add no roles to CEF.

![Figure 2. The Software Engineering Domain Model (SEDM) specializes the Engineering Reference Model (ERM). The software product architecture is optional.](../figures/04_LAYERED_SPECIALIZATION_VIEW_v2_1_REVIEWED.svg)
