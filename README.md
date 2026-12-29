# Purpose-Driven Knowledge System Theory

**Muharrem AYICI** · Independent Researcher · Working paper v1.10.29 · 27 December 2026

[Paper and abstract](https://muharremayici.github.io/pd-kst-cef/paper.html) · [PDF](reader/manuscript/PD-KST_Theory_v1_10_29.pdf) · [One-page guide](reader/guide/PD-KST_Reader_Guide_v1_6_29.pdf) · [Interactive site](https://muharremayici.github.io/pd-kst-cef/) · [Release files](https://github.com/muharremayici/pd-kst-cef/releases/tag/v1.10.29)

A shift remembers the rule for checking a warning. The operator cannot open the record it requires. Would a reminder help? Did the service lose a working route, never provide one, or still have a way to make the check?

Purpose-Driven Knowledge System Theory (PD-KST) connects a system’s commitments to the decisions it makes and the changes it can sustain. The paper follows a hypothetical reporting service across two shifts. It asks which finding led to a new duty, whether anyone carried out that duty and what would allow another shift to do so.

**Working paper.** Peer review and independent empirical validation are pending. The studies are proposals. The examples disclose answers and are unsuitable for blind testing.

<!-- LAYERS:BEGIN -->
## Follow the architecture

[All layers and 15 roles](LAYERS.md) · [Interactive guide](https://muharremayici.github.io/pd-kst-cef/layers/) · [Evidence across seven layers](docs/layers/evidence/README.md) · [O1 worked example](https://muharremayici.github.io/pd-kst-cef/layers/o1/) · [PD-KSRM v1.3-ed.2](docs/pd-ksrm/README.md) · [Companion PDF](docs/pd-ksrm/PD-KSRM_v1_3_ed2_EN.pdf) · [ERM v1.3-ed.1 · Published](docs/erm/README.md) · [SEDM v1.2-ed.1 · Published](docs/sedm/README.md) · [Product architecture v1.2-ed.1 · Published](docs/product-architecture/README.md) · [System specification v1.0-ed.1 · Published](docs/system-specification/README.md) · [Implementation and runtime v1.1-ed.1 · Published](docs/implementation-runtime/README.md)

PD-KST and its CEF core supply the theory. PD-KSRM organizes the architectural responsibilities. One engineering branch continues through ERM and SEDM. A system specification may inherit SEDM directly or use a product architecture. Each document keeps its own scope and version. The final layer asks which providers supplied evidence of actual work. The original [theory release](https://github.com/muharremayici/pd-kst-cef/releases/tag/v1.10.29) stays fixed.

**Program example** · [Nexora SAGE](https://github.com/muharremayici/nexora-sage) · [Reviewed software snapshot](https://github.com/muharremayici/nexora-sage/tree/9aecd7827682bbcc82230c085b1f29c4fc6ae772) · [What the evidence covers](https://muharremayici.github.io/pd-kst-cef/pd-ksrm/#p15)
<!-- LAYERS:END -->

## Why fifteen roles?

CEF maps fifteen functional roles and their dependencies. Learning and Capability are separate because a team may retain a rule without having the means to follow it. A shorter form could preserve the same distinction in two fields.

The cycle closes with **System → Reality** (E15). A rule adopted on one shift becomes a condition the next shift faces. Shared Reality is the wider context in which the service and its customers can refer to the same delivery.

The structural review (S8) considered each role’s removal and the meaning a merger might erase for **19 of 105 pairs**. A separate exercise (S16) merged the labels of **all 105 pairs**, one pair at a time, to check which evidence cards came up first. Some mergers helped and others hurt. The minimum number of roles remains open.

See the [105-pair table](tables/fixed-pairs.csv), [English evidence guide](ROLE_EVIDENCE.md) and [original S8 review in Turkish](reader/evidence/sources/historical/CEF_Structural_Integrity_Irreducibility_NonExpansion_Audit_Report_EDITORIAL_v1_1.md).

## What the evidence supports

- **Tracing a duty.** Of 135 possible records, 103 pass two local checks. In eight of those 103, no relevant finding informed a duty that staff performed. The enumeration assumes complete records. An ambiguous reference to a paragraph may leave the answer open. [Inspect record 20](https://muharremayici.github.io/pd-kst-cef/#records?record=20).
- **Detecting a missed repair.** A programmed rule deliberately drops the second repair and scores 96/128 overall but 0/32 on double faults. Direct lookup and matching links agree by construction on complete, one-to-one mappings. The 128 variants count 64 distinct inputs twice. [Check the assigned scores](reader/evidence/paired87.json).
- **Finding evidence.** With four cards and the base ranking, CEF15 and the four-heading index (PKAF4) both succeed on 21 questions. Four more are solved only by CEF15 and three only by PKAF4. With six cards and a weighted ranking, PKAF4 leads 31 to 30. These comparisons use 18 familiar cases. They cannot establish field performance. [Compare the rankings](https://muharremayici.github.io/pd-kst-cef/#retrieval?rank=weighted&cards=6).

**Related research note:** [P3 v1.1 · When does a shorter index still find both records?](docs/research/p3/v1.1/reader/NOTE_EN.md) ([reader package and checks](https://muharremayici.github.io/pd-kst-cef/research/p3/v1.1/)).

## What would a fair comparison ask?

Investigators can already trace requirements and check implementation. Section 10.3 proposes adding CEF to an established combination of tools and comparing that combination with and without the map. A separate study would give reviewers either a compact record or a CEF map alongside the same tools. Both questions concern decisions and the work of reaching them. Neither is settled by the calculations above.

## Inspect the reasoning

| Question | Where to look |
| --- | --- |
| How do the roles fit together? | [Manuscript source](reader/manuscript/PD-KST_Theory_v1_10_29.md) §§5–6 and [descriptions of both figures](reader/figures/README.md) |
| Which changes made it into practice? | §7.1, Appendix D and the [135 records](reader/evidence/identity-11029.csv) |
| Does the comparison depend on the search budget? | [Calculation guide](reader/evidence/reading-11029.md) and [ranks](reader/evidence/ranks.csv) |
| Which sources support the claims? | [Source catalogue](reader/evidence/sources/README.md), [literature record](reader/evidence/literature.md) and [access table](reader/evidence/reference-access.md) |
| What evidence could change the account? | [Independent study designs](reader/evidence/programme-11029.md) |
| What changed in this version? | [Change log](reader/CHANGELOG.md) and [earlier editions](reader/history/README.md) |

## Reproduce the internal checks

For the entire trusted checkout, run `python3 -B tools/verify.py` from the repository root with Python 3.12. This offline command checks all seven layers, O1, the [cross-layer evidence guide](docs/layers/evidence/README.md), the [fictional continuation](docs/layers/evidence/after-c/README.md), the [decision cases](tools/checks/decisions.json), generated views, local links and file integrity. Add `--json` for structured output or `--reader-zip PATH` to verify the separately distributed reader archive. Any failure returns a nonzero exit code. The [verification workflow](.github/workflows/verify.yml) runs only in public repositories on a standard Ubuntu runner. It checks the checkout without deploying anything.

The [edition record](tools/checks/edition.json) pins inventories, other reading assets and reviewed PDF page counts. On a new edition, review changed files, decision expectations and page counts before updating their pins. Source references are checked against local bytes. External sites and deployment are outside this command.

| If you downloaded… | Start here | Run with Python 3.12 without optimization |
| --- | --- | --- |
| The repository | Open the repository root, then `cd reader` | `python3 -B evidence/check_11029.py` |
| The named reader ZIP | Extract into a new directory. Open its `pd-kst-cef` folder. | `python3 -B evidence/check_11029.py` |

The checks run offline. The [reader directory](reader/README.md) preserves the 71 original files. The archive’s “candidate” label records the preparation stage. Keep notes and outputs outside the checked directory.

## Cite and discuss

AYICI, M. (2026). Purpose-Driven Knowledge System Theory (v1.10.29) [Working paper]. https://github.com/muharremayici/pd-kst-cef/releases/tag/v1.10.29

Use [BibTeX](CITATION.bib) or the [citation file](CITATION.cff). Include the section or table when challenging a claim. See [discussion and reporting guidance](CONTRIBUTING.md), [author and AI disclosures](DISCLOSURES.md) and [reading and reuse terms](RIGHTS.md).

Keep private records and unseen study materials out of public posts. This edition authorizes no experiment or operational use.
