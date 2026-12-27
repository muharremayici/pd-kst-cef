# Software Engineering Domain Model

Muharrem AYICI · 27 December 2026 · Editorial companion v1.2-ed.1 · **Published**

[Read online](https://muharremayici.github.io/pd-kst-cef/sedm/) · [Markdown](SEDM_v1_2_ed1_EN.md) · [21-page PDF](SEDM_v1_2_ed1_EN.pdf) · [All layers](../../LAYERS.md) · [ERM](../erm/README.md) · [PD-KSRM](../pd-ksrm/README.md) · [Theory](https://github.com/muharremayici/pd-kst-cef/releases/tag/v1.10.29)

Both stations received the release. Only one selected the new verification feature. Which evidence connects the revised duty to the next job?

## Authority and scope

The [full specification v1.0](contracts/SEDM_FULL_SPECIFICATION_v1_0.md) is the approved domain baseline. Its heading and §24 predate the approval of 6 October 2026. A separate decision accepted the [domain diagram](figures/05_SEDM_DOMAIN_VIEW_v2_1_REVIEWED.png) and its [Mermaid source](figures/05_SEDM_DOMAIN_VIEW_v2_1_REVIEWED.mmd). Those files retain the original drafting labels. See Appendix C for the status of the 7 October interpretation and of this reading.

The measurement service continues the [ERM case](https://muharremayici.github.io/pd-kst-cef/erm/#p15). [Nexora SAGE](https://github.com/muharremayici/nexora-sage/tree/9aecd7827682bbcc82230c085b1f29c4fc6ae772) is a separate example at the program level. Section 15 states which evidence accompanies that example and why a product architecture is optional.

## Reproduce the teaching exercise

Run `python3 data/receipt_check.py` in this folder with Python 3.9 or later. [Sixteen synthetic records](data/cases.json) give expected judgments for the [check](data/receipt_check.py). [Appendix B results](data/inventory_checks.json) refer to a separate internal declaration exercise.

[24-section comparison](data/alignment.csv) · [19 entries across three regions](data/architecture.csv) · [15 roles](data/roles.csv) · [15 dependencies](data/dependencies.csv) · [Public source list](data/sources.csv) · [BibTeX](CITATION.bib)

Check the distributed files with `sha256sum -c SHA256SUMS.txt`.

## Software examples by role

### Role Reality

The fixture in place, the running build and the active setting. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-reality) · [Engineering case](https://muharremayici.github.io/pd-kst-cef/erm/#role-reality)

### Role Purpose

Keep each classification attributable to the correct setup. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-purpose) · [Engineering case](https://muharremayici.github.io/pd-kst-cef/erm/#role-purpose)

### Role Observation

Read the station identifier and the receipt for the job. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-observation) · [Engineering case](https://muharremayici.github.io/pd-kst-cef/erm/#role-observation)

### Role Representation

Store the pair, time, job and instruction revision. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-representation) · [Engineering case](https://muharremayici.github.io/pd-kst-cef/erm/#role-representation)

### Role Meaning

Determine which physical setup the two identifiers denote. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-meaning) · [Engineering case](https://muharremayici.github.io/pd-kst-cef/erm/#role-meaning)

### Role Knowledge

Accept a bounded explanation after checking rival accounts. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-knowledge) · [Engineering case](https://muharremayici.github.io/pd-kst-cef/erm/#role-knowledge)

### Role Intent

Make revision 4 usable for jobs on the incoming shift. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-intent) · [Engineering case](https://muharremayici.github.io/pd-kst-cef/erm/#role-intent)

### Role Reason

Compare an automatic check, an assisted route and a hold. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-reason) · [Engineering case](https://muharremayici.github.io/pd-kst-cef/erm/#role-reason)

### Role Decision

Select an assisted check for the pilot. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-decision) · [Engineering case](https://muharremayici.github.io/pd-kst-cef/erm/#role-decision)

### Role Action

Enable the receipt comparison for the selected station. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-action) · [Engineering case](https://muharremayici.github.io/pd-kst-cef/erm/#role-action)

### Role Result

The station now runs with the selected setting. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-result) · [Engineering case](https://muharremayici.github.io/pd-kst-cef/erm/#role-result)

### Role Feedback

A matched trace of that state returns to the review group. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-feedback) · [Engineering case](https://muharremayici.github.io/pd-kst-cef/erm/#role-feedback)

### Role Learning

The team retains a revised rule for verifying active settings. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-learning) · [Engineering case](https://muharremayici.github.io/pd-kst-cef/erm/#role-learning)

### Role Capability

The service can repeat the check on comparable jobs in time. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-capability) · [Engineering case](https://muharremayici.github.io/pd-kst-cef/erm/#role-capability)

### Role System

Coordinate release, access, verification and handover. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-system) · [Engineering case](https://muharremayici.github.io/pd-kst-cef/erm/#role-system)
