# How much does an order identify?

Appendix D, working paper v1.10.29. The original calculations below are transcribed from v1.10.25. They describe the original 36 development questions with a four-card budget unless otherwise specified. These cycle counts were not recalculated for this edition. The full ordering and tie rules are in the [archived edition](../history/README.md), evidence/replication.md, graph-11010.md, splits.md, cycles-1100.csv, conditional-e14-1102.csv, budget-1103.csv and joint-cycles-1104.csv.

For the next comparison, “exact” gives priority to the requested role. The +1 and −2 orders then favor a role one step forward or two steps back. A hit requires both targets within four cards under both wordings.

Of 87,178,291,200 cycles, 14,278,268,832 solved at least 26 of 36 questions. Count an opportunity once if either target has the successor role. With opportunities on any six questions, 2,189,714,918 of 4,321,927,848 reached that threshold. For the same six questions as +1, 591,616 of 913,704 did. These are proportions of possible orders, not probabilities of success in an organization.

The first nine cases favored +1 (14/18). The second nine favored −2 (15/18). Each order scored 12/18 on the other set. Both sets were familiar to the investigators. The 24/36 total also occurs in the separate four-heading comparison.

At least one set had tied leaders in 18,977 of 24,310 equal splits. In the reported split both winners were unique. Given the pooled totals, two unique winners can score at most 25 on opposite sets.

Against exact priority, −2 reduced the required budget on four questions, increased it on seven and left 25 unchanged. Two gains and no losses crossed four cards. Reading time was unmeasured.

A stricter count preserves each question’s success or failure, in addition to the total. Of the orders reproducing the +1 pattern, 318,912,811 share only E14 (Capability to System) in the original direction. Without E14, 8,274,255,600 orders still score exactly 26. Of these, 1,480,555,080 preserve 29 other outcomes and five successes in seven Capability questions. At four cards, two specific questions each force E14 if the exact pattern of hits and misses is to be preserved. At six, 40,797,187,200 orders without it reproduce all 36 statuses at that budget. Across two rankings and seven budgets, 870 cycles match every outcome. These counts concern retrieval alone.

Two allowed alternate codes can reverse the +1 versus exact comparison from 26–25 to 26–27. An order fitted to both rankings lost its advantage on held-out cases. In a separate case omission test, two tie rules gave 24 and 27 successes out of 36. These are reasons to specify coding and ties before testing.

## Position as an alternative explanation

# How much does a source number reveal?

The 18 familiar cases contain eight cards and two questions each. A hit requires both target records by card four under both wordings of a question. Calculate this separately with ordinary and weighted text scores. The derived rows (positions-1109.csv) retain the published case codes and question numbers. Each 1 denotes success, except that adjacent describes the separation of the two targets in the source numbering. No private target labels or card text appear here. These are exploratory controls selected after seeing the materials.

## A control that never reads a card

For question one take source numbers 1–4. For question two take 5–8. Exact prioritizes the query role. The +1 rule then prioritizes its canonical successor. Within a tier, sort by text similarity with content-based tie breaking. Neighbour prioritizes an exact role and then its immediate source-number neighbours. It uses both the role and position. The text variant starts from the strongest text match. These controls describe the source files. A reader may see a different order.

| Rule | Questions out of 36, ordinary / weighted | Both questions out of 18, ordinary / weighted |
| --- | ---: | ---: |
| Exact | 25 / 24 | 9 / 8 |
| +1 | 26 / 26 | 9 / 9 |
| Question half | 26 / 26 | 12 / 12 |
| Role and positional neighbours | 32 / 32 | 14 / 14 |
| Text and positional neighbours | 22 / 23 | 5 / 6 |

| Comparison at four cards in each ranking | Both | Only +1 | Only position | Neither |
| --- | ---: | ---: | ---: | ---: |
| Questions | 17 | 9 | 9 | 1 |

Question half succeeds on 9 of the first 18 questions by case order and 17 of the remaining 18. The corresponding +1 counts are 14 and 12. These blocks were familiar before analysis. The target records are adjacent in 30 of 36 questions. Under a uniform permutation of eight numbers within each case, seven of the 28 unordered pairs are adjacent. Six fit a given half. The corresponding expected totals are 9 and 54/7. The questions within a case share the same permutation. This expectation uses linearity and makes no independence assumption. It gives no sampling p-value for a rule chosen after inspection. Content-based +1 scores survive consistent renumbering. This exercise cannot show that CEF used an ordinal cue.

## A second objective

A shared six-card limit changes the unit to a whole case. Alternate requests, counting a card once, and skip cards already read. Require both targets of both questions within that budget under both wordings. The private order replay gives the following counts. These totals need the private rankings for independent reconstruction.

| Rule | Question one first, ordinary / weighted | Question two first, ordinary / weighted |
| --- | ---: | ---: |
| Exact | 14 / 13 | 12 / 12 |
| +1 | 13 / 12 | 11 / 11 |
| E14 only | 15 / 15 | 13 / 14 |

Choose individual or shared retrieval, order, stopping rule, reading effort, safety losses and relevant margins before exposing the new families. This sensitivity check leaves the original per-question task intact.

## A fair comparison on new material

1. Keep both questions, aliases, derived records and variants of each family in one split. Seal the family mapping externally. Retain the old material solely for development.
2. Independently randomize display order of cards, order of questions and opaque identifiers. Hide filenames, ordinals and source IDs from every method. Inspect text and metadata for indirect cues. Where natural document sequence carries information, preserve that sequence in a separately specified condition. Give all methods the same access to it and report it apart from randomized display. Store the key separately. The internal demonstration tests the mapping with artificial strings only.
3. Give the simple procedure, a competent specialist and CEF the same evidence, time, error costs and opportunities to repair omitted fields. Compare a position-only control under the actual display. Record both question and whole-case outcomes, overlap, effort and both safety errors. Treat the family as the independent unit only if its provenance supports that choice.
4. Prefer a shorter account when it meets prespecified accuracy, support and safety margins with less work. To support added structure, identify a decision that even a repaired shorter account misses under the same constraints. A deletion loss alone is insufficient. Wide intervals leave the question open.

See the full sensitivity analysis (budgets-1109.md), priority switches (priorities-1109.md), protocol changes (revision-1109.md) and the calculation (examples_1109.py).


[Direct copy of rows](positions-1109.csv) · [Current checks](comparison87.py)
