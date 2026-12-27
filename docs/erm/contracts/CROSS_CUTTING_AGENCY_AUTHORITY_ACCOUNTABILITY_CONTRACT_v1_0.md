# Cross-Cutting Agency, Authority & Accountability Contract v1.0

**Date:** 2026-10-05  
**Status:** CURRENT EDITORIAL FORMALIZATION CANDIDATE — NOT HUMAN-SEALED  
**Scope:** Cross-cutting conditions over CEF/PD-KSRM/ERM roles, providers, decisions and system boundaries.  
**Non-expansion rule:** Agency, Authority and Accountability are **not** new CEF canonical roles.

## 1. Purpose

This contract operationalizes three concepts that recur across Boundary Analysis, Canonical Role Justification, the Structural Integrity audit, the C6 typed formalization and the human-sealed ERM Governed Engineering Capability Evolution View:

- **Agency** — who/what can meaningfully adopt or steward purpose, form intent, reason, decide, act or learn within a bounded context;
- **Authority** — who/what is permitted to make a bounded commitment, intervention, approval, hold, adoption or activation;
- **Accountability** — who/what remains traceably answerable for a bounded decision, action, consequence, governance choice or remediation obligation.

The contract prevents those concepts from being silently collapsed into canonical roles or into one another.

## 2. Governing position

The current evidence supports the following position:

1. Agency remains a **cross-cutting constitutive condition**, especially across Purpose, Intent, Reason, Decision, Action and persistent System identity.
2. Authority is a **governance/constraint relation**. It does not replace Decision or Action.
3. Accountability is an **answerability/traceability relation**. It does not imply that the accountable actor necessarily performed the Action or held the decision authority.
4. None of the three is promoted to a sixteenth CEF role.
5. Generic CEF full-core conformance does not automatically require one universal Agency/Authority/Accountability topology. Domain and governance context determine the appropriate realization.
6. A profile claiming conformance to the **governed ERM view** must make the relevant cross-cutting bindings explicit because governance and authorization are within that view's sealed scope.

## 3. Agency contract

Agency SHALL be represented on a **provider/actor/system-boundary**, not as a canonical-role identity.

An agency assertion SHOULD record:

- provider identity;
- agency mode: `direct`, `collective`, `delegated`, `functional_artificial`, or `none`;
- bounded scope;
- roles/mechanisms in which the provider participates;
- delegation source when delegated;
- evidence/provenance;
- known limitations.

Agency SHALL NOT be inferred merely from:

- physical state change;
- optimization;
- automated action selection;
- causal influence;
- possession of an Action implementation;
- or appearance in a system diagram.

A provider may realize Action without satisfying a strong agency interpretation if authority/intent/decision originate elsewhere. Such distribution must be traceable.

## 4. Authority contract

Authority is a bounded grant or standing to perform a governed operation.

Every authority grant used in a governed profile SHALL identify:

- grant ID;
- subject/provider;
- source or governing basis;
- permission(s);
- scope/boundary;
- status (`active`, `suspended`, `revoked`, `expired`);
- evidence/provenance;
- optional validity interval and delegation lineage.

Representative permissions include:

- `purpose_approve`;
- `observe`;
- `decide`;
- `act`;
- `hold`;
- `validate_candidate`;
- `adopt_candidate`;
- `institutionalize`;
- `activate`;
- `policy_update`.

Authority SHALL NOT be inferred from capability alone. "Can do" is not equivalent to "may do".

## 5. Accountability contract

Accountability SHALL identify an accountable provider for a bounded object or obligation, such as:

- purpose stewardship;
- decision;
- action;
- result/impact review;
- capability-change adoption;
- institutionalization;
- activation/system-version transition;
- remediation/rollback;
- learning/governance follow-through.

An accountability binding SHALL contain:

- binding ID;
- accountable provider;
- object type and target ID;
- scope;
- evidence/provenance;
- escalation/remediation rule when applicable.

Accountability SHALL NOT be equated with authority:

- the authorized decision maker and accountable owner may differ;
- execution may be delegated while accountability remains elsewhere;
- distributed accountability is permitted only when the distribution is explicit rather than leaving an orphan responsibility gap.

## 6. Cross-cutting role relations

| Canonical role | Agency relevance | Authority relevance | Accountability relevance |
|---|---|---|---|
| Reality | none by identity; providers are situated in it | access/intervention constraints may apply | consequences and boundary claims must remain traceable |
| Purpose | ownership/stewardship may express agency | legitimacy/approval may constrain Purpose | purpose steward is answerable for declared orientation |
| Observation | observer/provider may be human, machine or distributed | observation methods/access may be constrained | provenance and misuse responsibility may apply |
| Representation | provider may construct/maintain models | publication/change rights may apply | model ownership/provenance may apply |
| Meaning | interpretation may be agent-distributed | domain authority may constrain accepted interpretation | interpretive responsibility may be explicit in regulated domains |
| Knowledge | knowledge stewardship can be distributed | acceptance/use constraints may apply | claim/provenance stewardship may apply |
| Intent | strong agency discriminator | intent may require delegated/owned standing | commitment ownership should be traceable |
| Reason | reasoning may be human/artificial/distributed | permitted methods/constraints may apply | rationale/provenance responsibility may apply |
| Decision | agency expressed through commitment | `decide` authority is central in governed contexts | accountable decision owner required in governed profiles |
| Action | executor may differ from decision maker | `act` authority is central in governed contexts | action/impact accountability required in governed profiles |
| Result | not itself agency | — | consequence ownership/impact review may apply |
| Feedback | provider/collector may vary | access/audit rights may apply | ignored or mishandled feedback may create accountability |
| Learning | institutional/agent learning may express agency | authorized change boundaries may apply | follow-through responsibility may apply |
| Capability | agency may be enabled by capability but is not identical to it | capability use may be authorized or restricted | capability owner/steward may be accountable |
| System | persistent identity can carry collective/distributed agency | governance defines decision/action rights | system-level accountability structure belongs here |

## 7. Separation invariants

### AAA-INV-01 — No canonical-role expansion
`agency`, `authority`, and `accountability` SHALL NOT appear as canonical role IDs.

### AAA-INV-02 — Agency ≠ Authority
A provider's agency assertion does not itself grant permission.

### AAA-INV-03 — Authority ≠ Capability
Possessing technical capability does not constitute authorization.

### AAA-INV-04 — Authority ≠ Accountability
Granting a permission does not automatically define who remains answerable.

### AAA-INV-05 — Decision/Action separation retained
Authority metadata SHALL constrain Decision/Action; it SHALL NOT replace those roles.

### AAA-INV-06 — Delegation traceability
Delegated authority or agency SHALL identify the delegation source/boundary.

### AAA-INV-07 — No revoked authority use
A governed profile SHALL NOT rely on suspended, revoked or expired authority grants.

### AAA-INV-08 — Accountable-object trace
Every required accountability binding SHALL name the object/target for which answerability is asserted.

### AAA-INV-09 — Epistemic validation ≠ organizational adoption
Validation Gate and Adoption Gate may be held by the same provider, but their permissions, criteria and recorded decisions SHALL remain distinct.

### AAA-INV-10 — Profile boundary honesty
This contract formalizes cross-cutting governance; it does not by itself prove empirical Agency, legal authority, moral responsibility or organizational effectiveness.

## 8. Boundary Analysis relation

Boundary Analysis may continue rating **Agency boundary** separately from the 15 canonical roles. The rating is an empirical/classification judgment, not an automatic derivation from this metadata contract.

A machine-valid governance profile does not prove strong Agency in a scientific Boundary Analysis case.

## 9. C6 typed-formalization relation

This contract instantiates the C6 `governance_or_constraint` category and cross-cutting metadata layer. It does not alter the 15-role registry or canonical dependency spine.

## 10. ERM relation

For the human-sealed governed ERM view, this contract is applied through `ERM_APPLIED_CONFORMANCE_BRIDGE_v1_0.md` and the C9 machine profile. That bridge is an editorial conformance aid; it does not modify the sealed Mermaid source.
