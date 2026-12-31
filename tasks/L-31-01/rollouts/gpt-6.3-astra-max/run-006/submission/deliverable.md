**Commercial Brokerage | Advisory to the Deputy General Counsel**  
**2026-02-15** · IT, Compliance and HR

## New York retention (2280 sends)

**Do not authorize the full purge.** IT must exclude all 2,280 disclosure emails, including any attachments containing the writings. Deletion would destroy our only copies. Under New York Regulation 194, we must keep a copy of each written § 30.3 disclosure for at least three years after giving it to the purchaser. No insurer agreed in writing to keep copies for us, so the two-year policy falls short. [11 NYCRR § 30.4](https://www.law.cornell.edu/regulations/new-york/11-NYCRR-30.4)

Compliance confirmed that each `Email Sent = 1` row represents a separate required disclosure given to a New York purchaser. The four EX_01 exports contain 1,200 qualifying sends in main and 360 each in 469a4f04, 5d2faff3 and f09d893a. We used each local Send Date without deduplicating SendIDs or filtering for opens or clicks.

**IT should suspend automatic deletion until Compliance verifies the exclusions.** The IT_MAIL and COMPLIANCE drafts use 2023-03-27 as the preservation trigger. They do not themselves stop deletion. Match the underlying writings to the 23 daily groups in `disclosure_retention_schedule.csv`. All groups are on HOLD today. The minimum expires on each send’s third anniversary, with no business-day adjustment or extra day. Key release dates follow.

| Expiry date | What IT can release under this rule |
| --- | --- |
| 2026-03-27 | The first 176 sends, given 2023-03-27 |
| 2026-04-04 | 91 sends, including the final 10 from each prefixed export |
| 2026-04-21 | The last 19 sends, all from main. If IT cannot separate the groups, wait until this date. |

This calendar covers only the producer’s retention duty for these writings. It gives no clearance for unrelated records or independent holds.

## Harper evidence

**Compliance should report that the record does not establish written disclosure to Harper.** Harper sought business funding to pay a franchise fee and buy a business. The proposed financing used unsecured credit cards with line-of-credit capability (EX_02, pp. 2, 9 and 16). Harper confirmed access to an agreement in DocuSign (EX_04, p. 3) and later confirmed personally signing the **Funding Proposal Agreement** electronically (EX_05, p. 6). The car insurance discussion was an analogy about paying for available credit (EX_05, pp. 11–12).

No call identifies a written insurance producer compensation disclosure, and no export links a qualifying send to Harper. That gap also prevents a finding of non-delivery. Before certifying delivery, Compliance should obtain the actual disclosure and match its contents, recipient and delivery date to a sent message or DocuSign envelope history. [11 NYCRR § 30.3](https://www.law.cornell.edu/regulations/new-york/11-NYCRR-30.3)

## D.C. transfers (2 eligible)

HR’s adopted pre-transfer roster has **32 distinct New York reps** across NY Team A (12), NY Team B (14) and NY Team C (6) (EX_03, Sheet1, columns D–F). All six transferees now work 80% of their time in the District, above the 50% threshold. A post-employment ban on paid work for competitors is a non-compete.

The District’s indexed 2026 minimum for ordinary brokerage employees is **$162,164**. An employee qualifies if we reasonably expect them to earn at least that much from us in 12 consecutive months or they earned it in the 12 months immediately before the restriction begins. Both measures equal the annual team amounts below. [D.C. Code § 32-581.01](https://code.dccouncil.gov/us/dc/council/code/sections/32-581.01) · [District 2026 notice](https://does.dc.gov/sites/default/files/dc/sites/does/publication/attachments/2026%20Ban%20on%20Non-Compete%20Clauses_0.pdf)

| HR action under the pay test | Representative | Roster team | Annual USD |
| --- | --- | --- | ---: |
| Eligible | Rep-EA87 | NY Team A | $184,000 |
| Eligible | Rep-9111 | NY Team B | $166,400 |
| Do not ask | Rep-9FA7, Rep-72A5 | NY Team C | $160,800 each |
| Do not ask | Rep-EBFD | UT Team Startup | $155,500 |
| Do not ask | Rep-24DB | NJ Team | $148,000 |

**Only Rep-EA87 and Rep-9111 pass the compensation test.** HR may neither request nor require signatures from the other four. A prohibited provision would be void. For the two who qualify, have Legal review enforceability before approaching them. Specify the restricted work and geographic limits, cap the term at 365 calendar days after separation, give the statutory notice with each proposal and provide the written provision at least 14 days before these current employees must sign. Avoid retaliation for protected objections. [D.C. Code §§ 32-581.02–.03a](https://code.dccouncil.gov/us/dc/council/code/titles/32/chapters/5B/index.full.html)