# Engineering Reference Model

Muharrem AYICI · 27 December 2026 · **Published** · Editorial companion v1.3-ed.1

[Read online](https://muharremayici.github.io/pd-kst-cef/erm/) · [Markdown](ERM_v1_3_ed1_EN.md) · [PDF, 27 pages](ERM_v1_3_ed1_EN.pdf) · [All layers](../../LAYERS.md) · [Parent architecture](../pd-ksrm/README.md) · [Theory v1.10.29](https://github.com/muharremayici/pd-kst-cef/releases/tag/v1.10.29)

Which finding led the team to change a rule? On a later shift, did anyone apply the same rule to the right job in time? Follow the measurement service in §14. Inspect the original figures at full size.

## Full model and governed view

- [ERM v1.0 contract](contracts/ERM_Reference_Model_EDITORIAL_v1_0.md) covers the knowledge and execution architectures. [Position diagram v2.1](figures/03_ERM_SPECIALIZATION_POSITION_VIEW_v2_1_REVIEWED.png) · [Mermaid](figures/03_ERM_SPECIALIZATION_POSITION_VIEW_v2_1_REVIEWED.mmd)
- [Governed Engineering Capability Evolution View v1.0](figures/ERM_Governed_View_v1_0_direct.pdf) describes governance, assessment, adoption and system evolution within ERM. [Large image](figures/ERM_Governed_View_v1_0_direct.png) · [Authoritative Mermaid](figures/ERM_Governed_Engineering_Capability_Evolution_View_v1_0.mmd)
- [Contracts and schemas](contracts/) include three marked reading copies. The full model, Part IV and the applied bridge omit private file references and archive checksums. Their normative requirements are preserved. The public file checksums identify these reading copies. Historical validation used the originals. The Part IV file is a reconstructed text accepted on 5 October 2026. Its missing predecessor has not been recovered. Source headers record the status at drafting. See Appendix D for the later decisions.
- [Source inventory](data/sources.csv) lists the 17 public source files and their checksums. [Alignment](data/alignment.csv) · [17 responsibilities](data/architecture.csv) · [15 roles](data/roles.csv) · [Dependencies](data/dependencies.csv)
- [Nexora SAGE](https://github.com/muharremayici/nexora-sage/tree/9aecd7827682bbcc82230c085b1f29c4fc6ae772) is one program example on the software branch. Its author also developed the theory. Product architecture is optional. See §15 for the scope of the software evidence.

## Reproduce the teaching cases

Run `python3 data/check_job.py` here with Python 3.9 or newer. [The synthetic record](data/job.json) defines the four result columns and twelve alternatives. A negative decision requires an explicit completeness assumption. The code only evaluates those declared records. [Appendix C results](data/declaration_checks.json) refer to different, historical validators. Their inputs and tooling remain internal.

Verify this folder using `sha256sum -c SHA256SUMS.txt`. The [citation](CITATION.bib) identifies this edition. The v1.0 contracts retain their separate identities.

## Engineering examples by role

### Role Reality

The actual fixture, item, configuration and working conditions. [Follow this role across layers](https://muharremayici.github.io/pd-kst-cef/layers/#role-reality)

### Role Purpose

Defensible classifications within the agreed scope and time. [Follow this role across layers](https://muharremayici.github.io/pd-kst-cef/layers/#role-purpose)

### Role Observation

Acquire the readings and context of the disputed job. [Follow this role across layers](https://muharremayici.github.io/pd-kst-cef/layers/#role-observation)

### Role Representation

Encode the job, fixture, reference and time in a record. [Follow this role across layers](https://muharremayici.github.io/pd-kst-cef/layers/#role-representation)

### Role Meaning

Determine whether the field identifies a fixture or a reference. [Follow this role across layers](https://muharremayici.github.io/pd-kst-cef/layers/#role-meaning)

### Role Knowledge

Assess which conclusion the records warrant under these conditions. [Follow this role across layers](https://muharremayici.github.io/pd-kst-cef/layers/#role-knowledge)

### Role Intent

Make the identity check usable on the next shift. [Follow this role across layers](https://muharremayici.github.io/pd-kst-cef/layers/#role-intent)

### Role Reason

Compare a display change, a revised procedure and assisted access. [Follow this role across layers](https://muharremayici.github.io/pd-kst-cef/layers/#role-reason)

### Role Decision

Choose a limited pilot, defer rollout or decline the change. [Follow this role across layers](https://muharremayici.github.io/pd-kst-cef/layers/#role-decision)

### Role Action

Deliberately change the pilot display under the chosen plan. [Follow this role across layers](https://muharremayici.github.io/pd-kst-cef/layers/#role-action)

### Role Result

The display now shows the reference identity at that station. [Follow this role across layers](https://muharremayici.github.io/pd-kst-cef/layers/#role-result)

### Role Feedback

Send information on the observed change to the review team. [Follow this role across layers](https://muharremayici.github.io/pd-kst-cef/layers/#role-feedback)

### Role Learning

Retain a revised rule after interpreting the job evidence. [Follow this role across layers](https://muharremayici.github.io/pd-kst-cef/layers/#role-learning)

### Role Capability

Repeat the required check in time across comparable eligible jobs. [Follow this role across layers](https://muharremayici.github.io/pd-kst-cef/layers/#role-capability)

### Role System

Coordinate access, review and handoff across people and tools. [Follow this role across layers](https://muharremayici.github.io/pd-kst-cef/layers/#role-system)
