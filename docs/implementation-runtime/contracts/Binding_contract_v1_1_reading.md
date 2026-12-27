# System Assurance Binding Contract v1.1

> **Editorial reading copy.** The internal specification filename and its checksum are omitted. The public software revision is retained. Original status labels refer to the tooling project. This copy documents the selected revision and confers no certification.

**Date:** 2026-10-06  
**Status:** ADDITIVE MACHINE-PROJECTION CONTRACT — NOT A NEW SYSTEM OR THEORY SEAL

## Why a separate projection exists

The prior system specification contract was narrative-oriented. The new checker cannot reliably infer all mandatory IDs, provider scopes and conditional requirements from arbitrary prose. A reviewed machine projection therefore exposes those obligations explicitly while preserving the original narrative bytes and status. It does not claim that parsing prose or matching headings automatically proves semantic parity.

## Specification contents

`system_assurance_specification.schema.json` defines identity/version/domain, narrative and parent references, a source-document inventory, lineage, current CEF registry pins, Reality/Shared Reality boundary statements, providers, components, claim scopes, obligation inventories, acceptance criteria and deviations.

Each source document has actual-byte SHA-256, identity marker and version marker. Each lineage entry resolves to a document with the same declared version. The last entry identifies the immediate parent; duplicate IDs and self-cycles are rejected. These are declared-lineage checks, not a proof that every possible intermediate layer is present or semantically correct.

Provider records distinguish software, tools, humans, organizations, physical systems and environments, with explicit local/external location. Components belong to providers and have source/documentary locators. A locator match identifies a retained reference; it does not establish implementation behavior.

Claim scopes define exactly which providers and subject revision/environment a claim includes. Qualification and runtime obligations are explicit. A provider scope has one provider; the system scope accounts for the complete declared provider inventory. Stronger composed-system claims require evidence obligations for all their providers, not merely the software provider.

## Profile contents

`implementation_evidence_profile.schema.json` defines the reviewed specification reference, dataset origin class, scoped claims, mapping results, receipt inventory, acceptance results and deviation results. A profile cannot add required roles, remove obligations, change acceptance applicability or define its own waiver authority.

The new schema intentionally rejects old v1.0 profile shapes. Migration requires explicit reconstruction against a separately reviewed specification; a mechanical rename of old `expected_sha256`/`observed_sha256` fields is insufficient.

## Receipt contents

`evidence_receipt.schema.json` defines record identity, evidence family, scope/provider coverage, supported obligation IDs, subject revision/environment, time/origin/outcome, attachments, assertions and limitations. Authorization data is optional except when a waiver or remediation result relies on it.

Raw logs remain raw logs. A normalized receipt states which retained facts were checked and what those checks mean. Matching hashes and assertions are not a signature or a chain of independent source authentication.

## SAGE migration

The SAGE example contains a new `SAGE-ASSURANCE` v1.1 machine projection of the unchanged system specification for the recorded software example. It binds the retrieved PD-KST, PD-KSRM, ERM, SEDM and Product parent documents. The machine projection is not human-sealed and is not retroactively part of the earlier system specification.

The original 15 role identities, 15 spine IDs, 12 `SYS-SAGE-*` elements, seven `IF-SAGE-*` interfaces and ten `SAGE-AC-*` obligations remain accounted for. New `CMP-*`, provider and scope IDs are bookkeeping identifiers, not new CEF concepts or implementation discoveries.

The public software subject remains commit `9aecd7827682bbcc82230c085b1f29c4fc6ae772`. Existing CI observations are reused with their original dates. The projection does not elevate the complete socio-technical system beyond declared mapping.

## Domain-independence demonstration

A second fixture uses an explicitly fictional education system with three providers, three elements, one interface and two acceptance criteria. Its qualification/runtime records are synthetic and remain labeled as such in outputs. This demonstrates that the code does not depend on SAGE-specific counts or names; it does not demonstrate empirical validity across educational systems or every domain.

## Migration rules

Preserve original bytes. Record the projection's exact digest separately. Review the provider/obligation map against the narrative. Keep historical and new evidence origins separate. Do not automatically promote a source-grounded declaration into a behavioral result. Treat later evidence/scope changes as a new reviewed projection or separately versioned evidence release.
