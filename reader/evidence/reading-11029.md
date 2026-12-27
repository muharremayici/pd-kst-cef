# Rechecking the internal results

[Current paper](../manuscript/PD-KST_Theory_v1_10_29.md) · [Study designs](programme-11029.md) · [Earlier evidence](../history/README.md)

From a clean extraction of the current pd-kst-cef directory, use Python 3.12 without optimization.

~~~sh
python3 -B evidence/check_11029.py
~~~

This offline check verifies the inventory, reruns the worked controls and compares them with the stored results. It has no network, recruitment or authorization step.

## Founding records and boundaries

In CORPUS_ACCOUNTING.json, 65 rows carry in_s9. DR-031 is the plan. Expand the six relation tags on each included report with edge_key. Both endpoints also appear among its selected role tags in 159 of 390 instances. REPORT_RATINGS_v1_0.json covers 23 historical texts on 21 topics. Compare the 18 synthesis labels separately. The discrepancy for Business remains unresolved.

## Alternative frameworks and retrieval

In role-mapping.csv, count a role when any member of a three-family combination carries S. Repeat allowing P and PS. The totals are 31 and 651 out of 816 combinations respectively. These are readings of a mapping. The archived source table and the earlier code in evidence/compare_11018.py document the coding.

In ranks.csv, each source case supplies two questions. Each has two wordings. Use the larger of base_a and base_b for each index. A four-card hit requires depth at most four. The [recount](retrieval.py) and [full output](retrieval.json) give all case omissions. The difference is CEF15 minus PKAF4. For historical coding and order checks see evidence/replication.md §§1, 5 and 7.2a, contribution-11017.md, contribution-11018.md, graph-11010.md, cycles-1100.csv, conditional-e14-1102.csv, budget-1103.csv and joint-cycles-1104.csv in the preserved archive.

## Findings, clauses and scoring

The count in §10.1 asks whether any relevant finding reaches a clause used in practice. For a question about a particular finding, restrict the starting set to that finding. Suppose a and b both concern the same event, a informs only P, b informs only Q, and the team uses Q alone. The route through b answers the first question. It provides no link from a to the clause used.

The [independent enumeration code](logic.py) uses a second implementation of a logical count, written within this project. The [eight patterns](logic.json) contain indices for the focal set, the finding–clause relation and the used set. The earlier calculation is in measure_11023.py. The independent component scores in measure-11023.json illustrate the interaction and harm examples in Appendix D.

| Program | Complete / 128 | Changed / 64 | Stable / 64 | Quartets / 32 | Two faults / 32 |
|---|---:|---:|---:|---:|---:|
| skip_link | 64 | 0 | 32 | 0 | 16 |
| colour_cue | 64 | 32 | 0 | 0 | 16 |
| one_repair | 96 | 32 | 48 | 16 | 0 |
| wrong_witness | 0 | 0 | 0 | 0 | 0 |
| close_early | 32 | 0 | 16 | 0 | 0 |
| no_recheck | 0 | 0 | 0 | 0 | 0 |
| compact | 128 | 64 | 64 | 32 | 32 |
| join | 128 | 64 | 64 | 32 | 32 |

A quartet consists of two mappings crossed with two colors. Two layouts within each of 16 families give 32 quartets. The 128 variants give 64 distinct full inputs and 32 after dropping color. Dropping color is legitimate only for rules that ignore it. A correct pair requires both answers to be correct. The two-fault cell is a subset of variants. It differs from the set of entire quartets.

The [active script](paired87.py) and [scores](paired87.json) preserve the earlier artificial outputs. Boolean support without a decision is rejected. A known wrong decision with unresolved support remains an unresolved grading record and a definite failure for every success measure requiring that decision. A genuinely unknown decision and its support both use null. Table 1 assumes supplied support flags, bijective mappings and mandatory corrections. The labels compact and join in the output name two calculations on the same packet. The targets P and Q in the script are called T0 and T1 in the paper to distinguish them from the duties in §7.1. No human expert adjudication is simulated.

## Nine facts and incomplete information

[The reachability check](reach_11023.py) uses diagnostic_11020.py. In reach-11023.json compare unique_four_patterns with by_budget, including both_first, both_rev and target_first. Ten of sixteen patterns settle route status, giving 320 full-file completions. All leave the clause unknown at four requests. The six-request adaptive ceiling is a separate calculation documented in the earlier evidence/controls-11021.md, discrimination81.py and compact81.py. A program label in that calculation is unrelated to a proposed study arm.

The archived calculation guide and source records describe limits on reconstructing the original coding and rebuilding priorities. The selected files support arithmetic checks. They do not establish completeness of the founding archive, historical priority or external performance.

## When a paragraph number hides the duty

In §7.1, P means verification and Q means appointment. If one paragraph contains both duties, evidence that some duty was performed under that paragraph can leave the use of P unresolved. The following sensitivity check deliberately accepts matching labels at face value to show what could go wrong. It is an illustration of information loss in the 135 combinations already enumerated. The rows have no sampling weights or interpretation as field frequencies.

[Recount program](identity_11029.py) · [Paired records](identity-11029.csv) · [Totals](identity-11029.json)

From the extracted reader directory, the following commands print the two outputs without modifying the files.

~~~sh
python3 -B evidence/identity_11029.py
python3 -B evidence/identity_11029.py --csv
~~~

Each CSV row retains the original nonempty sets. X contains findings about the incident. R contains the recorded reasons for changing a duty. For example, aP means that finding a informed P. U contains the duties carried out. A local pass requires a link from X and a link into U. A path requires one link that does both. Each scenario supplies one column for each answer, with 1 for yes and 0 for no. The question is whether any relevant finding reaches practice. Tracing a particular finding requires restricting X to that finding.

| What the reviewer compares | Both checks pass | Path appears present | Gained | Lost |
|---|---:|---:|---:|---:|
| Original labels | 103 | 95 | 0 | 0 |
| Rename a and b, P and Q consistently | 103 | 95 | 0 | 0 |
| Give P and Q one code in R and U | 117 | 117 | 22 | 0 |
| Give a and b one code in X and R | 117 | 117 | 22 | 0 |
| Use one code for findings and one for duties | 135 | 135 | 40 | 0 |
| Swap P and Q in U only and omit the mapping | 103 | 95 | 22 | 22 |

Gains and losses are relative to the original path decision on the same row. The count always uses all 135 original combinations, even when several now look alike. A shared duty code records the use of at least one duty. It does not show that both were performed. With one code, a relevant finding with any outgoing link appears sufficient. There are 2 × 3 × 3 = 18 exceptions. X must be a singleton, only the other finding can have outgoing links, and there are three choices each for its nonempty set of links and for U. This leaves 117 apparent positives. The extra 22 include eight originally passing both local checks and fourteen originally failing at least one.

In the last row, 73 paths remain visible and 18 remain absent. The other 44 judgments change. Both readings leave eight records passing both checks without a path. None of those eight records is the same in both readings. This explains why a check on the total can succeed when a check on individual decisions fails.

For a real record, check the text, scope, revision and evidence of use for each obligation before matching codes. If the record supports multiple readings that would yield different answers, report the uncertainty. The transformations are diagnostic controls. They do not measure error rates of any actual method.

## Checks retained from v1.10.26

[Comparison code](comparison87.py) and [results](comparison87.json) recount the archived coverage matrix, each ranking, [position rows](positions-1109.csv), Table 1 families and local logical conditions. The depth vector gives total depth, hits at four, hits at six and positions charged up to six. For a missed question priced at m positions, total charges under the weighted ranking are 133 + 6m for CEF15 and 144 + 5m for PKAF4. The tie at m = 11 is illustrative. It assumes equal cost per position and ignores all other costs. No empirical cost was estimated. Three accepted code sets, S alone, S/P/PS and S/P/PS/WP, are shown separately in the JSON file. The paper uses the first two. The [order supplement](order-sensitivity.md) records limits of the order comparison.

[Bounds code](bounds87.py) and [results](bounds87.json) use a single artificial quartet with two possible decisions. Per item there are six combinations of a known decision and three support states, plus one genuinely missing response. All 7⁴ arrangements are checked for four scores. This finite check concerns the supplied key and design.

For sources use the [project records](sources/README.md), [search notes](literature.md) and [reference access table](reference-access.md). Paths identified as earlier evidence are relative to the archived v1.10.24 root. Links to the paired label checks above refer to this edition. No real trial is hidden in the archives.
