# Evidence across seven layers

EVIDENCE GUIDE  /  1.2

What decision are you making? Start with what the record supports. Open the questions that apply to your claim.

[Layer map](../../../LAYERS.md) · [O1](../o1/README.md) · [Application note](application.md) · [Fictional continuation](after-c/README.md)

### Apply the guide to another case

**For every review**

Identify the job and the claim. Write down the purpose, responsible actor, system boundary and observation window. Mark any choices made after seeing the outcome.

Which record supports which conclusion? Note any uncertainty and the judgments left unassessed.

<details>
<summary>If the scope changes</summary>

Keep a record of the initial boundary. Record the new evidence, date, reason for the change and affected judgments. Reassess those judgments within the revised boundary.

</details>

Stop when the record covers the claim and the applicable duties. A narrower review leaves contract and policy requirements in force.

**Choose by claim**

<details>
<summary>What prompted the change?</summary>

Name the event, duty and revision. Cite the records linking the same finding to the event and to the dated rationale for that revision. Note incomplete grounds and rival explanations. One event can yield two findings.

[Across every layer](#across-every-layer) · [Seven layers](#seven-layers)

</details>

<details>
<summary>Was the decision carried out?</summary>

Match provider, active version, action, acceptance test and effect to a single job. Who received the result? Separate decision from execution. Where a grant is required, check its source and validity at the time of action.

[Fifteen dependencies](#fifteen-dependencies) · [One incident](#one-incident)

</details>

<details>
<summary>Is there evidence of learning or retention?</summary>

Check retention and subsequent use separately. Keep the first eligible later opportunity, including missing results. State the comparison window. Include ties, failures and missing records.

[After the decision](#after-the-decision) · [Four judgments](#four-judgments)

</details>

<details>
<summary>How do I assess the whole case?</summary>

Eligibility for study · Learning maturity · Architectural conformance · Policy compliance. For each judgment give a conclusion, a supporting record, an alternative interpretation and the next observation that could change it. Name the first layer where a required link is missing. For full architectural conformance, check the immediate parent, version, 15 functions and 15 dependencies. A formal system specification accounts for all 15 roles even in a partial profile. Distinguish distributed and external provision, absence, exclusion and missing evidence.

[Four judgments](#four-judgments) · [Fifteen dependencies](#fifteen-dependencies)

</details>

[Seven layers](#seven-layers) · [Across every layer](#across-every-layer) · [One incident](#one-incident) · [Four judgments](#four-judgments) · [Fifteen dependencies](#fifteen-dependencies) · [After the decision](#after-the-decision)

## Seven layers

The original layer map uses several examples. A reporting service, Bench A and an author's software task are distinct units. A shared role name lets readers compare a question across them. It supplies no link between their events.

The software branch illustrates one path. For each step, carry forward the duty, the version and the responsible provider. If a family model is skipped, check the system specification against SEDM directly.

| Layer | Responsibility |
|---|---|
| [PD-KST / CEF](https://muharremayici.github.io/pd-kst-cef/paper.html) · v1.10.29 | Which finding changed which duty? Keep the event, rationale and later use identifiable. |
| [PD-KSRM](https://muharremayici.github.io/pd-kst-cef/pd-ksrm/index.html) · v1.0 · reading v1.3-ed.2 | Locate the providers. One function may be shared and one provider can serve several roles. |
| [ERM](https://muharremayici.github.io/pd-kst-cef/erm/index.html) · v1.0 · reading v1.3-ed.1 | Choose an intervention, check its authority and preserve a route for reporting its effects. The governed view covers part of ERM. |
| [SEDM](https://muharremayici.github.io/pd-kst-cef/sedm/index.html) · v1.0 · reading v1.2-ed.1 | Identify the software artifact, revision and verification step that carry the duty. |
| [Software Product Architecture](https://muharremayici.github.io/pd-kst-cef/product-architecture/index.html) · v1.0 · reading v1.2-ed.1 | Optional. Reuse a common contract across products when they share an obligation. A standalone system can inherit SEDM directly. |
| [System specification](https://muharremayici.github.io/pd-kst-cef/system-specification/index.html) · Generic candidate v1.0 · reading v1.0-ed.1 | Bind the obligation to a provider, interface, acceptance condition and exception for one system. |
| [Implementation and runtime](https://muharremayici.github.io/pd-kst-cef/implementation-runtime/index.html) · Evidence contracts v1.1 · reading v1.1-ed.1 | Read the record for that provider and version. Keep a declared assignment, build result and observed effect separate. |

SAGE is one program example. The original illustration is tied to v1.4.0. The later application note concerns static preflight with v1.10.0. The target application remains private. The two versions and the two systems must retain their own evidence.

### Application 01 · Trace decision M2 across the layers

<details>
<summary>Follow M2 across the seven layers</summary>

M1 selected an installation method. M2 addressed a compiler failure. M3 later reused a rule from M2 for a development tool. This retrospective reading of M2 checks whether the same obligation remains identifiable. It leaves the product’s origin and formal conformance open.

1. **PD-KST / CEF** · The feature imported a dependency missing from the root declarations. This finding motivated an explicit declaration. The earlier setup decision had its own grounds.
2. **PD-KSRM** · The assistant reviewed the import and graph. The author authorized a local trial. The compiler supplied an observation. These providers share the work.
3. **ERM** · Hold the package version fixed. Compare isolated copies and reverse the change. Keep the scope of approval separate from the test result.
4. **SEDM** · Trace the importing feature to the root declaration and lockfile. Both files changed together. Run the same compiler check on each copy.
5. **Software Product Architecture** · A family could require each importer to declare what it uses. This is a possible shared obligation. No adopted family contract was observed.
6. **System specification** · For this local trial the import must resolve on a fresh setup. A pass cannot settle whether all tests, export conditions or release criteria were met.
7. **Implementation and runtime** · The baseline failed. The candidate and a fresh copy passed. Reversal restored the error. This supports a local effect of the combined change. The effect of either file alone is open.

</details>

### Read back from a result

A separate trial found a chapter entry without confirming the expected text. Start with the record for that copy. Separate display, storage and successful retrieval in the acceptance condition. Revisit the parent only if the handoff lost a requirement. A local failure alone gives no reason to reopen the theory.

## Across every layer

**Boundary** · Fix the unit, providers, period and exclusions before judging an outcome. Identify the aim, the knowledge used and who could act. Shared Reality supplies context. It remains outside the fifteen roles.

**Conformance** · Name the immediate parent. Check concepts, meanings, dependencies, invariants and traceability. A complete row count can coexist with a missing function. A design assignment alone leaves actual provision open.

**Governance** · Ask who selected the course, who could authorize it at the time, who acted and who answered for the consequences. An unauthorized act can still occur. These questions cut across ERM.

**Evidence** · Check the record structure, bind it to a version and job, then examine what happened. Record the provider and environment for every result. An implementation record can inform any of the four judgments below.

These four checks guide the review. Section 3.3 of the theory gives the four judgments below. S5 records an earlier method. S14 distinguishes an unresolved rating from demonstrated absence. A function can be distributed and still be fully provided.

In the application case the author authorized a local trial. An assistant carried it out and returned the results. Preflight described scope. A separate local compiler recorded the error. Neither tool held approval authority. The record leaves production accountability unassessed.

Ask for the same finding on both sides. Which finding concerns this event? Which finding supports the change to this exact duty and version? A match is a common witness. It supports the documented reason. Whether the decision would have changed without it is a separate question.

## One incident

An operator proceeds despite a warning. A lead later receives a report and chooses to investigate. Which duty failed, which was fulfilled and which is still open? Follow the records in a fictional shift and a separate software case.

The published walkthrough follows history B. Here we follow history C. A is the operator, L the lead and U1 the reply for O1. Both histories require withholding D1. Only C gives A an early warning. In B its absence is stipulated. Identical record names in different histories cannot be joined.

<details>
<summary>Trace the six events</summary>

- 09.05 · **O1** · The order opens. The reply is bound to this order.
- 09.08 · **W1 · S1** · A knows L prohibited D1. The required hold is omitted.
- 09.09 · **D1** · A uses U1 without a grant.
- 09.10–09.11 · **I4** · The station classifies the use at 09.10. The team identifies it at 09.11.
- 09.12 · **F1** · A files the report on I4. Receipt is still open.
- 09.14 · **K1** · L receives F1 and chooses investigation. The original breach stands.

</details>

At 09.11 the report and receipt are still unavailable. At 09.12 filing alone leaves the response open. K1 supports an incident response at 09.14. It establishes neither an investigation result nor a repaired process.

**Distributed provision** · In C, A files F1 and L receives it. Separate actors can complete one return when both records point to the same incident.

**Missing evidence** · K1 records an investigation choice. C contains no investigation result. Seek that record before crediting a revision.

**Documented omission** · S1 records an omitted hold despite W1. The early response failed even though the incident was later acknowledged.

## Four judgments

In O1 history C the report reached the lead. The earlier unauthorized use still counts as a breach.

The build result changed at M2. M3 shows use of the rule in the same session. Retention remains open.

<details>
<summary>Compare the two cases</summary>

| Four judgments | O1 · History C · Fictional | Application 01 · First-party record |
|---|---|---|
| Eligibility for study | Bench A has a defined aim and responsible operator. L uses the incident report in choosing an investigation. The fictional boundary stays fixed even when A fails. | A local team sought reproducible setup and used the locked graph to choose an intervention. M2 is a retrospective case with a bounded comparison. |
| Learning maturity | L selected an investigation at 09.14. Its execution and any retained revision remain unobserved in C. | M2 informed M3 in the same session. Retention and use after handoff remain open. |
| Architectural conformance | The Bench A design covers twelve dependencies at design level. E12 and E13 are excluded. E14 is open. Full conformance remains unestablished. | The record supports a bounded comparison. It contains no complete claim about all roles, dependencies or providers. |
| Policy compliance | Route D1 was used without a grant. The earlier hold failed. The later incident response was supported by 09.14. The breach stands. | The author authorized isolated trials. Release approval was outside scope. A separate zero-warning gate remained unmet. |

</details>

### Application 01 · How far can the local record take us?

<details>
<summary>Test results, control copy and follow-up window</summary>

M1 established a working installation path. For M2 the compiler result changed, while the same 16 of 147 unit tests still failed and 6 of 9 browser checks passed on both copies under matched server settings. A separate 9 of 9 focused run covered the candidate alone. Static preflight recorded 66 then 67 direct declarations. Its scope warning remained. The compiler result was already known when this comparison was added. The default browser run on the candidate had timed out waiting for the server.

A separate control copy reproduced the import error on rebuild. M3 left rollback in the running environment untested.

The author and assistant knew the M3 error. As planned, the same operator consulted the M2 rule before acting in the same session. Reading the error alone could have led to the same decision. For retention, preserve the first naturally eligible authorized task from the later of 3 January 2027 at 22.00 Berlin time and 168 hours after recording the rule, through 27 March 2027 inclusive. Keep ties and unknown outcomes. No eligible task would leave use untested.

</details>

[Application note and limits](application.md)

## Fifteen dependencies

The 15 links are functional dependencies. A link can express a constraint or an enabling condition. They need no fixed timeline. Each row gives two readings and a separate Bench A design status. R01–R05, the five proposed returns, remain candidates.

<details>
<summary>Compare evidence for all 15 dependencies</summary>

| Fifteen dependencies | O1 · History C · Fictional | Application 01 · First-party record |
|---|---|---|
| [E01 · Reality → Purpose](https://muharremayici.github.io/pd-kst-cef/layers/#role-reality) · What actual constraint made this aim relevant? · Bench A, design only | Rival openings make the source of a reply consequential. O1 is the order under review. | The installation completed although an application import remained unresolved. |
| [E02 · Purpose → Observation](https://muharremayici.github.io/pd-kst-cef/layers/#role-purpose) · Which signals were selected for this purpose? · Bench A, design only | The aim is to use the reply only for the right opening and with permission. Check identity and grant separately. | The first question concerned setup. The compiler result arose after that choice. |
| [E03 · Observation → Representation](https://muharremayici.github.io/pd-kst-cef/layers/#role-observation) · Can the original observation be located in the record? · Bench A, design only | C records A’s awareness at 09.08 in W1. B has no earlier trigger by stipulation. | Preflight reported a scope gap. A separate compiler run produced the import error. |
| [E04 · Representation → Meaning](https://muharremayici.github.io/pd-kst-cef/layers/#role-representation) · Which interpretation of the record is warranted? · Bench A, design only | U1 identifies the reply. I4 identifies its prohibited use. F1 and K1 must refer to the same history and order. | The declaration, locked graph and compiler record describe different properties of one copy. |
| [E05 · Meaning → Knowledge](https://muharremayici.github.io/pd-kst-cef/layers/#role-meaning) · What can be used after testing that interpretation? · Bench A, design only | Knowing the source does not establish a grant. A missing grant record and an explicit denial require different descriptions. | An optional indirect package need not be available to a direct importer. |
| [E06 · Knowledge → Intent](https://muharremayici.github.io/pd-kst-cef/layers/#role-knowledge) · Which local change did that knowledge motivate? · Bench A, design only | W1 supports the duty to withhold D1. A’s personal aim cannot be read from that duty. I4 establishes a separate issue for the team. | M2 sought to restore resolution with the existing version. M3 tested how the rule applied to a tool. |
| [E07 · Intent → Reason](https://muharremayici.github.io/pd-kst-cef/layers/#role-intent) · What alternatives could deliver the intended change? · Bench A, design only | The lead could investigate or withdraw. K1 gives the choice. A comparison of the alternatives is unrecorded. | M2 kept the locked version. A fresh setup tests an environment explanation. Declaring the dependency tests the ownership explanation. |
| [E08 · Reason → Decision](https://muharremayici.github.io/pd-kst-cef/layers/#role-reason) · Which reasons were available before the choice? · Bench A, design only | F1 reached L by K1. The specific reason for preferring investigation over withdrawal remains open. | Before M2, the import, missing root entry and compiler error were known. The later reversal and preflight comparison cannot explain the earlier choice. |
| [E09 · Decision → Action](https://muharremayici.github.io/pd-kst-cef/layers/#role-decision) · What was chosen, permitted and actually done? · Bench A, design only | L prohibited D1. S1 documents the missed hold. A used U1 at 09.09. Execution of L’s later investigation choice is unknown. | The author permitted a local trial. The assistant tried the combined M2 change. Adoption and release remain outside scope. |
| [E10 · Action → Result](https://muharremayici.github.io/pd-kst-cef/layers/#role-action) · What consequence can be attributed to the act? · Bench A, design only | U1 was used and a classification followed. The use breached the prohibition. The sequence alone cannot establish that the reply changed the classification or caused harm. | The compiler passed on the candidate and a fresh copy. The same error returned on reversal. The lock changed too. |
| [E11 · Result → Feedback](https://muharremayici.github.io/pd-kst-cef/layers/#role-result) · Which result reached a responsible recipient? · Bench A, design only | F1 was filed at 09.12. At 09.14 K1 links L’s receipt to F1 and the same I4. | The assistant returned the M2 result to the author. A recorded rule was available at M3. Unresolved checks kept separate records. |
| [E12 · Feedback → Learning](https://muharremayici.github.io/pd-kst-cef/layers/#role-feedback) · Which finding prompted a revision that lasted? · Bench A, excluded | K1 establishes a response. A retained revision is stipulated only in the separate continuation. | The M2 rule was read before M3. The later retention check is still outstanding. |
| [E13 · Learning → Capability](https://muharremayici.github.io/pd-kst-cef/layers/#role-learning) · Could the retained change be used reliably under comparable demands? · Bench A, excluded | The original shift cannot demonstrate repeatability. A second success cannot replace an unknown first outcome. | M3 used a development dependency. No later series establishes reliable provision or improvement. |
| [E14 · Capability → System](https://muharremayici.github.io/pd-kst-cef/layers/#role-capability) · Who sustains authorized provision across jobs and shifts? · Bench A, open | The original record cannot establish coverage across shifts. A reserve in the continuation must serve the same order in time. | The author, assistant and tools supplied different functions. No independent handoff was observed. |
| [E15 · System → Reality](https://muharremayici.github.io/pd-kst-cef/layers/#role-system) · What changed for this order or its operating conditions? · Bench A, design only | D1 was used despite the prohibition. K1 cannot undo that fact. The additional effect of coordination is unresolved. | M2 changed local dependency resolution. No production effect or long-term continuity was observed. |

</details>

## After the decision

Six fictional continuations start at K1. The new duty D requires checking a grant before release. Finding a concerns a missing enforcement step and b a report label on the same incident. Only a is being traced to the revision D/V2. B here is a reserve operator. The original shift ends at K1 for this exercise.

In this exercise a missing grant requires a hold within 15 minutes. Check retention at least seven days after approval. Keep the complete list of comparable orders on days 10–30 inclusive, including ties. Require two distinct orders at least seven days apart for bounded repetition. Changing only a caption must leave all judgments intact.

<details>
<summary>Compare the changed record and new decision in six cases</summary>

| # | Initial intervention | Changed record | New decision |
|---|---|---|---|
| 1 | **Receipt, no result** · Find the investigation record | A dated finding a is supplied. | Seek the disposition of the reported finding |
| 2 | **Same event, different reason** · Correct the attribution to a | The complete reasons now cite a in place of b. | Check later use of the retained revision |
| 3 | **Retention without access** · Restore timely access | A gains timely access. | Look for execution after access is available |
| 4 | **An authorized reserve acts** · Keep the authorized reserve available | B’s authorization is removed. The hold still took effect. | Restore an authorized route |
| 5 | **Check O21, action O22** · Reconcile different order identifiers | The disposition names O21 instead of O22. | Credit a single matched intervention |
| 6 | **O21 outcome missing, O22 successful** · Seek O21’s result and preserve O22 | The missing O21 disposition is supplied. | Credit repetition on these two orders only |

</details>

A successful hold on O21 cannot establish prior capability or improvement. A missing result leaves the outcome open. An explicit omission establishes nonperformance. When the reasons list is incomplete, retain any positive citation and seek the missing context before completing this exercise.

[Read the six contrasts](after-c/README.md)

[Decision table (CSV)](after-c/results.csv)

## Sources and replay

Local checks compare the catalogue, evidence links, preserved O1 records and fictional decision contrasts. A clean run cannot establish what happened in a private application or certify a service.

From the repository root, run `python3 -B tools/verify.py` with Python 3.12. To replay only the continuation, run `python3 -B docs/layers/evidence/after-c/check.py`. Edit the [guide source](../../../tools/evidence_source.json) once. Run `python3 -B tools/build_layers.py` to generate both readings and the compatible data files [method.json](method.json), [guide.json](guide.json) and [labels.json](labels.json). The [catalogue](../catalog.json) supplies layer and role identities. [O1 history C](../o1/histories.json) supplies event times. [Bench A](../../implementation-runtime/data/dependencies.csv) supplies design status. Keep evidence for each case separate.

- [P3 v1.1 · Evidence retrieval and index size](../../research/p3/v1.1/reader/NOTE_EN.md)
- [Theory v1.10.29 · §§3, 5–7](https://github.com/muharremayici/pd-kst-cef/blob/0d9927d3881c93237f4be365d743bebc0aaf367d/reader/manuscript/PD-KST_Theory_v1_10_29.md)
- [S5 · Earlier method](https://github.com/muharremayici/pd-kst-cef/blob/0d9927d3881c93237f4be365d743bebc0aaf367d/reader/evidence/sources/method/Boundary_Analysis_Methodology_EDITORIAL_v1_1.md)
- [S14 · Handbook 1.1](https://github.com/muharremayici/pd-kst-cef/blob/0d9927d3881c93237f4be365d743bebc0aaf367d/reader/evidence/sources/amendments/BOUNDARY_ANALYSIS_EVALUATOR_HANDBOOK_v1_1_CORRECTION_CANDIDATE.md)
- [S14 · Reading corrections](https://github.com/muharremayici/pd-kst-cef/blob/0d9927d3881c93237f4be365d743bebc0aaf367d/reader/evidence/sources/amendments/PUBLICATION_CORRECTIONS_v1_3_3.md)
- [ERM · Authority and accountability](https://github.com/muharremayici/pd-kst-cef/blob/0d9927d3881c93237f4be365d743bebc0aaf367d/docs/erm/contracts/CROSS_CUTTING_AGENCY_AUTHORITY_ACCOUNTABILITY_CONTRACT_v1_0.md)
- [Bench A · Evidence scope](https://github.com/muharremayici/pd-kst-cef/blob/0d9927d3881c93237f4be365d743bebc0aaf367d/docs/implementation-runtime/data/dependencies.csv)
- [O1 · Files and replay](https://github.com/muharremayici/pd-kst-cef/blob/0d9927d3881c93237f4be365d743bebc0aaf367d/docs/layers/o1/README.md)
- [O1 · Original parent snapshot](https://github.com/muharremayici/pd-kst-cef/tree/39f48f849c4c228b9b502b672ed8beb117843183)
- [SAGE v1.4.0](https://github.com/muharremayici/nexora-sage/tree/9aecd7827682bbcc82230c085b1f29c4fc6ae772)
- [SAGE v1.10.0](https://github.com/muharremayici/nexora-sage/tree/aaecfa6abb9c774009a6a19a6da0967c8a332ba4)
