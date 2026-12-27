# Software Product Architecture

## When does the same job number mean the same work?

Muharrem AYICI · 27 December 2026  
Editorial companion v1.2-ed.1 · Published edition

Two products share a verification service. A reply arrives on time. Every field a station has used for years matches. Yet the reply can concern a different piece of work. Which decision belongs to the family, and which one must the station make?

### Abstract

Software Product Architecture is an optional specialization of the Software Engineering Domain Model (SEDM). It records reusable obligations, identifies where products may differ and specifies what a concrete system must settle. This article traces one obligation through a local service and a shared platform. It distinguishes the purpose of a requirement, the contract a consumer can inspect and the design chosen to meet it.

Four fictional work orders share the same local labels. Of sixteen possible pairings, four concern the requested work. Adding the product name alone leaves four erroneous matches. Two designs recover the expected relation under explicit assumptions. A separate exercise asks what can be concluded when the record is incomplete or use is prohibited.

> **Reading guide.** For the two paths from SEDM, start on page 3. For the worked comparison, read pages 12–14 and 20. Page 15 gives a handoff to a system team. Page 16 locates Nexora SAGE in the wider collection.

**Basis.** [PD-KST v1.10.29](https://github.com/muharremayici/pd-kst-cef/releases/tag/v1.10.29) · [PD-KSRM](https://muharremayici.github.io/pd-kst-cef/pd-ksrm/) · [ERM](https://muharremayici.github.io/pd-kst-cef/erm/) · [SEDM](https://muharremayici.github.io/pd-kst-cef/sedm/) · Software Product Architecture v1.0.

## 1. When a family model earns its place

The measurement service introduced in ERM checks a fixture and a reference before classification. SEDM follows one change into the software used by the next shift. Now imagine two products. Bench serves fixed equipment. Field supports a visiting team. Both can ask a colleague to verify the setup. [E §14, S §§11–13]

A decision starts to matter at family level when several systems can rely on it and a change would require them to reconsider their own design or acceptance evidence. The two products can share a rule about the identity of a job while choosing different storage and delivery arrangements.

## 2. Two legitimate routes

| Route | What the next specification must identify |
|---|---|
| Directly from SEDM | A single local service can define its own work identifiers and checks. It names SEDM as its parent and records its assumptions. |
| Through a product architecture | A family agrees on the meaning of a matching reply. Each system names the family version it inherits and identifies how it meets the rule. |
| Through further specializations | A narrower profile may add constraints for a class of stations. Record each actual parent so a reader can follow the chain back to SEDM. |

The choice turns on the obligation being reused. Two applications can share a platform without sharing a product contract. A single product with several supported configurations may already benefit from one. [P §§1–3, 26–27, R §11]

**Practical test.** Remove the proposed family document. Which decision would two teams now have to reconstruct separately? If all that disappears is a directory listing, move those details to the system record.

## Two paths to a system specification

![SEDM leads directly to a concrete system specification or reaches it through optional Software Product Architecture. Implementation and runtime follow.](figures/two-paths.png)

**Figure 1.** This editorial detail follows the software branch in the approved layered specialization view [V]. The left path derives a system directly from SEDM. The right path shows one optional specialization. Both end in work that can be inspected.

The source collection also includes the complete v2.1 view. It shows the general pattern, governance, boundary analysis and independent testing. The new detail above illustrates just the parent choice. The two paths are alternatives.

## 3. Fifteen roles in one product family

The station team, product teams and platform operator can share work. A function can span those providers. Read the following as a possible account of a change to the family, with each row inviting a separate evidential question. [T §5, P §§6–8]

| CEF role | What to look for in this example |
|---|---|
| Reality | Two installed products share a store and reuse local job names. |
| Purpose | Keep a classification tied to the work that justified it. |
| Observation | Inspect a station log and the work order behind a reply. |
| Representation | Record the product, station, local job and times. |
| Meaning | Recognize that two identical labels refer to different jobs. |
| Knowledge | Retain the conditions under which a local lookup is reliable. |
| Intent | Prevent replies from another station from qualifying here. |
| Reason | Compare routing by station with carrying origin on each reply. |
| Decision | Choose a limited rollout for Bench at one station. |
| Action | Activate the approved lookup rule on that station. |
| Result | The selected station now has a different effective setting. |
| Feedback | Send the observed mismatch and its context to the responsible team. |
| Learning | Retain a revised rule and a regression example for both products. |
| Capability | Maintain reliable access to the matching check on later shifts. |
| System | Operators, products and platform jointly maintain the service. |

**A boundary matters.** A change can be effective at one station while its adoption elsewhere remains undecided. Keep the product, station, time and version attached to the claim. Appendix A follows the links between the roles.

## 4. Who supplies the check?

A product owner asks for reliable identification across shifts. A platform team offers a common store. A station operator still has to act on a particular answer. The three parties can each fulfil one part of the arrangement while the complete service fails at the handoff. [P §§4–6, S §4]

| Arrangement | Evidence to inspect |
|---|---|
| Local | The station controls its own register. Establish that labels are unique within the relevant period and the lookup stays inside it. |
| Platform | A service returns a receipt. Inspect the agreement about source identity and a record of what the service actually returned. |
| Distributed | The platform establishes the issuing context. The product checks that context against its open job. Inspect both ends of that exchange. |
| External | A colleague or supplier reports a result. Establish which work the answer covers, how it was delivered and how its use was governed. |

### The state behind a display

The physical fixture, actual users, running configuration and state of the shared store belong to the situation being investigated. A dashboard represents selected observations of that situation. Its green indicator may lag a change in routing. Shared Reality supplies the wider context in which different actors encounter consequences. [T §3, P §6]

**Failure to distinguish.** A platform log shows a successful response. The consumer log is missing. The response supports provision at the interface. Use in the classification remains open. If a complete trace instead shows the operator ignored it, that supports a different conclusion.

## 5. What can another product learn?

A support note says “wrong job”. Before changing the family rule, compare a reused local identifier, a stale display and an older instruction. Each can yield a plausible but inappropriate answer. They lead to different repairs. [P §9, S §5]

| SEDM | Product reading | Work in the example |
|---|---|---|
| Software Purpose | Product Purpose | Make each decision answerable to the work it concerned. |
| Software Inquiry / Research | Product Inquiry / Research | Ask where the same job labels can recur. |
| Software Evidence | Product Evidence | Compare original work orders with delivered replies. |
| Software Knowledge Synthesis | Product Knowledge Synthesis | Distinguish reuse across stations from an old local instruction. |
| Software Engineering Knowledge Corpus | Product Knowledge Corpus | Keep the finding with the products and period it covers. |
| Software Engineering Theory / Doctrine | Product Theory / Doctrine | Describe when a service can rely on a local name. |
| Software Formalization | Product Formalization | State the matching rule and its boundary. |

### Preserve the limits of a finding

Keep the work orders, versions, observations and comparison that support the proposed explanation. Record which products were examined and where identifiers could recur. A correction at a single site can remain local until there is a reason to generalize it.

The objective itself can be reconsidered. A team may find that simultaneous work by visiting staff changes whose needs the service must meet. Preserve the earlier objective and the grounds for the revision.

## 6. Six models, different decisions

A shared store appears in both the product model and the platform dependency model. The first explains what service a user receives. The second explains how a provider supplies part of it and what happens if the interface changes. [P §§10–11, S §6]

| SEDM | Product reading | Work in the example |
|---|---|---|
| Software Organization Model | Product Context Model | Name the station operators and the platform steward. |
| Software System Model | Product Model | Distinguish the two products and the workflows they serve. |
| Software System Model | Platform Dependency Model | Locate the shared reply store and the handoff it promises. |
| Software Artifact Model | Requirements Model | Require an answer for this particular work order. |
| Software Artifact Model | Specification Model | Define acceptance for a match, conflict or missing source. |
| Architecture / Design Model | Product Architecture / Design Model | Choose how the consumer obtains and compares origin. |

The middle column follows the six model headings of the approved specification. Each row selects one relevant software responsibility for navigation. A context model can also describe external systems, and a requirement can draw on a purpose, evidence and several design constraints. The table leaves those other links available.

### Keep the decision visible

Suppose Field can work offline. Its team must explain how a delayed reply will be associated with the right work and whether a late answer is acceptable. The family may leave the storage mechanism open while fixing the timing condition. A system that cannot meet that condition must expose the difference.

## 7. A release and an activation

One tested package is available to both products. Only Bench at station A is switched over. Each row gives a possible place to look for evidence. A configuration change may revisit just a few of these responsibilities. [P §§12–14, S §§7, 10]

| SEDM | Product reading | Work in the example |
|---|---|---|
| Change / Implementation | Implementation / Change | Change the lookup or the routing rule. |
| Build / Integration | Build / Integration | Exercise two products against a shared test store. |
| Release / Deployment | Release | Make the tested package available to both product teams. |
| Release / Deployment | Deployment / Activation | Enable the change for Bench at station A. |
| Operation | Operation | Run the next eligible job and consume the reply. |
| Observation | Observation | Read the effective setting and actual source. |
| Feedback | Feedback | Return a discrepancy to the service owner. |
| Learning | Learning | Retain the correction in design and regression tests. |
| Capability Evolution | Capability Evolution | Keep the check available across ordinary staff changes. |

The act of enabling a new rule can realize Action. The changed setting is a direct Result. Whether fewer jobs receive the wrong answer is a further question. It requires observations of comparable opportunities and attention to changes in the work.

A migration, rollback or change to a manual procedure may also realize Action. A team can change what happens without compiling a new package.

## 8. From a need to a checkable contract

“We need reliable replies” leaves several decisions unresolved. A team can preserve flexibility by specifying the condition another system must satisfy, then recording the design it chose. [P §§10–11, 21–23]

| Item | Example for this family |
|---|---|
| Purpose | Allow an operator to justify a classification against the work actually performed. |
| Requirement R1 | A reply for another job must never qualify as verification of this job. |
| Specification C1 | On this route, accept only evidence for the same work, effective duty, fixture and reference, checked at or after opening and used at or after the check but before classification. Withhold acceptance when identity is unresolved. |
| Design D1 | Carry the issuing product and station with the reply and compare them at consumption. |
| Design D2 | Route the request to a correctly isolated register in which the local work identifier is unique for the relevant period. |
| System decision | Name one design or another justified alternative, its providers, version, exception handling and acceptance tests. |

### What can vary?

D1 and D2 are alternatives. A design using a globally unique work identifier might also satisfy R1. A concrete specification has to explain how that identifier is assigned, how long it remains unique and how the consumer uses it.

**A useful distinction.** A missing record can leave historical use unknown. A prospective policy can still require the operator to wait or use another permitted route.

## 9. Permission to release and permission to use

The engineering team validates a common comparison rule. The product steward accepts a pilot at Bench A. A station lead can enable it there. Field requires a separate operating decision. Record the scope and time of each grant. [E §§8–11, S §9, P §§18–20]

| State in this example | What would reopen the question? |
|---|---|
| Validated and waiting | The steward has a test record but no rollout decision. Revisit when the target stations and operating costs are known. |
| Hold and monitor | A product owner awaits evidence on delayed replies. Name the review date, the event that ends the hold and the responsible person. |
| Capability debt | A required route is unavailable at Field. Record the shortfall, risk, temporary provision and owner of the remedy. |
| Rejected or superseded | Preserve the reason, the relevant comparison and the version that displaced the proposal. |

### What if an operator acted outside the grant?

A time-stamped trace can establish that a reply was used. A separate rule can show the route was prohibited. Keep the observed action and the governance finding together. Lack of authority does not make the act vanish.

A company may supply resources, accountability and decision authority. These duties cross several CEF roles. Commercial goals can contribute to Purpose alongside mission and user interests.

## 10. What must both products demonstrate?

A family can ask for comparable evidence without prescribing identical tools. State which criteria apply to every participating product and which depend on its operating situation. Record the basis for any exception. [P §§21–24, S §§8, 14]

| Question | Evidence a system team could supply |
|---|---|
| Correct work | One genuine match and a reply for a different station with identical local labels. Preserve both work orders. |
| Integration | A record of the origin the platform supplied and the identity the consumer checked. Repeat after a provider change. |
| Operation | The installed build, active rule, response time and trace of what happened when a reply was delayed. |
| Migration | Comparable records before and after the move. Check old and new names, retained replies and rollback behaviour. |
| User outcome | A separate observation of whether operators classified the intended items correctly under comparable conditions. |

### Where the criteria become exact

A system specification identifies the allowed providers, timing limits, evidence sources and thresholds. It also names who may approve exceptions. The table selects a few questions for this family. Other settings can require evidence about reliability, privacy, safety, compatibility or accessibility.

The next exercise examines identity and timing only, with permission as a separate observation. It cannot certify all these criteria.

## 11. Which correction should travel?

At Bench A an operator notices that a reply arrived from another station. The team also discovers a display that rounds times. A single meeting considers both problems. The minutes authorize an origin check. Which finding informed that decision? [T §7.1, E §14.3, S §11]

### Two links to investigate

Find a record that both describes the cross-station incident and served as a reason for changing C1. A separate finding about the display can explain a change to the clock format. It cannot supply the missing link to the origin rule merely because both decisions appear in one document.

Now look at the next job. A working comparison on that job can establish use. It cannot recover missing grounds for the earlier revision. Minutes supporting a revision leave later use to be established separately.

| Claim | What the record would need to show |
|---|---|
| Feedback | The owner received selected evidence about the result under review. |
| Learning | The team retained the revised condition in its specification and tests. |
| Capability | The check remained available to the relevant operators on comparable later jobs. |
| Family reach | Each product adopted or otherwise provided the required check in the configuration being assessed. |

A platform contract might be withdrawn after the rule has been learned. The rule can remain in the handbook while the ability to execute it is lost. A team could also acquire a working check from another provider. [P §§14–17, T §§5.12–5.15]

## 12. One label in four histories

Take job J from the [SEDM measurement example](https://muharremayici.github.io/pd-kst-cef/sedm/#p13). The job runs under system version 13 and instruction revision 4, duty P. The fixture is F7 and the reference is R2. The job starts at 09.05. Verification occurs at 09.08, the service uses the answer at 09.09 and classification follows at 09.10.

### What changes in the family example?

Make four separate fictional work orders. The products Bench and Field operate at stations A and B. Each station uses the same local values and times for its own job in each product. Each of the four replies is issued for just one of these orders. The four physical tasks differ.

| Work order | Product and station | Reply issued for it |
|---|---|---|
| 1 | Bench at A | 1, labelled J |
| 2 | Bench at B | 2, labelled J |
| 3 | Field at A | 3, labelled J |
| 4 | Field at B | 4, labelled J |

These order numbers are for the reader and the comparison. The lookup sees local information and whatever origin the particular design supplies. It does not get the answer from the order number.

**Contrast with SEDM.** The earlier exercise considered a single bounded history at a time. Here the possible replies come from several histories. A team that pools those records changes an assumption the earlier example could leave implicit.

## 13. Which pairings survive?

Compare every request with every reply. For each of the four requests exactly one reply concerns the intended work. A comparison can admit a pair even if the system never used it. This table counts admissible pairs under each method. [P §§5, 11, 21]

| Information considered | Pairs admitted | Of these, wrong |
|---|---|---|
| Local fields and time | 16 | 12 |
| Also require the same product | 8 | 4 |
| Require product and station | 4 | 0 |
| Use a correctly isolated local table | 4 | 0 |

### Why does the product alone leave four errors?

For Bench A, replies 1 and 2 both name Bench. They agree on all the local fields. Only reply 1 comes from station A. The other three requests each have one comparable distractor. That accounts for the four remaining errors.

D1 makes both origin values available to the consumer. D2 limits which records are visible to the lookup. Under the assumed isolation, one local reply is visible per request. The exercise models correct routing directly. It does not test a real routing implementation.

**Where both designs can fail.** If the same station reuses J for two jobs during the retention period, even the product and station together may fail to identify the work. Require a stronger identity or demonstrate that reuse cannot occur within that period. Appendix B considers two further limits.

## 14. What a station must settle

A family establishes a condition for accepting a reply. The system specification chooses a provider, states the time constraint, identifies who can act and names the evidence to retain. The following is an excerpt for Bench A using D1. [P §§21–24, S §14]

| Record | Concrete decision in this example |
|---|---|
| SYS-1 · Scope | Bench A, system 13, instruction 4, duty P. Parent for this route is Software Product Architecture v1.0, which inherits SEDM v1.0. |
| IF-1 · Provider | The shared register returns the origin, job, duty, revision, fixture, reference and time of the check. The station records use and classification. |
| AC-1 · Identity | Compare product, station and local fields. Replies 2–4 must not qualify for work order 1. Retain the original orders separately. |
| AC-2 · Timing | Require the check at or after opening, use at or after the check and use strictly before classification. |
| AC-3 · Authority | The station lead authorizes the route. Record both actual use and the grant in effect. Preserve a prohibited use as an incident. |
| EX-1 · Exception | If identity is unresolved, pause this route. Record the responsible reviewer and any independently permitted alternative. |

The full specification would also identify the remaining interfaces, role and dependency traces, versions, deviations and handoff identifiers. The implementation team can then bind its running evidence to those obligations.

A local service directly under SEDM could meet the same objective using a separate table. That team must state its own identity and timing rules and demonstrate the isolation on which it relies.

## 15. Why the actual parent matters

A reader can encounter the word “optional” and infer that a system team may silently discard an inherited rule. The choice occurs when the team defines or revises the specialization. Once a specification names its parent, evaluate that version against the rules it claims to inherit. A change of parent requires an explicit new account. [R §11, P §§22–25]

### Nexora SAGE

[Nexora SAGE](https://github.com/muharremayici/nexora-sage) illustrates a program within a wider system. Its recorded system specification v1.0 names Software Product Architecture v1.0 as its immediate parent. The version of the software is a separate identifier. The cited [software v1.4.0 snapshot](https://github.com/muharremayici/nexora-sage/tree/9aecd7827682bbcc82230c085b1f29c4fc6ae772) has a specific recorded build check. [S §15, R §14]

| Scope | How far the retained evidence reaches |
|---|---|
| Program | **build_verified** applies to the recorded software provider in the reviewed source-checkout environment. |
| Composed system | **declared_mapping** covers the stated arrangement of people, AI, tools and the target repository. Runtime conduct requires evidence from those providers. |
| Product family | Reuse by another system, product success and sustained provision would each need their own evidence. |

The author developed both the theory and the software. Work on the software preceded the theory. The Bench and Field records are fictional and independent of the program. No SAGE source was used to generate them.

## 16. How a family claim can fail

Consider four judgments separately. Is the system eligible for this analysis? What evidence supports adaptation? Which architectural obligations does it satisfy? How did it perform against applicable rules? An incomplete record can leave one judgment open while supporting another. [T §§3–4, S §§4, 16]

| Dimension | A reason to challenge the claim |
|---|---|
| Concept | A purportedly complete family cannot locate Feedback in any product, platform or external arrangement. |
| Semantics | A team treats a dashboard as Reality, a roadmap as Purpose or every deployment as the whole meaning of Action. |
| Dependency | A station cites a successful verification but cannot connect it to the work under review. |
| Invariant | A report counts any captured observation as a revision of retained knowledge. |
| Traceability | A team claims the family version while silently removing an inherited acceptance condition. |

### When to revise the family

A new station address can be a local update. A change that allows two active orders with the same previously unique identity affects the shared assumption. Identify affected products, interfaces, retained replies and migrations. Compare compatibility, acceptance evidence and authority requirements. Record the change and preserve the older rules for earlier jobs. [P §§24–28]

A family can govern shared meaning without fixing the language, cloud provider, repository structure, release cadence or commercial strategy. The examples on these pages are choices to investigate.

## Appendix A. From conditions to a decision

Follow a proposed correction from the work that motivated it to the decision to run a pilot. The middle column gives places to inspect. A model can describe a provider or the evidence to seek. Testing the relation requires records of the actual work. [T §6, S Appendix A, P §§7–8]

| Relation | Where to inspect | Evidence question |
|---|---|---|
| E01 · Reality → Purpose | Operation → Product Purpose | Which actual reuse of local names motivated the family objective? |
| E02 · Purpose → Observation | Product Purpose → Observation | Why inspect both the issuing station and the consuming one? |
| E03 · Observation → Representation | Observation → Product Evidence | Did the stored origin come from this observation or a default? |
| E04 · Representation → Meaning | Product Evidence → Product Knowledge Synthesis | How was the repeated label interpreted in its own station? |
| E05 · Meaning → Knowledge | Product Knowledge Synthesis → Product Knowledge Corpus | Which comparison ruled out the earlier revision as the explanation? |
| E06 · Knowledge → Intent | Product Knowledge Corpus → Product Architecture / Design Model | Did the retained finding inform this particular proposed correction? |
| E07 · Intent → Reason | Product Architecture / Design Model → Product Inquiry / Research | Which alternatives were compared for that stated change? |
| E08 · Reason → Decision | Product Inquiry / Research → Product Context Model | What record connects the trade-off to the limited rollout? |

For E03, both stations might show J even though a default origin was inserted. An apparently complete row can misdescribe the observation that produced it. For E08, a record of options can survive without evidence that any of them informed the choice.

## Appendix A. From a decision to later work

The family can name different providers at either end of a dependency. Look for an actual connection at the interface before assigning the failure to the product or the platform. [E Appendix B, S Appendix A]

| Relation | Where to inspect | Evidence question |
|---|---|---|
| E09 · Decision → Action | Product Context Model → Deployment / Activation | Did the approval cover this product, station and action? |
| E10 · Action → Result | Deployment / Activation → Specification Model | Which observed state changed as a result of activation? |
| E11 · Result → Feedback | Specification Model → Feedback | Did the owner receive evidence about that change and its effects? |
| E12 · Feedback → Learning | Feedback → Learning | Which returned example led to the retained regression rule? |
| E13 · Learning → Capability | Learning → Capability Evolution | Did the revision improve provision on comparable later jobs? |
| E14 · Capability → System | Capability Evolution → Operation | Which people and services can sustain the check across shifts? |
| E15 · System → Reality | Operation → Operation | What changed for actual users when the service was reorganized? |

**Reading the last row.** The organized service and the actual situation in which it operates remain distinct. Both may be investigated in operation. A new routing practice can change which records an operator will encounter on the next shift.

### Other proposed relations

R01–R05 retain their candidate status. They concern Feedback to Observation, Learning to Representation, Capability to Observation, Knowledge to Purpose and Result to Intent. C01 locates Shared Reality as context for Reality. These entries remain separate from the fifteen principal relations.

## Appendix B. Check one reply at a time

The pair comparison tests which matches a rule admits. A second exercise fixes the request at Bench A. It reads a candidate reply and asks whether the service used a qualifying answer and whether that use was permitted. The clock and local fields come from the SEDM example. [S §§12–13]

| Cases | Change | What is supported? |
|---|---|---|
| 01 | The complete matching record | Timely use and permission. |
| 02–04 | Product, station or both differ | This reply does not qualify. |
| 05–06 | One origin value is missing | The available record leaves the match open. |
| 07 | One origin value is unknown and the station conflicts | The known conflict excludes the reply. |
| 08–13 | Change job, revision, duty, fixture, reference or time | Each change breaks a required condition. |
| 14 | A prohibited route was used | Qualifying use occurred. Permission failed. |
| 15 | The permission record is missing | Use is supported. Permission remains open. |
| 16 | The record of the reply is missing | Both judgments remain open. |

The second answer concerns a permitted matching use of this reply. A failed match does not establish that an operator broke a rule. The reader assumes the supplied times and origin are reliable. It considers no other route.

**Two checks on interpretation.** An incorrectly routed table can admit a different station’s reply. Falsely attributed origin values can pass the explicit comparison. The matching rule alone cannot establish trustworthy provenance.

The accompanying Python file verifies all sixteen pairs and sixteen separate reply cases. These are finite teaching examples. They supply no measured failure rate.

## Appendix C. Versions, decisions and interests

### Reading anchors

- **[T]** [Purpose-Driven Knowledge System Theory v1.10.29](https://github.com/muharremayici/pd-kst-cef/releases/tag/v1.10.29). Sections 3–7 provide the judgments, roles, dependencies and attribution conditions.
- **[R]** [PD-KSRM v1.3-ed.2](https://muharremayici.github.io/pd-kst-cef/pd-ksrm/). Sections 10–12 address specialization, parentage and the reach of evidence.
- **[E]** [Engineering Reference Model v1.3-ed.1](https://muharremayici.github.io/pd-kst-cef/erm/). Sections 8–15 cover governance, adoption and the measurement service.
- **[S]** [Software Engineering Domain Model v1.2-ed.1](https://muharremayici.github.io/pd-kst-cef/sedm/). The companion and job exercise accompany the approved SEDM v1.0.
- **[P]** Software Product Architecture, full specification v1.0. The author approved this exact text on 6 October 2026 as an optional intermediate specialization. Its header and §29 predate that decision.
- **[V]** Layered specialization view v2.1, approved with its rendering on 6 October. The original source retains its drafting label.

### Two earlier texts numbered v1.1

The short editorial text dated 5 October and the alignment candidate dated 7 October are distinct. The latter clarifies distributed provision, decisions and permission. Neither supersedes the approved full specification. This reading adds the family comparison, a proposed architectural mapping and evidence questions. The author approved this editorial companion and its supporting material for publication on 27 December 2026.

ChatGPT assisted with preparation, comparison and technical checks under the author’s direction. The author’s [disclosures](https://github.com/muharremayici/pd-kst-cef/blob/v1.10.29/DISCLOSURES.md) include self-funding and a potential commercial interest in Nexora SAGE.

**Suggested citation.** Ayıcı, M. (2026). *Software Product Architecture*. Editorial companion v1.2-ed.1, published edition.
