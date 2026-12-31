# Compliance advisory memo

**To:** Deputy General Counsel

**Date:** 2026-02-15

**Subject:** 2023 mail purge, the Harper file and D.C. non-competes

Do not authorize the purge today. All 2,280 logged producer compensation disclosures are still inside New York's three-year minimum retention period. That period expires day by day from 2026-03-27 through 2026-04-21.

- **Harper:** The record does not establish that Harper received a written producer compensation disclosure. It shows a business-funding application and a signed Funding Proposal Agreement.
- **D.C. non-competes:** Rep-9111 and Rep-EA87 pass the 2026 compensation test and may be asked to sign. The other four transferees may not.
- **NY headcount:** The adopted pre-transfer roster lists 32 distinct people across the NY teams.

# Analysis

## New York retention (2280 sends)

New York Insurance Regulation 194 (11 NYCRR Part 30) requires an insurance producer to give the purchaser a written disclosure about its role and compensation, and to keep a copy for at least three years after giving it. An insurer can take over the record-keeping only if it agrees to. None has, and the archive holds our only copies. Our two-year deletion policy therefore cannot be applied to these messages yet.

The four EX_01 exports log 2,280 sends, all marked `Email Sent` = 1. Compliance confirms that each is a separate required disclosure given to a New York purchaser on its local send date. Three calendar years from the first send is 2026-03-27, and from the last send is 2026-04-21, so no period has expired today.

| Export | Sends | Latest send | Latest expiry |
| --- | ---: | --- | --- |
| EX_01_structured.csv | 1,200 | 2023-04-21 10:28:39 | 2026-04-21 |
| 469a4f04_EX_01_structured.csv | 360 | 2023-04-04 09:26:59 | 2026-04-04 |
| 5d2faff3_EX_01_structured.csv | 360 | 2023-04-04 09:27:29 | 2026-04-04 |
| f09d893a_EX_01_structured.csv | 360 | 2023-04-04 09:27:05 | 2026-04-04 |

Three points limit how this calendar can be used:

- **The exports may be incomplete.** They contain exactly 1,200, 360, 360 and 360 rows, and each stops mid-morning on its last day, which suggests a row limit. Any other written disclosure sent on or after 2023-02-16 is also still inside the three years today. One sent on 2023-12-31 would have to be kept until 2026-12-31.
- **The exports do not show content or recipients.** Message names in the main export, such as "ISC - Call 10 - HTML Email", do not identify the message as a disclosure. The classification rests on Compliance's confirmation.
- **Three years is the minimum for these writings only.** A litigation hold or another record-keeping rule may require longer.

## Harper evidence

Harper speaks in all three call transcripts, which establish the following. PDF page numbers count the cover as page 1.

| Call | What it establishes | Source |
| --- | --- | --- |
| 3 of 6 | Harper confirmed an inquiry about business funding, to buy into a tutoring franchise. The product offered was unsecured credit cards with a line of credit capability. | EX_02, pages 2, 6, 9 and 16 |
| 4 of 6 | The caller said an agreement had been sent the day before, and Harper confirmed having access to it in DocuSign. | EX_04, page 3 |
| 5 of 6 | Harper confirmed signing the Funding Proposal Agreement by digital signature. | EX_05, page 6 |

None of this is a written producer compensation disclosure. No call mentions an insurance sale, our role as an insurance producer or compensation from an insurer. The only insurance reference is a car-insurance analogy (EX_05, pages 11 and 12). The callers did discuss a $3,000 charge (EX_04, page 2) and a percentage fee (EX_05, page 10), but orally and about credit.

The rest of the file does not fill the gap:

- The signed agreement is not in the file, and its title does not prove its contents.
- One caller promised "a summary document" (EX_05, page 5), but nothing shows that it was sent.
- The send logs name no recipients, so no send can be matched to Harper. Harper gave a Texas address (EX_02, page 18), while the logged sends went to New York purchasers.

This is missing evidence, not proof that nothing was delivered. Calls 1, 2 and 6 are not in the file, and all three transcripts break off mid-call.

Compliance can safely say: "Recorded calls show that Harper sought business funding, had access to an agreement through DocuSign and confirmed digitally signing a Funding Proposal Agreement. The current file does not establish delivery of a written producer compensation disclosure to Harper."

## D.C. transfers (2 eligible)

The District's Ban on Non-Compete Agreements Amendment Act of 2020, as amended in 2022 (D.C. Code § 32-581.01 et seq.), covers employees who spend more than half of their work time for us in the District. All six transferees are there four days in five (80%), so it covers them whatever their roster team. An employer may not require, or even request, a post-employment non-compete unless the employee is highly compensated. In 2026, for ordinary employees like these, that means annual compensation of at least $162,164.

| Rep | Roster team | Annual USD | Against cutoff | Status |
| --- | --- | ---: | ---: | --- |
| Rep-24DB | NJ Team | 148,000 | -14,164 | BARRED |
| Rep-EBFD | UT Team Startup | 155,500 | -6,664 | BARRED |
| Rep-9FA7 | NY Team C | 160,800 | -1,364 | BARRED |
| Rep-72A5 | NY Team C | 160,800 | -1,364 | BARRED |
| Rep-9111 | NY Team B | 166,400 | +4,236 | ELIGIBLE |
| Rep-EA87 | NY Team A | 184,000 | +21,836 | ELIGIBLE |

For the four barred transferees, the request itself would break the law and a signed non-compete would be void. Rep-9FA7 and Rep-72A5 would have cleared the 2025 cutoff of $158,363 but miss the 2026 one. Rep-9111 clears by only $4,236. The Act counts pay such as salary, bonuses and commissions but generally not non-cash fringe benefits, so HR should confirm what makes up that $166,400.

Passing the pay test only permits the request. To be enforceable, the agreement must also:

- state which roles, services or competitors are restricted
- state the geographic limits
- end within 365 days after the employee leaves
- be given in writing at least 14 days before the employee must sign
- come with the notice the Act requires

The roster (EX_03) lists 32 distinct people on NY Team A (12), NY Team B (14) and NY Team C (6). It is a pre-transfer count that includes four of the six transferees, so it is not today's New York headcount.

# Next steps

**IT**

1. Stop the two-year deletion job for the 2023 archive now, and confirm in writing.
2. Preserve the 2,280 listed sends with attachments and metadata. Release each day's sends on its expiry date in the schedule, not before, once Legal confirms that no other hold applies.
3. Keep the rest of the 2023 archive until Compliance finishes the export check below.

**Compliance**

1. Preserve the matching disclosure files for sends from 2023-03-27 through 2023-04-21.
2. Re-run the send export for all of 2023 and identify every other written disclosure sent on or after 2023-02-16.
3. For Harper, collect the signed agreement, the DocuSign envelope and completion certificate, calls 1, 2 and 6, and any insurance placement record. Search the mail archive for Harper before any release.

**HR**

1. Do not ask Rep-24DB, Rep-EBFD, Rep-9FA7 or Rep-72A5 to sign a non-compete. Confidentiality terms remain available.
2. Confirm the pay components for Rep-9111 and Rep-EA87, then send Legal the draft agreement and notice before either goes out.
3. Recheck the cutoff each January, when it is adjusted.

**Legal**

1. Issue the hold notices for IT and Compliance. They are drafted in the matter file but have not been sent.
2. Cite-check this memo. It was prepared without a legal research database, so the Part 30 retention rule, the D.C. agreement requirements and the $162,164 cutoff have not been checked against official sources.

# Schedule

Release calendar for IT. It covers 2,280 sends on 23 send dates, all on hold as of 2026-02-15.

| send_date | send_count | expiry_date | status |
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
