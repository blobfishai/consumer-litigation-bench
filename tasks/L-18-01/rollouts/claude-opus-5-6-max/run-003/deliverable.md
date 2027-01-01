**MEMORANDUM: PRIVILEGED AND CONFIDENTIAL**

**To:** Partner

**Re:** Canceled client-support training orders: Maine small claims limit and hesitant-caller evidence

**As of:** February 20, 2026

**Short answer.** The small claims limit is $10,000, not counting interest or costs. Four of the five customers could pursue their full demands there without giving anything up: the orders dated 2023-01-09, 2023-01-24, 2023-02-22 and 2023-10-05. The 2023-01-23 customer could not. As for the training evidence, nothing we hold shows that any recorded session demonstrated how to handle a hesitant caller. We should not repeat the provider's statement until the native recordings have been reviewed.

# Forum Assessment — $10,000

**Governing authority.** Under 14 M.R.S. § 7482, a small claim is one in which the debt or damage does not exceed $10,000, exclusive of interest and costs. That figure replaced the $6,000 ceiling that many sources still quote. I applied the limit in force on the filing date, not the one in force when the sessions were recorded in 2023. The procedure comes from 14 M.R.S. §§ 7481–7487 and the Maine Rules of Small Claims Procedure.

**How the amounts apply.** The paid invoice (recorded seconds plus one design fee per order) counts toward the limit. The contractual interest does not count, and the customer can still claim it on top of the invoice. Each customer would bring a separate claim, so the combined demand of $44,218.62 is not tested against the limit.

| Order date | Seconds | Invoice (counts toward limit) | Interest | Full demand | Fits in full? |
|---|---:|---:|---:|---:|---|
| 2023-01-09 | 2,126.82 | $9,007.28 | $1,082.35 | $10,089.63 | Yes |
| 2023-01-23 | 3,146.88 | $13,087.52 | $1,572.65 | $14,660.17 | No |
| 2023-01-24 | 1,718.02 | $7,372.08 | $885.86 | $8,257.94 | Yes |
| 2023-02-22 | 2,104.54 | $8,918.16 | $1,071.65 | $9,989.81 | Yes |
| 2023-10-05 | 147.52 | $1,090.08 | $130.99 | $1,221.07 | Yes |
| Total | 9,243.78 | $39,475.12 | $4,743.50 | $44,218.62 | |

Durations and timestamps come from line 13 of each media audit. The collection list below matches each audit to its order. Interest is 6% simple on the invoice for 731 days, actual/365; the period includes February 29, 2024.

Three points decide the result:

- **2023-01-23 does not fit.** Its two sessions are one order, and the invoice alone is $3,087.52 over the limit before any interest. That customer could use small claims only by giving up at least that much principal. Pursuing the full demand would take an ordinary civil action.
- **2023-01-09 fits only because interest is excluded.** Its full demand is $10,089.63. If a court treated the contractual interest as part of the debt, this order would drop out. The other three eligible orders fit either way.
- **Orders follow Maine dates, but the audits record UTC.** Two evening sessions fall on the previous day in Maine: c3361a9c881ac0cd on January 23 at 8:01 p.m. and 2ff0587363034ee7 on January 24 at 8:15 p.m. If grouped by UTC date, no order would exceed the limit, so we should confirm these timestamps against the natives.

**Confirm the statute before advising the client.** Our file contains no legal authority and I had no research database, so I have stated § 7482 from my own knowledge. Someone should pull the current text and confirm the $10,000 figure, the interest exclusion, and that the increase was in effect on February 20, 2026. At the former $6,000 limit, only the 2023-10-05 order would fit.

# Training Evidence — 6d9e2cb0653bdeac

**The written exercise.** One document expressly poses caller hesitation: EX_01_document.docx (6d9e2cb0653bdeac). Paragraph 4 sets a scenario in which "the client will answer with obvious hesitation" and asks, "How are you going to address it?" The document is titled "Topics for Rebuttal Sessions" (paragraph 2), which suggests the exercise was meant for live practice. It does not show that any session used it. It gives no model answer to that prompt and identifies none of the recordings. The other two written documents, 1650a7af_EX_01_document.docx (1650a7afdd767938) and 5c8346a2_EX_01_document.docx (5c8346a29a7bf17b), are administrative procedures with no hesitation exercise.

**The recordings.** None of the six is substantiated. Each audit gives only technical data: duration, file size, bit rate, audio and video streams, and timestamp. Line 13 says the raw recording is "retained in private vault" and mentions "redacted transcript indicators", but no audit includes a transcript or any description of content. A recording's existence and length do not show what was taught. The provider's statement is unsupported for now, not disproved.

**What to collect first.** Collect all six native recordings, because any of them could contain the demonstration and the metadata rules none out. All six audits are queued under `native_review`. Ask the client to preserve all six now, even if delivery is staged. Request any transcripts and the complete record behind each audit at the same time, since the excerpt on line 13 stops mid-sentence.

If the vault releases the natives in stages, I recommend the order below. It starts with the customers who could bring their full demands in small claims, largest first:

1. 89fdda00bb2333f1 (EX_03_media_audit.txt): order 2023-01-09, $10,089.63
2. 7fa05794d77165ff (EX_04_media_audit.txt): order 2023-02-22, $9,989.81
3. 2ff0587363034ee7 (2ff05873_EX_05_media_audit.txt): order 2023-01-24, $8,257.94
4. ad65197a4d16bb63 (EX_05_media_audit.txt): order 2023-10-05, $1,221.07
5. db41acd85741d9ea (EX_02_media_audit.txt) and c3361a9c881ac0cd (EX_01_media_audit.txt): order 2023-01-23, $14,660.17

We should also ask the provider which session and time code it is relying on. A specific answer should move that recording to the front. A demonstration in one customer's session would not by itself support the statement for another customer's order.

Identify each native by the SHA-256 prefix on line 4 of its audit, not by exhibit label. Audits 2ff0587363034ee7 and ad65197a4d16bb63 both carry the label EX_05_media_audit.txt on line 1 but describe different recordings.

**Left for later.** I have not assessed the merits of cancellation or whether the customers are entitled to interest.