**Privileged and confidential: attorney work product**

**To:** Supervising partner

**As of:** February 20, 2026

**Re:** Canceled client-support training orders: Maine small claims limit and proof of hesitant-caller training

**Short answer**

1. **Forum.** The small claims limit is $10,000, not counting interest and costs. Four of the five customers could bring their full demands there: those with orders dated 2023-01-09, 2023-01-24, 2023-02-22 and 2023-10-05. The 2023-01-23 customer could not, because that customer's paid invoice alone is $13,087.52.
2. **Evidence.** The exhibits do not support the statement that the recorded sessions demonstrated how to handle a hesitant caller. They contain one written exercise on the subject and nothing that shows what any recording contains. All six native recordings need to be collected.

The five demands total $44,218.62. This memo leaves aside the merits of cancellation and entitlement to interest. The legal citations still need to be checked against a current source before the client call, as explained below.

# Forum Assessment — $10,000

**Authority.** The Maine District Court hears small claims under 14 M.R.S. §§ 7481–7487. Section 7482 defines a small claim as one in which the debt or damage does not exceed $10,000, "exclusive of interest and costs." The limit used to be $6,000, and some guides still show that figure. Section 7481 permits monetary relief and orders to refund, so a refund demand fits the forum.

The amount that counts is therefore the paid invoice. Each customer claims contractual interest on top of it. That interest does not count toward the limit, and asking for it does not take a customer out of small claims.

**Order amounts.** Each invoice is $4.00 per recorded second plus one $500 design fee. Interest is simple, at 6% a year for 731 days (the period includes February 29, 2024) over a 365-day year. Durations come from line 13 of each media audit. The file orders.csv has the same figures with source IDs.

| Order date (Maine) | Seconds | Paid invoice (counts toward limit) | Interest | Full demand | Full demand in small claims? |
|---|---|---|---|---|---|
| 2023-01-09 | 2,126.82 | $9,007.28 | $1,082.35 | $10,089.63 | Yes |
| 2023-01-23 | 3,146.88 | $13,087.52 | $1,572.65 | $14,660.17 | No |
| 2023-01-24 | 1,718.02 | $7,372.08 | $885.86 | $8,257.94 | Yes |
| 2023-02-22 | 2,104.54 | $8,918.16 | $1,071.65 | $9,989.81 | Yes |
| 2023-10-05 | 147.52 | $1,090.08 | $130.99 | $1,221.07 | Yes |
| Total | 9,243.78 | $39,475.12 | $4,743.50 | $44,218.62 | |

Two orders need care:

- **2023-01-09.** The full demand exceeds $10,000 only because of interest. The invoice is $992.72 under the limit, so this customer qualifies. This is the only result that depends on excluding interest.
- **2023-01-23.** This order covers two sessions: EX_02_media_audit.txt (db41acd85741d9ea) and EX_01_media_audit.txt (c3361a9c881ac0cd). The audits give times in UTC. The second session is stamped 2023-01-24T01:01:05Z, which was 8:01 p.m. on January 23 in Maine. Together, the two sessions put the invoice $3,087.52 over the limit. Grouping by UTC date would separate them and wrongly make this customer look eligible.

The same conversion places 2ff05873_EX_05_media_audit.txt (2ff0587363034ee7) on January 24 rather than January 25.

**Options for the 2023-01-23 customer.** That customer could seek the full $14,660.17 on the regular civil docket. Using small claims would mean giving up $3,087.52 of principal and the interest on it. Filing one claim per session would invite a claim-splitting defense, because both sessions belong to one order. See *Beegan v. Schmidt*, 451 A.2d 642 (Me. 1982) (transactional test for claim preclusion).

**Check before the client call.** No legal authority is in the exhibits, and this workspace has no legal database, so I have not checked these citations against a current source. Please have § 7482 and its amendment history pulled to confirm that the $10,000 limit was in force on February 20, 2026. At the former $6,000 limit, only the 2023-10-05 customer would qualify. This section covers the dollar limit only and assumes venue and personal jurisdiction are proper.

# Training Evidence — 6d9e2cb0653bdeac

**Written exercise.** One document expressly poses caller hesitation: EX_01_document.docx (6d9e2cb0653bdeac), paragraph 4. It reads: "Hesitation: MINI VC scenario. The CS will conduct a mini VC and the client will answer with obvious hesitation. How are you going to address it?" ("VC" appears to mean verification call.) The exercise asks the question and gives no model answer. Some other prompts in the document quote reluctant clients, such as paragraph 22, but only paragraph 4 names and describes hesitation. The other two Word exhibits (1650a7afdd767938 and 5c8346a29a7bf17b) are procedural instructions with no such exercise.

**Recordings.** None is substantiated. Each of the six media audits reports a duration, file size, bit rate, audio and video streams, and a timestamp (line 13). Each says the raw file is "retained in private vault" and mentions "redacted transcript indicators," but none contains transcript text, a topic or a session title. The listed audio stream shows only that the file has a sound track, not what was said. Nothing in the exhibits links the written exercise to any session.

**What the evidence supports today.** The provider recorded six sessions totaling 9,243.78 seconds, and the exhibits include a written exercise on caller hesitation. Neither we nor the provider should claim more until the recordings are reviewed. The proof must also be specific to each customer: a demonstration in one customer's session does not show one in another's.

**Collect first: the six native recordings.** They are the only direct record of what was said. Line 4 of each audit shows a different hash prefix, so these are six distinct files. Their total running time is about 2 hours 34 minutes. I have queued all six audits for native review. Please ask the client now to preserve the vault copies unaltered. All six should be pulled together. If they must be staged, the order below starts with customers who can bring full demands in small claims, largest demand first.

| Pull order | Maine date and time | Source ID | Audit file | Seconds |
|---|---|---|---|---|
| 1 | 2023-01-09, 1:42 p.m. | 89fdda00bb2333f1 | EX_03_media_audit.txt | 2,126.82 |
| 2 | 2023-02-22, 1:57 p.m. | 7fa05794d77165ff | EX_04_media_audit.txt | 2,104.54 |
| 3 | 2023-01-24, 8:15 p.m. | 2ff0587363034ee7 | 2ff05873_EX_05_media_audit.txt | 1,718.02 |
| 4 | 2023-10-05, 10:49 a.m. | ad65197a4d16bb63 | EX_05_media_audit.txt | 147.52 |
| 5 | 2023-01-23, 1:57 p.m. | db41acd85741d9ea | EX_02_media_audit.txt | 2,203.9 |
| 6 | 2023-01-23, 8:01 p.m. | c3361a9c881ac0cd | EX_01_media_audit.txt | 942.98 |

Match each native file to the byte count and SHA-256 prefix at lines 3 and 4 of its audit. The source IDs above identify the audits, not the native files. Then log the exact time of any exchange in which a caller hesitates and someone models a response.

**Collect next:**

1. The complete audit records and any transcripts. Line 13 of each audit mentions transcript indicators but breaks off mid-sentence.
2. Session agendas, attendance records and the identity of each session's trainer, any of which may tie a session to the exercise.
3. The native Word file of the exercise, with its version history. The exhibit index dates it 2024-06-15, after every recording, but all three Word exhibits carry that date, so it may not show when the exercise was written.
4. Signed orders, paid invoices and payment records. None is in the exhibits, so the amounts above rest on the client's confirmed pricing and the audited durations.
