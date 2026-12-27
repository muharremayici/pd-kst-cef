# System Specification

## Which opening did the station verify?

Muharrem AYICI · 27 December 2026  
Editorial companion v1.0-ed.1 · Published edition

Bench A asks whether it may use a reply marked J. The product, station, instruction and time all fit. Then an operator finds a second order bearing J at the very same station. What would let the team settle which order the service checked?

### Abstract

A system specification assigns work to named providers within a stated boundary. It identifies the interfaces they need, who can act, what a reviewer should inspect and which claims must remain open. We follow one fictional handoff from a reusable software product architecture to a station that shares a register with other sites.

The example separates the identity of the work, the timing of the intervention and the authority to perform it. Sixteen records illustrate why an unresolved question and a known violation can coexist. A role inventory and a dependency table make omissions visible. The example makes a partial design claim. It supplies no operational observations.

> **Reading guide.** For the design, start on page 3. For the counterexample, go to pages 12–13. Page 16 explains the limits of the Nexora SAGE example. The two tables on pages 18–19 follow all fifteen dependencies.

**Basis.** [PD-KST v1.10.29](https://muharremayici.github.io/pd-kst-cef/paper.html) · [Layer map](https://muharremayici.github.io/pd-kst-cef/layers/) · Generic System Specification Contract v1.0, a formalization candidate.

## 1. Which decisions belong here?

A product family can require every consumer to use the reply intended for its own work. A system team must answer a more specific question. If two orders look alike, which record can the operator request, from whom, in time to make a decision?

| Scope | Decision in this branch |
|---|---|
| Theory and CEF | Distinguish functions, the relationships among them and the evidence each would need. |
| PD-KSRM | Organize those responsibilities across architectural elements. Several elements can contribute to one function. |
| ERM | Specialize them for engineering. A governance view covers only part of the full model. |
| SEDM | Make software versions, deployment choices and operational records explicit. |
| Product family | Reuse an identity condition across products. This intermediate step is optional. |
| System | Choose the actual provider, the terms of exchange and a fallback for a particular station. |
| Implementation | Show what the selected people, services and software actually provided for a stated version and environment. |

### Two routes to one kind of document

Here the immediate parent is **Software Product Architecture v1.0**. Its parent is SEDM v1.0. The earlier reading lineage continues through ERM and PD-KSRM to PD-KST and CEF. Appendix C identifies the versions. A standalone station could instead choose SEDM directly. In both routes the team states its immediate parent and the obligations it takes on. [PC §§22–25, G §§1–2]

## 2. One role, one arrangement, one description

![The integrative role is realized by coordinated work at Bench A. A specification describes that arrangement. Records of actual work are compared against it.](figures/role-and-record.png)

**Figure 1.** A functional question, an arrangement of providers and a written description have different objects. A specification can be complete on paper while an actual transfer loses its job reference. An operator can also preserve that reference by a local practice the text omits.

CEF calls the coordinating function **System**, role fifteen. One can ask whether arrangements among other providers already explain the coordination. This example leaves that question open. It adds no further role or mandatory links. [T §5.15]

The separate conformance view v2.1 in the accompanying files follows claims from a declaration through build and runtime evidence within a chosen scope. [V]

## 3. What the station undertakes

The profile is **partial**. These entries are design questions for a single shift. The last three show explicitly how far the proposal reaches. The shared register supplies part of the work from outside the station. [G §§4–6, T §5]

| CEF role | Bench A · proposed responsibility or limit |
|---|---|
| Reality | Ground the check in actual work at A, including possible reuse of J. |
| Purpose | Keep every classification tied to its own timely, permitted check. |
| Observation | Collect the opening, reply, use and classification records. |
| Representation | Keep original fields and a distinct opening reference together. |
| Meaning | Read J within its product, station and possible openings. |
| Knowledge | Assess whether the available records single out this order. |
| Intent | Seek a way to resolve reused labels before the deadline. |
| Reason | Compare an opening reference with a temporary hold. |
| Decision | Choose a route for this job and separately check the grant. |
| Action | Apply or withhold the reply and preserve the actual use record. |
| Result | Establish what classification, delay or other effect followed. |
| Feedback | Return the disputed outcome to the lead with its opening. |
| Learning | Outside this slice. No provision for retaining a revised practice. |
| Capability | Unresolved. One shift leaves durable ability unestablished. |
| System | Keep one order and a responsible owner across transfers. |

**Coverage.** A list of fifteen names is an inventory. It leaves out a retention process and leaves durable capacity unresolved. The role table records providers, evidence requests and limits. Appendix A carries these limits into the dependency map.

## 4. Name the work before inspecting the reply

**SYS-1** is the Bench A verification arrangement, system version 13. Its first teaching specification is **BA-1.0**. The station lead owns this proposed design. A shift runs from 09.00 to 17.00 on one fictional day. Times in this exercise share one clock. Retain the job history until the shift closes and carry any open incident forward under its reference.

| Boundary | Included work or stated limit |
|---|---|
| A · operator | Opens the job at the station, examines the reply, records use or a hold, reports the outcome and hands over any dispute. |
| L · lead | Chooses and authorizes a route within station policy, receives reports and remains accountable during the shift. |
| R · external register | Supplies a verification record under IF-1. Its internals and unrelated customers are outside this review. |
| Outside | Other stations, the production of fixtures, later maintenance and training across shifts. A shift can refer an incident beyond this boundary. |

### What can a log miss?

The shared setting includes actual orders, people, neighboring stations, fixtures and consequences. The bounded operational situation concerns the work under way at A and its constraints at the given time. An order may physically exist before anyone records it. A screen with one row cannot by itself rule out a second order.

A comparison needs grounds for treating the opening inventory as complete within the stated period. A repeated label outside that period still matters if an old reply can be replayed into the shift. [G §3, T §§5.1–5.4]

## 5. Who supplies each function?

Suppose R belongs to a different organization. The station can still rely on its contribution if the interface preserves the relevant identity and the team can establish what R actually supplied. Moving the work to a supplier changes the evidence needed at the boundary.

| Profile in the candidate contract | Obligation |
|---|---|
| full_core | Account for all fifteen functions and all fifteen inherited dependencies in the claimed scope. |
| composed_full_core | Meet the same coverage requirement across a named composition. Show the connections across providers. |
| partial | Identify exclusions, gaps and unresolved relationships. Limit the conclusion to what the declared scope supports. |

### Reading the role table

**R01–R15** are local references in CEF order. The names retain their meanings. The table marks context, local and shared provision, an exclusion and an open question. For Reality the named participants can observe conditions. The conditions themselves exist independently of the record. These descriptive fields belong to the exercise. They do not change the vocabulary of a production schema.

R13 is outside this design because no process here retains a revision across shifts. For R14 the team lacks a basis to decide whether it can repeat the work reliably. E12 and E13 consequently fall outside the slice. E14 remains open. E15 can still be investigated for this shift.

Redefining a required role breaks its inherited identity. Locating a provider elsewhere raises a separate question about provision. [G §§4–6, T §3.3]

## 6. Trace the boundary crossings

Three elements carry the local design. **AE-1**, the station record operated by A, preserves the job and actual use. **AE-2**, the verification service supplied by R, issues the check. **AE-3**, the lead’s register, records choices, grants and review receipts. The role table traces each element to parent functions.

| Interface · version 1 | Direction, authority and response to failure |
|---|---|
| IF-1 · check | A requests a check from R for an opening. R returns the original job fields, origin, opening reference when available, issue identity and check time. Accept only the designated issuer. Hold if the issuer or binding is unclear. |
| IF-2 · station record | A writes opening, reply reference, use and classification to AE-1. The record keeps its originator and time. A missing write leaves the affected conclusion open. Escalate to L. |
| IF-3 · route | L issues or withdraws a grant to A through AE-3. Include order, operator, route, interval and grant revision. No applicable grant means no permission to proceed. |
| IF-4 · return | A reports the result, hold or incident to L. L returns a receipt linked to the order and disposition. If absent, keep the incident open for handover. |

Keep source identity, order reference, interface version and time with every exchange. An unfamiliar version triggers a hold until L confirms compatibility. A retransmission must retain the original issue identity. Record a correction as a linked entry so reviewers can still inspect the disputed original. [G §§7–8]

## 7. A record is useful for a particular question

The operator sees a green mark beside J. The display is useful only if the team can explain where it came from and what it says about this opening. Separate the following surfaces even if they share a database. [G §9]

| Surface | An example and its limit |
|---|---|
| Operational situation | Two physical orders may be present even when the station has recorded only one. |
| Observation | A reads an opening ticket. A damaged reference may leave two readings possible. |
| Representation | The record stores J, origin and opening. A defaulted origin can look like an observed one. |
| Interpretation | The station reads A as the issuing station. A consumer might have used it for the destination. |
| Accepted knowledge | A comparison with original issues supports a particular match within an explicit search scope. |
| Decision and grant | L chooses a route. A separate entry states when A may use it and on whose authority. |
| Action and result | The use entry identifies the reply applied. A later inspection establishes which classification followed. |
| Return | A disputed classification reaches L under a receipt. The receipt alone leaves the remedy open. |
| Later revision | A changed practice, retention period and subsequent opportunities would require a wider study. |

One record can support several questions. A conclusion about which reply was displayed needs less than a conclusion about which reply the operator actually used.

## 8. The route was forbidden. Did it happen?

A can reach a service even after L has withdrawn permission. Removing the event from the history would erase precisely the intervention a reviewer should examine. The record must preserve the order, act, time, actor and applicable decision separately. [T §6.3, G §10]

### The local arrangement

L acts under the fictional station policy SP-1 for this shift and remains accountable for permission and escalation. L may grant A the D1 route for a named opening. SP-1 permits no further delegation. R can issue a verification record. It has no authority to authorize station use.

| What the reviewer finds | Treatment |
|---|---|
| Applicable grant and demonstrated use | Inspect identity and timing as well. Permission resolves only the authority question. |
| Express prohibition and demonstrated use | Record the use, preserve the prohibition and raise an incident. |
| No accessible grant history | Leave the historical permission judgment open unless another record settles it. Withhold a prospective action until authority is established. |
| An accessible route that nobody used | Keep the distinction between an available means and an event. |

**EX-1** is the response to uncertainty inherited from the product example. Hold the route, refer to L and document a separately permitted alternative if one exists. EX-1 grants no waiver. A complete log showing that a required grant never existed supplies stronger evidence than a missing log.

## 9. What would count as support?

For the family path, retain the first three criteria from the [product handoff](https://muharremayici.github.io/pd-kst-cef/product-architecture/#p15). BA-1.0 adds a fourth to examine what follows a hold or incident. Evidence identifiers denote requests. [PC §§21–23, G §11]

| Criterion | Required record and test |
|---|---|
| AC-1 · Identity | EV-1. Compare original openings, request and issue. Exactly the intended order must remain possible. Check origin, local fields and the basis for completeness. |
| AC-2 · Timing | EV-2. Use comparable source times. The check is at or after opening. Use is at or after the check and strictly before classification. |
| AC-3 · Authority | EV-3. Bind the actual act and actor to the applicable grant, including withdrawals and scope. |
| AC-4 · Response | EV-4. When doubt or conflict arises, verify a hold before use and a linked review receipt. If use already occurred, require an incident, receipt and disposition. |

### Two decisions

Before acting, require affirmative support for AC-1 through AC-3. Otherwise follow EX-1. After an event, retain what is known even if a different condition remains unresolved. A known violation is enough to reject a claim that the use met all three conditions.

The exercise checks the first three questions against supplied facts. It does not evaluate the response or supply EV-4. A system review also needs evidence for the design and providers at the level being claimed.

## 10. A hold is a design decision

The family example compares four orders at two products and two stations. Within those four, product and station remove the distractors. At Bench A another order can reuse the same label during the review window. This breaks an assumption behind that comparison. [P §§13–14]

| Deviation record | BA-1.0 |
|---|---|
| D-1 | A legacy IF-1 response may provide no opening reference when two Bench A orders have identical local fields. |
| Affected condition | AC-1 and the family requirement to identify the work. The old response cannot distinguish those openings alone. |
| Severity | Blocking for acceptance of that ambiguous route. A full-conformance claim remains unavailable. |
| Reason and duration | A temporary compatibility path preserves earlier replies for inspection during this shift. |
| Owner | L must resolve or withdraw the path before the next shift. SP-1 provides no authority to waive the identity check. |
| Disposition | Hold under EX-1. Request an independently bound reference. Preserve the earlier ambiguity and check the new record separately. |

A unique reference can settle one order while D-1 remains open for other orders. The team would need to show that the defective path no longer admits an ambiguous reply before closing the deviation. An incident report alone cannot do that. [G §12]

## 11. Two openings at the same station

Start with O1, the first order in the [four-job comparison](https://muharremayici.github.io/pd-kst-cef/product-architecture/#p13). The station is waiting for O1. Add O5, a different physical job at Bench A. Both opened within the same recorded minute. A copied queue entry has given both the same visible local information.

| Visible field | Value for both openings |
|---|---|
| Product and station | Bench, A |
| Job and duty | J, P |
| System and instruction | System 13, revision 4 |
| Fixture and reference | F7, R2 |
| Opening | 09.05 |

Suppose the shared register checks one order at 09.08. The operator uses the reply at 09.09 and classification follows at 09.10. One possible history has the service check O1. In a second history it checks O5. The visible fields and times agree in both histories.

### What distinguishes them?

An original issue entry can link the reply to a particular opening through a reference retained from the request. The reviewer must establish that the issuer actually used this reference and that it identifies one opening throughout the relevant period. Copying O1 into the consumer’s log after the fact leaves both histories possible.

The fifth order extends the earlier example. It leaves the original four-order result intact under its stated assumptions.

## 12. Change one condition at a time

Assume use occurred in all four records. Times are as on the previous page. The underlying opening inventory and the issuer’s bindings are supplied as facts for this comparison. [G §§8–11]

| Record | Which orders can the reply concern? | Judgment on recorded use |
|---|---|---|
| C01 · baseline | Only O1 fits. O5 is absent. Permission applies. | All three conditions are supported in this exercise. |
| C02 · reuse | O1 or O5. The visible fields fit both. Permission applies to the intended route. | Identity remains unresolved. A fresh action should be held. |
| C03 · binding | Both jobs exist. The original issue reference selects O1 alone. Permission applies. | The stronger record resolves identity. Timing and authority still pass. |
| C04 · prohibition | Only O1 fits as in C01. The lead has prohibited the route. | A known breach occurred even though identity and timing pass. |

### Why C02 needs its own outcome

The unresolved record cannot establish that the station used the wrong reply. It also cannot establish that the reply was right. A hold protects a prospective decision. A separate inquiry would ask what information was available when the operator acted and whether the prescribed response occurred. That question belongs to AC-4.

If the original issue instead unambiguously names O5, a known mismatch replaces the uncertainty. The record set includes that possibility as C08.

## 13. Which conclusion is the reader entitled to draw?

The four judgments in the theory remain distinct when a team begins writing an acceptance plan. A fifth question concerns the fidelity of a particular specialization to its parent. [T §3.3]

| Question | What the example permits |
|---|---|
| Is the case eligible for study? | A boundary assessment would have to establish that. A fictional example shows how to pose a question. |
| How mature is learning? | This slice includes no across-shift retention process or comparable later opportunities. |
| Does the architecture conform? | BA-1.0 declares a partial design with specific gaps. Even a successful reply leaves them in place. |
| Was policy followed? | C04 records a prohibited route. C13 leaves authority open. AC-4 needs separate evidence. |
| Does the design preserve the parent? | Trace concepts, relationships, invariants and applicable obligations. Check the alternatives and deviations as well as the names. |

**A separate question about evidence.** A design can identify what to observe. A passing software test can show behavior under the test conditions. A claim about real work needs records from that work. Each claim needs a subject and revision, a boundary, a time window and a reason to consider the evidence adequate.

The station’s example generates no estimate of real error rates, no measurement of maturity and no independent validation of the theory.

## 14. What goes to an implementation team?

Send the team a versioned design and a list of obligations selected independently of the implementation report. A team that reports only the checks it happened to perform can otherwise make a missing requirement disappear. [G §§11–13]

| Handoff | What a reviewer can trace |
|---|---|
| SYS-1 · BA-1.0 | System 13, shift and boundary, parent PC v1.0, policy SP-1 and route D1. |
| R01–R15 · E01–E15 | Role identities, possible providers, dependency questions and the partial profile’s limits. |
| AE-1–AE-3 · IF-1–IF-4 | Elements, endpoints, authority, versions and failure behavior. |
| AC-1–AC-4 · EV-1–EV-4 | Applicability and the records required to support each acceptance claim. |
| EX-1 · D-1 | Hold and escalation procedure, unresolved deviation and its owner. No approved exceptions. |

### When the inventory is machine-readable

Keep the human-readable source and the machine-readable obligations separately identifiable. Review the correspondence. Select both versions independently of a provider’s submission. Track any changes to either. Equal file digests establish identity of bytes under comparison. They cannot establish that a description captures the intended meaning.

The CSV tables are reading aids. They do not constitute an accepted machine projection. A formal review would also check every required provider, component, scope, revision, evidence source and freshness rule.

## 15. What the SAGE record covers

[Nexora SAGE](https://github.com/muharremayici/nexora-sage) illustrates a program at the implementation level. It is a different case from the fictional station. The author developed the theory and the software. Work on the software began before the theory. Its use here supplies no independent validation.

The retained example concerns [software v1.4.0 at 9aecd78](https://github.com/muharremayici/nexora-sage/tree/9aecd7827682bbcc82230c085b1f29c4fc6ae772). The associated system specification v1.0 names Software Product Architecture as its immediate parent. The generic availability of a direct SEDM route leaves this recorded choice intact.

| Scope and recorded standing | Meaning |
|---|---|
| Composed system · declared_mapping | A described arrangement assigns functions across humans, organizations, software, AI and a target repository. This supports a reading of the proposed allocation. |
| Software provider · build_verified | An existing continuous integration run concerns the selected source checkout, its configuration and a bounded set of tests. |
| Full system · runtime evidence open | The available record leaves actual coordinated behavior across those providers unestablished. A conditional criterion can be inactive without a successful runtime test. |

The specification’s earlier candidate wording and the later evidence qualification address different questions. This summary follows the [published program example](https://muharremayici.github.io/pd-kst-cef/layers/#program-example). It makes no new test claim about that checkout or a later release. The general system layer can be read without this example.

## 16. What changes in the next version?

BA-1.0 is a first issue. It has no predecessor within the exercise. Imagine a proposed BA-1.1 in which IF-1 always carries an opening reference. A field alone leaves a central question unanswered. Did the service use that reference when it inspected the physical job? [G §14]

| Change area | A review of the proposed revision |
|---|---|
| Parent and scope | Keep PC v1.0 and the single shift. Moving to a direct SEDM route would require a new parent comparison. |
| Roles and provision | Keep the role identities. Record who mints and retains the opening reference. Preserve the two limits on adaptive claims. |
| Elements and interfaces | Change AE-1 and AE-2. Version IF-1 and preserve compatibility information for old replies. |
| Evidence | Revise EV-1 to require the original issue binding. Retest reuse at the same station, retransmission and loss of the reference. |
| Deviation | Keep D-1 open until the team can show what happens to ambiguous legacy responses. |

### What prompted the amendment?

A reviewer attributing the amendment to a particular incident needs a finding that both describes that incident and informed this change. A dispute about O1 and an unrelated recommendation to use unique references can coexist. A shared label or a later date cannot by itself connect the two. Check the finding’s identity, the direction of influence and competing explanations. [T §7]

The proposed revision is a thought experiment. No new system version has been adopted.

## Appendix A. From conditions to a decision

The relation column gives a possible contribution in SYS-1. The question column identifies the evidence problem. The order follows the inherited dependencies. It sets no required execution schedule. [T §6.1, G §6]

| Dependency | Relation in this design | Review question |
|---|---|---|
| E01 · Reality → Purpose | The same label can recur during a shift. | Why does the job need a reference beyond J? |
| E02 · Purpose → Observation | The objective selects origin and timing. | Who selected the records needed to test both? |
| E03 · Observation → Representation | Capture preserves the opening reference. | Did the reply copy the actual reference or assume the latest one? |
| E04 · Representation → Meaning | A label is read within a station and opening. | Can the reader tell whether the station field denotes origin or destination? |
| E05 · Meaning → Knowledge | The interpretation is assessed against original records. | Would a second plausible opening change the conclusion? |
| E06 · Knowledge → Intent | The finding informs a local aim. | Which ambiguity does the proposed change address? |
| E07 · Intent → Reason | The aim frames the alternatives. | Did the lead consider holding the job when the reference is absent? |
| E08 · Reason → Decision | Reasons support a specific choice. | Which comparison informed the selected route for this order? |

**Check the transition.** A stored field may accurately copy the original observation while a reader misinterprets its scope. A meaningful comparison can also fail to inform the lead’s decision. Those failures call for different remedies. A shared provider does not erase the difference.

The dependency table retains the two product-level endpoints for every row so a reader can move back to the parent example.

## Appendix A. From action to consequences

A grant, a recorded act, an effect and a message about that effect can concern different orders. Keep the references attached to the same work at each crossing. [T §§5.9–5.15, 6.1–6.3]

| Dependency | Relation in this design | Review question |
|---|---|---|
| E09 · Decision → Action | A decision directs use or a hold. | What was actually done and did a separate grant permit it? |
| E10 · Action → Result | The operation can change the eventual classification. | What happened to the work after the reply was applied? |
| E11 · Result → Feedback | Information about the outcome returns to the lead. | Does the message refer to the disputed order? |
| E12 · Feedback → Learning | A return might inform a revision. | Excluded. Where would a revised instruction be retained? |
| E13 · Learning → Capability | Revision might affect repeatable performance. | Excluded. Would a retained change help on later comparable jobs? |
| E14 · Capability → System | Capacity supports continuing coordination. | Open. Can the route be sustained when responsibility changes? |
| E15 · System → Reality | Organization affects real work at the station. | Did coordination change which physical work was held? |

**Partial scope.** E12 and E13 would need a retained revision and a wider observation window. E14 requires evidence about provision across opportunities. The present design leaves that question open. A team can also acquire capability through external provision.

**A local consequence.** E15 asks how the arrangement shaped what happened at A. For example, a timely handover might keep a disputed job from proceeding. Other events could also have caused the delay. The question is meaningful even when the evidence leaves the answer uncertain.

## Appendix B. Read the sixteen records

The file **cases.json** gives a bounded exercise. Each record supplies facts for one intended order, O1. A list of possible bindings represents an independently assessed set of openings consistent with the reply. A missing list leaves this part open. The program does not derive that set from a live register.

| Records | What changes |
|---|---|
| C01–C04 | Baseline, label reuse, a distinguishing issue reference and prohibition. |
| C05–C08 | Another station, another product, unknown origin and a reference to O5 alone. |
| C09–C12 | Early check, premature use, use at classification and permitted equality at opening. |
| C13–C16 | Missing grant history, no use, unknown time of actual use and a prohibition despite uncertainty. |

The identity test checks the fixed job fields and the supplied opening binding. A definite conflict defeats that condition. Times are integer minutes after 09.00. The timing test checks the order of the four events. The grant value supplies the authority judgment for this route.

For actual use, one failed condition establishes a breach of the three-condition rule. Otherwise an open condition leaves the result unresolved. Three passes support that use within the stated assumptions. Without use the result is unused.

**Replay.** Keep check_cases.py beside cases.json and run **python3 data/check_cases.py** from the system directory. The expected distribution is three supported, eight breaches, four unresolved and one unused. No outcome establishes AC-4 or implementation conformance.

## Appendix C. Versions and authority

### Reading lineage

**[T]** [PD-KST v1.10.29](https://muharremayici.github.io/pd-kst-cef/paper.html), §§3–7. **[R]** [PD-KSRM v1.3-ed.2](https://muharremayici.github.io/pd-kst-cef/pd-ksrm/). **[E]** [ERM v1.3-ed.1](https://muharremayici.github.io/pd-kst-cef/erm/). **[S]** [SEDM v1.2-ed.1](https://muharremayici.github.io/pd-kst-cef/sedm/). **[P]** [Software Product Architecture v1.2-ed.1](https://muharremayici.github.io/pd-kst-cef/product-architecture/). The four corresponding model texts RC, EC, SC and PC are v1.0. The source table identifies the exact public copies.

**[G]** Generic System Specification Contract v1.0, 6 October 2026. A formalization candidate. This companion keeps its fifteen sections available for comparison. An editorial evidence addendum v1.1 addresses separate machine obligations. A different v1.1 prose candidate of 7 October clarifies external provision, dependency meanings and unauthorized acts. The latter leaves the schemas unchanged. Neither text confers approval on the generic contract.

**[V]** System / Implementation Conformance View v2.1. The later decision of 6 October approved the exact diagram source and associated renderings for presentation. Their earlier drafting labels remain in the originals. Approval of a diagram leaves the contract and the behavior of any system to separate review.

### Authorship and interests

Muharrem AYICI · 27 December 2026. The author approved this editorial companion v1.0-ed.1 and its supporting material for publication. The generic contract retains its candidate status. ChatGPT assisted with drafting, comparison and technical checks under the author’s direction. See the [theory disclosures](https://muharremayici.github.io/pd-kst-cef/paper.html) for self-funding and a potential commercial interest in Nexora SAGE.

**Suggested reference.** Ayıcı, M. (2026). *System Specification. Which opening did the station verify?* Editorial companion v1.0-ed.1, published edition.
