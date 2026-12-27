# Software Product Architecture

Muharrem AYICI · 27 December 2026 · Editorial companion v1.2-ed.1 · **Published**

[Read online](https://muharremayici.github.io/pd-kst-cef/product-architecture/) · [Markdown](SPA_v1_2_ed1_EN.md) · [21-page PDF](SPA_v1_2_ed1_EN.pdf) · [All layers](../../LAYERS.md) · [SEDM](../sedm/README.md) · [ERM](../erm/README.md) · [PD-KSRM](../pd-ksrm/README.md) · [Theory](https://github.com/muharremayici/pd-kst-cef/releases/tag/v1.10.29)

When can a station rely on a reply labelled J? Compare four work orders, two products and two stations in §§12–14. The [software example](https://muharremayici.github.io/pd-kst-cef/sedm/#p13) supplies the earlier local job. [Nexora SAGE](https://github.com/muharremayici/nexora-sage/tree/9aecd7827682bbcc82230c085b1f29c4fc6ae772) is a separate example at the program level.

## Two paths

A system may inherit SEDM directly or through a reusable family model. [Two paths](figures/two-paths.png) illustrates this choice. [Layered view v2.1](figures/04_LAYERED_SPECIALIZATION_VIEW_v2_1_REVIEWED.png) and the [original Mermaid source](figures/04_LAYERED_SPECIALIZATION_VIEW_v2_1_REVIEWED.mmd) retain their historical drafting labels. See Appendix C for the subsequent approval.

The author approved the [full product model v1.0](contracts/SOFTWARE_PRODUCT_ARCHITECTURE_FULL_SPECIFICATION_v1_0.md) on 6 October 2026 as an optional specialization. The original heading and §29 predate that decision.

## Reproduce the comparison

Run `python3 data/scope_check.py` in this folder with Python 3.9 or later. Keep the [case inputs](data/cases.json) and [pair table](data/pairs.csv) beside the [script](data/scope_check.py). Expected counts of admitted pairs are 16, 8, 4 and 4 for the four methods. The same script checks sixteen separate reply records. These fictional examples assume reliable recorded origins and correct routing for the isolated design.

[29-section comparison](data/alignment.csv) · [22 entries across three regions](data/architecture.csv) · [15 roles](data/roles.csv) · [15 dependencies](data/dependencies.csv) · [Source list](data/sources.csv) · [BibTeX](CITATION.bib)

Check the distributed files with `sha256sum -c SHA256SUMS.txt`.

## Product examples by role

### Role Reality

Two installed products share a store and reuse local job names. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-reality) · [Software case](https://muharremayici.github.io/pd-kst-cef/sedm/#role-reality)

### Role Purpose

Keep a classification tied to the work that justified it. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-purpose) · [Software case](https://muharremayici.github.io/pd-kst-cef/sedm/#role-purpose)

### Role Observation

Inspect a station log and the work order behind a reply. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-observation) · [Software case](https://muharremayici.github.io/pd-kst-cef/sedm/#role-observation)

### Role Representation

Record the product, station, local job and times. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-representation) · [Software case](https://muharremayici.github.io/pd-kst-cef/sedm/#role-representation)

### Role Meaning

Recognize that two identical labels refer to different jobs. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-meaning) · [Software case](https://muharremayici.github.io/pd-kst-cef/sedm/#role-meaning)

### Role Knowledge

Retain the conditions under which a local lookup is reliable. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-knowledge) · [Software case](https://muharremayici.github.io/pd-kst-cef/sedm/#role-knowledge)

### Role Intent

Prevent replies from another station from qualifying here. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-intent) · [Software case](https://muharremayici.github.io/pd-kst-cef/sedm/#role-intent)

### Role Reason

Compare routing by station with carrying origin on each reply. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-reason) · [Software case](https://muharremayici.github.io/pd-kst-cef/sedm/#role-reason)

### Role Decision

Choose a limited rollout for Bench at one station. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-decision) · [Software case](https://muharremayici.github.io/pd-kst-cef/sedm/#role-decision)

### Role Action

Activate the approved lookup rule on that station. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-action) · [Software case](https://muharremayici.github.io/pd-kst-cef/sedm/#role-action)

### Role Result

The selected station now has a different effective setting. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-result) · [Software case](https://muharremayici.github.io/pd-kst-cef/sedm/#role-result)

### Role Feedback

Send the observed mismatch and its context to the responsible team. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-feedback) · [Software case](https://muharremayici.github.io/pd-kst-cef/sedm/#role-feedback)

### Role Learning

Retain a revised rule and a regression example for both products. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-learning) · [Software case](https://muharremayici.github.io/pd-kst-cef/sedm/#role-learning)

### Role Capability

Maintain reliable access to the matching check on later shifts. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-capability) · [Software case](https://muharremayici.github.io/pd-kst-cef/sedm/#role-capability)

### Role System

Operators, products and platform jointly maintain the service. [All layers for this role](https://muharremayici.github.io/pd-kst-cef/layers/#role-system) · [Software case](https://muharremayici.github.io/pd-kst-cef/sedm/#role-system)
