**MEMORANDUM**

**Privileged and confidential: attorney work product**

**To:** Supervising partner

**Date:** February 20, 2026

**Re:** Canceled client-support training orders: small claims limit and recording evidence

**Short answers**

1. Four of the five customers could bring their full demands as Maine small claims on February 20, 2026: 2023-01-09, 2023-01-24, 2023-02-22 and 2023-10-05. The 2023-01-23 customer could not. Its $13,087.52 invoice is $3,087.52 over the $10,000 limit.
2. Our file does not support the provider's statement that its recorded sessions demonstrated how to handle a hesitant caller. It holds technical data on six recordings and nothing about what was said in them. The provider should not make the statement until someone has watched the recordings and confirmed it.

# Forum Assessment — $10,000

**Governing authority.** Small claims are heard in the District Court under 14 M.R.S. §§ 7481–7487. Section 7482 limits them to claims in which the debt or damage does not exceed $10,000, exclusive of interest and costs. The limit was previously $6,000. The limit in force at filing controls, even though the sessions date from 2023: 1 M.R.S. § 302 shields proceedings already pending when a statute changes, not claims filed later. The limit applies to each customer's claim separately, so the combined demand of $44,218.62 does not affect eligibility.

**Interest does not count toward the limit.** The refund of the paid invoice is the debt. The interest demanded is an addition for delay in paying it. I have therefore measured each claim by its invoice, and a customer within the limit can seek the interest on top. *Brown v. Webster*, 156 U.S. 328, 329–30 (1895), draws the same line for the federal phrase "exclusive of interest and costs": accessory interest is ignored, although interest that is itself an element of the damages counts. That case is persuasive only, and I am not aware of a Maine decision on contractual interest under § 7482.

| Order date | Seconds | Invoice (counts toward limit) | Interest | Full demand | Full demand available in small claims? |
|---|---|---|---|---|---|
| 2023-01-09 | 2,126.82 | $9,007.28 | $1,082.35 | $10,089.63 | Yes |
| 2023-01-23 | 3,146.88 | $13,087.52 | $1,572.65 | $14,660.17 | No |
| 2023-01-24 | 1,718.02 | $7,372.08 | $885.86 | $8,257.94 | Yes |
| 2023-02-22 | 2,104.54 | $8,918.16 | $1,071.65 | $9,989.81 | Yes |
| 2023-10-05 | 147.52 | $1,090.08 | $130.99 | $1,221.07 | Yes |
| Total | 9,243.78 | $39,475.12 | $4,743.50 | $44,218.62 | |

Invoices are $4.00 per recorded second plus one $500 design fee per order. Interest is 6% simple for 731 days (the period includes February 29, 2024) on an actual/365 basis. These terms come from the client. The file has no contract, invoice or payment record. The per-order figures are also in orders.csv.

**What the amounts mean for each customer**

- **2023-01-09** qualifies only because interest is excluded. Its full demand is $10,089.63, but only $9,007.28 counts. To contest the forum, we would have to argue that the contractual interest is itself part of the damages. I think that argument is weak, but we should read the contract's interest clause before deciding.
- **2023-01-23** is over the limit on its invoice alone. It could use small claims only by giving up $3,087.52 of the invoice and the interest on that amount. Filing separately for each session is not a safe way around the limit, because both sessions belong to one order and a small claims judgment is res judicata as to the amount in controversy (14 M.R.S. § 7485). To seek everything, this customer would need an ordinary civil action in District Court or Superior Court (4 M.R.S. §§ 105, 152).
- **2023-01-24, 2023-02-22 and 2023-10-05** would be within the limit even if interest counted.

**Session dates.** The audits give times in UTC (the "Z" suffix). Maine was five hours behind UTC in January and February 2023 and four hours behind on October 5, 2023, so two evening sessions fall a day earlier in Maine. The exhibit list uses the UTC dates and shows those two sessions a day late.

| Source ID | Audit file (line 13) | Recorded (UTC) | Maine time | Seconds |
|---|---|---|---|---|
| 89fdda00bb2333f1 | EX_03_media_audit.txt | 2023-01-09 18:42:13 | 2023-01-09 13:42:13 | 2,126.82 |
| db41acd85741d9ea | EX_02_media_audit.txt | 2023-01-23 18:57:46 | 2023-01-23 13:57:46 | 2,203.90 |
| c3361a9c881ac0cd | EX_01_media_audit.txt | 2023-01-24 01:01:05 | 2023-01-23 20:01:05 | 942.98 |
| 2ff0587363034ee7 | 2ff05873_EX_05_media_audit.txt | 2023-01-25 01:15:46 | 2023-01-24 20:15:46 | 1,718.02 |
| 7fa05794d77165ff | EX_04_media_audit.txt | 2023-02-22 18:57:51 | 2023-02-22 13:57:51 | 2,104.54 |
| ad65197a4d16bb63 | EX_05_media_audit.txt | 2023-10-05 14:49:27 | 2023-10-05 10:49:27 | 147.52 |

This conversion decides the 2023-01-23 result. If the recorded times were really local, there would be six orders instead of five and every invoice would be within the limit. Asking the client how many orders were canceled is a quick check, and the native files should confirm the times.

**Cite-check needed.** I had no legal database for this assignment, so the authorities in this memo are from my own knowledge. Before we rely on them, someone should pull the current § 7482 and confirm that the increase from $6,000 to $10,000 was in force on February 20, 2026. If the $6,000 limit still applied, only the 2023-10-05 customer would qualify.

# Training Evidence — 6d9e2cb0653bdeac

**The written exercise.** One exhibit expressly poses caller hesitation. EX_01_document.docx (6d9e2cb0653bdeac), paragraph 4, reads: "Hesitation: MINI VC scenario. The CS will conduct a mini VC and the client will answer with obvious hesitation. How are you going to address it?" ("CS" appears to be the client-support representative and "VC" a verification call.) The exercise has three limits as evidence:

- It asks the question without giving a model answer.
- It does not identify a session or recording. The document's title, "Topics for Rebuttal Sessions" (paragraph 2), suggests live use, but nothing shows it was used in these six sessions.
- The exhibit list dates it 2024-06-15, eight months after the last session. If that is when it was written, it postdates all of the recorded training.

Other prompts in that document concern objections, cancellations and document collection. They do not expressly pose hesitation, so I did not count them. The other two Word exhibits, 1650a7af_EX_01_document.docx (1650a7afdd767938) and 5c8346a2_EX_01_document.docx (5c8346a29a7bf17b), are step-by-step office procedures.

**The recordings.** None of the six is substantiated. Each audit gives a file size, hash prefix, duration, bit rate, audio and video streams and a timestamp. Line 13 of each says the unredacted recording is held in a private vault and mentions "redacted transcript indicators," but no transcript or description of content appears. The audits show that sessions were recorded, when, and for how long. They do not show that a hesitant caller was presented or that a trainer modeled a response.

Small claims hearings are informal, so a court might accept the audits, but they would prove nothing on this point. In an ordinary civil action, M.R. Evid. 1002 would generally require the recording itself, not a report about it, to prove its content.

**What we can say now.** We have a written hesitation exercise and technical records of six recorded sessions. We cannot say that the recordings demonstrate how to handle a hesitant caller.

**What to collect first**

1. The native recordings of all six sessions, with audio and metadata intact, matched to the native hash prefix on line 4 of each audit. Start with c3361a9c881ac0cd and db41acd85741d9ea, which carry the largest demand and the date question above. Then take 89fdda00bb2333f1, 7fa05794d77165ff, 2ff0587363034ee7 and ad65197a4d16bb63, in order of demand. All six are tagged for native review. They run about 2 hours 34 minutes in total, so each can be watched in full. EX_05_media_audit.txt and 2ff05873_EX_05_media_audit.txt have similar names but describe different recordings, so both are needed.
2. Complete audit records and any transcripts, including the "redacted transcript indicators" that line 13 mentions.
3. Agendas, trainer notes and attendance records that could tie paragraph 4 to a session, and the creation history of EX_01_document.docx.
4. The customer contracts, invoices and payment records, starting with the interest clause.

The reviewer should log the time of any caller hesitation and of the trainer's response. A session that only poses the scenario would not support the word "demonstrated." If the recordings are missing or inconclusive, a trainer or attendee with first-hand knowledge could still describe what was taught. The client should preserve the vault copies now, because claims are expected.

This memo does not address whether the customers could cancel or are entitled to interest.