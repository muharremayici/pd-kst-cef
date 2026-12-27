# Implementation / Runtime Conformance Contract v1.1

> **Editorial reading copy.** The link to a private archive has been removed. All eleven numbered sections are retained. Original status labels refer to the tooling project. This copy documents the selected revision and confers no certification.

**Date:** 2026-10-06  
**Work item:** P0.3-R  
**Status:** IMPLEMENTED INTERNAL ASSURANCE REVISION — NOT HUMAN-SEALED  
**Predecessor:** retained P0 v1.0 contract and validator. This is additive; the old files are unchanged.  
**Normative scope:** rules for checking supplied evidence records against an independently supplied, version-pinned system-assurance specification. This document does not change the human-sealed PD-KST/CEF core.

## 1. Purpose and limits

A description of conformance is not evidence that an implementation conforms. Version 1.0 checked several declaration shapes, but could accept an empty acceptance list, an unresolved evidence reference, and equal hash strings without loading the referenced bytes. This revision implements the generic repair recorded in the prior findings.

The validator checks internal content integrity, reference resolution, obligation coverage, provider scope and selected explicit evidence assertions. It does not inspect arbitrary program behavior, authenticate an author, establish whether an entire real-world system satisfies the theory, or replace independent evaluation. `PASS` is a result of the specified checks, not an unrestricted conformance certificate.

## 2. Inputs and trust boundary

The caller supplies four independent inputs: a System Assurance Specification JSON file, its externally reviewed SHA-256, a claimant's profile JSON file, and a root directory containing retained evidence. A caller-selected timezone-aware evaluation timestamp controls freshness checks.

The specification digest SHALL come from the review context, not merely from copying a field supplied by the claimant. The validator reads the specification bytes and compares their digest to this caller input before using its contents. It then checks the profile's specification identity, version and digest against that already bound specification.

This separation prevents the profile from silently shrinking its own required criteria. It does not prevent a malicious or mistaken reviewer from approving a false specification. A supplied checksum provides integrity relative to a trusted expectation; it is not a signature or an independent source of authority.

The new specification is a machine projection of the existing narrative, not a replacement for it. Its projection accuracy must be reviewed. The narrative, parents and their version markers remain separately pinned. A matching marker is a reproducible reference check, not automated understanding of all narrative semantics.

## 3. Scope and claim levels

A profile may make multiple claims, each associated with a named scope, provider inventory, subject identity, revision and environment from the specification.

| Level | Meaning within the named scope | What it does not establish |
|---|---|---|
| `declared_mapping` | Required design mappings have accountable providers/components and bound documentary support. | Execution, effective human authorization, actual learning, durable capability or general correctness. |
| `build_verified` | Declaration requirements plus the scope's required pre-operational qualification evidence are supported. Software/tool providers require build, test and configuration evidence. Other provider types require explicit qualification evidence. | Complete operational behavior or production readiness. |
| `runtime_evidenced` | Earlier requirements plus deployment/activation and scoped runtime trace or operational-record evidence are supported for every participating provider. | Universal behavior, absence of defects, safety, authenticity or C11 validation. |

No scope may claim a level above the separately reviewed specification's ceiling. Stronger evidence for one software provider cannot raise the surrounding human–AI–organization system's level. Every participating provider of a higher composed claim must have qualification obligations; a software CI run cannot substitute for external-provider evidence.

`Runtime` here means the actual operational scope named in the evidence; it is not intrinsically synonymous with production. A laboratory run can support a laboratory-scoped claim. It cannot be relabeled as production or as a complete socio-technical episode.

The frozen SAGE example remains `declared_mapping` for the composed system and `build_verified` for the software provider. No new runtime promotion is made.

## 4. Canonical identity and obligation derivation

The shipped verifier is bound to the existing fifteen-role CEF registry and canonical spine by their retained SHA-256 values. It loads those files. This is domain-independent within that CEF baseline, not a general engine for arbitrary theories or silently revised registries.

All fifteen role identities must be accounted for, including in partial profiles. A partial profile can explicitly mark an optional role `not_provisioned`. Full and composed-full specifications require all roles and all fifteen spine dependencies. The closing Reality occurrence is not an extra role. Candidate, contextual and governance edges do not become required spine edges.

Roles, dependencies, architecture elements and interfaces each have unique specification IDs and one mapping-result row. Duplicate, unknown and missing IDs fail. Provider/component references resolve against the specification inventories. Components have pinned documentary/source locators; an external provider is explicitly external rather than silently considered part of the software process.

Role identity, provider identity and component identity remain distinct. This verifier checks the supplied mapping's consistency and documentary bindings, not its complete scientific or behavioral correctness.

## 5. Acceptance and applicability

The specification, rather than the profile, determines required acceptance IDs and the claim levels at which each applies. Every criterion associated with a claimed scope needs exactly one result row, even when it is not applicable at the requested level.

If a runtime-only criterion is not triggered, the result must be `not_applicable` with no proof references. It is reported separately from supported criteria and cannot increase an evidence-success count. If a criterion applies but evidence is unavailable, `not_established` is a valid informative outcome, not PASS. A missing result row is malformed/incomplete coverage and fails.

`SAGE-AC-01` through `SAGE-AC-10` are retained in the SAGE projection. AC-10's runtime condition is not triggered by a declaration-level composed claim; that does not mean runtime evidence exists.

## 6. Content-bound receipts

The profile identifies each receipt by a unique ID, relative path and SHA-256. The verifier opens the file and recomputes its hash. Receipt contents identify the evidence family, supported obligation IDs, provider IDs, scope, subject, observed time, origin and outcome. They also bind their source attachments by actual content digests.

A receipt may contain only three supported assertion operations: nonempty text containment, JSON-pointer equality, and JSON-array membership. No code, shell command, template or expression from an input file is executed. All assertions are evaluated against the retained attachment bytes. Every attachment must participate in at least one check.

For higher-level qualification, the specification declares required proof assertions covering the subject revision, each named environment dimension and an outcome. Those assertions must appear in an eligible supporting receipt and pass against its attachments. A receipt cannot remove its revision check or use another environment while continuing to qualify the same requirement. Explicit source facts remain domain-specific data; no SAGE run IDs are hardcoded in the generic engine.

Documentary review is accepted for declaration support but is not accepted as a build, runtime or authorization event. An authorization receipt requires content-bound authority data. These checks establish record consistency; they do not independently authenticate the underlying actor or source.

## 7. Time and origin

Receipts require timezone-aware timestamps. Future evidence is rejected relative to the caller's evaluation timestamp. A specification may impose a maximum age; evidence older than that ceiling is rejected. A historical audit can intentionally have no freshness expiration while still retaining its actual observation date and revision.

Origins distinguish historical CI, external records, local execution, documentary review and synthetic fixtures. Reusing an earlier CI record is not a fresh local SAGE test. No product execution was performed during this P0.3-R task.

Synthetic fixture results may pass the validator's test expectations but never produce a real `qualified_level`; the output instead labels `synthetic_test_level` and sets `real_evidence_claim=false`. Neither the synthetic education example nor its operational receipts describe real participants or outcomes.

## 8. Deviations and authority

The specification lists deviations, affected IDs, scopes, blocked levels, waiver policy and permitted reviewer identities. The profile must account for every deviation. An open deviation blocks the affected claim levels, not unrelated lower scopes.

The claimant cannot resolve a deviation by changing an `accepted` flag. A waiver or remediation review requires a passing authorization receipt containing the reviewer, deviation ID, exact specification digest, decision type and expiry. That authority object must be present in the actual bound attachment. Non-waivable deviations, unauthorized reviewers, missing authority data and expired waivers fail.

A mechanically valid authorization record is still not independently authenticated human authority. Establishing actual authority requires organizational controls outside this checker.

## 9. Result semantics

`PASS` means all implemented requirements for the requested scope/level are supported by the supplied records. `FAIL` means malformed input, inconsistency, a broken reference, a failed assertion, an explicit failed criterion, a blocking deviation or a prohibited promotion was found. `NOT_ESTABLISHED` means the structure is interpretable but an applicable claim lacks sufficient qualifying evidence.

The command exits 0, 1 and 2 respectively. A crash is not accepted as a valid negative-test result. The report includes per-scope results, criterion applicability, checked file digests and reason codes. `authenticity_verified`, `semantic_truth_verified` and `empirical_validation` remain false.

## 10. File handling and reproducibility

Evidence paths must stay inside the supplied root. Absolute paths, traversal, cross-platform drive paths and symlink indirection are rejected. Inputs are regular files of at most 16 MiB each. JSON parsing rejects duplicate keys and non-finite constants. Only the trusted bundled schemas are used; input records cannot provide a weaker schema.

This is an offline snapshot checker, not a hardened multi-tenant security service. The evidence root should remain quiescent during a run. Race-free hostile-filesystem operation, signature verification, remote resource retrieval, very large streaming artifacts and arbitrary executable evidence are outside this version.

## 11. Change control

The old P0 contracts and validator remain preserved. Existing human seals are unchanged. The new schemas, projections and tool have internal candidate/tooling authority only. No P3 approval, candidate-edge promotion, new role, SAGE implementation modification or C11 result is inferred.

A future revision must record compatibility effects, new predicates, evidence-scope changes and regression results. Adding a fixture or passing a schema does not by itself justify widening a scientific claim.
