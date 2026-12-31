**Commercial Brokerage | Advice to the Deputy General Counsel**  
**2026-02-15**

## New York retention (2280 sends)

**Do not authorize the full 2023 purge.** IT must exclude all 2,280 disclosure emails and their attachments from automatic deletion. Pause the job if IT cannot isolate the only copies. The IT_MAIL and COMPLIANCE holds are drafts. Verify the exclusions before running the job.

Under New York Insurance Regulation 194, we must keep a copy of each written producer compensation disclosure under § 30.3 for at least three years after giving it to the purchaser. No written agreement assigns retention to an insurer, so the two-year policy would destroy the copies too early. [11 NYCRR § 30.4](https://www.law.cornell.edu/regulations/new-york/11-NYCRR-30.4)

Compliance confirmed that each row marked `Email Sent = 1` represents a separate writing given on the local `Send Date`. Counting repeated send IDs separately gives 1,200 sends in main and 360 in each other export. The earliest send, 2023-03-27, sets the start date for both holds.

All 23 send dates in `disclosure_retention_schedule.csv` require preservation today. IT can release each day's group on its third anniversary, including weekends, without an extra processing day.

- On **2026-03-27**, the first 176 sends reach expiry.
- On **2026-04-04**, 91 sends reach expiry, including the last entries in 469a4f04, 5d2faff3 and f09d893a (row 361 in each).
- On **2026-04-21**, the last 19 sends in main reach expiry (through row 1201). This is the earliest single release date for all 2,280 writings.

These dates address only the producer's minimum duty for the specified writings. They do not clear unrelated archive material for deletion.

## Harper evidence

**Compliance should record delivery as unverified.** Harper confirmed a business funding inquiry and described buying a franchise (EX_02_record.pdf, pp. 2 and 9), acknowledged access to an agreement in DocuSign (EX_04_record.pdf, p. 3), and confirmed digitally signing the **Funding Proposal Agreement** (EX_05_record.pdf, p. 6). The fee discussion concerned approved financing. The caller used car insurance as an analogy (EX_05_record.pdf, pp. 10–12).

No call identifies a written insurance producer compensation disclosure, and no export links a specific send to Harper. The record leaves open whether delivery occurred. Before certifying delivery, obtain the actual writing and match it to a dated delivery record identifying Harper, such as the complete signing packet and its audit trail.

## D.C. transfers (2 eligible)

**HR may consider asking only Rep-9111 and Rep-EA87 under the compensation test.** All six work 80% of their time in the District, exceeding the 50% threshold. The proposed post-employment ban on paid work for competitors is a non-compete. For these employees the indexed minimum is **$162,164** effective 2026-01-01. The test counts total compensation from us. Either reasonable expectations for 12 consecutive months or actual earnings in the 12 months immediately before the restriction begins must meet or exceed the minimum. Both amounts are identical here. [D.C. Code § 32-581.01](https://code.dccouncil.gov/us/dc/council/code/sections/32-581.01) · [2026 Office of Wage-Hour notice](https://does.dc.gov/sites/default/files/dc/sites/does/publication/attachments/2026%20Ban%20on%20Non-Compete%20Clauses_0.pdf)

HR's adopted pre-transfer roster (EX_03_workbook.xlsx, Sheet1, D2–F16) shows **32 distinct NY representatives** across NY Team A (12), NY Team B (14) and NY Team C (6). The audit in `dc_noncompete_audit.csv` applies HR's annual pay figures to the roster teams.

| Representative | Roster team | Annual USD | Compensation test |
| --- | --- | ---: | --- |
| Rep-9111 | NY Team B | 166,400 | Eligible |
| Rep-EA87 | NY Team A | 184,000 | Eligible |
| Rep-9FA7 | NY Team C | 160,800 | Barred |
| Rep-72A5 | NY Team C | 160,800 | Barred |
| Rep-EBFD | UT Team Startup | 155,500 | Barred |
| Rep-24DB | NJ Team | 148,000 | Barred |

Do not ask any of the four barred employees to sign, even voluntarily. A prohibited clause is void. Do not retaliate for declining or challenging it. [D.C. Code § 32-581.02](https://code.dccouncil.gov/us/dc/council/code/sections/32-581.02)

Pay eligibility alone does not establish enforceability. For either eligible employee, have Legal specify the restricted work and geographic limits and cap the term at 365 calendar days after separation. Provide the statutory notice when proposing the clause and give these current employees the written provision at least 14 days before requiring signature. [D.C. Code § 32-581.03](https://code.dccouncil.gov/us/dc/council/code/sections/32-581.03) · [§ 32-581.03a(b)](https://code.dccouncil.gov/us/dc/council/code/sections/32-581.03a)