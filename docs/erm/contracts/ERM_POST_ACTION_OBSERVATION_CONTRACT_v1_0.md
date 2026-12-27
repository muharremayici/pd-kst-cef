# ERM Post-Action Observation Contract v1.0

**Date:** 2026-10-05  
**Status:** A4 ERM COMPANION SPECIFICATION CANDIDATE — NOT HUMAN-SEALED

## 1. Canonical identity

`Observation₂` in the sealed ERM view is a repeated occurrence of canonical **Observation**, not a new role.

It observes post-action / post-result Reality conditions that may include direct results, delayed outcomes, external changes and stakeholder/environment effects.

## 2. Required provenance fields

A governed post-action observation SHOULD identify:

- observation ID;
- observer/provider identity;
- observation authority or lawful/authorized basis where applicable;
- target Reality boundary;
- sensor/source/data origin;
- sampling/selection method;
- coverage and known blind spots;
- event/source time;
- observation time;
- latency;
- freshness/expiry;
- framing/context assumptions;
- raw evidence reference where preserved;
- Representation₂ output reference;
- provenance chain.

## 3. Separation from Representation and Meaning

Observation₂ acquires evidence/signals.

Representation₂ structures/encodes them.

Meaning₂ interprets them in context.

These SHALL remain distinguishable even when one technical component performs all three operations.

## 4. Attribution caution

Post-action change in Reality is not automatically caused by the system's Action. External drift, other actors, delayed effects and confounders MAY contribute.

Evaluation/Feedback SHOULD therefore preserve attribution uncertainty where causal evidence is incomplete.

## 5. Failure conditions

Examples:

- unknown observer/provider;
- unknown source/sensor;
- no time/freshness information when material;
- undocumented sampling that hides blind spots;
- Representation/Meaning silently treated as raw Observation;
- causal attribution asserted without supporting evidence;
- provenance broken before Feedback/Evaluation.
