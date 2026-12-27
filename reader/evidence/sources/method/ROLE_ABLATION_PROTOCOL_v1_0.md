**Historical reading copy.** Internal paths in parentheses refer to the v1.10.24 selection. Wording and section references follow the original edition.

# Independent Canonical Role-Ablation Protocol v1.0

**Date:** 2026-10-05  
**Status:** EXECUTION-READY PROTOCOL CANDIDATE — NO EMPIRICAL RESULTS

## 1. Research question

Does removing a canonical role reduce useful explanatory/diagnostic information beyond what can be recovered by the remaining roles and relations?

## 2. Primary design

For each evaluated case, compare:

- full 15-role CEF representation;
- fifteen single-role ablations, each removing exactly one role identity while permitting the remaining model to be expressed as strongly as possible.

The comparison SHALL not punish an ablation simply for violating the current CEF definition. It evaluates practical information loss.

## 3. Primary outcome dimensions

Independent reviewers score each representation for:

- explanatory coverage;
- distinction of known failure modes;
- causal/dependency trace clarity;
- ability to distinguish superficially similar states;
- diagnostic actionability;
- contradiction introduced by collapse/reassignment;
- parsimony / conceptual cost.

## 4. Distinct-loss test

Ablation supports a role's independent utility only when removal produces a loss that cannot be adequately recovered by:

- relabeling a neighboring role;
- adding an ordinary property/quality;
- using an existing edge;
- using an existing cross-cutting condition;
- using a simpler competing model construct.

## 5. Predefined neighboring-risk pairs

The study SHALL pay special attention to distinctions repeatedly identified in prior work:

- Reality vs Observation;
- Observation vs Representation;
- Representation vs Meaning;
- Meaning vs Knowledge;
- Purpose vs Intent;
- Knowledge vs Reason;
- Reason vs Decision;
- Decision vs Action;
- Action vs Result;
- Result vs Feedback;
- Feedback vs Learning;
- Learning vs Capability;
- Capability vs System.

## 6. Randomization and blinding

Presentation order of full and ablated representations SHOULD be randomized and masked when feasible. The evaluator SHALL not receive the expected ablation consequence.

## 7. Interpretation

Evidence that an ablation causes little/no loss weakens irreducibility for that role and triggers review. Evidence of loss supports independent utility but does not by itself prove universal necessity.
