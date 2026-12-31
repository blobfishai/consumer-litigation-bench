# Compliance advisory memo

**To:** Deputy General Counsel

**For action by:** IT, Compliance and HR

**As of:** February 15, 2026

**Do not authorize the full purge today.** A narrower purge could follow once the disclosures below are excluded and the two open questions about the rest of the archive are resolved.

- **IT:** All 2,280 written compensation disclosures in the four exports must be kept. The first can be released on 2026-03-27 and the last on 2026-04-21.
- **Compliance:** The record does not establish that Harper was given a written producer compensation disclosure.
- **HR:** Of the six D.C. transferees, only Rep-9111 and Rep-EA87 may be asked to sign a new non-compete under the 2026 compensation test. The pre-transfer roster lists 32 distinct people across the NY teams.

**Before this memo circulates:** the file contains no copies of the New York regulation, the D.C. statute or the 2026 threshold notice. Check the legal citations and the $162,164 figure against the official sources.

# Analysis

## New York retention (2280 sends)

**The rule.** New York Insurance Regulation 194 (11 NYCRR Part 30) requires an insurance producer to keep a copy of each written compensation disclosure for at least three years after it is fully provided. No insurer agreed to keep these copies for us, so the duty is ours. Our two-year deletion policy cannot shorten it.

**The count.** Compliance confirms that each entry marked `Email Sent` = 1 is a separate required disclosure. All 2,280 entries carry that mark, and none has reached three years.

| Export | Sends | First send date | Last send date | Last expiry |
| --- | ---: | --- | --- | --- |
| main | 1,200 | 2023-03-27 | 2023-04-21 | 2026-04-21 |
| 469a4f04 | 360 | 2023-03-27 | 2023-04-04 | 2026-04-04 |
| 5d2faff3 | 360 | 2023-03-27 | 2023-04-04 | 2026-04-04 |
| f09d893a | 360 | 2023-03-27 | 2023-04-04 | 2026-04-04 |

The Schedule at the end gives the release date for each send date.

**Limits.** The calendar covers these disclosures only. Two questions stay open for the rest of the 2023 archive:

- **Are the exports complete?** They contain exactly 1,200, 360, 360 and 360 sends, and each stops mid-morning on its last day. That suggests a row limit cut them off. Any required written disclosure given after 2023-02-15 is still inside its three years, even if it is not in an export.
- **Does anything else apply?** This memo does not review other retention rules or legal holds.

**IT should:**

1. Exclude the 2,280 messages and their attachments from the purge. They are our only copies.
2. Leave the rest of the 2023 archive alone until Compliance confirms the exports are complete and Legal clears any other holds.
3. Release each day's messages on the date in the Schedule, unless another hold applies by then.

## Harper evidence

**Finding.** The calls do not establish delivery of a written producer compensation disclosure to Harper. All three are about business funding, not an insurance contract.

| Call | What it shows | Source (PDF page, cover = 1) |
| --- | --- | --- |
| EX_02_record.pdf (Call 3 of 6) | Harper wanted $18,000 toward buying a tutoring franchise. The product offered was unsecured credit cards with a line of credit. | Page 6, line 23; page 9, lines 12-16; page 16, lines 14-19 |
| EX_04_record.pdf (Call 4 of 6) | Harper had access to the agreement through DocuSign. | Page 3, lines 5-9 |
| EX_05_record.pdf (Call 5 of 6) | Harper confirmed digitally signing the "Funding Proposal Agreement". | Page 6, lines 14-18 |

On these calls Harper acknowledges having and signing a funding document. Nothing said shows that it was, or contained, an insurance producer compensation disclosure. The percentage fee they discuss is one Harper would pay on the funding obtained (EX_05, page 10), not compensation from an insurer.

The send exports do not fill the gap, because none identifies a recipient. The main export has no recipient field. The other three have blank subscriber keys and the same `Client_ID` on every row. Email names such as "ISC - Call 4" are reused across dozens of sends and cannot be matched to Harper's call numbers. Harper also gave a Texas address (EX_02, page 18), while Compliance says these sends went to New York purchasers.

**Limits.** The record does not prove non-delivery either. Calls 1, 2 and 6 are missing, all three transcripts appear to stop before the call ends, and the signed agreement is not in the file.

**Compliance should:**

1. Avoid stating, internally or to a regulator, that Harper received the disclosure.
2. Obtain calls 1, 2 and 6, the complete transcripts, the signed agreement and the DocuSign envelope history.
3. Pull recipient-level send records for Harper from the email platform.
4. Confirm whether we ever sold Harper an insurance contract. If we did not, Regulation 194 would not have required a disclosure.

## D.C. transfers (2 eligible)

**The rule.** The District's Ban on Non-Compete Agreements Amendment Act of 2020, as amended in 2022 (D.C. Code § 32-581.01 et seq.), covers employees who spend more than half of their work time in the District. The six transferees spend four days of five there (80%), so all are covered whatever their former team. An employer may ask a covered employee for a non-compete only if the employee is highly compensated. For 2026 that means at least $162,164 a year for anyone who is not a medical specialist. The pay figures are the same for compensation earned and reasonably expected, so both of the Act's measures give the same result.

| Rep | Roster team (EX_03 cell) | Annual pay | Against $162,164 | Result |
| --- | --- | ---: | ---: | --- |
| Rep-EA87 | NY Team A (D3) | $184,000 | +$21,836 | Eligible |
| Rep-9111 | NY Team B (E3) | $166,400 | +$4,236 | Eligible |
| Rep-9FA7 | NY Team C (F3) | $160,800 | -$1,364 | Barred |
| Rep-72A5 | NY Team C (F4) | $160,800 | -$1,364 | Barred |
| Rep-EBFD | UT Team Startup (C3) | $155,500 | -$6,664 | Barred |
| Rep-24DB | NJ Team (G3) | $148,000 | -$14,164 | Barred |

The year matters. Rep-9FA7 and Rep-72A5 would have passed the 2025 threshold of $158,363 but do not pass now.

**Roster.** EX_03 lists 32 distinct people on the NY teams before the transfers: 12 on Team A, 14 on Team B and 6 on Team C.

**HR should:**

1. Leave the four barred employees out. Do not ask them to sign, and do not impose the restriction through a policy. The request itself is a violation, and the non-compete would be void. Lawful confidentiality terms are still available.
2. Treat pay as only the first test for Rep-9111 and Rep-EA87. The agreement must be in writing and state the restricted work, the geographic limits and a term of no more than 365 days after separation. They must receive it, with the notice the Act prescribes, at least 14 days before the signing deadline.
3. Re-check pay before anyone signs. The threshold resets each January 1, and Rep-9111 clears it by only $4,236.
4. Send Legal any non-compete these six signed before the move. This memo covers new agreements only.

# Schedule

Every row is on HOLD as of 2026-02-15. The total is 2,280 sends across 23 send dates. Release dates are the calendar dates the three years expire, with no weekend adjustment.

| Send date | Sends | Expiry and release date |
| --- | ---: | --- |
| 2023-03-27 | 176 | 2026-03-27 |
| 2023-03-28 | 204 | 2026-03-28 |
| 2023-03-29 | 248 | 2026-03-29 |
| 2023-03-30 | 248 | 2026-03-30 |
| 2023-03-31 | 236 | 2026-03-31 |
| 2023-04-01 | 34 | 2026-04-01 |
| 2023-04-03 | 254 | 2026-04-03 |
| 2023-04-04 | 91 | 2026-04-04 |
| 2023-04-05 | 57 | 2026-04-05 |
| 2023-04-06 | 66 | 2026-04-06 |
| 2023-04-07 | 52 | 2026-04-07 |
| 2023-04-08 | 19 | 2026-04-08 |
| 2023-04-10 | 52 | 2026-04-10 |
| 2023-04-11 | 59 | 2026-04-11 |
| 2023-04-12 | 61 | 2026-04-12 |
| 2023-04-13 | 65 | 2026-04-13 |
| 2023-04-14 | 65 | 2026-04-14 |
| 2023-04-15 | 15 | 2026-04-15 |
| 2023-04-17 | 61 | 2026-04-17 |
| 2023-04-18 | 70 | 2026-04-18 |
| 2023-04-19 | 64 | 2026-04-19 |
| 2023-04-20 | 64 | 2026-04-20 |
| 2023-04-21 | 19 | 2026-04-21 |
