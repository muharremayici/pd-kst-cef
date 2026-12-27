# Which finding changed the decision?

PD-KST / CEF · Application note 01 · v1.1.1 · 27 December 2026

A package manager completed an installation. The compiler then stopped at an import in an export feature. Both observations are true. They answer different questions about the same application. Which one warrants changing the setup instruction, and which one warrants changing the dependency declaration?

This is a first-party account of maintenance in a private TypeScript application. The work took place in isolated local copies. The guide uses the existing records. The application and research programme share an author. An AI assistant helped prepare the records and ran local checks. The account omits source code, project identifiers, product data, raw logs and private links. Readers can inspect the inference and its limits. Independent replay of the private build would require the original materials.

## Three decisions

| Duty | Evidence available to the decision | Action and result | What would weaken the inference? |
|---|---|---|---|
| M1 · Choose a reproducible installation path | The declared manager, lock and automation agreed despite inconsistent instructions. | The next authorized local installation used that manager and a frozen lock. Installation completed. | A different package root or a conflicting automation requirement. |
| M2 · Declare a dependency used by application code | The feature imported a package directly. The root omitted it. The locked graph supplied it indirectly through an optional route. The compiler could not resolve the import. | A local candidate declared the existing version at the root and updated the lock. The type check and build passed. | A clean baseline that already passed, recurrence under the changed declaration or failure of reversal to recover the original error. |
| M3 · Apply the ownership check to a tool | A different known failure concerned a configuration import. A record created from M2 was consulted before trying the change. | The same ownership check selected the development dependency group. The linter reached the files. A separate zero-warning requirement still failed. A separately rebuilt control copy reproduced the import error. M3 did not test a rollback in the running environment. | No dated link to the rule before the choice, or the same import error after the change. |

The decision about installation preceded the local compiler result. That result cannot have supplied the reason for M1. For M2, the matching finding concerns a particular import and its missing owner. A scope warning from a separate analysis tool cannot take its place. M3 needs its own observation of a tool import. The recorded rule connects two distinct incidents. The second import had already been identified when the reuse check was set up.

## Which finding travels?

For M2 the same finding must appear in both the description of the failure and the grounds for the changed declaration. The feature imported a dependency missing from the root declarations. This match supports the stated reason. A compiler error without that ownership link would leave the reason open. The result of reversal bears on the effect of the intervention. It became available later.

## What was observed

The original worktree failed the compiler check. The changed copy passed, a fresh copy with the same change passed, and reversal reproduced the same error. Clean installations used the same tool versions with dependency scripts disabled. The two-file change also changed optionality in the lock. The comparison identifies the local effect of that combined intervention. It does not isolate a single line of the lock or imply that every project should pin this way.

The original and changed copies had the same 16 failing unit tests out of 147. The default browser run on the candidate timed out while waiting for the server. With matched local server settings, six out of nine existing checks passed on each copy. A separate, focused check on the changed copy exercised synthetic wide, tall and missing-target cases across three engines. All nine checks passed and six documents were inspected. There was no corresponding focused run on the original copy. A whole-product acceptance claim would exceed these observations. Subsequent local experiments changed both code and tests on separate copies. Their positive counts cannot be combined into one build result. A further check found that visible text could not be confirmed in the expected stored record. Persistence remained unresolved outside this bounded trial.

[SAGE v1.10.0](https://github.com/muharremayici/nexora-sage/tree/aaecfa6abb9c774009a6a19a6da0967c8a332ba4) served as a program-level example of static preflight. It reported 66 direct declarations before the change and 67 after it. Effective coverage stayed at 401 out of 411 supported items and the scope warning remained. The native execution field stayed at `not_run`. The before/after preflight comparison was added after the compiler outcome was known. Preflight ran no application tests. The assistant ran the local checks separately. The [earlier program example](https://github.com/muharremayici/nexora-sage/tree/9aecd7827682bbcc82230c085b1f29c4fc6ae772) remains attached to its original version.

## Read the case through seven layers

| View | Question for this record |
|---|---|
| PD-KST / CEF | Which dated finding motivated a change to which duty? |
| PD-KSRM | How are observation, records, choice and enactment provided across people and tools? |
| ERM | Which intervention was authorized, what was held constant, and what was reversed? Governance covers only part of that engineering question. |
| SEDM | Which importer owns the dependency and what does the downstream command establish? |
| Software product architecture, optional | Could a family contract assign dependency ownership by use? This is a proposed reading. No adopted family contract was observed. |
| System specification | What must count as a pass for installation, compilation, export or release? The distinctions here are local criteria. |
| Implementation and runtime | Which commands and browser cases actually ran on which copy? |

## Role and evidence ledger

| Roles | Trace in this case |
|---|---|
| Reality · Purpose · Observation | The fixed tree and local environment constrained reproducible preparation. A clean install and a compiler error were observed separately. |
| Representation · Meaning · Knowledge | Command records and the dependency graph distinguished an indirect package from one declared by its importer. The resulting rule requires checking ownership and scope. |
| Intent · Reason · Decision | Restore local resolution, compare rival environment explanations and authorize only an isolated change. |
| Action · Result · Feedback | Apply and reverse a small change, compare the outcomes and carry unresolved failures into separate records. |
| Learning · Capability · System | A recorded rule was reused promptly. Persistence, reliable provision by other operators and continuity across work periods remain unresolved. |

The initial selection predated local execution. The import failures were already known before their respective interventions. The seven-layer interpretation is retrospective. M3 was named before its intervention. Its error was already known. The same operator was prompted to consult the rule during the same session. There was no blind selection. A shorter reading of the error could have recommended the same change. The record supports a trace of use. It supplies no causal advantage over that simpler reading.

**Four separate judgments.** The identifiable goal, operator and knowledge used in the choice support a bounded retrospective study. Learning maturity remains open. Full architectural conformance is unassessed. Authorization concerned local trials only. It cannot certify release policy compliance.

**Next observation.** Use the later of 3 January 2027 at 22.00 Berlin time and 168 hours after the rule was recorded. Through 27 March 2027 inclusive, preserve the first naturally occurring authorized maintenance task with a new missing direct import and an untried intervention. Preserve all ties. Keep the first task even if its outcome is unknown. If no eligible task occurs, later use remains untested. Check whether a responsible operator could retrieve the rule, used it for the same duty and had timely access. A later successful task must keep its own identity.

[Theory v1.10.29](https://github.com/muharremayici/pd-kst-cef/releases/tag/v1.10.29) · [Seven-layer map](https://muharremayici.github.io/pd-kst-cef/layers/) · [Fictional O1 example](https://muharremayici.github.io/pd-kst-cef/layers/o1/)

[Return to the evidence guide](README.md)
