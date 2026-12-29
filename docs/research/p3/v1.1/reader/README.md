# How to check the research note

PD-KST / CEF · P3 v1.1 · 29 December 2026 · [Read the note](NOTE_EN.md)

Extract the reader folder into an empty location. Run the following in that folder with Python 3.12 or 3.13. Everything runs offline with the standard library. The first command prints five tables and checks 28 data rows, their titles within the tables, column order, denominators and the paragraphs immediately attached to them. It does not evaluate the rest of the prose. The file list and checksums detect accidental changes. They cannot authenticate the publisher.

~~~sh
python3 -IB check.py
python3 -IB check.py --pools
python3 -IB check.py --controls
~~~

The last two commands print counts at four and six for the base and weighted rankings. The pool view shows six procedures at each size. The control view covers all 15 single and 12 split procedures from the initial local B run on the 900 main questions. Each row describes the same tasks within that pool. Do not count it as a new sample. The later merger and lookup analyses are separate.

## Optional comparison with published ranks

Download the raw [ranks.csv at the pinned revision](https://github.com/muharremayici/pd-kst-cef/blob/bfbaf99fe7ec2bf06ff24136be6ed41d480e4415/reader/evidence/ranks.csv) with its original line endings and keep it outside this directory. If stored one level above, run

~~~sh
python3 -IB check.py --ranks ../ranks.csv
~~~

The script verifies the exact bytes. For each of 36 questions, it takes the greater depth over the two wordings by index and ranking. It checks the paired CEF15 and PKAF4 counts and the base versus weighted text counts for A8. The public file contains ranks, so the step starts after card scoring. The paper’s [original checks](https://github.com/muharremayici/pd-kst-cef/blob/bfbaf99fe7ec2bf06ff24136be6ed41d480e4415/reader/evidence/reading-11029.md) remain separate.

## Read the grouped counts

A depth is the last position needed to find both targets under both wordings, using the worse wording. Digit 0 means positions 1–4, 1 means 5–6 and 2 means 7 or later. Each item contributes to one of nine cells. In c12 the first method needs five or six places and the second needs at least seven. At four, count row 0 for the first method and column 0 for the second. At six, include bands 0 and 1. At four, c00 gives shared successes, c01 plus c02 the first method alone and c10 plus c20 the second alone.

| Input | Rows | First / second dimension | Coverage |
| --- | ---: | --- | --- |
| [pools](data/pools.csv) | 20 | CEF15 / PKAF4 | Two banks × five sizes × two rankings |
| [queries](data/queries.csv) | 24 | CEF15 / PKAF4 | Six searches × same or different broad headings × two rankings at B32 |
| [ranking](data/ranking.csv) | 4 | Base / weighted | Two index sizes × supplied or estimated topics with scope |
| [merges](data/merges.csv) | 210 | Before / after | 105 pairs × two rankings at B32 |
| [controls](data/controls.csv) | 15 | Base / weighted | Remaining local B procedures after the twelve in queries |
| [sensitivity](data/sensitivity.csv) | 36 | Base / weighted | Text, TFIDF and two bounded procedures at the nine other bank–size combinations |

The [reported inputs](data/reported.json) hold the two B128 blockage counts and four direct lookup summaries. Each summary contains the direct hits, hits unique to direct lookup against each ranker, and the histogram of candidate counts. Estimated conditions add two fill totals. A supplied lookup already succeeds on every question, so filling cannot improve its score. The checker uses these archived inputs for arithmetic and consistency. It cannot infer individual matches from them. In particular, subtracting direct hits from the rankers' intersection requires both direct-only counts to be zero.

## What changes between methods?

The text score is Jaccard similarity over sets of within-word character trigrams after Turkish lowercasing. The weighted version assigns each trigram weight 1/(1 + number of pool cards containing it). Score ties use a fixed text-digest order. TFIDF uses binary trigram cosine with inverse document frequency 1 + ln((N+1)/(df+1)) on the full A bank (N = 144) or B domain (N = 320). Its score is fixed, so its repeated columns are identical.

In A, recorded whole-question and card labels are used directly for each index. In B, broad labels group the roles as follows. Purpose contains Purpose and Intent. Knowledge contains Reality, Observation, Representation, Meaning, Knowledge and Reason. Action contains Decision, Action, Capability and System. Feedback contains Result, Feedback and Learning. The four partner offsets in the cyclic list of fifteen functions are +1, −1, +2 and +5. The first two generate the same unordered pairs, leaving three sets of fifteen distinct pairs.

| Label in the output | Priority or information |
| --- | --- |
| CEF, PKAF | Match the supplied topic under CEF15 or PKAF4. Single searches in B use the first topic unless specified otherwise. |
| softCEF, softPKAF | With text position p and match indicator m, sort by 2p − 5m. This gives a two-place promotion with ties in favor of a match. |
| Text, TFIDF | Text only, using the indicated rule. |
| unit, pair | Supplied producing unit alone, or the composite of PKAF4 and unit. The unit is assigned by role. |
| Scope | Prioritize the relevant current desk or desks in the workplace. No topic label. |
| reverseCEF, reversePKAF | Use the second topic for priority while retaining the whole question text. |
| guessCEF, guessPKAF | Use the nearest of 60 subquestion examples from the other two families of a fixed 90-text collection. Both methods inherit labels from the same example. |
| group13, shuffled | Combine Reality, Knowledge and Intent, or permute fine card labels within each workplace while keeping question labels fixed. |
| split… | Use both desk-specific subquestions, one list each. Alternate positions and drop duplicates. Unit, Pair, Text, Scope, CEF, PKAF and Guess retain the meanings above. |
| splitScopeCEF, splitScopePKAF, splitScopeGuessCEF, splitScopeGuessPKAF | Prioritize scope first, then supplied or estimated topic within scope. |

The query file uses one, soft, topics, estimated, scoped and scoped_est in the order of the six all-question rows in Table 2. Known and Guess in the ranking file indicate supplied and estimated topics.

## What can be reproduced?

The six CSV files retain joint depth bands from previously scored results. They omit the items, labels, splits by individual case, target keys and exact depths. A reader can recalculate the displayed comparisons, but cannot recreate draws, predictions, card rankings, direct lookup or person-level performance from this package. The note selects the mixed series in A and the main task in B. It does not pool case variants, claim a result in every domain or report every historical analysis.

Table 5 is self-contained. For a common assignment, intersect the two eligibility matrices. Every subset of duties must still reach at least as many distinct providers as there are duties in the subset. The checker compares this condition with a direct search and with intersections of feasible assignment sets on every pair. For a separate total it uses inclusion and exclusion over the six assignments. If a subset forces e distinct edges, its term has magnitude 2^(9−e) for one shift or 4^(9−e) for a common assignment. The sign alternates with subset size. Squaring the single-shift count gives the unrestricted handover total.
