**Commercial Brokerage | Office of the Deputy General Counsel**  
**Advisory to IT, Compliance and HR · 2026-02-15**

## New York retention (2280 sends)

**Do not authorize the entire 2023 purge.** IT must exclude all 2,280 qualifying sends from the two-year deletion job. If IT cannot isolate those messages and their attachments, pause the job until the final expiry on **2026-04-21**.

Under New York Regulation 194, the producer must keep a copy of each written § 30.3 disclosure for at least three years after giving it to the purchaser unless an insurer agrees in writing to retain the copy. [11 NYCRR § 30.4](https://www.law.cornell.edu/regulations/new-york/11-NYCRR-30.4) governs these writings. We have no such agreement, and a purge would destroy our only copies. The calendar addresses only this minimum duty.

Compliance confirms that each EX_01 row with `Email Sent = 1` represents a separate disclosure given on the local `Send Date`. From 2023-03-27 through 2023-04-21, counting repeated SendIDs separately yields 1,200 sends in main and 360 in each of 469a4f04, 5d2faff3 and f09d893a.

IT should activate the exception and have Compliance verify the retained copies against `disclosure_retention_schedule.csv` before the job runs. All 23 dates are on HOLD today. Release each day’s group from this requirement on its third anniversary, including weekends, with no extra day. The first 176 expire on **2026-03-27**. The final sends in all three prefixed exports expire on **2026-04-04**. The last 19 in main expire on **2026-04-21**. The two administrative hold drafts do not themselves suspend deletion.

## Harper evidence

**Record written delivery as unverified.** Harper confirmed a business funding inquiry and described financing a franchise purchase. The caller offered unsecured cards with credit lines (EX_02_record.pdf, pp. 2, 9, 16). Harper acknowledged access to an agreement in DocuSign (EX_04_record.pdf, p. 3) and confirmed digitally signing the **Funding Proposal Agreement** (EX_05_record.pdf, p. 6). The fee discussion concerned approved credit. The caller used car insurance as an analogy (EX_05_record.pdf, pp. 10–12).

Regulation 194 does not require a purchaser’s signature. [New York DFS guidance](https://www.dfs.ny.gov/apps_and_licensing/insurance_companies/faqs/regulation_194) confirms this. The gap here is that no call identifies a written producer compensation disclosure in the packet and no export ties a qualifying send to Harper. Compliance should look for the disclosure itself and match it to Harper using an addressed message or the DocuSign envelope contents and delivery history. The gap alone does not prove non-delivery.

## D.C. transfers (2 eligible)

**HR may approach only Rep-9111 and Rep-EA87 under the compensation test.** HR adopted EX_03_workbook.xlsx as the pre-transfer roster despite its template caption. Sheet1, D2:F16 contains **32 distinct NY reps** across NY Team A (12), NY Team B (14) and NY Team C (6).

Four of five equal workdays put all six in the District for 80% of their working time, satisfying the more-than-half requirement. The proposed post-employment ban on paid competitor work is a non-compete. The indexed minimum for these employees is **$162,164** effective 2026-01-01. A rep qualifies by meeting or exceeding it in either of two ways. We reasonably expect the rep to earn that much from us in a consecutive 12-month period, or the rep earned that much from us in the 12 months before the restriction begins. The supplied team amounts are the same under both measures. [D.C. Code § 32-581.01(3), (6), (10), (13), (15)](https://code.dccouncil.gov/us/dc/council/code/sections/32-581.01) and [2026 Department of Employment Services notice](https://does.dc.gov/sites/default/files/dc/sites/does/publication/attachments/2026%20Ban%20on%20Non-Compete%20Clauses_0.pdf)

| Employee | Roster team | Annual USD | HR action |
| --- | --- | ---: | --- |
| Rep-9111 | NY Team B | $166,400 | Eligible |
| Rep-EA87 | NY Team A | $184,000 | Eligible |
| Rep-24DB | NJ Team | $148,000 | Barred |
| Rep-EBFD | UT Team Startup | $155,500 | Barred |
| Rep-9FA7 | NY Team C | $160,800 | Barred |
| Rep-72A5 | NY Team C | $160,800 | Barred |

Do not request or require signatures from the four barred employees. A prohibited clause would be void. For the two eligible employees, compensation alone does not establish enforceability. Have Legal check that the agreement specifies restricted activities, geographic limits and a term no longer than 365 calendar days after separation. Give the statutory notice with each proposal and provide the written restriction at least 14 days before the required signing date. Avoid retaliation for protected objections or inquiries. [D.C. Code §§ 32-581.02, 32-581.03 and 32-581.03a(b)](https://code.dccouncil.gov/us/dc/council/code/titles/32/chapters/5B/index.full.html)