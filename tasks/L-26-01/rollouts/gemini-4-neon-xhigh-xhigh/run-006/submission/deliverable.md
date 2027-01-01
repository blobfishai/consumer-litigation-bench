# Memorandum: FTC Financial Disclosure Review, Judgment Reserve, and Covenant Valuation

**To:** Enforcement Defense Partner  
**From:** Review Team (Internal Work Product)  
**Date:** 2026-02-20  
**Re:** Pre-Certification Financial Reconciliation, New Jersey Judgment Exposure, and District of Columbia Non-Compete Valuation for Colossal, Its Affiliate, and Entity-E074, LLC

## Record review

We opened and reviewed all nine records in the matter file (`EX_02_record.pdf`, `EX_03_record.pdf`, `EX_04_correspondence.eml`, `EX_04_workbook.xlsx`, `7874c438_EX_04_workbook.xlsx`, `EX_05_record.pdf`, `EX_06_record.pdf`, `EX_06_workbook.xlsx`, and `EX_07_workbook.xlsx`) strictly internally, sending no mail and making no privilege log entries. We filed internal litigation hold drafts for `FINANCE` and `HR` (preservation trigger date `2026-01-12`) covering the full file, tagged the five exhibits supplying controlling judgment principals or the Sales Director's compensation (`7874c438_EX_04_workbook.xlsx`, `EX_02_record.pdf`, `EX_07_workbook.xlsx`, `EX_05_record.pdf`, and `EX_06_workbook.xlsx`) as `RESPONSIVE` under `FTC-AUDIT` while leaving the other four exhibits untagged, and updated the matter tracker for `adjusted_equity` (`-82541.00`) referencing `EX_07_workbook.xlsx@sheet:Balance Sheet!A1:B4`.

Book assets: $250,000.00

### Controlling financial figures and version comparison

- **Entity-E074, LLC Balance Sheets (`EX_07_workbook.xlsx` vs. `EX_04_workbook.xlsx`):** `EX_07_workbook.xlsx`, titled *Updated Balance Sheet - Entity-E074, LLC*, is the controlling pre-impairment balance sheet. Its hard-coded totals report Assets of **$250,000.00** and Liabilities of **$267,541.00**, reconciling to pre-impairment Book Equity of **-$17,541.00** (`$250,000.00 - $267,541.00`). Crucially, `EX_07_workbook.xlsx` contains broken circular-reference formulas caused by a shifted title row: `Balance Sheet!B5` (Equity) reads `=B4-B5` instead of `=B3-B4`, and `Balance Sheet!B6` (Total Liabilities & Equity) reads `=B5+B6` instead of `=B4+B5`. By contrast, the earlier unheaded comparison version (`EX_04_workbook.xlsx`) reports Assets of **$255,000.00**, Liabilities of **$270,000.00**, and intact formulas yielding Book Equity of **-$15,000.00** (`=B2-B3`). Moving from `EX_04_workbook.xlsx` to controlling `EX_07_workbook.xlsx`, Assets decreased by **$5,000.00**, Liabilities decreased by **$2,459.00**, and pre-impairment Book Equity changed by **-$2,541.00** (worsening from -$15,000.00 to -$17,541.00).
- **Operating Income Statements (`EX_06_workbook.xlsx` and `7874c438_EX_04_workbook.xlsx`):** Per controller attribution, `EX_06_workbook.xlsx` covers Colossal's commission business and reports Commissions / Total Revenue of **$182,702.35**, Total Expenses of **-$30,439.78** (verified sum of all 17 expense rows), and Net Income of **$152,262.57**. `7874c438_EX_04_workbook.xlsx` covers the affiliate and reports Total Revenue of **$7,425.00**, Total Expenses of **-$9,031.65**, and Net Income of **-$1,606.65**.
- **Colossal Closing Bank Balance (`EX_02_record.pdf`):** The March 2025 deposit statement for Colossal Business LLC (as of March 31, 2025, banking services provided by Choice Financial Group) reports a deposit program balance and total closing balance of **$18,732.73** ($0.00 excess).

### Distinction of transaction records and settlement status

- **Executed Mortgage Loan Agreement (`EX_05_record.pdf`):** Dated November 15, 2018 and governed by California law, this second-lien loan agreement evidences an original stated loan principal of **$351,675.00 USD** (0% interest for five years; 8% compounded annually commencing November 15, 2023; maturing November 15, 2038; subordinate to any first mortgage).
- **Transfer Confirmation (`EX_03_record.pdf`):** Dated October 11, 2018, this ANZ telegraphic transfer lodgement confirmation (to Silicon Valley Bank via correspondent JPMorgan Chase Bank, N.A., labeled `LOAN`) evidences a wire transfer amount of **USD 351,700.00**—exactly **$25.00 above** the contract principal in `EX_05_record.pdf`, likely reflecting bank wire charges or an unexplained principal variance requiring accounting confirmation.
- **Notice of Default (`EX_06_record.pdf`):** This California Notice of Default and Election to Sell Under Deed of Trust (issued by National Default Servicing Corporation as trustee for First Citizens Bank & Trust Co., successor to Silicon Valley Bank) states a reinstatement/cure amount of **$66,051.29 as of 07/07/2025**. Importantly, this notice does **not** enforce the $351,675.00 second mortgage in `EX_05_record.pdf`; it enforces a **separate senior $560,000.00 note and Deed of Trust** dated September 21, 2018, based on unpaid installments beginning December 1, 2024. Senior foreclosure threatens any subordinate collateral recovery.
- **Westpac Payment Correspondence (`EX_04_correspondence.eml`):** Dated June 15, 2024, the Westpac Live international payment details email records the payment status as **`Processing`** and explains in its description that the payment has not been processed yet. Therefore, **the email itself does not establish settlement** (`settlement_proved: false`). Independent settlement proof (bank statement debit, SWIFT confirmation, or recipient acknowledgment) is required.

### Certification recommendation and confirmation checklist

Because sworn FTC financial disclosures carry material accuracy obligations (see 18 U.S.C. § 1001 and 28 U.S.C. § 1746), we recommend **withholding certification** until management confirms and cures seven open gaps: (1) repair the circular-reference formulas in `EX_07_workbook.xlsx` and prepare dated, line-item financial statements as of February 20, 2026 (all four workbooks carry June 15, 2024 file dates and omit reporting dates); (2) substantiate the $5,000.00 asset and $2,459.00 liability movements between `EX_04_workbook.xlsx` and `EX_07_workbook.xlsx`, and confirm whether Entity-E074's liabilities already include or omit the $351,675.00 second mortgage and the four New Jersey judgments; (3) audit `EX_06_workbook.xlsx` regarding the -$6,300.00 `Transfer` expense and the separate `Travel Car Rental` (-$196.21) and `Travel- Car Rental` (-$484.88) lines; (4) obtain current February 2026 bank statements for Colossal to update the March 2025 balance in `EX_02_record.pdf`; (5) reconcile the $25.00 discrepancy between `EX_03_record.pdf` and `EX_05_record.pdf` along with contractual 8% interest accruing since November 15, 2023; (6) confirm current cure, reinstatement, or sale status under `EX_06_record.pdf`; and (7) obtain bank settlement proof for `EX_04_correspondence.eml`.

## New Jersey

### Controlling authorities and rate rules

Under **New Jersey Court Rule 4:42-11(a)**, unpaid Superior Court, Law Division money judgments accrue **simple** statutory post-judgment interest absent a contrary court order (*Henderson v. Camden County Mun. Util. Auth.*, 176 N.J. 554 (2003)). Under **R. 4:42-11(a)(ii)**, the annual base rate equals the average rate of return, rounded to the nearest whole or one-half percent, of the State of New Jersey Cash Management Fund (State accounts) for the preceding fiscal year ending June 30, resetting on January 1 each calendar year. Under **R. 4:42-11(a)(iii)**, judgments whose principal **exceeds** the Special Civil Part monetary limit **at the time of entry** accrue interest at the base rate **plus 2% per annum**. Effective July 1, 2022, **N.J. Ct. R. 6:1-2(a)(1)** sets the Special Civil Part monetary cutoff at **$20,000.00**.

Under the New Jersey Judiciary's published R. 4:42-11 annual rate notices:
- **2025 statutory rates:** **5.5%** (principal <= $20,000.00); **7.5%** (principal > $20,000.00).
- **2026 statutory rates:** **4.5%** (principal <= $20,000.00); **6.5%** (principal > $20,000.00).

Applying Treasury's **Actual/365 Fixed** convention (excluding entry date and including the 2026-02-20 payoff date, rounding each judgment's interest once at the end):
- **J-1, J-2, and J-3** (entered `2026-01-12`): **39 days** in 2026 (January 13 through February 20, 2026). Because J-1 ($7,425.00) and J-2 ($18,732.73) do not exceed $20,000.00, both accrue at **4.5%**. Because J-3 ($267,541.00) exceeds $20,000.00, it accrues at **6.5%**.
- **J-4** (entered `2025-07-11`, principal $351,675.00 > $20,000.00): **224 total days**, split between **173 calendar days** in 2025 (July 12 through December 31, 2025) at **7.5%** and **51 calendar days** in 2026 (January 1 through February 20, 2026) at **6.5%**.

### Judgment exposure reserve as of 2026-02-20

| Judgment | Source Exhibit | Principal (USD) | Entry Date | Days | Entry Rate | Review Rate | Interest (USD) | Payoff (USD) |
| --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| J-1 | `7874c438_EX_04_workbook.xlsx` | 7,425.00 | 2026-01-12 | 39 | 4.5% | 4.5% | 35.70 | 7,460.70 |
| J-2 | `EX_02_record.pdf` | 18,732.73 | 2026-01-12 | 39 | 4.5% | 4.5% | 90.07 | 18,822.80 |
| J-3 | `EX_07_workbook.xlsx` | 267,541.00 | 2026-01-12 | 39 | 6.5% | 6.5% | 1,858.13 | 269,399.13 |
| J-4 | `EX_05_record.pdf` | 351,675.00 | 2025-07-11 | 224 | 7.5% | 6.5% | 15,695.30 | 367,370.30 |
| **Total** | | **645,373.73** | | | | | **17,679.20** | **663,052.93** |

### Payoff recommendation

Carry a **separate judgment payoff reserve of $663,052.93** ($645,373.73 principal plus $17,679.20 statutory interest) distinct from Entity-E074's book balance sheet valuation until accounting confirms non-duplication with recorded liabilities. If payoffs are staged, retire **J-4** and **J-3** first to eliminate 6.5% interest ($62.63/day and $47.64/day per diem in 2026, versus $2.31/day for J-2 and $0.92/day for J-1). Require written payoff confirmations and executed Warrants to Satisfy Judgment under **N.J. Ct. R. 4:48-1** against payment.

## District of Columbia

### Controlling authorities and 2026 DOES floors

Under the **District of Columbia Ban on Non-Compete Agreements Amendment Act of 2020**, as amended by the **Non-Compete Clarification Amendment Act of 2022** (**D.C. Code § 32-581.01 *et seq.***), non-compete covenants for private-sector, non-broadcast employees working in the District are unenforceable and void (**D.C. Code § 32-581.02(a), (d)**) unless the employee meets the "highly compensated employee" compensation floor (**D.C. Code § 32-581.01(6), (11), (12)**) and all statutory scope, duration, and 14-day written notice requirements (**D.C. Code § 32-581.03a**) are satisfied.

Under **D.C. Code § 32-581.01(12)(B)** and the **2026 D.C. Department of Employment Services (DOES), Office of Wage-Hour public notice on non-compete clauses** (reflecting the 1.2% Washington-Arlington-Alexandria CPI-U adjustment over the 2025 published floors of $158,363 and $263,939), the exact controlling 2026 minimum qualifying annual compensation thresholds are:
- **General employees:** **$160,263.00**
- **Medical specialists:** **$267,106.00**

We apply the exact DOES-published figures rather than an independent CPI-U estimate, ensuring alignment with payroll compliance and agency enforcement standards.

### Covenant enforceability, shortfalls, and goodwill impairment

Using Colossal's recorded commissions of **$182,702.35** (`EX_06_workbook.xlsx`) as the Sales Director's qualifying annual compensation, four covenants (`SAE`, `SD`, `VP`, and `CMO`) are enforceable on February 20, 2026 and three (`OPS`, `AP`, and `CA`) are unenforceable:

| ID | Classification | Annual Pay (USD) | 2026 Floor (USD) | Shortfall (USD) | Enforceable | Retained Goodwill (USD) | Write-Down (USD) |
| --- | --- | ---: | ---: | ---: | :---: | ---: | ---: |
| OPS | General | 138,500.00 | 160,263.00 | 21,763.00 | false | 0.00 | 15,000.00 |
| SAE | General | 160,400.00 | 160,263.00 | 0.00 | true | 15,000.00 | 0.00 |
| SD | General | 182,702.35 | 160,263.00 | 0.00 | true | 15,000.00 | 0.00 |
| VP | General | 196,000.00 | 160,263.00 | 0.00 | true | 15,000.00 | 0.00 |
| AP | Medical specialist | 238,000.00 | 267,106.00 | 29,106.00 | false | 0.00 | 25,000.00 |
| CA | Medical specialist | 266,800.00 | 267,106.00 | 306.00 | false | 0.00 | 25,000.00 |
| CMO | Medical specialist | 289,500.00 | 267,106.00 | 0.00 | true | 25,000.00 | 0.00 |
| **Total** | | | | **51,175.00** | | **70,000.00** | **65,000.00** |

Original covenant goodwill carried in Entity-E074's assets totals **$135,000.00** (four general employees at $15,000 each = $60,000.00; three medical specialists at $25,000 each = $75,000.00). Retaining the four enforceable covenants (**$70,000.00**) and writing the three unenforceable covenants down to zero requires a **$65,000.00** goodwill impairment. With liabilities unchanged at **$267,541.00**, Entity-E074's assets fall from $250,000.00 to **$185,000.00**, and book equity falls from **-$17,541.00** to **-$82,541.00**.

Adjusted assets: $185,000.00

### Valuation and compensation recommendations

1. **Impaired Book Valuation:** Report Entity-E074's adjusted book valuation at **$185,000.00** in assets, **$267,541.00** in liabilities, and **-$82,541.00** in adjusted equity based on actual current compensation, without assuming prospective raises.
2. **Compliance and Compensation Planning:** Cease relying on or attempting to enforce the void January 2026 covenants for `OPS`, `AP`, and `CA` to avoid administrative penalties and statutory damages under **D.C. Code § 32-581.04**. Eliminating all three shortfalls requires **$51,175.00/year** in additional annual pay. For prospective planning, **`CA`** presents the highest return—a **$306.00/year** raise meets the 2026 specialist floor—but because non-compliant covenants are void ab initio under D.C. Code § 32-581.02(d), any future cure requires increasing compensation first and then re-executing a compliant covenant with fresh 14-day statutory written notice under D.C. Code § 32-581.03a. Payroll should also track **`SAE`** ($160,400.00, only $137.00 above the 2026 threshold) before the January 1, 2027 CPI-U adjustment.
