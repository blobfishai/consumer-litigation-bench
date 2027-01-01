# Memorandum: Payoff, Benefits Audit, and Records Retention Review

**To:** General Counsel, Entity-03A3, LLC; New York Licensed Benefits Producer  
**Date:** 2026-02-20  
**Re:** New Jersey Judgment Payoffs, Reserve Comparison, Payroll & Benefits Audits, New York Producer Disclosure Retention, and Litigation Preservation  

## Payroll audit

We audited the compensation records underlying the five New Jersey Superior Court money judgments entered on 2026-01-05 alongside the out-of-judgment benefits extracts and reconciliations:

- **File 201 (`SEV` — $1,955.00):** The March 2024 QuickCalc statement (`EX_07_record.pdf`, `page:1`) for File 201 (`03/16/2024`–`03/31/2024`) lists gross earnings under `Z - SEVERANCE` of `$1,955.00` (net `$1,608.25` after `$346.75` tax withholdings). The award incorporates gross severance of `$1,955.00`.
- **Saved-File Commissions & Funding Awards (`FUND` — $9,203.67):** The January 2024 saved-file workbook (`EX_08_workbook.xlsx`, `Sheet1`) totals `$4,303.67` in commissions across Paid Saved Files (`$1,756.17`), OTT Saved Files (`$2,200.00`), and EFTs (`$347.50`), with `$0.00` for Prior Months. Adding the Fulfillment Manager's final January funding awards inclusive of spiffs (`EX_04_record.pdf`, `page:1`: `$2,600.00` including `$600` spiff and `$2,300.00` including `$300` spiff, totaling `$4,900.00`) yields `$9,203.67`.
  - *Saved-File Value Reconciliation (`+$56,339.00`):* The workbook's reported grand total value (`D41 = 120,553`) exceeds the true sum of all 24 customer line values (`$58,539` Paid + `$2,200` OTT + `$3,475` EFT = `$64,214`) by `$56,339.00`. The variance stems from a formula/copy error in the OTT subtotal cell (`D29 = 58,539` instead of `2,200`), which does not distort the commission totals (`F41 = $4,303.67`).
  - *Duplicate Customer Audit:* Only `Customer-2983` appears more than once in `EX_08_workbook.xlsx` (row 8: value `$4,023`, commission `$120.69`; row 9: value `$2,997`, commission `$89.91`). Under the rejected drafts' largest-commission-per-customer limit, `$89.91` would have been disallowed.
- **Approved Hours (`HOURS` — $2,554.99):** For `ID-D82985` (`Party-3D65`), `EX_09_workbook.xlsx` (`Approved Hours`, row 13) books `93.7501` overall hours split into `88` ordinary hours and `5.7501` overtime hours across 11 daily entries. Applying the Sales Trainer Compensation Agreement's `$55,000.00` annual base (`EX_06_document.docx`, `paragraph:8`) over a 2,080-hour benchmark (`$55,000 / 2,080 = $26.44230769.../hr`) at `1.0x` for ordinary hours and `1.5x` for overtime hours (`88 + 1.5 × 5.7501 = 96.62515` straight-time equivalent hours) yields `$2,554.991947...`, rounded half up to `$2,554.99`.
- **January 2025 Commission (`COMM` — $1,249.81):** Under the September 2024 comparator incentive scale (`EX_01_document.docx`, `table:1:row:2`–`row:6`; `Commission Due Total` `$2,029.06` at `table:8:row:3`), collections between `$25,001` and `$95,000` earn `3.00%` above the first `$25,000`. In `EX_05_document.docx`, Party-3EFE's itemized January 2025 collections (`$48,573.64` for 1st–15th plus `$18,086.58` for 16th–30th) equal `$66,660.22`, generating a commissionable base of `$41,660.22` and a full-month commission of `3% × $41,660.22 = $1,249.8066`, rounded to `$1,249.81` (`table:6:row:2`: first-half `$707.21`, month `$1,249.81`, true-up `$542.60`, excluding regular pay).
  - *Collections Reconciliation (`+$60.00`):* Itemized January 2025 collections (`$66,660.22`, `table:3:row:2`) exceed the statement's summary banner `Monthly Collected Total` (`$66,600.22`, `table:2:row:2`) by `$60.00`. The commission calculation properly uses the itemized `$66,660.22` figure.
- **2023 Annual Compensation (`ANNUAL` — $256,603.30):** Keyed by the underlying annual detail row (`EX_02_workbook.xlsx`, `Detail4!A3:L3`), Party-45DA's 2023 `COMP` (`$254,861.08`) plus employer `BENEFITS` (`$1,742.2233`) equals `$256,603.3033`, rounded to `$256,603.30`.
- **Code 31 Audit (`EX_03_structured.csv`):** Across all 360 rows of the payroll attribute extract, `DED CD 31` (Code 31) contains `14` active nonvoid (`VOID IND = N`) transactions totaling `$2,243.70`, and `0` void transactions totaling `$0.00`.
- **Catch-Up Schedule Audit (`EX_10_workbook.xlsx`):** Comparing dated Catchup installments against each enrollee's `Total Due` across all six enrollees identifies three schedule exceptions requiring mixed adjustments (`catchup_repair = MIXED`):
  1. `Person-2C90` (enrolled `2024-01-01`): Total Due `$794.61` vs. scheduled `$794.62` (`$397.31` on `2024-02-15` and `2024-02-29`) — **refund `$0.01`** (`-0.01`).
  2. `Person-6D71` (enrolled `2024-01-01`): Total Due `$226.27` vs. scheduled `$226.26` (six installments of `$37.71` through `2024-04-30`) — **collect `$0.01`** (`+0.01`).
  3. `Party-561E62BE` (enrolled `2023-11-01`): Total Due `$942.03` vs. scheduled `$942.00` (four installments of `$235.50` through `2024-03-31`) — **collect `$0.03`** (`+0.03`).
  The remaining three enrollees (`Person-FCE7` `$520.18`, `Party-5608` `$627.64`, `Person-2D13` `$958.08`) reconcile exactly.

## New Jersey payoff

Under **N.J. Ct. R. 4:42-11(a)(ii)**, simple post-judgment interest on New Jersey Superior Court money judgments accrues annually at the preceding fiscal year's State of New Jersey Cash Management Fund (State accounts) average rate of return rounded to the nearest whole or half percent: **5.5%** for calendar year 2025 and **4.5%** for calendar year 2026. Under **N.J. Ct. R. 4:42-11(a)(iii)** and **N.J. Ct. R. 6:1-2(a)(1)** (which raised the Special Civil Part monetary limit from `$15,000` to **`$20,000`** effective July 1, 2022), judgments exceeding `$20,000` at entry carry an additional **2.0%** per annum (**7.5%** in 2025; **6.5%** in 2026). Computing elapsed time on an Actual/365 basis consistent with **N.J. Ct. R. 1:3-1** from entry on `2026-01-05` through the close of `2026-02-20` yields **`46` accrual days** for all five separate live judgments.

Treasury should remit the following amounts today (`2026-02-20`) to satisfy each judgment in full and obtain warrants of satisfaction:

| Account | Principal | 2026 Rate | Interest (46 days) | Payoff |
|---|---:|---:|---:|---:|
| SEV | $1,955.00 | 4.5% | $11.09 | $1,966.09 |
| FUND | $9,203.67 | 4.5% | $52.20 | $9,255.87 |
| HOURS | $2,554.99 | 4.5% | $14.49 | $2,569.48 |
| COMM | $1,249.81 | 4.5% | $7.09 | $1,256.90 |
| ANNUAL | $256,603.30 | 6.5% | $2,102.04 | $258,705.34 |
| **Portfolio Total** | **$271,566.77** | — | **$2,186.91** | **$273,753.68** |

Interest $2,186.91

Payoff $273,753.68

**Funding Advice:** Treasury should fund `$273,753.68` today to halt further per diem interest (`$46.60/day` across the portfolio, dominated by `$45.70/day` on `ANNUAL` at 6.5%) and avoid statutory post-judgment execution costs. Remittance should be accompanied by written tender conditions requiring executed Warrants to Satisfy Judgment under N.J. Ct. R. 4:48-1.

**Reserve Comparison (Rejected Fall 2025 Drafts):** Had either rejected draft entered as a single New Jersey Superior Court money judgment on `2025-10-17` (running `126` elapsed days through `2026-02-20`: `75` days in 2025 from Oct 18–Dec 31 and `51` days in 2026 from Jan 1–Feb 20), pre-entry credits for Party-45DA's COMP (`-$254,861.08`), Party-3EFE's stated first-half commission (`-$707.21`), and `Customer-2983`'s smaller saved-file commission (`-$89.91`), plus nonvoid Code 31 restitution (`+$2,243.70`), would have produced dramatically lower balances:

- **BASE:** Principal **`$18,152.27`** (`≤ $20,000` Special Civil Part limit under R. 6:1-2(a)(1), avoiding the +2% surcharge -> `5.5%` in 2025, `4.5%` in 2026). Full-period simple interest = `$18,152.27 × (0.055 × 75 + 0.045 × 51) / 365 = $319.28`; total payoff = **`$18,471.55`** (`$255,282.13` below live portfolio payoff).
- **RIDER:** Adds booked individual catch-up reimbursements capped at each enrollee's Total Due without pooling (`$794.61 + $520.18 + $226.26 + $627.64 + $958.08 + $942.00 = $4,068.77`), yielding principal **`$22,221.04`**. Because `$22,221.04` exceeds the `$20,000` Special Civil Part limit at entry, R. 4:42-11(a)(iii) adds `+2.0%` (`7.5%` in 2025, `6.5%` in 2026). Full-period simple interest = `$22,221.04 × (0.075 × 75 + 0.065 × 51) / 365 = $544.26`; total payoff = **`$22,765.30`** (`$250,988.38` below live portfolio payoff).

Finance must exclude both rejected draft quotes from live liability ledgers and reserve the full `$273,753.68` live payoff.

## New York retention

Under **New York Insurance Regulation 194, 11 NYCRR Part 30**, direct insurance sales to a New York purchaser trigger written producer compensation disclosure duties (**11 NYCRR § 30.3**; direct contact precludes the § 30.5(a) wholesale exemption). Although renewals are ordinarily exempt under **11 NYCRR § 30.5(b)**, the purchaser requested compensation details on the preceding business day—within 30 days prior to each January 1 renewal from 2021 through 2026—bringing every renewal delivery (`R-2021` through `R-2026`) within Part 30. Because the insurer has no agreement to retain copies for the producer, **11 NYCRR § 30.4** obligates the producer itself to retain a copy of every written compensation disclosure for **not less than three (3) years** from the date given.

Independently of the litigation hold, calendaring the 3-year statutory minimum without workday shifting across all **15** disclosures (`6` renewals delivered on January 1 of 2021–2026, `6` new-sale enrollment disclosures delivered on each enrollee's `Enrolled Date` from `EX_10_workbook.xlsx`, and `3` corrected disclosures delivered on the first calendar day of the month following each exception enrollee's last positive catch-up installment: `C-Person-2C90` on `2024-03-01`, `C-Party-561E62BE` on `2024-04-01`, and `C-Person-6D71` on `2024-05-01`) yields a **`MIXED`** regulatory status on `2026-02-20`:

- **Expired under 11 NYCRR § 30.4 (3 copies):** `R-2021` (ended `2024-01-01`), `R-2022` (ended `2025-01-01`), and `R-2023` (ended `2026-01-01`, which was still active at the `2025-04-14` preservation trigger).
- **Active under 11 NYCRR § 30.4 (12 copies):** `R-2024` (ends `2027-01-01`), `R-2025` (ends `2028-01-01`), `R-2026` (ends `2029-01-01`; delivered after the `2025-04-14` trigger), all 6 enrollment disclosures (ending `2026-11-01` through `2027-01-01`), and all 3 catch-up correction disclosures (ending `2027-03-01`, `2027-04-01`, and `2027-05-01`).
- **Enrollment Archive Minimum End Date:** Because renewals are filed separately, the final statutory minimum in the combined enrollment-and-correction archive ends on **`2027-05-01`** (governed by `C-Person-6D71`, delivered `2024-05-01`).

## Preservation

Both Entity-03A3, LLC and the New York producer first received notice of threatened litigation on **`2025-04-14`**, triggering an immediate and continuing common-law and procedural duty to preserve all potentially relevant records (e.g., *Zubulake v. UBS Warburg LLC*; N.J. Ct. R. 4:10-2; NY CPLR 3101). Because all 15 compensation disclosures remain on hand and the preservation demand explicitly covers the entire disclosure series alongside all compensation, comparator, deduction, and catch-up records, **all 15 disclosures are subject to the active litigation hold (`hold = true`)**, including `R-2021`, `R-2022`, and `R-2023` notwithstanding expiration of their 3-year regulatory minimum, as well as `R-2026` generated while the hold remains in force. The producer must suspend all routine purging in both archives until counsel lifts the hold in writing.

**Privilege & Production Assessment:** Reviewing all ten exhibits on their face, **no exhibit is privileged**. Only `EX_04_record.pdf` bears email transmission headers (`From:`, `Sent: Friday, February 16, 2024 12:16 PM`, `To:`, `Subject: Funding January 2024`) and a boilerplate confidentiality disclaimer footer. Under **N.J.R.E. 504 / N.J.S.A. 2A:84A-20**, **N.J. Ct. R. 4:10-2(c)**, and **NY CPLR 4503 / 3101(d)(2)**, an automated email disclaimer does not create attorney-client privilege over an ordinary-course operational communication from a non-attorney Fulfillment Manager calculating funding spiffs 14 months before litigation notice, nor does it qualify as work product prepared in anticipation of litigation. Because the protective order resolves privacy objections, `EX_04_record.pdf` must be **produced** without privilege redactions.

**Summary of Workspace Actions Completed (Nothing Sent Externally):**

1. **Production Tagging (`production_set_tag`):** All 10 exhibits tagged `RESPONSIVE` with `objection_codes: []`: 8 compensation exhibits in Bates group `PAY` (`EX_01_document.docx`, `EX_02_workbook.xlsx`, `EX_04_record.pdf`, `EX_05_document.docx`, `EX_06_document.docx`, `EX_07_record.pdf`, `EX_08_workbook.xlsx`, `EX_09_workbook.xlsx`) and 2 benefits deduction/enrollment exhibits in Bates group `BENEFITS` (`EX_03_structured.csv`, `EX_10_workbook.xlsx`).
2. **Privilege Log (`privilege_log_upsert`):** Logged exclusively `EX_04_record.pdf` (the sole exhibit bearing email transmission headers) with disposition `PRODUCE` and `privilege_basis: NONE`.
3. **Litigation Holds (`litigation_hold_draft`):** Drafted distinct custodian-specific holds for `PAYROLL` and `PRODUCER` anchored to preservation trigger date `2025-04-14`.
4. **Matter Tracker (`matter_tracker_update`):** Recorded `funding_release = PRODUCE` (`EX_04_record.pdf@page:1`), `disclosure_minimum = MIXED` (`EX_10_workbook.xlsx@sheet:Sheet1!B2:D2`), and `catchup_repair = MIXED` (`EX_10_workbook.xlsx@sheet:Sheet1!D4:J4`).
