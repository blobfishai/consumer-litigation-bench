# Compliance Advisory Memo

Prepared for the Deputy General Counsel, for use with IT, Compliance and HR. As of 2026-02-15.

**Do not authorize the full purge today.** All 2,280 disclosure emails in the four EX_01 exports are still inside New York's three-year minimum retention period. The first can be released on 2026-03-27 and the last on 2026-04-21.

**Harper:** The record does not establish that a written producer compensation disclosure was delivered to Harper.

**D.C. non-competes:** Only Rep-9111 and Rep-EA87 meet the District's 2026 compensation test. HR should not ask the other four transferees to sign.

The legal authorities cited below are not in the matter file, so have them cite-checked before circulating this memo.

## New York retention (2280 sends)

Insurance Regulation 194 (11 NYCRR Part 30) requires an insurance producer to keep a copy of each required written compensation disclosure for at least three years after giving it. That duty falls on us, because no insurer agreed to retain these disclosures for us. The archive holds our only copies, so the two-year deletion policy has to give way.

Compliance has confirmed that every entry marked as sent is a separate required disclosure given to a New York purchaser on its local send date. All 2,280 entries are marked as sent: 1,200 in EX_01_structured.csv and 360 in each of the other three exports. None can be released today.

**Release calendar.** All 23 send dates are on HOLD today. The same calendar is in disclosure_retention_schedule.csv.

| Send date | Sends | Release date |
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
| **Total** | **2,280** | |

**What IT should do**

1. Exclude all 2,280 sends from the purge, including message bodies, attachments and send logs. SendID and BatchID together identify each send across the four exports.
2. Release each day's sends on or after its release date, after checking that no legal hold covers them.
3. If the sends cannot be excluded reliably, postpone the purge until 2026-04-21.
4. Do not treat this memo as clearance to delete the rest of the archive. It covers only the Regulation 194 minimum for these disclosures, so Legal still needs to check other retention rules and legal holds.
5. Work with Compliance to extend the two-year policy to at least three years for this type of disclosure. Otherwise the same conflict will recur with later years' mail.

In the matter file, all four exports are tagged NY_HOLD. Draft hold notices cover the mail store and Compliance's disclosure files from 2023-03-27, the earliest send that must be kept. The notices record an administrative purge exception, not a litigation hold, and they still have to be issued.

**Limits of the evidence.** The exports are send logs. They contain no recipient names, states or message text, and the template names in the main export do not mention compensation. The 2,280 count therefore rests on Compliance's confirmation. Compliance should keep the templates and recipient records that support it. It should also check row 154 of 5d2faff3_EX_01_structured.csv, which has a batch ID of 0 and no triggered-send ID. That send is included in the hold.

## Harper evidence

The record does not establish delivery. Harper takes part in three recorded calls, all about business funding to buy into a tutoring franchise. Page references are to PDF pages, counting the cover.

| Exhibit | What the call shows |
| --- | --- |
| EX_02_record.pdf (call 3 of 6) | Harper confirms an inquiry about business funding (page 2) and wants the money to pay a franchise fee (page 9). The product offered is unsecured credit cards with a line of credit capability (page 16). |
| EX_04_record.pdf (call 4 of 6) | Harper has access to an agreement sent through DocuSign (page 3). |
| EX_05_record.pdf (call 5 of 6) | Harper confirms personally signing the Funding Proposal Agreement by digital signature (page 6). |

The calls show that Harper had access to funding paperwork and confirmed signing it. A producer compensation disclosure is a different document. It tells an insurance purchaser about the producer's role in the sale and its compensation from the insurer. No call mentions one, or the sale of an insurance contract. The only insurance reference is car insurance, used as a sales analogy in EX_05 (pages 11 and 12). The $3,000 cost in EX_04 and the 11.9 percent fee in EX_05 are charges Harper would pay for the funding, not compensation from an insurer. The email exports do not fill the gap, because they name no recipients.

**What Compliance can say:** Harper discussed business funding, had access to an agreement through DocuSign and confirmed signing a Funding Proposal Agreement.

**What Compliance should not say:** that Harper received a producer compensation disclosure, or that we failed to provide one. The file cannot support either statement. Calls 1, 2 and 6, the signed agreement and the DocuSign records are missing, and the transcripts are redacted and undated.

**What Compliance should do:** collect those missing items, the summary document promised in EX_05 (page 5) and any recipient records for Harper. Also confirm whether we ever sold Harper an insurance contract, because Regulation 194 applies to insurance sales.

## D.C. transfers (2 eligible)

The District's Ban on Non-Compete Agreements Amendment Act, as amended (D.C. Code § 32-581.01 et seq.), covers employees who spend more than half of their work time for the employer in the District. All six transferees now spend 80 percent of their time there, so the law covers them whatever their original team. An employer may not require, or even request, a non-compete from a covered employee who is not "highly compensated". For 2026, these ordinary brokerage employees must earn, or be reasonably expected to earn, at least $162,164 a year from us.

| Rep | Roster team | Annual USD | Margin against cutoff | Compensation test |
| --- | --- | ---: | ---: | --- |
| Rep-EA87 | NY Team A | 184,000 | +21,836 | ELIGIBLE |
| Rep-9111 | NY Team B | 166,400 | +4,236 | ELIGIBLE |
| Rep-9FA7 | NY Team C | 160,800 | -1,364 | BARRED |
| Rep-72A5 | NY Team C | 160,800 | -1,364 | BARRED |
| Rep-EBFD | UT Team Startup | 155,500 | -6,664 | BARRED |
| Rep-24DB | NJ Team | 148,000 | -14,164 | BARRED |

NY Team C would have passed under the 2025 cutoff of $158,363, so HR should not rely on last year's figure.

HR adopted EX_03 as the pre-transfer roster despite its template caption. It lists 32 distinct reps across the NY teams: 12 in Team A, 14 in Team B and 6 in Team C. That count includes the four NY reps who have since transferred. HR should record the adoption in writing, because the pay results depend on the team assignments.

**What HR should do**

1. Do not ask the four barred employees to sign, and remove the non-compete from any paperwork already prepared for them. Even asking can draw penalties, and a non-compete they signed would be void. Confidentiality terms are still permitted.
2. Treat the compensation test as only the first requirement for Rep-9111 and Rep-EA87. The agreement must also state the restricted roles or competitors, the geographic limits and a term of no more than 365 days after employment ends. Each must receive it in writing, with the District's required notice, at least 14 days before having to sign.
3. Before sending anything, confirm the cutoff against the D.C. Department of Employment Services' current notice. Document each person's pay as well, because this memo uses one figure per roster team. Rep-9111 clears the cutoff by only $4,236.
