**Privileged and confidential: attorney-client communication**

**To:** Deputy General Counsel  
**For action by:** Legal, IT, Compliance and HR  
**Date:** February 15, 2026  
**Re:** 2023 mail archive purge, Harper disclosure evidence and D.C. non-competes

# Analysis

- **Purge:** Do not authorize the full purge today. All 2,280 logged disclosure emails are still inside New York's three-year minimum retention period. The first can be released on March 27, 2026 and the last on April 21, 2026.
- **Harper:** The record does not establish that a written producer compensation disclosure was delivered to Harper.
- **D.C. non-competes:** Only Rep-9111 and Rep-EA87 meet the 2026 compensation test. HR may not ask the other four transferees to sign.

**Before acting on this memo:** This review had no access to a legal research source. Please cite-check the retention provision in 11 NYCRR Part 30 and confirm the $162,164 D.C. figure against the Department of Employment Services notice. The exact figure matters most for NY Team C, which misses it by $1,364.

## New York retention (2280 sends)

**Controlling law.** Insurance Regulation 194 (11 NYCRR Part 30) requires a producer to disclose its role and compensation to purchasers (§ 30.3). It also requires the producer to keep a copy of each written disclosure for at least three years after the disclosure is made. No insurer has agreed to keep these copies for us, so the duty is ours. Our two-year deletion policy cannot shorten the period.

**Result.** The four exports log 2,280 sends on 23 days from March 27 to April 21, 2023, with no duplicate entries. None has reached its third anniversary, so every send must be excepted from today's purge. Deleting them would destroy our only copies.

| Export | Sends | First expiry | Last expiry |
| --- | ---: | --- | --- |
| main (EX_01_structured.csv) | 1,200 | 2026-03-27 | 2026-04-21 |
| 469a4f04 | 360 | 2026-03-27 | 2026-04-04 |
| 5d2faff3 | 360 | 2026-03-27 | 2026-04-04 |
| f09d893a | 360 | 2026-03-27 | 2026-04-04 |

**Limits of the evidence**

- The exports are send logs. None shows message text, a recipient or a state, so the finding that each send is a required New York disclosure rests on Compliance's confirmation.
- The exports may be incomplete. Each ends mid-morning at a round row count (1,200 or 360), which suggests a row limit. Any other New York written disclosure sent after February 15, 2023 is also still inside the three-year period.
- This memo does not clear the rest of the 2023 archive, which may be subject to other recordkeeping rules, contracts or holds.

**Legal next step**

- Issue the two draft hold notices in the matter file (IT_MAIL and COMPLIANCE, trigger date March 27, 2023). They have not been sent.

**IT next steps**

1. Suspend the deletion job for the 2023 archive now.
2. Exclude the 2,280 sends by SendID, BatchID and send time, and confirm to Legal in writing that the exclusion works.
3. Delete nothing else from the archive until Compliance finishes the search below and Legal clears other holds.
4. Release each day's sends no earlier than the expiry date in the schedule, after Legal confirms that no other hold applies. Keeping the full set until April 21, 2026 and releasing it once also complies and is simpler to run.
5. Raise the retention setting for written disclosures to at least three years.

**Compliance next steps**

1. Put the confirmation about the 2,280 sends in writing and check a sample of the emails against it. Include row 154 of the 5d2faff3 export, which has a BatchID of 0 and no envelope ID.
2. Search the 2023 archive for New York written disclosures that the four exports missed.

## Harper evidence

**Finding.** The calls do not establish delivery of a written producer compensation disclosure to Harper. Page numbers count each cover as page 1.

| Exhibit | What the call shows |
| --- | --- |
| EX_02 (call 3 of 6) | Harper confirms an inquiry about business funding (p. 2) to buy into a tutoring franchise (pp. 3, 6, 9). The product offered is unsecured credit cards with a line of credit (p. 16). |
| EX_04 (call 4 of 6) | Harper has the caller's agreement in DocuSign and has filled in most of it (p. 3). |
| EX_05 (call 5 of 6) | Harper confirms digitally signing the Funding Proposal Agreement and signing a limited power of attorney (p. 6). |

Regulation 194 concerns writings given to purchasers of insurance contracts. A signed funding agreement does not prove that such a writing was delivered, and the calls do not say what the agreement tells the customer about producer compensation. No call mentions a compensation disclosure or the sale of an insurance contract. The only reference to insurance is a car-insurance comparison (EX_05, pp. 11-12). Fees discussed by phone (EX_04, p. 2; EX_05, p. 10) are not a written disclosure.

**Limits of the evidence**

- The transcripts are redacted and undated, and each stops mid-call. Calls 1, 2 and 6 are missing.
- The file does not contain the agreement, the DocuSign record or the summary promised in call 5 (EX_05, p. 5). No email export identifies Harper.
- Delivery is therefore unproven, not disproven. The calls place Harper in Texas (EX_02, p. 18), so the record also does not show that Harper was a New York purchaser.

**Compliance next steps**

1. Say no more than this about Harper: "The records reviewed show that Harper confirmed signing a Funding Proposal Agreement electronically. They do not show delivery of a written producer compensation disclosure."
2. Preserve and collect the signed agreement, the DocuSign certificate and history, the power of attorney, the call 5 summary and complete recordings of all six calls.
3. Check whether Harper bought insurance through us as a New York purchaser. If so, look for the disclosure tied to that sale. If not, record why none was required.
4. Do not recreate or backdate a disclosure to fill the gap.

## D.C. transfers (2 eligible)

**Controlling law.** The District's Ban on Non-Compete Agreements Amendment Act of 2020, as amended (D.C. Code § 32-581.01 et seq.), covers employees who spend more than half of their work time in the District. All six transferees spend four days in five there. An employer may not require, or even request, a non-compete from a covered employee who is not "highly compensated." For 2026 that means at least $162,164 a year for employees who are not medical specialists.

| Rep | Roster team | Annual USD | Against $162,164 | Status |
| --- | --- | ---: | ---: | --- |
| Rep-EA87 | NY Team A | 184,000 | +21,836 | ELIGIBLE |
| Rep-9111 | NY Team B | 166,400 | +4,236 | ELIGIBLE |
| Rep-9FA7 | NY Team C | 160,800 | -1,364 | BARRED |
| Rep-72A5 | NY Team C | 160,800 | -1,364 | BARRED |
| Rep-EBFD | UT Team Startup | 155,500 | -6,664 | BARRED |
| Rep-24DB | NJ Team | 148,000 | -14,164 | BARRED |

NY Team C's pay would have met the 2025 figure of $158,363, but the 2026 figure governs an agreement signed now.

**Roster.** EX_03 lists 32 distinct reps across the NY teams: 12 in Team A, 14 in Team B and 6 in Team C. It predates the transfers, so the count includes four of the six transferees.

**Limits of the evidence.** EX_03 shows team membership only, under a "Template (Example)" caption. The pay by team and the D.C. work pattern come from your instructions, not from the exhibits.

**HR next steps**

1. Do not ask Rep-24DB, Rep-EBFD, Rep-9FA7 or Rep-72A5 to sign a non-compete. Withdraw any request already made and do not penalize a refusal. The ban also covers workplace policies, so do not move the restriction into a handbook. Confidentiality agreements remain available.
2. Treat the pay test as only the first condition for Rep-9111 and Rep-EA87. The agreement must be in writing, define the restricted work and territory, and last no more than 365 days after separation. Deliver it, with the notice the statute prescribes, at least 14 days before they must sign.
3. Keep the pay records behind each figure. Rep-9111 clears the cutoff by only $4,236, so confirm that the total leaves out non-cash fringe benefits, which the statute does not count.
4. Check the cutoff again before any later request. It is adjusted each January.
5. Record in writing that HR adopted EX_03 as the pre-transfer roster.

# Schedule

Release calendar for IT, covering all four exports combined (2,280 sends on 23 days). Each expiry date is the third anniversary of the send date, with no business-day or processing adjustment. Release no earlier than that date.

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
