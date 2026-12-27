# ERM System / Reality Version Semantics v1.0

**Date:** 2026-10-05  
**Status:** A4 ERM COMPANION SPECIFICATION CANDIDATE — NOT HUMAN-SEALED

## 1. Independent indices

- `t` indexes operational Reality-state occurrences/cycles.
- `k` indexes active System versions.

There is no one-to-one `t ↔ k` mapping.

## 2. Core rules

1. Multiple `t` cycles MAY occur while active system version remains `k`.
2. `t` MAY advance because of external change even when the system takes no Action.
3. A candidate/institutionalization process MAY span multiple `t` cycles without changing `k`.
4. `Prepared Systemₖ₊₁` is a target version and is not active merely because it exists.
5. `k` advances only after successful Activation/Entry into Operation.
6. After activation, the generic current-system binding may again be written `Systemₖ` with the index rebased to the newly active version; version history SHALL still preserve the actual transition.
7. Activation itself is a lifecycle transition and does not substitute for canonical `Action → Result` in operational cycles.

## 3. Reality state semantics

- `Realityₜ`: current bounded operational state.
- `Realityₜ₊Δ`: intermediate/changed Reality after direct results, delayed outcomes, external effects or other changes.
- `Realityₜ₊₁`: a later operational state selected as the next cycle boundary.

The transition from one Reality state to another MAY occur with or without a System version change.

## 4. System version transition

A version-transition record SHOULD include:

- prior active system version;
- prepared target version;
- institutionalized capability set/change;
- activation attempt ID;
- activation authority;
- activation evidence;
- success/failure/abort state;
- effective time;
- rollback target where relevant;
- assumptions/evidence requiring revalidation.

## 5. Failed activation

Failed or aborted activation SHALL NOT advance the active `k` binding.

Partial deployment SHALL be represented explicitly; it SHALL NOT be silently treated as globally active Systemₖ₊₁.

## 6. Rollback

Rollback MAY restore a prior operational configuration/capability state, but version history SHALL not pretend the intervening attempt never occurred.

A rollback SHOULD preserve:

- triggering evidence;
- authority;
- affected components/boundary;
- target stable version/state;
- residual migration effects;
- verification after rollback.

## 7. Re-baselining after k-transition

A successful system-version change MAY invalidate assumptions, models, observations or evidence. The next operational cycle SHOULD identify what must be freshly observed/revalidated rather than carrying all prior knowledge forward silently.
