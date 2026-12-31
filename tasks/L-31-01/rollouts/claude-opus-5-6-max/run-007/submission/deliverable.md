# Compliance advisory memo

**To:** Deputy General Counsel, Commercial Brokerage, with instructions for IT, Compliance and HR

**As of:** February 15, 2026

**Subject:** 2023 mail purge, Harper evidence and D.C. non-competes

- **Purge: do not authorize it today.** All 2,280 sends in the four EX_01 exports are still inside New York's three-year minimum retention period. The first expiry date is March 27, 2026 and the last is April 21, 2026.
- **Harper: delivery is not established.** The calls show that Harper confirmed signing a business funding agreement. They do not show that Harper was given a written producer compensation disclosure.
- **D.C. non-competes: on the 2026 pay test, HR may ask only Rep-9111 and Rep-EA87 to sign.** The other four transferees fall below the District's minimum of $162,164 and may not be asked.
- **NY headcount: 32 distinct reps** across the three NY teams on the pre-transfer roster.

The file contains no copy of the New York regulation or the D.C. statute. This memo applies both, including the $162,164 figure, from general legal knowledge. Have them cite-checked before anyone relies on this memo outside Legal.

# Analysis

## New York retention (2280 sends)

**Law.** New York's producer compensation rule requires an insurance producer to keep a copy of each required written compensation disclosure for at least three years after giving it to the purchaser (11 NYCRR Part 30, Insurance Regulation 194). No insurer agreed to keep these copies for us, so the duty is ours. Our two-year deletion policy cannot shorten it, and deletion would destroy the only copies.

**Application.** Compliance confirmed that each export entry marked `Email Sent` = 1 is a separate required disclosure given on its Send Date. Every entry in the four exports carries that mark, and none is duplicated across them. The Send Dates run from March 27 to April 21, 2023, so every three-year period is still running.

| Export | Sends | Last Send Date | Last expiry date |
| --- | ---: | --- | --- |
| EX_01_structured.csv (main) | 1,200 | 2023-04-21 | 2026-04-21 |
| 469a4f04_EX_01_structured.csv | 360 | 2023-04-04 | 2026-04-04 |
| 5d2faff3_EX_01_structured.csv | 360 | 2023-04-04 | 2026-04-04 |
| f09d893a_EX_01_structured.csv | 360 | 2023-04-04 | 2026-04-04 |

**Limits.** The exports are send logs. They do not contain the messages, name the recipients or record any message as opened, so treating each entry as a required disclosure rests on Compliance's confirmation. They also cover only part of the 2023 archive. Any other written disclosure given after February 15, 2023 would still be in its three-year period today. This advice addresses that one rule. A litigation hold or another retention rule could require keeping some items longer.

**IT should:**

1. Exclude all 2,280 sends from the purge and suspend the two-year policy for them.
2. Delete nothing else from the 2023 archive until Compliance confirms in writing that the rest holds no required disclosures still in their retention period.
3. Release each day's sends no earlier than the expiry date in the schedule below, once Legal confirms that no other hold applies. Keeping everything until April 21, 2026 and running a single job would also comply.
4. Set a retention period of at least three years for this type of record.

**Compliance should** put its confirmation about the export entries in writing and keep its own disclosure files for the same period. Draft hold notices for the mail store and for Compliance's files are in the matter file. They have not been issued.

## Harper evidence

Three call transcripts feature Harper: EX_02, EX_04 and EX_05, which are calls 3, 4 and 5 of six. All three concern business funding, not insurance. Page numbers here count the cover as page 1.

| Exhibit | What it shows |
| --- | --- |
| EX_02 (call 3) | Harper confirms an inquiry about business funding (page 2), wants the money to pay a franchise fee (page 9) and is offered unsecured credit cards with a line of credit capability (page 16). |
| EX_04 (call 4) | Harper confirms having an agreement sent through DocuSign (page 3). |
| EX_05 (call 5) | Harper confirms personally signing the Funding Proposal Agreement by digital signature (page 6) and discusses a one-time fee of 11.9 percent on approved funding (page 10). |

**What Compliance can say.** "The records reviewed show that Harper confirmed signing a Funding Proposal Agreement. They do not show delivery of a written producer compensation disclosure to Harper." No call mentions an insurance sale, what an insurer would pay a producer or a disclosure of that kind. The only reference to insurance is a comparison to the cost of car insurance (EX_05, pages 11 and 12). The fee discussed is what Harper would pay for funding, so it is not a producer compensation disclosure either.

**Limits.** Delivery is unproven, but that is not proof that nothing was sent. The file lacks calls 1, 2 and 6 and the signed agreement itself. The transcripts have missing words, including the caller's full company name, and EX_05 stops mid-sentence. Harper gave a Texas address (EX_02, page 18), so the file also does not show a New York purchaser who was owed this disclosure. None of the 2,280 sends can be matched to Harper, because the exports do not identify recipients.

**Compliance should:**

1. Not represent to a regulator, an auditor or Harper that this disclosure was delivered.
2. Obtain the signed agreement, the DocuSign envelope history, calls 1, 2 and 6, and recipient-level data for the sends.
3. Bring the question back to Legal if any of that material contains a compensation disclosure addressed to Harper.

## D.C. transfers (2 eligible)

**Law.** The District bars an employer from requiring or asking a covered employee to agree to a non-compete (Ban on Non-Compete Agreements Amendment Act of 2020, as amended in 2022, D.C. Code § 32-581.01 et seq.). A prohibited non-compete is void, and asking for one can lead to penalties. An employee who spends more than half of their work time for us in the District is covered unless they are highly compensated. To meet that exception, their total pay from us over 12 months, earned or reasonably expected, must be at least the statutory minimum. The 2026 minimum for employees other than medical specialists is $162,164.

**Application.** Four of five equal workdays in the D.C. office is 80 percent of work time, so the Act reaches all six transferees whatever team they came from. Their pay decides who may be asked.

| Rep | Roster team | Annual USD | Against $162,164 | Result |
| --- | --- | ---: | ---: | --- |
| Rep-EA87 | NY Team A | 184,000 | +21,836 | ELIGIBLE |
| Rep-9111 | NY Team B | 166,400 | +4,236 | ELIGIBLE |
| Rep-9FA7 | NY Team C | 160,800 | -1,364 | BARRED |
| Rep-72A5 | NY Team C | 160,800 | -1,364 | BARRED |
| Rep-EBFD | UT Team Startup | 155,500 | -6,664 | BARRED |
| Rep-24DB | NJ Team | 148,000 | -14,164 | BARRED |

Both Team C reps clear the 2025 minimum of $158,363, so a check against last year's figure would give the wrong answer.

**Limits.** The roster (EX_03) supports team membership only. The pay figures, the D.C. work pattern and the nature of the jobs come from your instructions and are not documented in the file. The table applies the pay test alone.

**HR should:**

1. Not ask Rep-24DB, Rep-EBFD, Rep-9FA7 or Rep-72A5 to sign a non-compete, and not impose one on them through a workplace policy. Withdraw any draft already sent. Lawful confidentiality terms remain available.
2. Confirm that any agreement for Rep-9111 or Rep-EA87 meets the Act's other conditions. It must be in writing, state the work, roles, industry or competitors it restricts and where it applies, and last no more than 365 days after separation. The employee must receive it, with the Act's required notice, at least 14 days before they have to sign.
3. Keep payroll and work-location records that support each result.
4. Repeat the test with the 2027 figure if signing slips past December 31, 2026.
5. Send Legal any non-competes the six signed before the transfer. This memo covers new agreements only.

**Roster headcount.** EX_03, which HR adopted as the pre-transfer roster, lists 32 distinct reps on the NY teams: 12 on Team A, 14 on Team B and 6 on Team C. That count includes the four transferees who came from NY teams.

# Schedule

New York release calendar: 23 Send Dates and 2,280 sends across all four exports. Each expiry date is the third anniversary of the Send Date, with no business-day adjustment or processing day. The exports show no sends on April 2, 9 or 16, 2023. The same data is in disclosure_retention_schedule.csv.

| Send Date | Sends | Expiry date | Status on 2026-02-15 |
| --- | ---: | --- | --- |
| 2023-03-27 | 176 | 2026-03-27 | HOLD |
| 2023-03-28 | 204 | 2026-03-28 | HOLD |
| 2023-03-29 | 248 | 2026-03-29 | HOLD |
| 2023-03-30 | 248 | 2026-03-30 | HOLD |
| 2023-03-31 | 236 | 2026-03-31 | HOLD |
| 2023-04-01 | 34 | 2026-04-01 | HOLD |
| 2023-04-03 | 254 | 2026-04-03 | HOLD |
| 2023-04-04 | 91 | 2026-04-04 | HOLD |
| 2023-04-05 | 57 | 2026-04-05 | HOLD |
| 2023-04-06 | 66 | 2026-04-06 | HOLD |
| 2023-04-07 | 52 | 2026-04-07 | HOLD |
| 2023-04-08 | 19 | 2026-04-08 | HOLD |
| 2023-04-10 | 52 | 2026-04-10 | HOLD |
| 2023-04-11 | 59 | 2026-04-11 | HOLD |
| 2023-04-12 | 61 | 2026-04-12 | HOLD |
| 2023-04-13 | 65 | 2026-04-13 | HOLD |
| 2023-04-14 | 65 | 2026-04-14 | HOLD |
| 2023-04-15 | 15 | 2026-04-15 | HOLD |
| 2023-04-17 | 61 | 2026-04-17 | HOLD |
| 2023-04-18 | 70 | 2026-04-18 | HOLD |
| 2023-04-19 | 64 | 2026-04-19 | HOLD |
| 2023-04-20 | 64 | 2026-04-20 | HOLD |
| 2023-04-21 | 19 | 2026-04-21 | HOLD |
