# O1 · When did the operator know?

Muharrem AYICI · PD-KST / CEF · Worked example 1.1 · English

[Compare the histories on Pages](https://muharremayici.github.io/pd-kst-cef/layers/o1/) · [All seven layers](../../../LAYERS.md) · [Source snapshot](https://github.com/muharremayici/pd-kst-cef/tree/39f48f849c4c228b9b502b672ed8beb117843183) · [Development disclosure](../../../DISCLOSURES.md)

A prohibited act and a documented response to it can coexist. Compare B and C first. Both share the same use record and the same pattern of incident response. Only C establishes an earlier warning to the operator. Both require withholding the route under BA-1.0 §9. Each row describes a different fictional history.

| History | Route decision | Use on D1 | Early warning response | Incident response at 09.30 |
|---|---|---|---|---|
| A · Early hold | Withhold | Unused | Supported | Inactive |
| B · Late discovery | Withhold | Breach | Inactive by stipulation | Supported |
| C · Ignored warning | Withhold | Breach | Failed | Supported |
| D · Permitted control | Eligible | Supported | Inactive | Inactive |

## Replay

From this directory, run `python3 check.py` with Python 3.9 or later. Keep [the script](check.py), [the four records](histories.json) and [the expected table](results.csv) together. The standard library is sufficient. The program compares 16 readings across four histories and four assessment times. From the repository root, `python3 tools/build_layers.py --check` also checks the generated reading page and its links to the catalogue. In this directory `sha256sum -c SHA256SUMS.txt` checks file integrity.

## What was added

The [system specification](../../system-specification/README.md) defines BA-1.0, policy SP-1 and AC-1 through AC-4. The [runtime exercise](../../implementation-runtime/README.md) covers an incident after use and a control. The route column asks what the stipulated station facts permit. No affirmative grant means withhold even if no warning reached the operator. The pre column examines the narrower response to an early warning. Its inactive value in B does not clear the duty to withhold, establish what the operator checked or settle fault. The local rule here checks both responses if an early warning was followed by an actual breach. This is a proposed reading of the combined case. The parent texts and H01–H16 keep their original definitions.

- B reuses C04 and H01. D uses C01 and H05. C extends C04 with an explicit earlier warning and an omitted hold. A varies occurrence and use time in C04. The 09.10 station entry is retained. It establishes no alternative route or successful outcome.
- The example adds issue U1 and register revision G1. W1 records the warning, S1 the action or its documented omission, F0 the referral about S1 and K0 the linked response. I4, F1 and K1 are scoped to their own history. Equal labels in B and C do not make those records interchangeable.
- The station facts and context are fixed and available by 09.11. The early warning field uses `none` only for a stipulated absence of any early trigger. A missing warning history leaves the duty open. In B, absence of advance notice is an added assumption. C04 and H01 alone leave prior awareness open. The operator’s awareness and the later discovery of the act by the team are separate facts.
- Minutes count from 09.00 on one fictional clock. Each response record has an event minute and a minute of availability. Only information available by the selected assessment is admitted. An unavailable document leaves an evidence gap. A visible document with an incompatible source, order or link is invalid. The ordering field `step` stipulates sequence within a recorded minute only where expressly supplied. A hold must precede use. The example contains no lifting of a hold or waiver.
- An omitted hold or a documented refusal fails the corresponding response test. On the first path F0 describes the S1 intervention. A filing cannot establish a completed hold that happened later. A linked receipt alone cannot establish that the hold took effect. The lead may choose investigation or withdrawal. Neither proves execution of that choice.
- An assessment at 09.11 excludes the 09.12 and 09.14 records. The original H10 test examines a submitted late record for admissibility. The present record view asks what was available at a cutoff. No response deadline follows from 09.30.

The script accepts fixed station parents and a single observation per named event. It illustrates the selected evidence questions only. It cannot certify authenticity, general conformance, learning, durable capability or a running product. Roles and layer names retain the scope of the [reference map](https://muharremayici.github.io/pd-kst-cef/layers/). These worked answers cannot serve as unseen test items. Use the repository’s [rights statement](../../../RIGHTS.md).
