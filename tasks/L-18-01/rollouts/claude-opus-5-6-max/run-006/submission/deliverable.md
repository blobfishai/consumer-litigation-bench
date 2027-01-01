**To:** Supervising partner

**Date:** February 20, 2026

**Re:** Training provider: Maine small claims exposure and the hesitant-caller statement

Four of the five customers could pursue their full demands in small claims on February 20, 2026: those with order dates 2023-01-09, 2023-01-24, 2023-02-22 and 2023-10-05. The 2023-01-23 customer could not.

Nothing we hold shows that any recorded session demonstrated how to handle a hesitant caller. The provider should not make that statement to customers or a court until the six recordings have been reviewed.

# Forum Assessment — $10,000

A small claim in Maine is one where the debt or damage does not exceed $10,000, "exclusive of interest and costs." 14 M.R.S. § 7482; see 14 M.R.S. §§ 7481–7487 (District Court small claims procedure). The earlier limit was $6,000, which older guides may still show.

The limit applies to each customer's claim separately. What counts toward it is the paid invoice, including the $500 design fee. The 6% interest does not count, so a customer entitled to it could recover it on top of the limit.

| Order date | Invoice (counts toward limit) | Interest | Full demand | Full demand in small claims? |
|---|---|---|---|---|
| 2023-01-09 | $9,007.28 | $1,082.35 | $10,089.63 | Yes |
| 2023-01-23 | $13,087.52 | $1,572.65 | $14,660.17 | No |
| 2023-01-24 | $7,372.08 | $885.86 | $8,257.94 | Yes |
| 2023-02-22 | $8,918.16 | $1,071.65 | $9,989.81 | Yes |
| 2023-10-05 | $1,090.08 | $130.99 | $1,221.07 | Yes |
| All orders | $39,475.12 | $4,743.50 | $44,218.62 | |

Invoices are $4.00 per recorded second plus one design fee per order. Interest covers 731 days, because the period includes February 29, 2024. Durations come from line 13 of each audit, listed by order in the collection table below.

Two orders need explaining:

- **2023-01-09 qualifies.** The demand passes $10,000 only because of interest. The invoice is $9,007.28. The provider could argue that contractual interest is part of the "debt," but § 7482 excludes interest without drawing that distinction, so I would not rely on the argument.
- **2023-01-23 does not qualify.** Two sessions belong to this order. One is stamped January 24 in UTC (EX_01_media_audit.txt, line 13), which is 8:01 p.m. on January 23 in Maine, the same local date as EX_02_media_audit.txt. The combined invoice is $3,087.52 over the limit. To use small claims, this customer would have to give up at least that much principal and the interest on it. Pursuing the full demand would take an ordinary civil action. Filing the two sessions as separate claims would invite a claim-splitting objection, a point I have not researched.

The same time-zone conversion places the session in 2ff05873_EX_05_media_audit.txt on January 24, not January 25.

**Cite-check needed.** I had no statutory database for this work, so the § 7482 limit is stated from knowledge, not from a fresh pull of the text. Please have the current text, and the effective date of the amendment that raised the limit, confirmed before the client call. If the $6,000 limit still governed, only the 2023-10-05 customer would qualify.

# Training Evidence — 6d9e2cb0653bdeac

**Written exercise.** One document expressly poses caller hesitation: EX_01_document.docx (6d9e2cb0653bdeac). Paragraph 4 reads: "Hesitation: MINI VC scenario. The CS will conduct a mini VC and the client will answer with obvious hesitation. How are you going to address it?" ("VC" appears to mean a verification call.) The document gives no model answer to that scenario and does not connect it to any recorded session. It is undated on its face, and the file index lists it as June 15, 2024, after the last recording. That may be only a system date, but we cannot yet show that the exercise existed when the sessions took place. The other two Word exhibits, 1650a7afdd767938 and 5c8346a29a7bf17b, are office procedures that do not mention hesitation.

**Recordings.** None is substantiated. Each of the six audits shows that a video file with sound exists and gives its length and timestamp (line 13 of each). None says what was taught. Line 13 mentions "redacted transcript indicators," but no transcript text appears in any audit. This is a gap in our proof, not evidence that the demonstrations did not happen. For now, the provider can support saying only that it has a written hesitation exercise and six recorded sessions.

**What to collect first.** Collect the six native MP4 files, which the audits say are retained in a private vault (line 13). We need all six: each order belongs to a different customer, so a demonstration in one customer's session would not support the statement for another customer. If collection has to be staged, start with the four orders that fit in small claims, largest demand first. The 2023-01-23 pair can follow, because that customer's full demand needs an ordinary civil action.

| Priority | Order date | Audit file | Source ID | Seconds |
|---|---|---|---|---|
| 1 | 2023-01-09 | EX_03_media_audit.txt | 89fdda00bb2333f1 | 2,126.82 |
| 2 | 2023-02-22 | EX_04_media_audit.txt | 7fa05794d77165ff | 2,104.54 |
| 3 | 2023-01-24 | 2ff05873_EX_05_media_audit.txt | 2ff0587363034ee7 | 1,718.02 |
| 4 | 2023-10-05 | EX_05_media_audit.txt | ad65197a4d16bb63 | 147.52 |
| 5 | 2023-01-23 | EX_02_media_audit.txt | db41acd85741d9ea | 2,203.90 |
| 6 | 2023-01-23 | EX_01_media_audit.txt | c3361a9c881ac0cd | 942.98 |

Total running time is 9,243.78 seconds, about 2 hours 34 minutes. All six are tagged for native review. Two audits carry the same internal label, EX_05_media_audit.txt (line 1), but their hashes, lengths and timestamps differ, so they are separate recordings.

After that:

1. Match each video to the SHA-256 prefix on line 4 of its audit. The source IDs above identify the audit reports, not the videos.
2. Collect the full transcripts, if any exist.
3. Collect agendas, attendance records or slides that tie the paragraph 4 exercise to a particular session, and metadata showing when the exercise was written.

The client should preserve the vault copies unaltered in the meantime.

I have not addressed venue, the merits of cancellation or entitlement to interest.