**Historical reading copy.** Internal paths in parentheses refer to the v1.10.24 selection. Wording and section references follow the original edition.

# A second comparison for S6

**18 December 2026. Editorial supplement to the historical concordance.** The original 18-label table (Boundary_Analysis_v2_Selected_Classifications_v1_2.md) and its 17 reconstructed rows remain unchanged. This supplement uses the texts supplied by the author as DeepSeek reports. The separate search exercise at the end used different material.

## Three different records

1. The synthesis grouped 18 labels. Its 17 reconstructed summaries omit a separate row for Software. All 17 classes reproduce their source.
2. The supplied set contains 23 distinct texts on 21 topics. A repeat of the same Music text counts once. We kept both Mechanical and both Software texts. Letters A and B mark order of receipt only. They imply neither chronology nor authority. Related items elsewhere in the archive do not enter this defined set.
3. No independently rated packets follow from those texts. The underlying observations, run settings, prompt history, edit trail and decisions behind the synthesis cannot be established from the texts alone.

## Compare by topic

The table uses short forms of the partial classes. The placement is the report's own recommendation. A dash means that the synthesis has no separate entry. The numbers 01–17 refer to the reconstructed rows. SW, ADM, LAW and EDU are local identifiers only.

| ID | Supplied title | Parts | Report | Synthesis | Placement |
|---|---|---:|---|---|---|
| 01-A | Mechanical Engineering | 16 | Core Match | Core Match | Positive Control |
| 01-B | Mechanical Engineering | 12 | Strong Partial | Core Match | Edge Cases / Domain Validation |
| 02 | Civil Engineering | 16 | Core Match | Core Match | Positive Control |
| 03 | Healthcare / Clinical Practice | 16 | Core Match | Core Match | Positive Control |
| 04 | Scientific Discovery | 16 | Core Match | Core Match | Positive Control |
| 05 | Military Operations | 16 | Core Match | Core Match | Positive Control |
| 06 | Business / Company Management | 16 | Core Match | Strong Partial | Positive Control |
| 07 | Government / Public | 16 | Strong Partial | Strong Partial | Domain Validation |
| 08 | Architecture / Building Design | 16 | Strong Partial | Strong Partial | Domain Validation |
| 09 | AI Agent System | 16 | Strong Partial | Strong Partial | Edge Case |
| 10 | Multi-Agent System | 16 | Strong Partial | Strong Partial | Domain Validation |
| 11 | Music Composition | 16 | Weak Partial | Weak Partial | Edge Case |
| 12 | Literature / Novel Writing | 16 | Weak Partial | Weak Partial | Edge Case |
| 13 | Autonomous Robotics | 16 | Weak Partial | Weak Partial | Edge Case |
| 14 | Biological Evolution | 16 | Outside | Outside | Negative Control |
| 15 | Weather System | 16 | Outside | Outside | Negative Control |
| 16 | Earthquake | 16 | Outside | Outside | Negative Control |
| 17 | Galaxy Formation | 16 | Outside | Outside | Negative Control |
| SW-A | Software Engineering | 16 | Core Match | Core Match | Positive Control |
| SW-B | Software Engineering | 12 | Core Match | Core Match | Positive Control / Core exemplar |
| ADM | Administration | 16 | Core Match | — | Domain Validation |
| LAW | Law / Judicial Decision-Making | 16 | Core Match | — | Positive Control |
| EDU | Education | 16 | Core Match | — | Domain Validation |

For each of the 18 synthesis labels, collect every supplied report mapped to that label. Count the label once. Sixteen agree throughout, one has both an agreement and a disagreement, and one has only a disagreement. This measures correspondence between texts. Selecting the best-matching version would conceal the Mechanical discrepancy. Treating versions as independent replications would give two topics extra weight.

* **01-A and 01-B.** The first fourteen role judgments agree. For System, A integrates professional practice as a whole. B finds insufficient unity at the discipline level and rates System partial. A project may integrate work across several providers. A requirement for a single controller would add a condition beyond the present handbook.
* **SW-A and SW-B.** Both give every role a strong rating. The former identifies the software product as System and emphasizes agreement in its account of Shared Reality. The latter identifies the project team and refers to constraints on users and systems. Specify whose coordination is being assessed and what conditions can challenge a representation.
* **06.** The supplied Business text assigns Core Match and Positive Control. The historical table assigns Strong Partial. Its list of positive controls omits Business. The source of this discrepancy is unknown.
* **ADM, LAW and EDU.** These texts are useful for examining changes of scale. A legal decision, an administrative function and a teaching episode each involve different choices of participants and period. The education report is distinct from the earlier project exercise about teaching density.

## Recheck the transcription

The rating extract (REPORT_RATINGS_v1_0.json) contains 23 rows with 15 historical rating and confidence positions each. Check the string length against the ordered names. Each row gives the text's Part 5 judgments. Where the summary disagrees, the Part 5 value stands. The two shorter reports give collective confidence statements. For 01-B the specific moderate qualification on System takes precedence over the general high statement. Some prose counts sixteen roles, for example in Scientific Discovery. Its table has fifteen.

The original first position was Shared Reality. Under §§4–5 of this edition Reality is the first role. These ratings neither measure the current role on a common scale nor establish the fifteen dependencies. Do not infer the order of failure from a hypothetical degradation ladder, a frequency from a fragility judgment, or an irreducible set from the lists of proposed minimum conditions. No systematic time series was supplied. Ten reports give all fifteen positions the strongest rating. The resulting concentration is a reason to test harder contrasts.

A model of an imagined world can be fictional while the constraints on making the work are observable. The terms of a commission, rehearsal records or a documented revision could provide evidence. A new review must identify the object, the activity and the basis for using knowledge before classifying a creative practice. Likewise, disagreement about policy does not by itself establish the loss of Reality or Meaning. These are questions for new packets. No label has been adjudicated.

## Separate internal exercise on retrieving evidence

The 23 reports above did not enter this exercise. Two sets of nine cases used, respectively, DR-058 through DR-066 and nine additional events. Neither set is now an untouched hold-out. A single ChatGPT analyst prepared the Turkish cards, questions, targets and labels. Each case had eight cards and two questions with two target cards each. The two questions share a case.

Under the primary rule, rank cards sharing the question's heading first. Within each group, order by Jaccard similarity between sets of three-character sequences from the question and card words, breaking ties by the digest of the card text. The four-heading baseline used Purpose, Knowledge, Action and Feedback. The text baseline used only the text order.

| Questions with both targets, out of 18 per set | Set 1, fifteen / four | Set 2, fifteen / four |
|---|---:|---:|
| First four cards | 16 / 14 | 15 / 13 |
| Alternative question wording, four cards | 13 / 12 | 16 / 16 |
| First six cards | 17 / 17 | 17 / 17 |
| Four cards, expected under random order within each group | 6.26 / 7.64 | 8.10 / 10.33 |

The text baseline found both targets in 15 and 10 tasks at four cards. Omitting one case erased the first set's advantage. The second set's difference came from two cases. Reassigning cards after suppressing a heading kept the information available. The Capability losses under local reassignment disappeared with a fixed neighbor. In the second set, Purpose, Observation, Knowledge and Learning had no direct target or question. Screening 105 pairs this way is different from the earlier conceptual review of 19 pairs in S8.

The exercise tests retrieval under specific ranking rules. It provides no independent evidence about diagnosis, the value of a repair, elapsed review time, generalization, or the necessity of the roles. The analytic records remain outside this reading edition. The proposed v3 design and the five independent C11 protocols have separate status.
