**Historical reading copy.** Internal paths in parentheses refer to the v1.10.24 selection. Wording and section references follow the original edition.

# How to challenge the CEF account

**PD-KST v1.9.5 · Internal review of 18 December 2026, H2, H3 and H4 clarified on 19 December**

**v1.10.23.** Read the five studies (../evidence/programme-11023.md), decision experiment (../evidence/design-11023.md) and synthetic checks (../evidence/controls-11023.md) for the current proposal. Earlier designs remain available. No study has started.

This review asks what a reader would have to see to distinguish two explanations. The situations below extend the fictional reporting service in §§8.1–8.2. None is a reported observation. The definitions (amendments/cef_role_registry_v1_1_CORRECTION_CANDIDATE.json) and relations (amendments/cef_edge_registry_v1_2_CORRECTION_CANDIDATE.json) retain their earlier versions. The reading note (amendments/PUBLICATION_CORRECTIONS_v1_3_3.md) explains how this paper uses them.

## Choose a unit before evaluating it

Specify the service, actors, external interfaces, task, period, evidence cutoff and stated purpose. For the reporting example, include the coordinator, drafting assistant and checker over one cycle and its workflow review. Treat the input supplier as external. A second cycle, a changed staff roster or a new supplier requires an explicit extension for the relevant test. Preserve the initial assessment.

Keep four questions separate. Does this case belong in the study? How well does the arrangement learn and adapt? Can it substantiate a claim of full architectural conformance? Did a particular action satisfy policy? The same team can qualify for inclusion, learn poorly, have incomplete architectural evidence and breach a constraint. A strong Boundary Analysis classification alone does not establish full conformance.

## Fifteen distinctions at risk

Each row names the outgoing relation. Read the third column as a request for evidence. The fourth gives an alternative explanation to check. A missing record can leave the question open. A competing account that preserves the distinction in fewer fields could perform equally well.

| Role and section | Outgoing relation | What to check | Failure of inference or rival explanation |
|---|---|---|---|
| Reality · §5.1 | E01 → Purpose | Identify a delivery constraint and trace how it limits the reporting aim. Compare an independent receipt with the dashboard. | A target in a planning document may be negotiable. Even the independent receipt remains a representation. |
| Purpose · §5.2 | E02 → Observation | Show how the aim of complete reporting determines which inputs are sampled. | A legacy collector may take the same sample for an unrelated reason. |
| Observation · §5.3 | E03 → Representation | Trace an actual retrieval to the field that records it. | The retrieval succeeded but a conversion collapsed an unknown value to zero. |
| Representation · §5.4 | E04 → Meaning | Compare how two readers interpret the same blank under different field definitions. | Agreement about the symbol can coexist with disagreement about its significance. |
| Meaning · §5.5 | E05 → Knowledge | Check whether the inference of late arrival survives comparison with supplier receipts and clock settings. | A plausible delay story may be a time-zone error. |
| Knowledge · §5.6 | E06 → Intent | Look for a warranted finding that informed the local aim of reducing delay while preserving completeness. | The aim may already have been fixed by an unrelated deadline. |
| Intent · §5.7 | E07 → Reason | Inspect whether completeness shaped the alternatives compared and the trade-offs retained. | A post hoc rationale can repeat the aim without having constrained deliberation. |
| Reason · §5.8 | E08 → Decision | Link the comparison of batching and alerts to the recorded selection. | The recommendation could be rejected or the choice predetermined. |
| Decision · §5.9 | E09 → Action | Match the chosen change and its scope to the actual edit. Check the applicable permission separately. | Approval may lapse before execution. An unapproved edit can occur. A choice to wait may require no intervention. |
| Action · §5.10 | E10 → Result | Separate the edit and its configuration effect from the later run and the report it produced. Match versions and times. | A concurrent manual fix could have produced the observed result. A desired consequence is insufficient. |
| Result · §5.11 | E11 → Feedback | Trace an actual output to the returned signal by run and input snapshot. Record accuracy separately. | A recent refresh can still show an earlier run. A signal may misstate a correctly identified result. |
| Feedback · §5.12 | E12 → Learning | Compare the received warning with a persistent rule change that records why it was made. | Acknowledgement can terminate the incident with no revision. The rule could also predate the warning. |
| Learning · §5.13 | E13 → Capability | Trace the revised rule to training, implementation and repeatable use under the stated conditions. | A purchased checker may function without carrying the lesson. A policy edit can leave execution unchanged. |
| Capability · §5.14 | E14 → System | Check whether the working checker has maintained ownership, access and a handoff. | A successful isolated run can conceal an unstaffed service. |
| System · §5.15 | E15 → Reality | Identify how the coordinated service operates under, and may alter, actual delivery conditions. Check the recipient’s receipt. | An internally closed ticket may coexist with a missed delivery. The next state need not equal the initial state. |

Reality supplies grounding. Providers perform work under those conditions. The closing Reality is the same role identity at a potentially different time. Shared Reality is the wider context, irrespective of consensus. For System, distinguish coordination, the actual service and its descriptive profile. A diagram of ownership can be out of date.

## What counts as a connection

* **Same subject, different episodes.** A process alarm can be Feedback in §5.12. To credit E11 for a particular Result, identify its originating result. Test whether the information was returned, whether it was accurate and whether anyone learned from it as three separate questions.
* **Provided route, failed instance.** Establish the route through a documented, usable handoff or a traceable occurrence. One failed delivery can coexist with a working route. Persistent failure under the claimed operating conditions challenges the route itself. A plan alone cannot show that the route operates.
* **Missing, weak or unknown.** When records cannot distinguish a missing role from inaccessible evidence, use `unresolved`. Use `none` only with adequate evidence against provision. A distributed function can be strong. Report confidence separately under the handbook (amendments/BOUNDARY_ANALYSIS_EVALUATOR_HANDBOOK_v1_1_CORRECTION_CANDIDATE.md), §§3–7. Include counter-evidence.
* **Time and nesting.** A standing policy may implement a decision made in an earlier cycle. Link that policy and its effective period to the event. An edit, a run and an external delivery have different immediate consequences. Record the unit before assigning each Result. An inherited capability alone cannot establish the Learning pathway.
* **Responsibility.** Agency concerns who can adopt the aim or act. Authority identifies who may decide and who may execute under which conditions. Accountability identifies who must explain or remedy an outcome. Governance determines the applicable constraints. A signature can document multiple functions only if the policy grants those effects.

## Additional links and constraints

| Registry ID | Interpretation | Evidence that would justify using it here |
|---|---|---|
| R01 | Feedback → Observation | A returned warning causes a fresh input check. |
| R02 | Learning → Representation | A durable lesson motivates the addition of a snapshot field. |
| R03 | Capability → Observation | A new instrument makes a former blind spot measurable. |
| R04 | Knowledge → Purpose | A warranted finding changes what the team values as success. |
| R05 | Result → Intent | A delivery consequence changes the next local aim. Establish who learned of the consequence and how. |
| C01 | Shared Reality → Reality | Identify shared external conditions and the bounded operational state they constrain. This link is contextual. |

The five recursive candidates add possible routes. C01 occurs in the same JSON array for storage. Its class is different. None of the six adds a mandatory spine edge. The two figures use dashed arrows for several purposes. Figure 1 distinguishes context and constraints. Figure 2 also shows an optional direct specialization. Read each label locally. Neither figure imposes a chronological workflow or a mandatory link from System to every role.

## Check the seven master invariants

| S1 · Appendix B | Challenge to an inheritance claim | Check |
|---|---|---|
| §5.1 Canonical Identity | An implementation renames the checker “Knowledge”. | Demand an explicit mapping to a warranted claim and a provider. |
| §5.2 Canonical Abstraction | A product feature is declared universal. | Trace the immediate parent and the scope narrowed at each step. An optional intermediate branch may be absent. |
| §5.3 Canonical Semantics | “Approved” counts as “executed”. | Separate the choice, applicable authority and actual intervention. |
| §5.4 Canonical Dependency | All roles are named but the result cannot be linked to its signal. | Examine the provider interface and run identity. Wall-clock order alone is insufficient. |
| §5.5 Canonical Traceability | An aggregate score hides the trail back to a source. | Reconstruct the parent, mapping and evidence in both directions. |
| §5.6 Canonical Stability | A release changes a core meaning by implication. | Require a scoped, versioned decision and supporting reasons before revising the baseline. |
| §5.7 Boundary Preservation | A missing function prompts an unannounced expansion to the supplier. | Retain the original boundary and report any enlarged analysis separately. |

S1 §6 requires concept, semantic, dependency, invariant and traceability conformance for claimed inheritance. The seven master rules govern that claim. S4 §11 has ten formal constraints for profiles. S8 §18 proposed twenty earlier tests. For example, S4 INV-02 concerns the Reality boundary, whereas S8 INV-02 addresses Representation Separation. Always cite the document and local identifier. A machine check of profile shape cannot establish empirical necessity.

## Six candidate operationalizations for §9.1

The first row is an auxiliary ambiguity hypothesis. The primary H1 exposure is disagreement between two independent pre-action readings. Code both separately. An ambiguous null may elicit identical readings.

These are possible operational choices. Before seeing outcomes, define inclusion, observation windows, blind assessment, a meaningful difference, uncertainty method and handling of missing data. Compare like tasks, report effort and identify correlated observations. Interpret differences as associations unless the design supports a causal inference. A sufficiently precise estimate excluding the proposed useful advantage weighs against the specified prediction. An imprecise estimate leaves it unsettled.

| §9.1 | Predictor recorded first | Outcome measured later | Important rival |
|---|---|---|---|
| 1 (auxiliary) | Presence of ambiguous null values in the input schema under a predefined rubric | Independently adjudicated wrong-context choices on new items | Reader experience or poor input quality |
| 2 | At authorization, compare eligible tasks with neither a named implementer nor an acknowledged handoff against those with both. Keep partial and unknown arrangements separate. | Proportion unfinished at the original deadline, including actionable tasks that never started | Workload and dependencies. Separate cancellations and lost opportunities under M4 of the methods supplement (../evidence/methods.md). Eligibility does not require a recorded forecast. |
| 3 | Timely, accurate warnings with no lasting revision by the cutoff, where a correctable cause and feasible response can be identified in advance | Same-class incidents per subsequent opportunity | A supplier defect outside the team's control |
| 4 | Dated adoption, later confirmed retention, then separate access assessment before work | Independent error rating on subsequent comparable opportunities | Handoff disruption, task mix and ordinary resource dependence |
| 5 | High baseline throughput and incentives rewarding speed alone despite an agreed completeness target | Missed completeness targets on subsequent deliveries despite faster processing | A shift in the input mix |
| 6 | Conflicting local ownership or unassigned handoffs in a pre-cycle service map | End-to-end regressions during local improvements | A common outage or resource cut |

For H4 use four separate observations (../evidence/comparison.md). Keep lost rules, unobserved retention and unknown access visible. Classify retention without using later errors.

**A serious competitor for role 15.** Give two groups the same neutral packet. One may use an explicit System field. The other may represent ownership, continuity and handoffs as relations among providers. Keep all other information available. Randomize comparable tasks, blind adjudicators to the representation, score correct diagnosis and feasible repairs, and measure time. Agree on an equivalence margin before testing. Equivalent decisions with less work would weaken the case for a separate field. To challenge the underlying function as well, show that dropping the coordination information still preserves performance. Keep the two conclusions separate.

**A boundary control.** Contrast a storm with a forecasting service. For the storm alone, require independent evidence of adopted purpose, knowledge use and agency. Do not import the forecaster. Repeated literal positive judgments under frozen rules would challenge the boundary. A failed forecast by an eligible service stays in the evaluation.

These suggestions do not amend the independent programme (method/INDEPENDENT_VALIDATION_PROGRAMME_v1_0.md) or supply a preregistration. The claim trace (CLAIM_TRACE.md) separates historical evidence from prospective tests.

## Questions for a practitioner

Appendix A gives starting points for investigation. A recorded Decision can be followed by no Action. An actual Result can go unmeasured. Establish which role, transition or record is in question before assigning a failure.

Use the questions that could change the decision. Record missing evidence explicitly.

- **Reality:** What actual conditions constrain this system, and where may our model be wrong?
- **Purpose:** What are we trying to achieve, for whom, and who legitimately stewards that purpose?
- **Observation:** What evidence are we acquiring, and what are we systematically missing?
- **Representation:** How are observations structured, compressed, or abstracted?
- **Meaning:** What context turns those representations into significance?
- **Knowledge:** What understanding is sufficiently warranted and usable?
- **Intent:** What local commitment follows from purpose and knowledge?
- **Reason:** What alternatives, risks, assumptions, and constraints were evaluated?
- **Decision:** Which course was chosen? Where permission was required, what evidence shows who could decide and who could act?
- **Action:** What intervention actually occurred? Did it comply with the applicable constraints?
- **Result:** What happened directly?
- **Feedback:** What information about the result returned?
- **Learning:** What persistent model, rule, assumption, or practice changed?
- **Capability:** What can the system now reliably do differently?
- **System:** What organized structures sustain these functions and return to Reality?

## Two ways to challenge an inference

For a fixed revision, look for a warning that both describes the stated result and contributed to that revision. If two teams used different identifiers, test the correspondence before joining the evidence. Next try to find a retained rule that an incoming provider cannot apply. A documented substitute for the missing resource challenges that explanation. See the constructed cases (../evidence/trace.md) and §§7.1–7.2.


## Reading the short examples in Appendix A

* **Choice and action (§§4, 5.8–5.10 and 6.3).** Read the decision record for what was chosen. Check its justification against the alternatives and evidence available then. Check permission against the governing rule. One instrument can establish both choice and permission if the rule says so. Verify execution from what was done.
* **Feedback (§5.12).** Check the path back and the identity of the result. A team may receive the correct warning and justifiably retain the rule. No change alone cannot identify a communication failure.
* **Learning (§5.13).** Identify a particular change and set the retention check in advance. If a team still retains that change when a failure recurs, examine access, skill, opportunity and the merits of the rule. Recurrence alone cannot establish that the change was lost.

These examples clarify how to read E09, E11 and E12. The role and edge definitions are unchanged.

## Two checks on interpretation

A receiving unit may stop safely (../evidence/comparison.md) and delay service. Separate those outcomes from an incorrect action. For role 15, compare two checks on a delivery (../evidence/coordination.md) with a short record retaining their relation. A loss caused by discarding delivery identities cannot establish a need for a separate System label.
