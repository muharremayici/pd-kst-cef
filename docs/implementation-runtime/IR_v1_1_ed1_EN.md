# Implementation and Runtime

## Did the right person receive the incident report?

Muharrem AYICI · 27 December 2026  
Editorial companion v1.1-ed.1 · Published edition

The operator used the right reply on time. The route was prohibited. A second record says that the lead received an incident report and opened an investigation. Which part of the history does that record settle?

### Abstract

A system specification assigns duties. Inspecting an implementation requires a new kind of account. It connects those duties to providers, deployed versions, operating conditions and observations. A successful software build and a successful handoff between people have different evidence requirements.

This companion follows one unresolved acceptance question from the Bench A specification. Sixteen fictional alternatives separate a supported response, unavailable evidence, an inconsistent submission, documented refusal and a condition that never arose. An adequate response can coexist with a violation in the same history.

We also examine what can be learned from retained records about Nexora SAGE. The software provider and the wider system have different evidence limits. No new product execution is claimed.

> **Reading guide.** Page 3 shows the two questions. Pages 12–14 examine the incident. Page 16 treats SAGE as one program example. Appendix B explains how to replay the exercise.

**Basis.** [PD-KST v1.10.29](https://muharremayici.github.io/pd-kst-cef/paper.html) · [System Specification](https://muharremayici.github.io/pd-kst-cef/system-specification/) · Evidence and binding contracts v1.1.

## 1. What changes at implementation?

A station team can design a withdrawal procedure without ever exercising it. To find out whether the team withdrew a route on Tuesday, a reviewer needs a record of what the responsible provider did on Tuesday, for the relevant version and station.

| Across the collection | What travels into the review |
|---|---|
| PD-KST and CEF | Which functions and dependencies matter to this explanation? What would count against it? |
| PD-KSRM and ERM | Which architectural responsibilities are inherited, and how are they specialized for engineering? A governance view covers part of ERM. |
| SEDM | Which software, operating conditions and changes are at issue? |
| Optional product family | Which obligations are shared? A standalone system can inherit SEDM directly. |
| System Specification | Who owns which duty? Which constraints, interfaces, exceptions and acceptance criteria apply? |
| Implementation and runtime | What records identify the providers, work and consequences in the scope being claimed? |

The immediate reference for this review is the design for the specific system. Its parentage still matters. For Bench A, that design chooses the family path. A record showing that a provider followed a faulty design could support execution of that design while exposing a defect in the design itself.

**Limit.** Implementation evidence answers questions within a boundary. The theory also distinguishes eligibility for study, learning maturity, architectural conformance and policy compliance. None can be inferred from a file count. [T §3.3, D §13, I §1]

## 2. A response cannot undo an earlier act

![Two findings for O1. A prohibited use breaches AC-3. A later receipt can support the response required by AC-4.](figures/two-judgments.png)

**Figure 1.** The same fictional job gives rise to two distinct findings. The operator’s grant at the time of use settles the authority question. A report, its recipient and a disposition bear on the response. H01 is one possible continuation of C04.

A later investigation could uncover evidence that the earlier grant history was wrong. That would reopen the historical judgment because the evidence changed. A well-handled incident by itself leaves the original judgment intact.

The [conformance view v2.1](https://muharremayici.github.io/pd-kst-cef/system-specification/#p3) gives the broader account of claims by provider and evidence level. This new figure illustrates just one incident. [V]

## 3. Fifteen questions for the records

The left column follows CEF. The right column asks what a reviewer should inspect in this particular history. The station design remains partial. Named providers, trace requests and exclusions travel with the role table. [T §5, D §§3–5]

| CEF role | What would a reviewer need to establish? |
|---|---|
| Reality | Which actual order was under review when the reply arrived? |
| Purpose | Which commitment governed the operator and the lead? |
| Observation | Who saw the prohibited use, and when did they learn of it? |
| Representation | Did the report preserve the recorded order and incident IDs? |
| Meaning | Does “received” refer to a mailbox or a review by the lead? |
| Knowledge | What supports the conclusion that L received this report? |
| Intent | Was the aim to contain the incident or to revise a practice? |
| Reason | What alternatives did the lead weigh for this specific job? |
| Decision | What disposition was chosen and under which grant? |
| Action | What did the operator actually use at 09.09? |
| Result | Which classification or hold actually took effect? |
| Feedback | Did the outcome reach the accountable lead under the same ID? |
| Learning | Outside this slice. Did any practice change persist? |
| Capability | Open. Could the response be repeated under comparable loads? |
| System | Did the same order keep an accountable owner across handoff? |

**An important limit.** Receiving the report can supply Feedback. A retained revision and the ability to act on it require different observations. The last three questions remain useful even when the file contains only one shift.

## 4. Who decides what must be shown?

Imagine a submission containing three passing results. The design has four acceptance criteria. A count of successful tests conceals whether the fourth condition was inactive, unsupported or simply left out.

### Select the obligations first

The selected evidence contract takes a machine-readable account of the design, a separately reviewed digest for that account, an implementation profile and a retained evidence directory. The reviewer also chooses a time for the assessment. [I §2, B]

| Input | Reviewer’s question |
|---|---|
| Design and projection | Do these named obligations faithfully capture the intended version of the human-readable specification? |
| Expected digest | Who selected the acceptable version? A value copied from the claimant’s profile offers no separate check on the selection. |
| Profile | Which providers, components, levels and outcomes does the claimant identify? |
| Evidence directory | Can the reviewer retrieve the exact observations and their attachments? |
| Assessment time | What could the reviewer have known by that time, under the declared freshness policy? |

A mismatch at the first step invalidates that comparison. Agreement identifies the selected bytes. It still leaves the accuracy of the projection and the credibility of its sources for review.

The public Bench A exercise has a narrower purpose. Its short table of records is a teaching device. A full machine projection for BA-1.0 remains outside its scope.

## 5. Which provider, at which level?

Write the subject, revision, providers, environment and assessment time before choosing a claim level. A laboratory exercise may establish something about a laboratory run. Changing the environment to production changes the claim.

| Level | Minimum kind of support in the selected contract |
|---|---|
| declared_mapping | Identify the responsible providers and components. Bind the required mappings to documentary evidence. |
| build_verified | Add qualification for the participating providers. Software and tools require build, test and configuration evidence. Other providers need relevant qualification records. |
| runtime_evidenced | Add deployment or activation evidence and operational observations for the participating providers in the claimed setting. Retain the earlier requirements. |

A provider claim concerns one provider. A claim about the composed system has to account for the complete declared provider inventory. A successful run by the shared register cannot show that the lead received a report. A receipt from the lead cannot establish which software revision served the request.

### A ceiling belongs to a scope

The separately selected specification limits the requested level. Better evidence about one participant does not automatically raise the ceiling for another participant or for the whole system. A submission can therefore support different levels for different scopes. [I §3, B]

## 6. Account for the gaps

Start from the inventory selected with the specification. Compare identifiers and their meanings before reading the outcomes. Each required entry needs one corresponding result. A repeated row cannot cover a missing one. [I §§4–5]

| Inventory | Bench A inspection |
|---|---|
| R01–R15 | Retain every identity. R13 concerns learning beyond the shift. R14 remains unresolved. Neither entry may silently disappear. |
| E01–E15 | Preserve the dependency questions. E12 and E13 are excluded here. E14 is open. The final link returns to Reality. |
| AE-1 to AE-3 | Identify the station record, verification service and lead’s register. A component belongs to a named provider. |
| IF-1 to IF-4 | Locate the exchange where the evidence should cross the boundary. IF-4 carries the response examined here. |
| AC-1 to AC-4 | Determine whether each condition applies. Distinguish an inactive row from a row that was never submitted. |
| D-1 | Preserve the original unresolved identity deviation. A report about a prohibited route cannot resolve it. |

**An external provider can still supply a function.** The register R is outside the station organization. Its relevant records remain necessary for claims that depend on it. If access is missing, record the uncertainty unless there is separate evidence that the function was absent.

Appendix A gives the evidence questions for every inherited connection. Even a complete inventory would still need support for the relationships it asserts.

## 7. A receipt about a receipt

The station lead’s acknowledgment is an operational record. A verifier may use another record to describe that acknowledgment, the facts checked in it and the obligations it bears on. The two records serve different purposes.

### What the evidence record should identify

| Field group | Example question |
|---|---|
| Identity | Which receipt and attachments were examined? Do their contents match the selected versions? |
| Coverage | Does the evidence support the named criterion, provider and job? |
| Subject | Which system or component revision and environment are covered? |
| Origin and time | Who observed the event, how was it obtained and when was it observed? |
| Assertions | Which facts in the original attachment support the reported outcome? |
| Limits | Was the observation documentary, operational or synthetic? Which judgments remain outside it? |

The selected tool checks three forms of assertion against retained attachments. It can look for nonempty text, compare a value at a JSON pointer or check membership in a JSON array. Every attachment has to participate in a check. Higher claims require the prescribed revision, environment and outcome assertions. [I §6]

Finding the word “received” in an export is a weak test if the word also appears in “never received”. Check the structured outcome and its links to the order and recipient. A reviewer still needs grounds for trusting how the record was created.

## 8. When was the evidence available?

Suppose a reviewer assessed the incident at 09.30. A report created at 09.31 could support a later review. It cannot be used to reconstruct what was available at the earlier cutoff without an additional account of the timing.

| Time | What it dates |
|---|---|
| Event | When the operator used the reply. |
| Observation | When someone or something saw the event or established a fact about it. |
| Receipt | When the accountable recipient received the report. |
| Assessment | The point at which the reviewer asks whether the records support the claim. |

The selected contract uses timestamps with time zones. It rejects observations in the future relative to the chosen assessment and applies any specified age limit. A historical check may preserve an earlier assessment date without claiming that the evidence is current. [I §7]

### Keep the origin attached

A saved continuous integration log, a fresh local execution and a documentary inspection answer different questions. A synthetic fixture can test how software handles a known input. Even a successful synthetic run supplies no real operational qualification.

The station exercise uses minutes after 09.00 on one fictional clock. That simplification lets readers check ordering by hand. It leaves clock synchronization, actual dates and evidence age for an operational review. The cutoff is an assessment choice. No response deadline is inferred from it.

## 9. Apply the right condition

BA-1.0 has four acceptance criteria. The first three concern the original use. The fourth concerns how people responded when they found a problem. [D §§8–10]

| Criterion and record | What is fixed in C04 |
|---|---|
| AC-1 · EV-1 | The reply uniquely matches the intended opening O1. |
| AC-2 · EV-2 | Opening at 09.05, check at 09.08, use at 09.09 and classification at 09.10 meet the timing condition. |
| AC-3 · EV-3 | The lead prohibited the route. Use took place. The prohibition was violated. |
| AC-4 · EV-4 | The original case supplies no follow-up record. A reviewer must examine the incident, the linked acknowledgment and the disposition. |

If the problem is discovered **before** use, the station must hold the route and seek review. Here the operator has already used the reply. The selected branch of AC-4 asks whether the incident was reported and handled. The exercise adds a discovery time and possible continuations.

For the untroubled C01 control we assume no doubt or conflict arose. The incident condition remains inactive. In a formal profile, an inactive criterion still needs a result row without borrowed proof. A missing row is a coverage error. [I §5]

## 10. What can an exception change?

D-1 concerns legacy replies whose origin fields cannot distinguish two openings at the same station. EX-1 tells the operator to hold a doubtful route and refer it to the lead. Neither gives the operator a general right to ignore a prohibition.

### Three records to keep apart

| Record | What it can show |
|---|---|
| Operational grant | Who could act on a particular route and order at a particular time. |
| Incident review | Who received a report, what they decided and what follow-up remains. |
| Deviation decision | Whether an authorized reviewer accepted a permitted exception or verified a remedy under the selected version. |

The selected contract binds a deviation to affected obligations, scopes, levels and any permitted reviewers. A waiver or remediation decision needs an authorization record linked to the reviewer, exact specification, deviation, decision type and expiry. A non-waivable requirement cannot acquire a waiver through a checkbox. [I §8]

**In this example** the original station policy allows no waiver of the identity check. The response to C04 deals with an authority breach. It leaves D-1 in place for ambiguous legacy orders. Nor does an instruction to withdraw a route demonstrate that the route was taken out of service. Inspect the resulting state separately.

## 11. What does the verifier conclude?

A formally valid submission can still lack enough evidence for the requested level. The selected verifier distinguishes that case from a contradictory or malformed submission. [I §9]

| Result | Reading within the checked scope |
|---|---|
| PASS · exit 0 | All implemented requirements for the requested scope and level are supported by the supplied records. Inspect the origin and limits before drawing a wider conclusion. |
| FAIL · exit 1 | The verifier found a defect such as a broken reference, explicit failure, inconsistent identity or prohibited claim. Read the reason to find out what failed. |
| NOT_ESTABLISHED · exit 2 | The submission can be interpreted, but adequate evidence for an applicable obligation is unavailable. The requested level remains unsupported. |

A process crash warrants investigation. Treating every unsuccessful invocation as an expected rejection would hide defects in the checker itself.

### What these results leave open

A correctly linked record can contain a false statement. A profile can pass while the design misses a hazard. A documentary mapping can be sound while a real handoff fails. The verifier leaves authenticity, semantic truth and empirical validation for other forms of inquiry.

The labels in the next exercise are deliberately local. In particular, “invalid” describes evidence supplied for the incident and “failed” describes a recorded refusal. The formal verifier may report FAIL for different reasons. Inspect those reasons before assigning responsibility.

## 12. Follow one report from the station

Return to [C04 in the system specification](https://muharremayici.github.io/pd-kst-cef/system-specification/#p13). The operator A used a prohibited route for opening O1. In one possible continuation the incident is discovered at 09.11. The station assigns it the reference **I4**.

| Minute | Fictional record in H01 |
|---|---|
| 09.09 | A uses the matching reply for O1 despite the prohibition. |
| 09.10 | The station records the classification. |
| 09.11 | The team discovers the problem. The original use remains in the history. |
| 09.12 | A files F1 about incident I4 for O1. The report goes to the lead through IF-4. |
| 09.14 | The lead L acknowledges F1. Entry K1 identifies O1, I4 and the disposition “investigate”. |
| 09.30 | The reviewer assesses the available records for this incident. |

The disposition describes the next action selected by the lead. It supplies no finding about the investigation’s eventual result. The operator’s original action and the lead’s later response remain independently inspectable.

**Why retain both references?** One opening may have more than one incident. The same incident may also be reported again. An acknowledgment about the correct job can still concern a different incident or a different filing. Carry all three references through the return path.

## 13. Four continuations of the same breach

Each history starts with the same prohibited use. A files F1 for O1 and incident I4 at 09.12. Only the later evidence changes. Treat the histories as alternatives. Combining their receipts would create a new and inconsistent story.

| History | Offered record | Local response judgment |
|---|---|---|
| H01 | K1 links L to F1, O1 and I4. L records “investigate”. | Supported. The reporting and review condition has the requested support. |
| H02 | The operator filed F1. No receipt is available to the reviewer. | Open. A review might have occurred. Its acknowledgment and disposition remain unestablished. |
| H03 | K2 names O5 while claiming to address F1 for O1. | Invalid. Reject that link. Whether L actually handled O1 remains an independent question. |
| H04 | K3 links the right records but states that L refused the incident. | Failed. The given evidence describes a response that did not meet the local requirement. |

### Which remedy follows?

For H02, look for the receipt or determine why it is unavailable. For H03, repair the association and inspect the original records. For H04, investigate why the lead refused the report. Sending all three cases to a developer to repair a lookup would assume a cause that the records do not supply.

AC-3 remains breached in every row. Only the judgment about the later response varies.

## 14. Did this incident change the rule?

Assume that a later handbook requires the lead to acknowledge incidents by opening, incident and report reference. A reviewer wants to attribute that change to O1. The receipt in H01 supplies a starting point. It leaves the attribution open. [T §7]

### Two histories with the same visible result

| History | Evidence available beyond K1 |
|---|---|
| A common finding | Finding W describes the problem in O1. The decision record identifies that same W as informing the amendment. The reviewer can now examine the claimed influence. |
| Separate findings | W describes O1. The team adopted the rule on the basis of an earlier audit finding Z about a different site. No available record connects W to the amendment. |

In the first history, test the identity of W across records, its actual use and plausible alternative accounts. A name match alone is insufficient. In the second, a complete record that excludes any connecting finding would undermine this route of attribution. If important records are missing, the judgment remains open.

**Keep the questions separate.** Acknowledgment can establish that information reached the lead. A later change may show that a practice was revised. Evidence that one particular finding informed one particular change supplies the additional connection.

The fictional exercise ends before any such revision. A claim of durable capability would require comparable later opportunities and evidence about the means available to the team.

## 15. What the SAGE records support

[Nexora SAGE](https://github.com/muharremayici/nexora-sage) is one program example. The author developed the software and the theory. Work on the software began before the theory. This history limits what the example can contribute as independent evidence.

The retained records concern [v1.4.0 at 9aecd78](https://github.com/muharremayici/nexora-sage/tree/9aecd7827682bbcc82230c085b1f29c4fc6ae772). The associated design names the software product architecture as its parent. Other systems may take the direct route from SEDM. [D §15, B]

| Subject | What the retained review supports |
|---|---|
| Software provider | **build_verified** within the recorded source-checkout environment. The earlier continuous integration evidence concerns that revision and selected checks. |
| Composed system | **declared_mapping** across the described human, organizational, AI, software and target-repository responsibilities. |
| Whole-system operation | The runtime-only criterion was inactive for the requested declaration. Full runtime behavior remains unestablished. |

The selected tool was rerun on retained records using their historical assessment time of 6 October 2026 at 10.30 UTC. It returned the two scoped results above. That replay checked evidence bindings. No new SAGE product test or deployment occurred.

The program’s presence is optional. Removing the example leaves the general questions about providers, evidence and consequences in place. The station exercise is fictional and makes no assertion about SAGE.

## 16. What was checked in this edition?

Two retained packages share the v1.1 label. The earlier downstream alignment selected the contract paired with a separate binding contract. We followed that pair and checked the retained tool and package identities. The alternatives have different implementations. Their test counts remain separate.

| Check | Result and boundary |
|---|---|
| Selected package | All 69 files listed in its manifest matched before and after the replay. |
| Selected regression suite | All 143 expected outcomes matched. Nine cases expected PASS, 128 expected FAIL and six expected NOT_ESTABLISHED. There were no crashes. |
| Other retained package | The historical report records 123 matching outcomes. That suite was not rerun or combined with the selected suite. |
| Public exercise | Sixteen fictional alternatives test a small decision rule for incident response. This exercise runs independently of the archived verifier. |

### Reproducibility boundary

The reading copies describe the selected checks. The teaching files let readers reproduce the incident exercise. The historical verifier, its private inputs and the complete regression archive are outside this publication. Readers cannot reconstruct the 143-case run from the teaching files alone.

The selected tool operates on a stable local snapshot with bounded files and a fixed set of schemas. It checks retained inputs without executing the target application. A result refers to those inputs, their scope and the chosen time. It supplies no general assurance about other inputs or environments. [I §§10–11]

## Appendix A. From work to a decision

Follow each link through the records that could support it. Compare the subjects and versions first. Then ask what evidence establishes the proposed relationship. [T §6.1, D Appendix A]

| Dependency | Records to connect | Question for the reviewer |
|---|---|---|
| E01 · Reality → Purpose | Order log and service terms | Did concurrent work make the identity requirement relevant? |
| E02 · Purpose → Observation | Service terms and inspection request | Was the issuing order selected for comparison? |
| E03 · Observation → Representation | Operator observation and original entry | Which fields were actually captured? |
| E04 · Representation → Meaning | Entry and field definition | Does the order refer to the work or its filing date? |
| E05 · Meaning → Knowledge | Definition and reviewed match | Could two jobs still satisfy the interpretation? |
| E06 · Knowledge → Intent | Established breach and stated objective | Did the known breach motivate the requested response? |
| E07 · Intent → Reason | Objective and alternatives | Was investigation considered alongside withdrawal? |
| E08 · Reason → Decision | Alternatives and disposition | What grounds connect the choice to this job? |

**Where a record can mislead.** A comparison may use an accurate export but attach the wrong meaning to “received”. A clear finding can also fail to inform a decision. Those are different breaks, even when the same person reads the export and decides what to do.

The downloadable table carries the inherited station references and scope limits. These examples do not assert that every function was realized on this occasion.

## Appendix A. From action to consequences

Authority is checked separately from occurrence. The consequences of an action, the record describing them and the information that reaches a responsible provider can all differ. [T §§5.9–5.15, 6.1–6.3]

| Dependency | Records to connect | Question for the reviewer |
|---|---|---|
| E09 · Decision → Action | Route choice and actual use | Did the operator follow the decision and hold a valid grant? |
| E10 · Action → Result | Use entry and subsequent classification | What supports an effect beyond succession in time? |
| E11 · Result → Feedback | Classification and review receipt | Does the receiver acknowledge the same incident? |
| E12 · Feedback → Learning | Return and retained change | Excluded. Which finding informed a lasting revision? |
| E13 · Learning → Capability | Change and later opportunities | Excluded. Did the change improve repeatable response? |
| E14 · Capability → System | Sustained provision and ownership | Open. Who could keep the route available across shifts? |
| E15 · System → Reality | Coordination and work at A | Did the arrangement alter what happened to this order? |

The station design excludes E12 and E13. E14 is unresolved. A team may also acquire capability from an outside provider. A retained revision by itself does not establish a durable capacity.

E15 asks a narrower question about real consequences within the selected shift. A handoff can change what work proceeds even if the arrangement has yet to demonstrate performance across shifts. Investigate other causes before attributing a particular outcome to coordination.

## Appendix B. Run the station exercise

Keep **check_cases.py**, **cases.json** and **observations.csv** in one directory. From the layer directory run **python3 data/check_cases.py** with Python 3.9 or later. Each line gives the history, the parent case and the response judgment. [U, AC]

| Histories | Change to inspect |
|---|---|
| H01–H04 | Linked receipt, unavailable receipt, inconsistent order and explicit refusal. |
| H05–H07 | An inactive control, unavailable report and receipt, then an incomplete disposition. |
| H08–H10 | Wrong provider, receipt before filing and receipt after assessment. |
| H11–H14 | Wrong filing, wrong incident, unresolved reference and report before discovery. |
| H15–H16 | Withdrawal at the cutoff and a receipt in the same recorded minute as filing. |

The exercise uses three additional conventions. The lead may record “investigate” or “withdraw”. A recorded refusal fails the response condition. The program accepts equal recorded minutes for filing and review, since these data cannot order events within a minute. Equality does not prove which occurred first.

**Expected results.** Three supported, three open, eight invalid, one failed and one inactive. Invalid means the submission cannot support this comparison. For example, an absent optional receipt and an explicit reference to a nonexistent receipt lead to different outcomes.

Only the after-use incident branch and the inactive control are exercised here. The original pre-use hold procedure requires a different history.

## Appendix C. Versions and authority

**[T]** [PD-KST v1.10.29](https://muharremayici.github.io/pd-kst-cef/paper.html), §§3–7. **[R]** [PD-KSRM v1.3-ed.2](https://muharremayici.github.io/pd-kst-cef/pd-ksrm/). **[E]** [ERM v1.3-ed.1](https://muharremayici.github.io/pd-kst-cef/erm/). **[S]** [SEDM v1.2-ed.1](https://muharremayici.github.io/pd-kst-cef/sedm/). **[P]** [Software Product Architecture v1.2-ed.1](https://muharremayici.github.io/pd-kst-cef/product-architecture/).

**[D]** [System Specification v1.0-ed.1](https://muharremayici.github.io/pd-kst-cef/system-specification/). Its generic source [G] retains candidate status. [U] identifies the parent cases and [AC] the four acceptance criteria. [V] identifies the previously approved system and implementation diagram v2.1. Figure 1 is a new editorial illustration.

**[I]** Implementation / Runtime Conformance Contract v1.1. **[B]** System Assurance Binding Contract v1.1. These are editorial tooling documents dated 6 October 2026. A link to a private archive and an internal filename and checksum are omitted from the reading copies. The source table identifies the copies used here. The original internal files remain unchanged.

Neither a publication decision nor the tool replay grants new authority to the contracts. New versions require explicit review of compatibility, changes to obligations and the scope of any supporting tests.

### Authorship and interests

Muharrem AYICI · 27 December 2026. The author approved this editorial companion v1.1-ed.1 and its supporting material for publication. The evidence contracts retain their original scope. ChatGPT assisted with drafting, comparison and technical checks under the author’s direction. See the [theory disclosures](https://muharremayici.github.io/pd-kst-cef/paper.html) for self-funding and a potential commercial interest in Nexora SAGE.

**Suggested reference.** Ayıcı, M. (2026). *Implementation and Runtime. Did the right person receive the incident report?* Editorial companion v1.1-ed.1, published edition.
