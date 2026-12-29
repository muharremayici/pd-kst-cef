# When does a shorter index still find both records?

**Muharrem AYICI · PD-KST / CEF · Research note P3 v1.1 · 29 December 2026**  
Candidate for author review · Companion to [working paper v1.10.29](https://github.com/muharremayici/pd-kst-cef/blob/bfbaf99fe7ec2bf06ff24136be6ed41d480e4415/reader/manuscript/PD-KST_Theory_v1_10_29.md)

A reviewer has four places on a screen and needs two records. One describes the rule in force, the other records a check by the receiving desk. Should the index put every record matching the first topic at the top? If that fills the screen, the second record can disappear.

**What changes the answer?** In our constructed bank, a finer index helped when one topic took priority. Reducing that priority almost erased the difference. With both topics and the correct desk and period supplied, an eight-heading lookup always fit both records on the screen. It returned more candidates than a fifteen-heading lookup. Estimating the topics changed which index led, depending on how the spare places were used.

We measured retrieval. Whether anyone read the records, understood them or made a better decision remains open. The [companion files](README.md) separate public ranks, grouped results, archived summaries and a self-contained calculation.

## 1. What happens as the pool grows?

Success requires **both target cards among the first four under each of two wordings**. Each question and pool counts once. CEF15 and PKAF4 are indexes using fifteen functions or four broad headings (Purpose, Knowledge, Action and Feedback). This comparison tests search procedures using those labels. It cannot rank entire frameworks.

**Bank A** starts with the [36 published questions](https://github.com/muharremayici/pd-kst-cef/blob/bfbaf99fe7ec2bf06ff24136be6ed41d480e4415/reader/evidence/ranks.csv) from 18 development cases. Each question and card has a recorded label under each index. Matches to the whole question come first. We use the corrected mixed-pool series. The eight cards from each case stay in the pool. At each larger size the two questions share 96 draws of added cards from other cases.

**Bank B** has 60 constructed workplaces across six domains, with shared templates. Each workplace has two desks, each with a current card for every function and one historical card. The 900 main questions ask about two different functions. Each function comes first 60 times with four possible partner functions. Broad labels are fixed groupings of the fine labels. Matches to the first topic come first. The separate same-function exercise was designed to favor fine labels and is excluded throughout.

In B, smaller pools retain both targets and sample other local cards. Larger ones include all 32 local cards and add cards from other workplaces in the domain. Each size other than 32 uses 16 draws per question. Repeated draws share questions. The two banks have different sampling designs and should be read separately.

**Table 1. Hits with full priority.** Both indexes see the same pools. Within each priority group the base rule orders by overlap of three-character sequences. The weighted rule discounts common sequences. The bounded alternative moves a matching card ahead of up to two intervening nonmatches. [Six procedures at all sizes](README.md) are available for both budgets.

<!-- banks -->
| Bank · cards | Question–pool pairs | Base, CEF15 / PKAF4 | Weighted, CEF15 / PKAF4 |
| --- | ---: | ---: | ---: |
| A · 8 | 36 | 25 / 24 | 24 / 23 |
| A · 16 | 3,456 | 1,326 / 958 | 1,445 / 803 |
| A · 32 | 3,456 | 509 / 199 | 692 / 168 |
| A · 64 | 3,456 | 145 / 7 | 188 / 61 |
| A · 128 | 3,456 | 96 / 0 | 96 / 4 |
| B · 8 | 14,400 | 11,033 / 10,037 | 10,868 / 9,973 |
| B · 16 | 14,400 | 7,565 / 5,392 | 7,486 / 5,353 |
| B · 32 | 900 | 286 / 129 | 275 / 117 |
| B · 64 | 14,400 | 653 / 436 | 479 / 282 |
| B · 128 | 14,400 | 4 / 66 | 1 / 25 |

The budget matters even on the published sample. At A8, weighted CEF15 leads by 1 at four and trails 30 to 31 at six.

At B128, text alone recovered both cards in **124 / 59** pairs (base / weighted), ahead of both full-priority indexes. Bounded priority gave 139 / 62 for CEF15 and 141 / 62 for PKAF4. The TF–IDF control gave 119 with its own fixed scoring rule.

The archive reports that the first group already excluded the second target from the first four positions in 14,343 pairs for CEF15 and 8,640 for PKAF4. That leaves at most 57 and 5,760 possible successes respectively. The grouped retrieval counts alone cannot verify these ceilings.
<!-- end -->

## 2. Which part of the task favors each index?

At B32 every broad heading contains at least four cards. When the targets have different broad headings, full priority for the first heading leaves no slot for the second target under PKAF4. The zero follows from the design. When the headings agree, PKAF4 leads under both rankings. This subgroup analysis followed inspection of the bank.

**Table 2. Same 900 questions, different searches.** The first two rows partition the third. Two searches use separate subquestions. They alternate list positions, starting with the first list and counting each card once. The limit stays at four distinct cards. Scope supplies workplace, desk and current period. The estimator uses the closest subquestion text from the other two wording families. Both indexes use the same match. Card labels are already available.

<!-- queries -->
| Search and available information | Questions | Base, CEF15 / PKAF4 | Weighted, CEF15 / PKAF4 |
| --- | ---: | ---: | ---: |
| One, full priority, same broad heading | 360 | 118 / 129 | 105 / 117 |
| One, full priority, different headings | 540 | 168 / 0 | 170 / 0 |
| One, full priority, all | 900 | 286 / 129 | 275 / 117 |
| One, bounded priority, all | 900 | 151 / 142 | 149 / 149 |
| Two, topics supplied | 900 | 827 / 441 | 803 / 356 |
| Two, topics estimated | 900 | 246 / 178 | 240 / 147 |
| Two, scope and topics supplied | 900 | 900 / 628 | 900 / 642 |
| Two, scope supplied, topics estimated | 900 | 543 / 283 | 561 / 302 |

**Where the gap comes from.** With full priority, CEF15 gains 168 successes across headings and loses 11 within a heading, leaving 157 on balance. The weighted figures give 170 − 12 = 158. With bounded priority the gaps fall to 9 and 0. The weighted tie at 149 includes 133 shared successes and 16 unique to each index.

Two searches without topic labels gave 215 / 167 successes with text alone and 318 / 328 with scope (base / weighted). Combining supplied PKAF4 labels with producing-unit labels gave 755 / 695. This composite uses an additional field. With scope supplied, the text-and-scope control beats estimated PKAF4 and trails estimated CEF15 under both rankings.
<!-- end -->

Splitting the question changes the inputs and the work per question. Equal display budgets do not imply equal preparation, computation or human effort. The [27 local procedures](README.md) also include reversing topic priority and searching by unit alone.

## 3. When can we remove the ranking step?

We grouped fifteen headings into eight after seeing earlier results. The seven pairs are Purpose and Intent, Reality and Observation, Representation and Meaning, Knowledge and Reason, Decision and Action, Capability and System, and Result and Feedback. Learning stands alone. The details remain in the cards.

With reliable topics and scope each addressed group has at most two current cards. Their union therefore fits in four slots. This explains the perfect result before any scoring. The guarantee depends on correct assignments, current records and the size bound. It gives no minimum number of headings.

**Table 3. Direct lookup and ways of filling the display.** Each hit count is out of 900. Direct lookup selects by scope and topic, using target identities only for scoring. Candidate cards sum the larger union size across wordings for each question. Fill uses spare places for eligible current cards in ascending or descending identifier order. Ranked search uses the two text lists. Estimated lookup still uses text to infer topics.

<!-- lookup -->
| Index and topics | Direct hits | Candidate cards | Fill ↑ / ↓ | Ranked, base / weighted |
| --- | ---: | ---: | ---: | ---: |
| 15 supplied | 900 | 1,800 | 900 / 900 | 900 / 900 |
| 8 supplied | 900 | 3,310 | 900 / 900 | 900 / 900 |
| 15 estimated | 242 | 1,800 | 301 / 305 | 543 / 561 |
| 8 estimated | 375 | 3,408 | 379 / 385 | 400 / 400 |

Across 60 workplaces with two desks each, grouping reduces desk-specific headings from 1,800 to 960 while retaining 1,800 current card assignments. With supplied topics, the eight-heading lookup returned 85 sets of two, 120 of three and 695 of four, for 1,510 extra candidate slots. With estimated topics it led direct lookup by 133 hits, but the fifteen-heading index led ranked search by 143 and 161.

**Equal totals can hide different questions.** The two eight-heading rankers with estimated topics shared 395 successes out of 400 each. The archive reports zero direct-only hits against either ranker. Given that inclusion, the 375 direct hits lie inside the shared set. The rankers recovered 30 distinct additional questions, with 20 recovered by both, 5 by base alone and 5 by weighted alone. The fill controls added 4 or 10 hits. Their overlap with ranked gains is unknown.
<!-- end -->

We derived the eight codes from the existing fine labels. We have no time or cost measurements for producing either index or inspecting an extra card. Filling unused slots can itself help, so a gain over direct lookup cannot all be credited to text similarity.

## 4. What changes when two labels merge?

Back at B32, we merged one pair at a time in the single-topic index and kept the cards. The [105 possible mergers](data/merges.csv) describe edits to the index. The [working paper’s earlier exercise](https://github.com/muharremayici/pd-kst-cef/blob/bfbaf99fe7ec2bf06ff24136be6ed41d480e4415/ROLE_EVIDENCE.md) concerns 36 questions and has a separate denominator.

**Table 4. Changes relative to CEF15 on 900 questions.** The first two rows are the only exceptions to a net loss under both rankings at four. The third illustrates a change of sign between rankings at six. Net loss equals lost hits minus gained hits. A negative value means a gain.

<!-- merges -->
| Merged pair | Base, lost / gained at four | Weighted, lost / gained at four | Net loss at six, base / weighted |
| --- | ---: | ---: | ---: |
| Meaning + Knowledge | 19 / 21 | 21 / 20 | 0 / -3 |
| Decision + Action | 23 / 15 | 20 / 20 | 3 / 9 |
| Capability + System | 33 / 17 | 32 / 14 | -4 / 4 |

Only 45 pairs occur together as topics. Of 105 mergers, 103 reduced hits under both rankings at four cards. At six, 92 reduced hits under both and 4 increased them under both. The weighted Decision + Action tie exchanged 20 successes for 20 others.

All 14 mergers involving System reduced hits under both rankings at four cards. At six, 12 did. The exceptions were Reality + System (net losses 0 and 1) and Capability + System (-4 and 4).
<!-- end -->

An index can benefit from distinguishing System without requiring a separate System field in a record. The next example asks exactly which information a different decision needs.

## 5. Separate worked example · Who can keep the same duty?

Three duties must be covered simultaneously. Each of three providers may cover at most one duty per shift. A 3 × 3 binary matrix records who is authorized and available for each duty. If handover is unrestricted we may assign people afresh. With continuity required we need one assignment valid on both shifts.

**Table 5. Complete enumeration.** Each shift has 512 possible matrices. The paired counts describe possibilities under the stated rules. They carry no frequency or staffing assumptions beyond this model.

<!-- duty -->
| Test | Ordered pairs out of 262,144 |
| --- | ---: |
| Each duty has a provider in each shift | 117,649 |
| Each shift admits a full assignment | 61,009 |
| The same assignment works on both shifts | 22,141 |

Requiring continuity rules out 38,868 pairs that permit a full assignment on each shift separately.
<!-- end -->

Suppose duties 1, 2 and 3 allow only C, B and A respectively. Repeating that arrangement works. Changing the second shift to B, C and A keeps every duty and provider total unchanged, but continuity fails.

For this decision we can keep a six-bit record per shift, one bit for each permutation, set if that assignment is feasible. A shared set bit establishes continuity. [The calculation](check.py) also tries every assignment, checks capacity for every subset of duties and verifies the totals by inclusion and exclusion. This summary cannot explain a missing permission. Keep the underlying evidence when reasons matter.

## 6. Implication for the paper

For the bank as built, use direct lookup when the two addresses are verified and the union fits. If topics are uncertain, compare ranking with simpler ways of filling the available space. If the task is continuity, preserve the provider relationships the decision depends on.

This is internal development evidence for the questions in §§5.15 and 10 and Appendix D. The subgroup, eight-heading design, lookup comparison and overlap analysis are exploratory. The role-based construction leaves the effect of granularity entangled with the choice of these particular functions. No independent validation, minimum architecture, human benefit or effect of the [Study D intervention](https://github.com/muharremayici/pd-kst-cef/blob/bfbaf99fe7ec2bf06ff24136be6ed41d480e4415/reader/evidence/programme-11029.md) follows. Keep these materials out of unseen evaluation sets.

**Provenance.** Muharrem AYICI originated the framework and directed the research. ChatGPT (OpenAI) assisted with analysis, programming, drafting and internal checks. See the [project disclosures](https://github.com/muharremayici/pd-kst-cef/blob/bfbaf99fe7ec2bf06ff24136be6ed41d480e4415/DISCLOSURES.md). The working paper remains at v1.10.29. The supplementary aggregate data accompany this note separately. Card texts, answers and item-level traces remain private.
