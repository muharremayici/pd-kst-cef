# Purpose-Driven Knowledge System Reference Model

Muharrem AYICI · Editorial companion v1.3-ed.2 · 27 December 2026

[Read the paper](PD-KSRM_v1_3_ed2_EN.md) · [PDF](PD-KSRM_v1_3_ed2_EN.pdf) · [Pages](https://muharremayici.github.io/pd-kst-cef/pd-ksrm/) · [All layers](../../LAYERS.md) · [Theory release](https://github.com/muharremayici/pd-kst-cef/releases/tag/v1.10.29)

A service adopts a safeguard. Can another shift perform it? §5 locates the responsibilities. §9 follows the actual duty. Appendices C–F cover the mapping, all fifteen dependencies, a worked handoff and limitations of declaration checks. The reporting and education examples are fictional. The author’s own software is an example at the implementation layer. The model requires no specific program.

## Authority and provenance

- [Section crosswalk](data/alignment.csv) · [Contract](data/PD-KSRM_Canonical_Reference_Model_EDITORIAL_v1_0.md) · The approval of 6 October 2026 (DEC-CANONICAL-CORE-SEAL-001) covers the exact v1.0 bytes. The earlier header is preserved. Its §10 records the state of work at consolidation.
- [Figure](figures/02_PDKSRM_REFERENCE_ARCHITECTURE_VIEW_v2_1_REVIEWED.png) and [Mermaid source](figures/02_PDKSRM_REFERENCE_ARCHITECTURE_VIEW_v2_1_REVIEWED.mmd) · DEC-RB03-DIAGRAM-SOURCE-RENDER-SEAL-001 covers view 02 in v2.1, including the preserved earlier header. The diagram is a selected view.
- [Mapping](data/pdksrm_architectural_mapping_registry_v1_0.json) · The 40 associations are editorial. [Role table](data/role_element.csv) and [dependency examples](data/dependencies.csv) make the distinction inspectable.
- [Registry comparison](data/registry_comparison.json) · The historical checker uses the original pins. Current readings of Decision, Action, E09 and E11 follow the paper. [Reading files](https://github.com/muharremayici/pd-kst-cef/tree/v1.10.29/reader/evidence/sources/amendments) keep their candidate labels.
- [Source inventory](data/sources.csv) · The SHA-256 values identify the versions used. Internal records are listed for traceability. The public theory collection may contain separately edited reading copies. A digest cannot replace access to the underlying record.
- [C7 observations](data/c7_results.json) · The earlier tool accepted four additional problematic declarations. The historic inputs and executable are outside this collection. Run `python3 data/check_example.py` from this directory for one new positive and four negative structural checks on a [fictional declaration](data/example.json). This small example does not reproduce the archived C7 program.

## Citing and checking

Use the [separate BibTeX entry](CITATION.bib). The [working paper](https://github.com/muharremayici/pd-kst-cef/blob/v1.10.29/reader/manuscript/PD-KST_Theory_v1_10_29.md) has its own citation. The theory release remains unchanged. This companion has no separate DOI or release tag. The author approved this text, its examples and the accompanying layer map for publication on 27 December 2026. The previous approvals are limited to the exact earlier items.

[Disclosures](../../DISCLOSURES.md) · [Reading and reuse](../../RIGHTS.md) · [Report a discrepancy](https://github.com/muharremayici/pd-kst-cef/issues/new)

From this directory use `sha256sum -c SHA256SUMS.txt`. The list excludes itself. No software product source, private review bundle or field data is included.
