# FTC Financial Disclosure Review Memorandum

**To:** Enforcement Defense Partner  
**Date:** 2026-02-20  
**Re:** Reconciled Balance Sheet, Judgment Reserve, and D.C. Covenant Valuation for Colossal and Entity-E074, LLC

## Record review

We opened and reviewed all nine records in the matter file: `EX_02_record.pdf`, `EX_03_record.pdf`, `EX_04_correspondence.eml`, `EX_04_workbook.xlsx`, `7874c438_EX_04_workbook.xlsx`, `EX_05_record.pdf`, `EX_06_record.pdf`, `EX_06_workbook.xlsx`, and `EX_07_workbook.xlsx`. Internal file updates are complete: we placed distinct preservation holds for `FINANCE` and `HR` triggered as of `2026-01-12`, tagged the five exhibits supplying controlling judgment principals or the Sales Director's pay (`7874c438_EX_04_workbook.xlsx`, `EX_02_record.pdf`, `EX_07_workbook.xlsx`, `EX_05_record.pdf`, and `EX_06_workbook.xlsx`) as `RESPONSIVE` under `FTC-AUDIT`, and recorded `adjusted_equity` (`-97541.00`) in the matter tracker without sending external mail or creating privilege log entries.

### Usable figures, balance sheet reconciliation, and version variance

Book assets: $250,000.00

Between the two Entity-E074, LLC balance sheets, `EX_07_workbook.xlsx` ("Updated Balance Sheet - Entity-E074, LLC") is the controlling version and supersedes the untitled prior draft in `EX_04_workbook.xlsx`. However, `EX_07_workbook.xlsx` contains broken circular Excel formulas in cell `B5` (`=B4-B5`) and cell `B6` (`=B5+B6`) introduced when the title row shifted line items down one row without updating references from `EX_04_workbook.xlsx`. Reconciling directly from reported assets and liabilities:

- **Controlling version (`EX_07_workbook.xlsx`, pre-impairment):** Assets of `$250,000.00` minus Liabilities of `$267,541.00` equal Book Equity of `-$17,541.00` (Total Liabilities & Equity = `$250,000.00`).
- **Prior version (`EX_04_workbook.xlsx`):** Assets of `$255,000.00` minus Liabilities of `$270,000.00` equal Book Equity of `-$15,000.00`.
- **Book equity movement:** From `EX_04_workbook.xlsx` to `EX_07_workbook.xlsx`, assets declined by `$5,000.00` and liabilities declined by `$2,459.00`, resulting in a signed pre-impairment book equity change of `-$2,541.00` (deepening balance-sheet insolvency from `-$15,000.00` to `-$17,541.00`).

For operations, `EX_02_record.pdf` establishes Colossal Business LLC's March 31, 2025 closing deposit balance at `$18,732.73` (Choice Financial Group program deposits; `$0.00` excess). Per the controller's entity attribution, `EX_06_workbook.xlsx` reflects Colossal's commission business with recorded commissions (and total revenue) of `$182,702.35`, total expenses of `-$30,439.78`, and net income of `$152,262.57`; `7874c438_EX_04_workbook.xlsx` reflects the affiliate's total revenue of `$7,425.00`, total expenses of `-$9,031.65`, and net loss of `-$1,606.65`.

### Distinction of transaction records and payment status

The four transaction records evidence distinct instruments and amounts that must not be conflated:

1. **Executed Mortgage Loan Agreement (`EX_05_record.pdf`):** Dated November 15, 2018, evidencing a subordinate second-mortgage loan with controlling original principal of `$351,675.00` USD (0% interest for five years, then 8% compounded annually starting November 15, 2023; maturity November 15, 2038; California law).
2. **Telegraphic Transfer Confirmation (`EX_03_record.pdf`):** ANZ confirmation dated October 11, 2018 for a wire transfer of `USD 351,700.00` labeled `LOAN`. The `$25.00` excess over the executed loan principal (`$351,675.00`) likely reflects a wire or intermediary fee deducted prior to receipt, but requires written reconciliation against closing statements and bank ledgers.
3. **Notice of Default (`EX_06_record.pdf`):** Trustee notice citing a default on a separate first-lien Deed of Trust securing a `$560,000.00` original promissory note (originated with Silicon Valley Bank, now held by First Citizens Bank & Trust Company) for unpaid installments beginning December 1, 2024. The stated reinstatement/cure amount is `$66,051.29` as of July 7, 2025, which continues to increase daily. This cure figure pertains to the senior obligation, not the `$351,675.00` second mortgage, though senior foreclosure threatens the collateral securing the second lien.
4. **Bank Payment Correspondence (`EX_04_correspondence.eml`):** Westpac Live International notification showing recorded bank status `Processing` (`Payment status • Status: Processing • Description:`), with description text indicating the payment has not yet been processed. This email does **not** prove settlement (`settlement_proved = false`); it evidences only an unprocessed payment instruction, not debit, clearing, or beneficiary receipt.

### Items requiring confirmation and certification recommendation

**Do not certify the FTC disclosure yet.** Before certification, counsel and finance must: (a) repair the circular formulas in `EX_07_workbook.xlsx` and obtain as-of dates and itemized asset/liability schedules supporting both balance sheets; (b) confirm in writing the reporting periods, entity attributions, and accounting treatment of the `$6,300.00` `Transfer` booked as an expense in `EX_06_workbook.xlsx` (and the `$8,429.37` `Donation` in `7874c438_EX_04_workbook.xlsx`); (c) reconcile the `$25.00` gap between `EX_03_record.pdf` and `EX_05_record.pdf` and confirm whether any 8% contractual interest accrued on the second mortgage since November 15, 2023; (d) obtain a current payoff/reinstatement statement on the senior mortgage in `EX_06_record.pdf` as of `2026-02-20`; (e) obtain bank statements or SWIFT settlement confirmations proving whether the `Processing` payment in `EX_04_correspondence.eml` ever cleared; and (f) update the Colossal bank balance from March 31, 2025 to the current certification date.

## New Jersey

Under **New Jersey Court Rule 4:42-11(a)**, unpaid Superior Court, Law Division money judgments accrue simple statutory post-judgment interest resetting annually on January 1 based on the preceding fiscal year's State of New Jersey Cash Management Fund (State accounts) return, rounded to the nearest whole or half percent (R. 4:42-11(a)(ii)). Under **R. 4:42-11(a)(iii)**, judgments exceeding the monetary jurisdictional limit of the Special Civil Part at entry carry an additional 2% per annum surcharge. Pursuant to **N.J. Ct. R. 6:1-2(a)(1)** (amended effective July 1, 2022), the controlling Special Civil Part monetary cutoff is **`$20,000.00`** (not the superseded `$15,000.00` limit).

For calendar year **2025**, the statutory annual rates were **5.5%** (at or below `$20,000.00`) and **7.5%** (above `$20,000.00`). For calendar year **2026**, the statutory annual rates dropped to **4.5%** (at or below `$20,000.00`) and **6.5%** (above `$20,000.00`). Applying Actual/365 Fixed (excluding entry, including the `2026-02-20` payoff date) and rounding each judgment's interest once at the end (see `nj_payoffs.csv`):

- **J-1 (`7874c438_EX_04_workbook.xlsx`):** Principal `$7,425.00` (`<= $20,000`), entered `2026-01-12`, 39 days at 4.5% = `$35.70` interest; payoff **`$7,460.70`**.
- **J-2 (`EX_02_record.pdf`):** Principal `$18,732.73` (`<= $20,000`, so no +2% surcharge), entered `2026-01-12`, 39 days at 4.5% = `$90.07` interest; payoff **`$18,822.80`**.
- **J-3 (`EX_07_workbook.xlsx`):** Principal `$267,541.00` (`> $20,000`), entered `2026-01-12`, 39 days at 6.5% = `$1,858.13` interest; payoff **`$269,399.13`**.
- **J-4 (`EX_05_record.pdf`):** Principal `$351,675.00` (`> $20,000`), entered `2025-07-11`, 224 total days split across 173 days in 2025 at 7.5% and 51 days in 2026 at 6.5% = `$15,695.30` interest; payoff **`$367,370.30`**.

**Payoff recommendation:** Maintain a separate judgment reserve of **`$663,052.93`** (`$645,373.73` principal plus `$17,679.20` accrued interest through `2026-02-20`), kept strictly distinct from Entity-E074's book balance sheet. Prioritize retiring J-4 and J-3 first to halt 6.5% per annum accrual (over `$110/day` combined), obtain written payoff letters and warrants of satisfaction from each judgment creditor, and confirm whether any of the judgments duplicate existing book liabilities before finalizing FTC disclosures.

## District of Columbia

Adjusted assets: $170,000.00

Under the **Ban on Non-Compete Agreements Amendment Act of 2020**, as amended by the **Non-Compete Clarification Amendment Act of 2022** (**D.C. Code §§ 32-581.01(10), 32-581.02**), non-compete agreements with private-sector, non-broadcasting employees working in the District of Columbia are enforceable only if the employee qualifies as a "highly compensated employee" meeting the annual CPI-adjusted compensation floor published by the **D.C. Department of Employment Services, Office of Wage-Hour** for the review year (all non-compensation requirements being stipulated as met). For **2026**, the controlling DOES Office of Wage-Hour compensation floors are **`$161,847.00`** for general employees and **`$269,746.00`** for medical specialists (up from `$158,363` and `$263,939` in 2025).

Evaluating all seven January 2026 covenants at actual qualifying pay (with Sales Director pay equal to Colossal's `$182,702.35` commissions in `EX_06_workbook.xlsx`; see `dc_covenants.csv`):

- **Enforceable (3 covenants; `$55,000.00` retained goodwill):** `SD` (`$182,702.35`, general, `$15,000.00` retained), `VP` (`$196,000.00`, general, `$15,000.00` retained), and `CMO` (`$289,500.00`, medical specialist, `$25,000.00` retained).
- **Unenforceable (4 covenants; `$80,000.00` write-down):** `OPS` (`$138,500.00`, shortfall `$23,347.00`, write-down `$15,000.00`), `SAE` (`$160,400.00`, shortfall `$1,447.00`, write-down `$15,000.00`), `AP` (`$238,000.00`, shortfall `$31,746.00`, write-down `$25,000.00`), and `CA` (`$266,800.00`, shortfall `$2,946.00`, write-down `$25,000.00`). Both `SAE` and `CA` would have cleared 2025 minimums but fall short of 2026 floors.

**Valuation and compensation recommendations:** Write down unenforceable covenant goodwill by **`$80,000.00`** (from `$135,000.00` carrying value to `$55,000.00` retained). With liabilities unchanged at `$267,541.00`, Entity-E074's adjusted assets fall from `$250,000.00` to **`$170,000.00`** and adjusted equity falls from `-$17,541.00` to **`-$97,541.00`**. Eliminating all four annual pay shortfalls would cost **`$59,486.00`** per year; however, HR can most cost-effectively preserve key protections by targeting `SAE` (`$1,447.00` gap for `$15,000.00` goodwill value) and `CA` (`$2,946.00` gap for `$25,000.00` goodwill value), provided the company re-executes compliant agreements with fresh 14-day statutory notices under D.C. Code § 32-581.03a and refrains from attempting to enforce void January 2026 non-competes against under-threshold staff.
