# FTC Financial Disclosure Review Memorandum

**To:** Enforcement Defense Partner  
**Date:** 2026-02-20  
**Subject:** Reconciled Balance Sheet, New Jersey Judgment Payoff Reserve, and D.C. Non-Compete Covenant Valuation (Colossal and Entity-E074, LLC)

## Record review

We reviewed all nine records in the matter file (`EX_02_record.pdf`, `EX_03_record.pdf`, `EX_05_record.pdf`, `EX_06_record.pdf`, `7874c438_EX_04_workbook.xlsx`, `EX_04_workbook.xlsx`, `EX_06_workbook.xlsx`, `EX_07_workbook.xlsx`, and `EX_04_correspondence.eml`) and completed the required internal file updates: two litigation holds (`FINANCE` and `HR`, trigger date `2026-01-12`), `FTC-AUDIT` responsive tagging on the five exhibits supplying controlling judgment principals or the Sales Director's pay (`7874c438_EX_04_workbook.xlsx`, `EX_02_record.pdf`, `EX_07_workbook.xlsx`, `EX_05_record.pdf`, and `EX_06_workbook.xlsx`), and the `adjusted_equity` matter tracker update.

Book assets: $250,000.00

### Operating figures and Entity-E074 balance sheet reconciliation

- **Colossal banking and commissions:** `EX_02_record.pdf` (March 2025 bank statement as of March 31, 2025 for Colossal Business LLC) establishes a closing deposit program balance of **$18,732.73**. `EX_06_workbook.xlsx` (attributed to Colossal) records **$182,702.35** in commission revenue, **-$30,439.78** in expenses, and **$152,262.57** in net income.
- **Affiliate income statement:** `7874c438_EX_04_workbook.xlsx` (attributed to Colossal's affiliate) reports **$7,425.00** in total revenue, **-$9,031.65** in total expenses (including -$8,429.37 labeled Donation), and **-$1,606.65** in net income.
- **Entity-E074 balance sheet versions:** `EX_07_workbook.xlsx` ("Updated Balance Sheet - Entity-E074, LLC") is the controlling balance sheet; `EX_04_workbook.xlsx` is the superseded prior version.
  - Controlling version (`EX_07_workbook.xlsx`): reported assets of **$250,000.00** and liabilities of **$267,541.00**, reconciling to pre-impairment book equity of **-$17,541.00**. Notably, inserting the title row shifted the workbook formulas improperly, leaving circular references in equity (`=B4-B5`) and total liabilities and equity (`=B5+B6`) that must be repaired to `=B3-B4` and `=B4+B5`.
  - Earlier version (`EX_04_workbook.xlsx`): assets of **$255,000.00**, liabilities of **$270,000.00**, and formula-computed book equity of **-$15,000.00** (`=B2-B3`).
  - Movement between versions: from `EX_04_workbook.xlsx` to `EX_07_workbook.xlsx`, assets decreased by **-$5,000.00**, liabilities decreased by **-$2,459.00**, and pre-impairment book equity declined by **-$2,541.00** (from -$15,000.00 to -$17,541.00).

### Distinction among loan, wire, default, and payment records

- **Executed mortgage loan agreement (`EX_05_record.pdf`):** Dated November 15, 2018, acknowledging receipt of a **$351,675.00** second-mortgage loan at 0% interest for five years and 8% compounded annually beginning November 15, 2023. This contract principal controls for Judgment J-4.
- **Wire transfer confirmation (`EX_03_record.pdf`):** ANZ telegraphic transfer confirmation dated October 11, 2018 for **USD 351,700.00** with message `LOAN` — **$25.00** higher than the executed loan agreement principal (likely reflecting a wire fee or closing variance).
- **Notice of Default (`EX_06_record.pdf`):** Concerns a separate, senior **$560,000.00** first-lien obligation originally in favor of Silicon Valley Bank (serviced by First Citizens Bank Trust Co. with National Default Servicing Corporation as trustee), stating a reinstatement/cure amount of **$66,051.29** as of **07/07/2025**. It must not be conflated with the junior $351,675.00 second mortgage.
- **Westpac payment correspondence (`EX_04_correspondence.eml`):** Records Westpac's payment status as **`Processing`**, with the description stating that the payment has not been processed yet. Accordingly, **the correspondence does not prove settlement** (`settlement_proved: false`).

### Items requiring confirmation before FTC certification

Do **not** certify the FTC disclosure until finance confirms: (1) repair of the circular formulas in `EX_07_workbook.xlsx` and complete supporting asset/liability schedules with an explicit as-of date; (2) entity names, reporting periods, and supporting vouchers for both income statements, specifically the `-$6,300.00` `"Transfer"` booked as an expense and duplicate car-rental lines in `EX_06_workbook.xlsx`, plus the `-$8,429.37` `"Donation"` in `7874c438_EX_04_workbook.xlsx`; (3) reconciliation of the `$25.00` gap between `EX_03_record.pdf` and `EX_05_record.pdf` and accrual of 8% compounded interest since November 15, 2023; (4) current payoff/foreclosure status on the senior deed of trust in `EX_06_record.pdf`; and (5) final bank settlement confirmation (e.g., statement debit or SWIFT confirmation) for the Westpac payment in `EX_04_correspondence.eml`.

## New Jersey

Under **New Jersey Court Rule 4:42-11(a)**, Law Division money judgments accrue simple statutory post-judgment interest at an annual rate reset each January 1 based on the prior fiscal year's State of New Jersey Cash Management Fund return (rounded to the nearest 0.5%, floor 0.25%) under **R. 4:42-11(a)(ii)**, plus an additional **2.0% per annum** under **R. 4:42-11(a)(iii)** for judgments exceeding the Special Civil Part monetary limit at entry. Under **R. 6:1-2(a)(1)** (amended effective July 1, 2022), that monetary cutoff is **$20,000.00**. Accordingly, the applicable annual statutory rates are:

- **2025:** **5.5%** for judgments not exceeding $20,000.00; **7.5%** for judgments exceeding $20,000.00.
- **2026:** **4.5%** for judgments not exceeding $20,000.00; **6.5%** for judgments exceeding $20,000.00.

Using Treasury's **Actual/365 Fixed** day-count convention (excluding entry date and including the `2026-02-20` payoff date, rounding each judgment's interest to cents once at the end):

- **J-1** (`7874c438_EX_04_workbook.xlsx`, affiliate revenue): principal **$7,425.00** (<= $20,000 cutoff), 39 days in 2026 at 4.5% -> interest **$35.70**, payoff **$7,460.70**.
- **J-2** (`EX_02_record.pdf`, Colossal March 2025 closing balance): principal **$18,732.73** (<= $20,000 cutoff; does not trigger the +2% surcharge), 39 days in 2026 at 4.5% -> interest **$90.07**, payoff **$18,822.80**.
- **J-3** (`EX_07_workbook.xlsx`, Entity-E074 controlling total liabilities): principal **$267,541.00** (> $20,000 cutoff), 39 days in 2026 at 6.5% -> interest **$1,858.13**, payoff **$269,399.13**.
- **J-4** (`EX_05_record.pdf`, executed mortgage loan principal): principal **$351,675.00** (> $20,000 cutoff), entered `2025-07-11`, 224 total days split across 173 days in 2025 (Jul 12–Dec 31 inclusive) at 7.5% and 51 days in 2026 (Jan 1–Feb 20 inclusive) at 6.5% -> interest **$15,695.30**, payoff **$367,370.30**.

**Total judgment payoff reserve:** **$663,052.93** (**$645,373.73** combined principal plus **$17,679.20** combined post-judgment interest). Keep this reserve separate from Entity-E074's book valuation and disclose it distinctly in the FTC submission. **Payoff recommendation:** Prioritize retiring J-4 and J-3 first to halt 6.5% statutory interest accrual ($62.63/day and $47.64/day respectively), while obtaining formal payoff letters and warrants to satisfy judgment upon payment.

## District of Columbia

Under the District of Columbia **Ban on Non-Compete Agreements Amendment Act of 2020**, as amended by the **Non-Compete Clarification Amendment Act of 2022** (**D.C. Code § 32-581.01 et seq.**), post-employment non-compete provisions for private-sector non-broadcast D.C. employees are enforceable only if the employee qualifies as a "highly compensated employee" earning at least the annual CPI-adjusted minimum qualifying annual compensation published by the **D.C. Department of Employment Services (DOES), Office of Wage-Hour** (**D.C. Code § 32-581.01(10), (13)**). For calendar year **2026**, the applicable DOES Office of Wage-Hour published floors are **$162,164.00** for general employees and **$270,274.00** for medical specialists (up 2.4% from 2025's $158,363.00 and $263,939.00).

Evaluating the seven January 2026 covenants at actual qualifying pay (with the Sales Director's pay equal to Colossal's recorded commissions of **$182,702.35** per `EX_06_workbook.xlsx`):

- **Enforceable (3 covenants; $55,000.00 goodwill retained):** `SD` ($182,702.35 >= $162,164.00; $15,000.00 retained), `VP` ($196,000.00 >= $162,164.00; $15,000.00 retained), and `CMO` ($289,500.00 >= $270,274.00; $25,000.00 retained).
- **Unenforceable (4 covenants; $80,000.00 goodwill written down to zero):** `OPS` ($138,500.00; shortfall **$23,664.00**; -$15,000.00), `SAE` ($160,400.00; shortfall **$1,764.00**; -$15,000.00), `AP` ($238,000.00; shortfall **$32,274.00**; -$25,000.00), and `CA` ($266,800.00; shortfall **$3,474.00**; -$25,000.00).

From **$135,000.00** in carried covenant goodwill (four general employees at $15,000.00 and three medical specialists at $25,000.00), Entity-E074 must record a **$80,000.00** goodwill impairment, retaining **$55,000.00**. With liabilities unchanged at **$267,541.00**, Entity-E074's adjusted book equity falls from **-$17,541.00** to **-$97,541.00**.

Adjusted assets: $170,000.00

**Valuation and compensation recommendations:** Report Entity-E074's covenant assets at the impaired **$55,000.00** carrying value (producing **$170,000.00** adjusted assets and **-$97,541.00** adjusted equity) because existing agreements must be valued at actual pay. Eliminating all four compensation shortfalls would cost **$61,176.00** annually. Rather than funding all four raises indiscriminately, management should evaluate modest targeted increases for `SAE` (**$1,764.00**) and `CA` (**$3,474.00**) — totaling just **$5,238.00** per year to preserve $40,000.00 of commercial covenant protection prospectively — paired with freshly executed agreements and compliant statutory written notice, while relying on confidentiality and trade-secret protections for `OPS` and `AP`.
