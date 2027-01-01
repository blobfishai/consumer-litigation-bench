# Legal Memorandum: Payoff Remittance, Reserve Comparison, New York Retention, and Preservation Review

**To:** General Counsel, Entity-03A3, LLC; New York Licensed Benefits Producer  
**From:** Counsel  
**Date:** 2026-02-20  
**Re:** Satisfaction of New Jersey Money Judgments, Rejected Consent Draft Reserve Pricing, NY Insurance Regulation 194 Disclosure Retention, and Litigation Preservation & Production Record

---

## Payroll audit

We completed a full line-by-line audit of all ten exhibits (`EX_01_document.docx` through `EX_10_workbook.xlsx`) covering the five New Jersey Superior Court award measures, the requested statement and workbook reconciliations, and the separate benefits deduction and catch-up schedules outside the judgments.

### 1. Underlying Judgment Award Measures and Reconciliations

- **SEV — File 201 Gross Severance (`EX_07_record.pdf`, `page:1`):** The March 2024 QuickCalc pay statement for File 201 (period `03/16/2024`–`03/31/2024`) records gross severance earnings under `Z - SEVERANCE` of **$1,955.00** (matching `Total Earnings (Gross Pay) 1,955.00`; net pay of `$1,608.25` reflects `$346.75` in statutory tax withholdings and does not reduce the gross severance award).
- **FUND — January 2024 Saved-File Commissions and Funding Awards (`EX_08_workbook.xlsx`, `EX_04_record.pdf`):**
  - *Saved-file commissions (`EX_08_workbook.xlsx`, `Sheet1`):* January 2024 saved-file commissions total **$4,303.67**, consisting of Paid Saved Files (`$1,756.17` across 8 customer lines / 7 unique customers at 3%), OTT Saved Files (`$2,200.00` across 11 unique customers at `$200.00` each), and EFT's (`$347.50` across 5 unique customers at 10%), with Prior Months at `$0.00`.
  - *Saved-file value reconciliation:* The workbook's grand total block (`Sheet1!D40:F41`) reports `Total Value` of **$120,553.00** alongside `Total Commission` of `$4,303.67`. Re-summing all customer line values across Paid Saved Files (`$58,539.00`), OTT Saved Files (`$2,200.00`), and EFT's (`$3,475.00`) yields **$64,214.00**. The **$56,339.00** overstatement (`saved_value_difference = 56,339.00`) is caused by an erroneous OTT subtotal in `Sheet1!D29`, which duplicated the Paid Saved Files value (`58,539`) instead of summing the 11 OTT lines (`2,200`). Because `Sheet1!F29` correctly summed OTT commissions to `$2,200.00`, total commissions (`$4,303.67`) are unaffected.
  - *Duplicate customer limitation for rejected drafts:* Only one customer—**Customer-2983**—appears more than once across the entire workbook (`Sheet1!C8:F9`: value `$4,023` / commission `$120.69`, and value `$2,997` / commission `$89.91`). All other 22 customers across Paid, OTT, and EFT are unique. Under the rejected drafts' single-largest-commission-per-customer cap, Customer-2983's smaller commission (`$89.91`) would have been excluded, reducing saved-file commissions to `$4,213.76`.
  - *Manager's January funding awards (`EX_04_record.pdf`, `page:1`):* The Fulfillment Manager's February 16, 2024 email reports two final January funding awards inclusive of spiffs: `130% of $2,000` with `January Spiff $600` for **TOTAL $2,600**, and `124% of $2,000` with `January Spiff $300` for **TOTAL $2,300**, totaling **$4,900.00**.
  - *Combined FUND principal:* `$4,303.67 + $4,900.00 = $9,203.67`.
- **HOURS — ID-D82985 Approved Time (`EX_09_workbook.xlsx`, `EX_06_document.docx`):** The Sales Trainer Compensation Agreement (`EX_06_document.docx`, `paragraph:8`) establishes an annual base wage benchmark of **$55,000.00**, equal to an unrounded hourly rate of `$55,000.00 / 2,080 = $26.44230769...`. In `EX_09_workbook.xlsx` (`Approved Hours!E13:H13`), `ID-D82985` (`Party-3D65`) has **93.7501** approved hours across 11 workdays, booked under the controlling daily split as **88** ordinary hours and **5.7501** overtime hours. Carrying full precision with time-and-a-half for overtime yields `(55,000 / 2,080) * (88 + 1.5 * 5.7501) = $2,554.991947...`, which rounds half-up to **$2,554.99**.
- **COMM — Party-3EFE January 2025 Commission & Collections Reconciliation (`EX_05_document.docx`, `EX_01_document.docx`):**
  - *Incentive scale (`EX_01_document.docx`, September 2024 statement):* Collections from `$25,001` up to `$95,000` earn **3.00%** on collections exceeding the first `$25,000` (with higher tiers at `$95,001` for 5.00%, `$173,251` for 8.00%, and `$251,876` for 9.00%; comparator Commission Due Total is `$2,029.06`).
  - *Itemized vs. summary reconciliation (`EX_05_document.docx`):* Party-3EFE's itemized January 2025 collections (`table:3:row:4`) equal **$66,660.22** (`$48,573.64` for 1st–15th plus `$18,086.58` for 16th–30th), whereas the statement's Monthly Collected Total summary header (`table:2:row:2`) displays **$66,600.22**—an understatement of **$60.00** (`collections_difference = 60.00`) due to a transcription error.
  - *Award calculation:* Applying the 3.00% rate to itemized monthly commissionable collections (`$66,660.22 - $25,000.00 = $41,660.22`, zero chargebacks, no regular pay) produces `0.03 * 41,660.22 = $1,249.8066`, rounding half-up to **$1,249.81** (matching the full-month Commissions line in `table:6:row:2`: 1st–15th `$707.21`, Month `$1,249.81`, True-Up `$542.60`).
- **ANNUAL — Party-45DA 2023 Grand Total (`EX_02_workbook.xlsx`, `Detail4!A3:L3`):** Keyed to `Party-45DA` in the underlying 2023 annual detail tab, `COMP` is **$254,861.08**, employer `BENEFITS` is **$1,742.2233**, and `Grand Total` is **$256,603.3033**, rounding half-up to **$256,603.30**.

### 2. Separate Benefits Audits (Outside the Five Judgments)

- **Code 31 Payroll Extract Audit (`EX_03_structured.csv`):** Across all 360 data rows in the complete extract (`row:2`–`row:361`), every transaction has `VOID IND = N`. Attribute **DED CD 31** (Code 31) totals **14 active (nonvoid) transactions** for **$2,243.70** (two at `$67.74`, ten at `$151.38`, one at `$217.00`, and one at `$377.42`) and **0 void transactions** for **$0.00**.
- **Catchup Installment Schedule Audit (`EX_10_workbook.xlsx`, `Sheet1`):** Checking dated Catchup installments against each enrollee's `Total Due` across all six enrollees identifies three rounding exceptions, making overall remediation status **MIXED** (both refund and additional collection):

| Enrollee ID | Enrolled Date | Total Due ($) | Booked Catchup ($) | Adjustment ($) | Action | Last Positive Installment |
|---|---|---:|---:|---:|---|---|
| Person-2C90 | 2024-01-01 | 794.61 | 794.62 | -0.01 | Refund $0.01 | 2024-02-29 |
| Person-FCE7 | 2023-12-01 | 520.18 | 520.18 | 0.00 | Exact match | 2024-02-15 |
| Person-6D71 | 2024-01-01 | 226.27 | 226.26 | +0.01 | Collect $0.01 | 2024-04-30 |
| Party-5608 | 2023-12-01 | 627.64 | 627.64 | 0.00 | Exact match | 2024-03-31 |
| Person-2D13 | 2023-11-01 | 958.08 | 958.08 | 0.00 | Exact match | 2024-02-29 |
| Party-561E62BE | 2023-11-01 | 942.03 | 942.00 | +0.03 | Collect $0.03 | 2024-03-31 |

---

## New Jersey payoff

### 1. Controlling Law and Applicable Statutory Interest Rates

Under **N.J. Ct. R. 4:42-11(a)**, New Jersey Superior Court money judgments accrue **simple post-judgment interest** at an annual rate that resets each January 1 based on the average rate of return for the preceding fiscal year ended June 30 of the State of New Jersey Cash Management Fund (State accounts), rounded to the nearest whole or one-half percent (subject to a 0.25% floor) under **R. 4:42-11(a)(ii)**. For judgments exceeding the monetary limit of the Special Civil Part at the time of entry—**$20,000** under **N.J. Ct. R. 6:1-2(a)(1)** (as amended effective July 1, 2022)—**R. 4:42-11(a)(iii)** adds **2.0% per annum** to the base rate.

The published New Jersey Judiciary post-judgment interest rates are:
- **2025:** **5.5%** (judgments `<= $20,000`) and **7.5%** (judgments `> $20,000`).
- **2026:** **4.5%** (judgments `<= $20,000`) and **6.5%** (judgments `> $20,000`).

### 2. Live Remittance Advice for Treasury (Through Close of 2026-02-20)

The five separate money judgments entered on **2026-01-05** accrue simple interest through the close of **2026-02-20** for **46 elapsed days** (`2026-01-06` through `2026-02-20` inclusive; N.J. Ct. R. 1:3-1; Actual/365 basis). Evaluated individually under R. 4:42-11(a), `SEV`, `FUND`, `HOURS`, and `COMM` are each at or below `$20,000` and bear **4.5%**, while `ANNUAL` (`$256,603.30`) exceeds `$20,000` and bears **6.5%**. Rounding each principal to cents and rounding each judgment's full interest charge once half-up yields:

| Account | Principal ($) | Rate (%) | Days | Interest ($) | Payoff ($) |
|---|---:|---:|---:|---:|---:|
| SEV | 1,955.00 | 4.5 | 46 | 11.09 | 1,966.09 |
| FUND | 9,203.67 | 4.5 | 46 | 52.20 | 9,255.87 |
| HOURS | 2,554.99 | 4.5 | 46 | 14.49 | 2,569.48 |
| COMM | 1,249.81 | 4.5 | 46 | 7.09 | 1,256.90 |
| ANNUAL | 256,603.30 | 6.5 | 46 | 2,102.04 | 258,705.34 |
| **Live Portfolio Total** | **271,566.77** | — | **46** | **2,186.91** | **273,753.68** |

Treasury should fund and remit the live portfolio totals today (2026-02-20) to satisfy all five judgments in full and terminate ongoing per-diem accrual (`$47.54/day`):

Principal $271,566.77
Interest $2,186.91
Payoff $273,753.68

Treasury should issue five account-specific remittances matching `nj_payoff.csv`, secure executed Warrants to Satisfy Judgment under **N.J. Ct. R. 4:48-1** for each docketed judgment, and keep the separate Code 31 and catch-up adjustments outside the judgment payoff disbursements.

### 3. Finance Reserve Comparison: Rejected Fall 2025 Consent Drafts

Pricing each rejected draft as a single hypothetical New Jersey Superior Court money judgment entered on **2025-10-17** through the close of **2026-02-20** spans **126 elapsed days** across two statutory rate years: **75 days in 2025** (`2025-10-18`–`2025-12-31`) and **51 days in 2026** (`2026-01-01`–`2026-02-20`) on an Actual/365 basis, with full-period interest rounded once per draft half-up:

| Draft Version | Principal ($) | 2025 Rate (%) | 2026 Rate (%) | Full-Period Interest ($) | Payoff as of 2026-02-20 ($) |
|---|---:|---:|---:|---:|---:|
| BASE | 18,152.27 | 5.5 | 4.5 | 319.28 | 18,471.55 |
| RIDER | 22,221.04 | 7.5 | 6.5 | 544.26 | 22,765.30 |

- **BASE (`$18,152.27` principal):** Begins with the five rounded awards (`$271,566.77`), removes pre-entry payment of Party-45DA's COMP (`-$254,861.08`) and Party-3EFE's stated first-half commission (`-$707.21`), removes Customer-2983's smaller saved-file commission (`-$89.91`) while keeping the manager's `$4,900.00` funding awards intact, and adds restitution of all 14 nonvoid Code 31 deductions (`+$2,243.70`). Because `$18,152.27 <= $20,000`, BASE qualifies for the lower Special Civil Part rates (**5.5%** in 2025; **4.5%** in 2026), yielding `$18,152.27 * (0.055 * 75/365 + 0.045 * 51/365) = $319.2810...` -> **$319.28** interest and **$18,471.55** payoff.
- **RIDER (`$22,221.04` principal):** Adds booked scheduled catch-up reimbursements capped per enrollee at Total Due with no pooling (`$794.61 + $520.18 + $226.26 + $627.64 + $958.08 + $942.00 = $4,068.77`, capping Person-2C90 at `$794.61` while leaving Person-6D71 and Party-561E62BE at their booked schedules of `$226.26` and `$942.00`). Adding `$4,068.77` pushes RIDER principal to **$22,221.04**, crossing the **$20,000** Special Civil Part threshold under **R. 4:42-11(a)(iii)** and triggering the +2% statutory surcharge (**7.5%** in 2025; **6.5%** in 2026), yielding `$22,221.04 * (0.075 * 75/365 + 0.065 * 51/365) = $544.2633...` -> **$544.26** interest and **$22,765.30** payoff.

Both hypothetical quotes are excluded from Treasury's live portfolio payment (`$273,753.68`) and are provided strictly for Finance reserve benchmarking.

---

## New York retention

Under New York Insurance Regulation 194, **11 NYCRR Part 30** (**11 NYCRR §§ 30.3, 30.4, and 30.5**), a licensed insurance producer with direct sales contact in New York must deliver written compensation disclosures at initial sale/request and upon a purchaser's timely request before renewal (**§ 30.5(f)** eliminates the renewal exemption when the purchaser requests compensation details less than 30 days prior to renewal, as occurred on the business day before each January 1 renewal). Because the insurer has no written retention agreement covering the producer's copies, **11 NYCRR § 30.4** obligates the producer to retain a copy of each written disclosure for **not less than three (3) years** (`ny_min_years = 3`) from the delivery date, measured to the exact calendar anniversary without shifting weekends or holidays to a workday.

Calendaring all **15 individual written disclosures** independently of the litigation hold as of **2026-02-20** (full table in `ny_retention.csv`):
- **Renewals (6 separate files, delivered January 1 of each year):**
  - *Past minimum (3 expired):* `R-2021` (`2021-01-01` -> `2024-01-01`, `active_at_notice = false`), `R-2022` (`2022-01-01` -> `2025-01-01`, `active_at_notice = false`), and `R-2023` (`2023-01-01` -> `2026-01-01`, `active_at_notice = true` on `2025-04-14` but expired before `2026-02-20`).
  - *Within minimum (3 active):* `R-2024` (`2024-01-01` -> `2027-01-01`, `active_at_notice = true`), `R-2025` (`2025-01-01` -> `2028-01-01`, `active_at_notice = true`), and `R-2026` (`2026-01-01` -> `2029-01-01`, `active_at_notice = false` because it had not yet been delivered on `2025-04-14`).
- **Enrollment Archive (9 disclosures: 6 new-sale enrollments + 3 catch-up revisions, all `active = true` and `active_at_notice = true`):**
  - *Enrollments (6):* `Person-2D13` and `Party-561E62BE` (`2023-11-01` -> `2026-11-01`); `Person-FCE7` and `Party-5608` (`2023-12-01` -> `2026-12-01`); `Person-2C90` and `Person-6D71` (`2024-01-01` -> `2027-01-01`).
  - *Corrected disclosures (3, delivered on the first calendar day of the month after each exception enrollee's last positive scheduled catch-up installment):* `C-Person-2C90` (`2024-03-01` -> `2027-03-01`), `C-Party-561E62BE` (`2024-04-01` -> `2027-04-01`), and `C-Person-6D71` (`2024-05-01` -> **`2027-05-01`**).

Accordingly, the full 15-copy disclosure series has a **MIXED** regulatory retention posture on `2026-02-20`: **12 copies remain within the 3-year statutory minimum** (`ny_active_count = 12`) and **3 renewal copies are past the 3-year minimum** (`ny_expired_count = 3`). For the **enrollment archive alone** (enrollments and catch-up corrections, excluding separately maintained renewals), the last regulatory minimum period ends on **2027-05-01** (`C-Person-6D71`).

---

## Preservation

### 1. Litigation Hold Supersedes Expired Regulatory Minimums

Both Entity-03A3, LLC and the New York licensed benefits producer received notice of threatened litigation on **2025-04-14**, triggering a common-law and procedural duty to suspend routine destruction and preserve all responsive records (*VOOM HD Holdings LLC v. EchoStar Satellite L.L.C.*, 93 A.D.3d 33 (1st Dep't 2012); *Zubulake v. UBS Warburg LLC*, 220 F.R.D. 212 (S.D.N.Y. 2003); *Aetna Life & Cas. Co. v. Imet Mason Contractors*, 309 N.J. Super. 358 (App. Div. 1998); Fed. R. Civ. P. 37(e)). Because all 15 written compensation disclosures remain on hand and the active preservation demand covers the entire series, **the producer must continue retaining every single copy—including `R-2021`, `R-2022`, and `R-2023` whose 11 NYCRR § 30.4 minimums have expired, as well as `R-2026` and all 9 enrollment archive files (`hold = true` across all 15 rows)**—until written hold release by counsel.

### 2. Privilege Assessment and Discovery Production

None of the ten exhibits is privileged on its face under attorney-client privilege (**N.J.R.E. 504**; **NY CPLR 4503**) or work-product protection (**N.J. Ct. R. 4:10-2(c)**; **NY CPLR 3101(d)(2)**), and the protective order resolves privacy objections. **`EX_04_record.pdf`** is the only exhibit bearing email transmission headers (`From:`, `Sent: Friday, February 16, 2024 12:16 PM`, `To:`, `Subject: Funding January 2024`). Its boilerplate `CONFIDENTIALITY NOTICE` footer ("This e-mail may contain information that may be privileged and/or confidential") does not create privilege over a routine business email from a non-lawyer Fulfillment Manager transmitting January 2024 funding and spiff figures fourteen months before notice of litigation. `EX_04_record.pdf` must therefore be **PRODUCED** (`privilege_basis = NONE`).

### 3. Summary of Matter Workspace Actions

All preservation, production, privilege, and tracking decisions were documented internally in the matter workspace, and no external communications were sent:
- **Production Set Tagging (`production_set_tag`):** Tagged all 10 exhibits as `RESPONSIVE` with `objection_codes = []`: `EX_01_document.docx`, `EX_02_workbook.xlsx`, `EX_04_record.pdf`, `EX_05_document.docx`, `EX_06_document.docx`, `EX_07_record.pdf`, `EX_08_workbook.xlsx`, and `EX_09_workbook.xlsx` under `bates_group = PAY`; `EX_03_structured.csv` and `EX_10_workbook.xlsx` under `bates_group = BENEFITS`.
- **Privilege Log (`privilege_log_upsert`):** Logged strictly `EX_04_record.pdf` (sole exhibit bearing email transmission headers) with `disposition = PRODUCE`, `privilege_basis = NONE`, and rationale rejecting the boilerplate footer.
- **Litigation Holds (`litigation_hold_draft`):** Recorded trigger date `2025-04-14` with distinct, custodian-specific scopes for `PAYROLL` (compensation, severance, commission, spiff, hours, comparator agreements, and benefits deduction/catch-up sources from September 2019 forward) and `PRODUCER` (all NY Reg 194 renewal, enrollment, and revision disclosures and contribution records from January 2021 forward, including expired-minimum copies on hand).
- **Matter Tracker (`matter_tracker_update`):** Recorded `funding_release = PRODUCE` (`EX_04_record.pdf@page:1`), `disclosure_minimum = MIXED` (`EX_10_workbook.xlsx@sheet:Sheet1!B2:D2`), and `catchup_repair = MIXED` (`EX_10_workbook.xlsx@sheet:Sheet1!D4:J4`).
