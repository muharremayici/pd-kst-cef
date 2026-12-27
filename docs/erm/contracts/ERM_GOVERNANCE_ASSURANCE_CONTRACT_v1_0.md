# ERM Governance & Assurance Contract v1.0

**Date:** 2026-10-05  
**Status:** A4 ERM COMPANION SPECIFICATION CANDIDATE — NOT HUMAN-SEALED  
**Parent view:** `ERM — Governed Engineering Capability Evolution View v1.0`  
**Related contract:** `CROSS_CUTTING_AGENCY_AUTHORITY_ACCOUNTABILITY_CONTRACT_v1_0.md`

## 1. Purpose

This companion defines the governance/assurance concerns represented by the sealed ERM view without adding canonical CEF roles.

Governance & Assurance is a cross-cutting engineering mechanism. It constrains roles, mechanisms, gates and lifecycle transitions; it does not replace Purpose, Decision, Action, Feedback, Learning, Capability or System.

## 2. Required governance dimensions

A governed ERM realization SHOULD make the following explicit where applicable:

- legitimate purpose authority;
- decision rights;
- action/intervention authority;
- observation/data-acquisition authority;
- validation authority;
- adoption authority;
- institutionalization authority;
- activation authority;
- emergency disablement / rollback authority;
- ethics and rights constraints;
- safety constraints;
- risk criteria;
- compliance obligations;
- auditability and provenance;
- accountability for decisions, actions, capability changes and system versions.

## 3. Separation invariants

- epistemic validation ≠ organizational adoption;
- adoption ≠ successful institutionalization;
- institutionalization ≠ activation;
- capability to act ≠ authority to act;
- authority to act ≠ absence of accountability;
- emergency authority does not erase later review/accountability;
- governance criteria do not become new CEF canonical roles.

## 4. Emergency authority

Emergency intervention MAY use a pre-authorized bounded path. The path SHALL identify:

- triggering condition;
- authorized provider/role;
- permitted actions;
- scope and expiry;
- evidence preserved during/after use;
- mandatory post-event review;
- rollback/disablement authority where relevant.

## 5. Assurance evidence

A conformance claim SHOULD preserve evidence for:

- authority grants and status;
- policy/constraint version;
- gate decision and rationale;
- evidence/provenance used;
- exception or emergency invocation;
- accountable owner;
- downstream state/version change.

## 6. Boundary

This contract does not establish legal validity, ethical acceptability, safety certification or regulatory compliance by itself. It specifies what a governed ERM profile must make explicit and traceable.
