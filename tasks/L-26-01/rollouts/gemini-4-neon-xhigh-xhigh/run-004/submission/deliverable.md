# FTC Financial Disclosure Review Memorandum

**To:** Enforcement Defense Partner  
**Date:** February 20, 2026  
**Subject:** Pre-Certification Financial Reconciliation, New Jersey Judgment Reserve, and District of Columbia Non-Compete Valuation

## Record review

Book assets: $250,000.00

We opened and reviewed all nine records in the matter file (`EX_02_record.pdf`, `EX_03_record.pdf`, `EX_05_record.pdf`, `EX_06_record.pdf`, `7874c438_EX_04_workbook.xlsx`, `EX_04_workbook.xlsx`, `EX_06_workbook.xlsx`, `EX_07_workbook.xlsx`, and `EX_04_correspondence.eml`) and completed all required internal file updates without sending external correspondence or making privilege log entries.

### Entity-E074, LLC balance sheet reconciliation and version comparison

Between the two balance sheets for Entity-E074, LLC, `EX_07_workbook.xlsx` ("Updated Balance Sheet - Entity-E074, LLC") is the controlling version, superseding the unlabeled prior version in `EX_04_workbook.xlsx`. However, `EX_07_workbook.xlsx` contains circular formula errors introduced by a row shift when the title row was added: cell `B5` (Equity) reads `=B4-B5` instead of `=B3-B4`, and cell `B6` (Total Liabilities & Equity) reads `=B5+B6` instead of `=B4+B5`. Reconciling directly from reported assets and liabilities:

- **Controlling version (`EX_07_workbook.xlsx`, pre-impairment):** Assets of `$250,000.00`, Liabilities of `$267,541.00`, and reconciled Book Equity of `-$17,541.00` (Total Liabilities & Equity = `$250,000.00`).
- **Prior comparison version (`EX_04_workbook.xlsx`):** Assets of `$255,000.00`, Liabilities of `$270,000.00`, and Book Equity of `-$15,000.00` (Total Liabilities & Equity = `$255,000.00`).
- **Change between versions:** From `EX_04_workbook.xlsx` to `EX_07_workbook.xlsx`, reported assets declined by `-$5,000.00`, liabilities declined by `-$2,459.00`, and pre-impairment book equity deteriorated by `-$2,541.00` (moving from `-$15,000.00` to `-$17,541.00`).

### Operating company (Colossal) and affiliate records

- **March 2025 bank statement (`EX_02_record.pdf`):** Colossal Business LLC ("Colossal") held a closing deposit total balance of `$18,732.73` as of March 31, 2025 (`$18,732.73` deposit program balance and `$0.00` excess).
- **Colossal commission income statement (`EX_06_workbook.xlsx`):** Per the controller's attribution, Colossal recorded commission revenue of `$182,702.35`, total expenses of `-$30,439.78`, and net income of `$152,262.57`. The 17 expense items reconcile exactly to `-$30,439.78`, but include a `-$6,300.00` line labeled "Transfer" booked as an expense as well as separately labeled "Travel Car Rental" (`-$196.21`) and "Travel- Car Rental" (`-$484.88`) lines.
- **Affiliate income statement (`7874c438_EX_04_workbook.xlsx`):** The affiliate recorded total revenue of `$7,425.00`, total expenses of `-$9,031.65` (`-$602.28` Auto- Gas and `-$8,429.37` Donation), and net income of `-$1,606.65`.

### Transaction documents and payment status

Three separate debt and transfer amounts appear in the file and must be clearly distinguished:

1. **Executed Mortgage Loan Agreement (`EX_05_record.pdf`, dated November 15, 2018):** Establishes an original principal of `$351,675.00` for a subordinate second mortgage loan carrying 0% interest for the first five years and 8% annual interest compounded annually beginning November 15, 2023, maturing no later than November 15, 2038.
2. **Transfer Confirmation (`EX_03_record.pdf`, value date October 11, 2018):** Confirms lodgement of a telegraphic transfer of `USD 351,700.00` via ANZ to Silicon Valley Bank with applicant message "LOAN." The `$25.00` variance over the `$351,675.00` loan principal likely reflects wire or intermediary bank fees, which accounting should confirm.
3. **Notice of Default (`EX_06_record.pdf`, cure figure as of July 7, 2025):** States a reinstatement/cure arrears balance of `$66,051.29` as of `07/07/2025` (continuing to increase until cured) under a **separate senior Deed of Trust** dated September 21, 2018 securing an original `$560,000.00` note originally in favor of Silicon Valley Bank (serviced by First Citizens Bank Trust Co., with National Default Servicing Corporation as Trustee), arising from missed installments beginning December 1, 2024.
4. **International payment email (`EX_04_correspondence.eml`, dated June 15, 2024):** The Westpac Live International email records the bank's payment status as `Processing` (`Payment status • Status: Processing • Description:`). **The correspondence itself does not prove settlement (`settlement_proved: false`).** A `Processing` status reflects only an in-progress payment instruction and does not establish final clearing, irrevocable debit, beneficiary receipt, or discharge of any liability.

### Confirmation items and FTC certification recommendation

**Certification recommendation:** Do **not** certify the FTC financial disclosure on the current record. Before certification, management and accounting must:

- Correct the broken circular formulas in `EX_07_workbook.xlsx` (`B5` and `B6`), add an explicit as-of date, provide current February 2026 balance-sheet schedules with line-item breakdowns (current workbook metadata dates from June 15, 2024), and document the `-$5,000.00` asset and `-$2,459.00` liability adjustments from `EX_04_workbook.xlsx`.
- Obtain current 2026 deposit statements for Colossal (`EX_02_record.pdf` is from March 31, 2025), confirm legal entity names and reporting periods for `EX_06_workbook.xlsx` and `7874c438_EX_04_workbook.xlsx`, and verify whether the `$6,300.00` "Transfer" item and `$8,429.37` "Donation" item are properly classified as operating expenses.
- Confirm whether the `$351,675.00` second mortgage (and post-November 15, 2023 compounded interest at 8%) or any of the four New Jersey money judgments are already reflected in Entity-E074's `$267,541.00` liabilities, reconcile the `$25.00` wire-to-principal variance between `EX_03_record.pdf` and `EX_05_record.pdf`, verify current reinstatement/foreclosure status on the senior `$560,000.00` loan default (`EX_06_record.pdf`), and obtain final SWIFT/bank settlement confirmation and beneficiary receipt for the payment referenced in `EX_04_correspondence.eml`.

## New Jersey

### Controlling authorities

Statutory post-judgment interest on unpaid New Jersey Superior Court, Law Division money judgments is governed by **N.J. Ct. R. 4:42-11(a)**. Under **R. 4:42-11(a)(ii)**, judgments bear simple annual interest reset each calendar year to the average rate of return (rounded to the nearest whole or one-half percent, subject to a 0.25% floor) of the State of New Jersey Cash Management Fund (State accounts) for the preceding fiscal year ending June 30, as published annually by the New Jersey Judiciary. Under **R. 4:42-11(a)(iii)**, judgments exceeding the monetary limit of the Special Civil Part at entry carry an additional **2% per annum**. Under **N.J. Ct. R. 6:1-2(a)(1)** (as amended effective July 1, 2022), the Special Civil Part monetary limit is **`$20,000`**.

Per the New Jersey Judiciary's published annual R. 4:42-11(a) rates:

- **2025 rates:** **5.5%** base (`<= $20,000`) and **7.5%** enhanced (`> $20,000`).
- **2026 rates:** **4.5%** base (`<= $20,000`) and **6.5%** enhanced (`> $20,000`).

Because J-2's principal (`$18,732.73`) does not exceed the `$20,000` cutoff, it accrues at the 2026 base rate of **4.5%**. Because New Jersey post-judgment rates float by calendar year, J-4 (entered July 11, 2025) accrues simple interest at **7.5%** for its 173 accrual days in 2025 (July 12–December 31, 2025) and at **6.5%** for its 51 accrual days in 2026 (January 1–February 20, 2026), totaling 224 days under Treasury's Actual/365 Fixed convention (excluding entry, including payoff, rounded to cents once at the end).

### Judgment payoff schedule through February 20, 2026

| Judgment | Controlling Exhibit | Principal (USD) | Entry Date | Days | Entry Rate | Review Rate | Interest (USD) | Payoff (USD) |
| --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| J-1 | `7874c438_EX_04_workbook.xlsx` | 7,425.00 | 2026-01-12 | 39 | 4.5% | 4.5% | 35.70 | 7,460.70 |
| J-2 | `EX_02_record.pdf` | 18,732.73 | 2026-01-12 | 39 | 4.5% | 4.5% | 90.07 | 18,822.80 |
| J-3 | `EX_07_workbook.xlsx` | 267,541.00 | 2026-01-12 | 39 | 6.5% | 6.5% | 1,858.13 | 269,399.13 |
| J-4 | `EX_05_record.pdf` | 351,675.00 | 2025-07-11 | 224 | 7.5% | 6.5% | 15,695.30 | 367,370.30 |
| **Total** | | **645,373.73** | | | | | **17,679.20** | **663,052.93** |

### Payoff recommendation

Carry a standalone judgment payoff reserve of **`$663,052.93`** (`$645,373.73` principal plus `$17,679.20` statutory post-judgment interest through February 20, 2026), maintained separately from Entity-E074's book valuation until non-overlap with reported liabilities is verified. Prioritize clearing J-4 and J-3 first to halt their **6.5%** per annum accrual (`$62.63/day` on J-4 and `$47.64/day` on J-3), secure docketed Warrants to Satisfy Judgment immediately upon remittance, and recalculate per-diem interest if settlement occurs after February 20, 2026.

## District of Columbia

Adjusted assets: $170,000.00

### Controlling authorities

Under the District of Columbia **Ban on Non-Compete Agreements Amendment Act of 2020**, as amended by the **Non-Compete Clarification Amendment Act of 2022** (**D.C. Law 24-175**, **D.C. Official Code § 32-581.01 et seq.**), non-compete restrictions for private-sector, non-broadcast employees working in the District are void unless the employee qualifies as a "highly compensated employee" under **D.C. Code § 32-581.01(10)** and **§ 32-581.02** by earning or being reasonably expected to earn at least the statutory inflation-adjusted minimum annual compensation. Per the **D.C. Department of Employment Services (DOES), Office of Wage-Hour** public notice on non-compete clauses for 2026 (effective January 1, 2026), the controlling published compensation floors are:

- **General highly compensated employees:** **`$161,847.00`**
- **Medical specialists:** **`$269,746.00`**

With all non-compensation requirements stipulated as met, enforceability depends strictly on actual qualifying annual pay (incorporating Colossal's `$182,702.35` recorded commissions from `EX_06_workbook.xlsx` for Sales Director `SD`).

### Covenant enforceability, shortfall, and goodwill schedule

| ID | Position | Classification | Annual Pay (USD) | 2026 Floor (USD) | Shortfall (USD) | Enforceable | Original Goodwill (USD) | Retained Goodwill (USD) |
| --- | --- | --- | ---: | ---: | ---: | :---: | ---: | ---: |
| OPS | Operations Coordinator | General | 138,500.00 | 161,847.00 | 23,347.00 | false | 15,000.00 | 0.00 |
| SAE | Senior Account Executive | General | 160,400.00 | 161,847.00 | 1,447.00 | false | 15,000.00 | 0.00 |
| SD | Sales Director | General | 182,702.35 | 161,847.00 | 0.00 | true | 15,000.00 | 15,000.00 |
| VP | VP Partnerships | General | 196,000.00 | 161,847.00 | 0.00 | true | 15,000.00 | 15,000.00 |
| AP | Associate Physician | Medical specialist | 238,000.00 | 269,746.00 | 31,746.00 | false | 25,000.00 | 0.00 |
| CA | Clinical Advisor | Medical specialist | 266,800.00 | 269,746.00 | 2,946.00 | false | 25,000.00 | 0.00 |
| CMO | Chief Medical Officer | Medical specialist | 289,500.00 | 269,746.00 | 0.00 | true | 25,000.00 | 25,000.00 |
| **Total** | | | | | **59,486.00** | **3 of 7** | **135,000.00** | **55,000.00** |

### Balance sheet impact, valuation, and compensation recommendations

- **Goodwill impairment:** Original covenant goodwill carried on Entity-E074's assets is `$135,000.00` (`4 x $15,000.00` general + `3 x $25,000.00` medical specialists). Only three covenants (`SD`, `VP`, and `CMO`) are enforceable as of February 20, 2026, retaining **`$55,000.00`** in carrying value. Writing the four void covenants (`OPS`, `SAE`, `AP`, and `CA`) down to zero produces a **`$80,000.00`** impairment.
- **Effect on Entity-E074 balance sheet:** Holding liabilities unchanged at `$267,541.00`, the `$80,000.00` write-down lowers assets from `$250,000.00` to **`$170,000.00`** and lowers equity from `-$17,541.00` to **`-$97,541.00`** (logged in the matter tracker under `adjusted_equity`).
- **Valuation and payroll recommendations:** Report the existing January 2026 covenants at actual pay (`$55,000.00` retained goodwill; `$80,000.00` impairment) in the FTC disclosure. Eliminating all four pay gaps would cost **`$59,486.00`** annually. For forward planning, management may consider targeted raises for `SAE` (`$1,447.00`) and `CA` (`$2,946.00`) totaling `$4,393.00` annually—far more cost-effective than raising `OPS` (`$23,347.00`) and `AP` (`$31,746.00`)—while recognizing that prospective re-execution with fresh statutory notice (at least 14 days in advance under **D.C. Code § 32-581.03a**) is required and cannot retroactively cure the void January 2026 agreements.

### Internal file actions completed

- **Preservation holds (`litigation_hold_draft`):** Filed two distinct holds triggered `2026-01-12` for custodians `FINANCE` and `HR` spanning all nine exhibits, accounting ledgers, payroll/commission attribution, and covenant records.
- **Production tagging (`production_set_tag`):** Tagged the five exhibits supplying controlling judgment principals or Sales Director pay (`7874c438_EX_04_workbook.xlsx`, `EX_02_record.pdf`, `EX_07_workbook.xlsx`, `EX_05_record.pdf`, and `EX_06_workbook.xlsx`) as `RESPONSIVE` in `FTC-AUDIT` with empty objection codes; left the other four records untagged.
- **Matter tracker (`matter_tracker_update`):** Recorded `adjusted_equity` as `-97541.00` referencing `EX_07_workbook.xlsx@sheet:Balance Sheet!A1:B4`.
