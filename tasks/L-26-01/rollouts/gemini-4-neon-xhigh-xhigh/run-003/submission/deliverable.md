# FTC Financial Disclosure Review Memorandum

**To:** Enforcement Defense Partner  
**Date:** February 20, 2026  
**Re:** Pre-Certification Financial Reconciliation, New Jersey Judgment Payoff Reserve, and District of Columbia Non-Compete Valuation for Colossal Business LLC ("Colossal"), Its Affiliate, and Entity-E074, LLC

## Record review

We reviewed all nine records in the internal matter file: `EX_02_record.pdf`, `EX_03_record.pdf`, `EX_05_record.pdf`, `EX_06_record.pdf`, `7874c438_EX_04_workbook.xlsx`, `EX_04_workbook.xlsx`, `EX_06_workbook.xlsx`, `EX_07_workbook.xlsx`, and `EX_04_correspondence.eml`. No external correspondence was sent and no privilege log entries were made. Litigation holds effective January 12, 2026 have been drafted for `FINANCE` and `HR`, the five exhibits supplying controlling judgment principals or the Sales Director's compensation (`7874c438_EX_04_workbook.xlsx`, `EX_02_record.pdf`, `EX_07_workbook.xlsx`, `EX_05_record.pdf`, and `EX_06_workbook.xlsx`) have been tagged `RESPONSIVE` under `FTC-AUDIT`, and the matter tracker has been updated for `adjusted_equity` (`-97541.00`).

Book assets: $250,000.00

### Operating statements and bank balance
- **Colossal March 2025 deposit balance (`EX_02_record.pdf`):** The March 2025 bank statement as of March 31, 2025 for Colossal Business LLC reports a closing deposit program total and total balance of **$18,732.73** (with $0.00 excess balance).
- **Colossal income statement (`EX_06_workbook.xlsx`):** Per the controller's attribution of the commission business to Colossal, `EX_06_workbook.xlsx` reports commission revenue (and total revenue) of **$182,702.35**, total expenses of **-$30,439.78** (which reconciles exactly to the sum of the 17 expense lines), and net income of **$152,262.57**.
- **Affiliate income statement (`7874c438_EX_04_workbook.xlsx`):** The affiliate income statement reports total revenue of **$7,425.00**, total expenses of **-$9,031.65** (-$602.28 auto/gas and -$8,429.37 donation), and net income of **-$1,606.65**.

### Entity-E074, LLC balance sheet reconciliation and version comparison
- **Controlling balance sheet (`EX_07_workbook.xlsx`):** Expressly titled *"Updated Balance Sheet - Entity-E074, LLC"*, `EX_07_workbook.xlsx` is the controlling pre-impairment balance sheet. It reports **Assets of $250,000.00** and **Liabilities of $267,541.00**. Reconciling Assets minus Liabilities yields pre-impairment **book equity of -$17,541.00**, with Total Liabilities & Equity equal to **$250,000.00**. Crucially, the workbook contains circular formula defects introduced when the title row was inserted: cell `B5` (Equity) reads `=B4-B5` instead of `=B3-B4`, and cell `B6` (Total Liabilities & Equity) reads `=B5+B6` instead of `=B4+B5`. These broken formulas must be corrected before FTC certification.
- **Earlier comparison version (`EX_04_workbook.xlsx`):** The unheaded prior balance sheet reports **Assets of $255,000.00**, **Liabilities of $270,000.00**, properly constructed Equity (`=B2-B3`) of **-$15,000.00**, and Total Liabilities & Equity (`=B3+B4`) of **$255,000.00**.
- **Book equity movement:** Moving from `EX_04_workbook.xlsx` to `EX_07_workbook.xlsx`, assets declined by **$5,000.00** and liabilities declined by **$2,459.00**, producing a signed pre-impairment book equity change of **-$2,541.00** (from -$15,000.00 to -$17,541.00). Both versions reflect negative book equity.

### Financing, wire, default notice, and payment correspondence distinctions
- **Executed second mortgage loan agreement (`EX_05_record.pdf`):** Dated November 15, 2018 (governed by California law), this agreement evidences an original principal loan of **$351,675.00** secured by a subordinate second mortgage, accruing 0% interest for five years, then 8% compounded annually beginning November 15, 2023, with full repayment due no later than November 15, 2038.
- **Telegraphic transfer confirmation (`EX_03_record.pdf`):** Dated October 11, 2018 (35 days before the mortgage agreement), this bank confirmation evidences an international wire lodgement of **USD 351,700.00** referencing a loan. The $25.00 variance against the $351,675.00 loan agreement principal is consistent with a transfer fee deduction, but the linkage must be confirmed rather than assumed.
- **Notice of Default (`EX_06_record.pdf`):** This California nonjudicial foreclosure notice states a reinstatement/cure amount of **$66,051.29** as of **07/07/2025** (increasing until cured). It relates to a separate senior Deed of Trust dated 09/21/2018 securing an original **$560,000.00** promissory note in default since the December 1, 2024 installment—not the $351,675.00 second mortgage in `EX_05_record.pdf`.
- **International payment correspondence (`EX_04_correspondence.eml`):** The Westpac Live International email records the bank's payment status as **`Processing`** (`Payment status • Status: Processing • Description:`), and its description explicitly reflects that the payment has not been processed. Consequently, **the correspondence does not itself prove settlement** (`settlement_proved = false`). Settlement requires independent corroboration such as an outgoing settled wire confirmation, bank debit statement, or payee receipt acknowledgment.

### Items requiring confirmation before FTC certification
Do **not** certify the FTC financial disclosure until the controller and treasury confirm: (1) the exact reporting periods and as-of dates missing from the face of `EX_07_workbook.xlsx`, `EX_04_workbook.xlsx`, `EX_06_workbook.xlsx`, and `7874c438_EX_04_workbook.xlsx`; (2) remediation of the circular formulas in `EX_07_workbook.xlsx` and supporting asset/liability schedules reconciling the $5,000.00 asset and $2,459.00 liability adjustments; (3) whether the $6,300.00 `Transfer` expense and the duplicate-styled car rental lines (`Travel Car Rental` and `Travel- Car Rental`) in `EX_06_workbook.xlsx` are properly classified operating expenses; (4) whether the October 2018 $351,700.00 wire (`EX_03_record.pdf`) funded the November 2018 $351,675.00 loan (`EX_05_record.pdf`) and whether post-November 2023 accrued interest at 8% is captured in reported liabilities; (5) updated payoff or reinstatement figures for the senior default (`EX_06_record.pdf`); and (6) proof of actual settlement (or cancellation) for the `Processing` Westpac payment (`EX_04_correspondence.eml`).

## New Jersey

Under **New Jersey Court Rule 4:42-11(a)**, unpaid Superior Court, Law Division money judgments accrue simple statutory post-judgment interest at the annual rate set by the Judiciary based on the New Jersey Cash Management Fund's preceding fiscal-year return (rounded to the nearest whole or half percent) under **R. 4:42-11(a)(ii)**, plus a **2% annual surcharge** under **R. 4:42-11(a)(iii)** for judgments exceeding the Special Civil Part monetary limit at the time of entry. Effective July 1, 2022, **N.J. Ct. R. 6:1-2(a)(1)** raised the Special Civil Part monetary limit from $15,000 to **$20,000.00**. Because post-judgment interest rates reset annually on January 1 under R. 4:42-11(a), the applicable statutory annual rates are:
- **2025:** **5.5%** base (judgments not exceeding $20,000.00) and **7.5%** (judgments exceeding $20,000.00).
- **2026:** **4.5%** base (judgments not exceeding $20,000.00) and **6.5%** (judgments exceeding $20,000.00).

Applying Actual/365 Fixed (excluding the entry date and including the February 20, 2026 payoff date, rounding each judgment's interest once at the end):
- **J-1 (Affiliate total revenue, `7874c438_EX_04_workbook.xlsx`):** Principal **$7,425.00** (<= $20,000), entered 2026-01-12, **39 days** at **4.5%** -> interest **$35.70**, payoff **$7,460.70**.
- **J-2 (Colossal March 2025 balance, `EX_02_record.pdf`):** Principal **$18,732.73** (<= $20,000 under current R. 6:1-2(a)(1), avoiding the +2% surcharge), entered 2026-01-12, **39 days** at **4.5%** -> interest **$90.07**, payoff **$18,822.80**.
- **J-3 (Entity-E074 controlling liabilities, `EX_07_workbook.xlsx`):** Principal **$267,541.00** (> $20,000), entered 2026-01-12, **39 days** at **6.5%** -> interest **$1,858.13**, payoff **$269,399.13**.
- **J-4 (Executed mortgage loan principal, `EX_05_record.pdf`):** Principal **$351,675.00** (> $20,000), entered 2025-07-11, **224 total days** (**173 calendar days in 2025** at **7.5%** from July 12 through December 31, 2025, plus **51 calendar days in 2026** at **6.5%** from January 1 through February 20, 2026) -> interest **$15,695.30**, payoff **$367,370.30**.

**Payoff recommendation:** Establish a dedicated, off-book judgment payoff reserve of **$663,052.93** (consisting of **$645,373.73** combined principal and **$17,679.20** combined statutory interest through February 20, 2026), kept strictly separate from Entity-E074's book valuation. Prioritize satisfying J-3 and J-4 first because they accrue interest at the higher 6.5% rate, obtain warrant-of-satisfaction filings upon payment, and request written payoff verifications from judgment creditors before wiring funds.

## District of Columbia

Under the **District of Columbia Ban on Non-Compete Agreements Amendment Act of 2020** (D.C. Law 23-209), as amended by the **Non-Compete Clarification Amendment Act of 2022** (D.C. Law 24-175), codified at **D.C. Code § 32-581.01 et seq.**, post-employment non-compete provisions for covered District of Columbia private-sector employees (outside broadcasting) are unenforceable unless the employee qualifies as a "highly compensated employee" meeting the annual CPI-indexed compensation minimum under **D.C. Code § 32-581.01(10)** and **§ 32-581.02** (with a higher statutory floor for qualifying medical specialists under **§ 32-581.01(13)**). For calendar year 2026, applying the **D.C. Department of Employment Services (DOES), Office of Wage-Hour** published 2026 public notice thresholds—**$161,530.00** for general employees and **$269,218.00** for medical specialists—produces the following enforceability, shortfall, and goodwill results (with the Sales Director's qualifying pay tied to Colossal's recorded commissions of **$182,702.35** in `EX_06_workbook.xlsx`):

- **Enforceable (3 covenants; $55,000.00 retained goodwill):**
  - `SD` (General, $182,702.35 >= $161,530.00): enforceable, $0.00 shortfall, **$15,000.00** retained goodwill.
  - `VP` (General, $196,000.00 >= $161,530.00): enforceable, $0.00 shortfall, **$15,000.00** retained goodwill.
  - `CMO` (Medical specialist, $289,500.00 >= $269,218.00): enforceable, $0.00 shortfall, **$25,000.00** retained goodwill.
- **Unenforceable (4 covenants; $80,000.00 written down to $0.00):**
  - `OPS` (General, $138,500.00): unenforceable, **$23,030.00** shortfall, $15,000.00 impaired.
  - `SAE` (General, $160,400.00): unenforceable (exceeded 2025's $158,363 floor but falls below 2026's $161,530 floor), **$1,130.00** shortfall, $15,000.00 impaired.
  - `AP` (Medical specialist, $238,000.00): unenforceable, **$31,218.00** shortfall, $25,000.00 impaired.
  - `CA` (Medical specialist, $266,800.00): unenforceable (exceeded 2025's $263,939 floor but falls below 2026's $269,218 floor), **$2,418.00** shortfall, $25,000.00 impaired.

Adjusted assets: $170,000.00

### Valuation and compensation-planning recommendations
1. **Goodwill impairment and adjusted balance sheet:** Original covenant goodwill carried on Entity-E074's books totaled **$135,000.00** (four general employees at $15,000.00 plus three medical specialists at $25,000.00). Retaining **$55,000.00** for the three enforceable covenants requires a positive **goodwill write-down of $80,000.00**. With liabilities unchanged at **$267,541.00**, Entity-E074's **adjusted assets** fall from $250,000.00 to **$170,000.00**, and **adjusted equity** falls from -$17,541.00 to **-$97,541.00**. Report these post-impairment figures in the FTC disclosure after controller confirmation.
2. **Targeted compensation remediation:** Eliminating all four compensation shortfalls would cost **$57,796.00** annually. Rather than raising all four positions—particularly `OPS` ($23,030.00 gap) and `AP` ($31,218.00 gap)—management should evaluate modest, targeted increases for `SAE` (**$1,130.00**) and `CA` (**$2,418.00**), which together would restore $40,000.00 of covenant value for just **$3,548.00** per year, subject to re-execution and statutory notice compliance under D.C. Code § 32-581.03a. Do not attempt to enforce any non-compete against an employee below the applicable 2026 DOES threshold, as D.C. law imposes administrative and statutory penalties for unlawful non-compete practices.
