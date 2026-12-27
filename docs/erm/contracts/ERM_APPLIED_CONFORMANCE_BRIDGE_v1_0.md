# ERM Applied Conformance Bridge v1.0

> **Public reading copy.** Internal record identifiers and archive checksums are omitted. The original governs historical validation. The requirements below are unchanged. See [the edition notes](../README.md).

**Date:** 2026-10-05  
**Status:** CURRENT EDITORIAL APPLIED-CONFORMANCE CANDIDATE — NOT HUMAN-SEALED  
**Upstream model:** `ERM_Reference_Model_EDITORIAL_v1_0.md`  
**Scoped sealed view:** [Governed Engineering Capability Evolution View v1.0](../figures/ERM_Governed_Engineering_Capability_Evolution_View_v1_0.mmd)  
**Cross-cutting contract:** `CROSS_CUTTING_AGENCY_AUTHORITY_ACCOUNTABILITY_CONTRACT_v1_0.md`

## 1. Purpose

This bridge makes the governed ERM view operationally checkable without changing its sealed topology. It maps CEF role occurrences and ERM mechanisms to explicit provider, authority, accountability and provenance declarations.

It is **not** a claim that every engineering organization must use identical job titles, boards, workflows or approval structures.

## 2. Upstream pins

The original profile pins the CEF role registry, the CEF edge registry, the ERM editorial full model and the sealed governed view. The four historical checksum values are omitted here. Do not substitute the checksums of the public copies for those original values.

## 3. Applied mapping

| ERM/CEF construct | Cross-cutting requirement in a governed applied profile |
|---|---|
| Governance & Assurance | governance source/policy plus authority and accountability bindings |
| Systemₖ | bounded system identity and provider set |
| Purpose | purpose steward; legitimacy/approval basis when required |
| Observation₁ / Observation₂ | provider + provenance; authorized access/method where governed |
| Representation / Meaning / Knowledge | provenance/stewardship; Knowledge Contract remains epistemic, not a decision-right substitute |
| Intent | committing provider/source must be traceable |
| Reason | provider/method/constraint trace; Reasoning Contract is not Decision authority |
| Decision | active `decide` permission plus accountable decision owner |
| Action | active `act` permission plus executor/provider and accountable action/impact owner |
| Hold / Monitor | active `hold` permission if used as governed decision state |
| Evaluation | evaluator/provider + criteria/provenance; evaluation itself does not authorize adoption |
| Validation Gate | explicit `validate_candidate` permission; epistemic validation decision recorded |
| Adoption Gate | explicit `adopt_candidate` permission; organizational adoption decision recorded separately |
| Institutionalization | `institutionalize` permission + accountable capability owner |
| Activation / Entry into Operation | `activate` permission + accountable system-version/rollback owner |
| Candidate / Validated / Backlog / Debt / Rejected | state change must trace to the decision/gate that produced it |
| Institutionalized Capabilityₖ₊₁ | capability owner/steward and provenance of adopted change |
| Prepared Systemₖ₊₁ | version identity, readiness evidence and activation authority |

## 4. Applied conformance levels

A profile may declare:

- `descriptive` — records cross-cutting metadata without governed-conformance claim;
- `governed_partial` — selected governed mechanisms are mapped; no full governed-view claim;
- `erm_governed_applied` — claims applied conformance to the named governed ERM view and therefore must satisfy C9 mandatory controls.

`erm_governed_applied` does **not** mean the organization is high quality, safe, legally compliant or successful. It means the declared profile preserves the scoped governance/authorization/accountability semantics checked by this bridge.

## 5. Mandatory controls for `erm_governed_applied`

The profile SHALL:

1. pin the four upstream artifacts above by SHA-256;
2. use only the 15 governed CEF role IDs for canonical roles;
3. keep Agency/Authority/Accountability outside the canonical role set;
4. declare providers and agency assertions;
5. provide active authority for Purpose approval/stewardship, Decision, Action, Hold (if used), Validation, Adoption, Institutionalization and Activation;
6. provide accountability bindings for Purpose, Decision, Action, capability change/adoption and system-version activation;
7. preserve separate Validation Gate and Adoption Gate records/permissions;
8. identify provenance/evidence for grants and bindings;
9. reject revoked/suspended/expired authority when referenced;
10. retain the Reality / Shared Reality distinction.

## 6. Non-conformance examples

- `Agency` listed as canonical role #16;
- Action executor has capability but no active Action authority in a profile claiming governed applied conformance;
- Decision is recorded with no accountable owner;
- Validation Gate is treated as automatic adoption authorization;
- Adoption Gate and Validation Gate are collapsed into one undifferentiated permission;
- activation authority is inherited implicitly from development capability;
- revoked authority remains referenced by a current Decision/Action;
- Shared Reality is used as the operational Reality role;
- accountability is assigned to a vague team label that is not a declared provider/boundary.

## 7. Relationship to ERM seal

The human-sealed ERM view remains authoritative for its topology and scope. This bridge interprets its explicit governance/authorization semantics into a machine-checkable declaration format. Any conflict with the sealed source is resolved in favor of the sealed source until an explicit human revision occurs.
