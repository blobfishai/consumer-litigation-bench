# MEMORANDUM

**TO:** Management, Entity-03A3  
**FROM:** Restructuring & Litigation Counsel  
**DATE:** February 24, 2026  
**RE:** Settlement Reserve, Operating Capacity Screening, Marketing Fee Counterclaim Illustration, and Initial EDNY Discovery Strategy

---

## Reconciliation

We reviewed and reconciled all eight exhibits in the matter record as of February 24, 2026:

1. **Funding Ledgers (`4a6f5d43_EX_01_workbook.xlsx` [selected `ledger`] vs. `EX_03_workbook.xlsx` [superseded `prior_ledger`]).** Both workbooks contain the same 62 transaction rows (`Sheet1!A3:R64`, dated October 1, 2024). Under Finance's selection rule, `4a6f5d43_EX_01_workbook.xlsx` is selected because row 2 contains six separate column total formulas (`G2`, `I2`, `N2`, `P2`, `Q2`, and `R2`), adding `N2 =SUM(N3:N500)` for `ECR Moved`, whereas `EX_03_workbook.xlsx` has only five totals (`G2`, `I2`, `P2`, `Q2`, and `R2`) and omits `N2`.  
   *Reliability issues:* The export stores no cached values for formula cells, causing tabular SQL queries to return blanks in rows 41–64 where `IOF ECR` uses `=G<row>` references (`I41`, `I42`, `I44`–`I47`, `I51`–`I55`, `I58`, `I60`–`I64`) and where `ECR Moved`, `Invoiced`, `Paid`, and `Outstanding` use live formulas. Resolving those cell references recovers 17 funded advances totaling $294,700.00. Additional ledger anomalies include mixed text (`"No"`) in numeric columns, inconsistent `Paid` formulas (`=G*0.0999` on rows 5–7 versus `=P` on later rows, creating discrepancies when `Sold ECR` differs from `ECR Moved`), `ECR Moved` exceeding `Sold ECR` on rows 24 (`Party-A17C`) and 42 (`Party-7757`), missing funding dates on rows 51–55 and 58, one `Into Funding = Yes` row with zero `IOF ECR` (`Party-28A3`, row 32), two `"In Process"` rows (`Party-43F6`), one blank status (`Party-A23D`), and repeated same-client transactions (treated as separate advances per client instructions).

2. **Operating Forecasts (`EX_05_workbook.xlsx` [selected `forecast`] vs. `EX_06_workbook.xlsx` [superseded `prior_forecast`]).** `EX_05_workbook.xlsx` is selected because it covers the widest range of income sources, adding the Refinance revenue module (`Opt in Rate` 20%, average `Funding` $40,000, `Commission to Meridian` 4%), raising `Application Fee` from $2,895 to $3,295 (over the $795 `Existing App Fee`), and updating current fulfillment rate from 60% to 65%.  
   *Reliability issues:* Both forecast workbooks contain broken, vertically shifted formulas (for example, circular references `C8 =C7*C8` and `C9 =(C2-C4)*C9` and shifted downstream references in rows 10–17 caused by deleted separator rows). All economic figures below are therefore reconstructed directly from the labeled inputs and cost adjustments.

3. **Q3 Cost Savings Study (`EX_01_workbook.xlsx` [`savings`]).** The `SUMMARY` sheet tracks eight departments, but its top-level rollups (`K3:O3`) and average/headcount formulas reference shifted rows and return `#VALUE!` or `#DIV/0!`. Across the backing departmental tabs, payroll `VLOOKUP` formulas point to a missing `'adi (3)'` worksheet, producing widespread `#NAME?` and `#VALUE!` errors. Only four departments on `SUMMARY` reconcile numerically (`Monthly Cost Before Savings - Monthly After Savings = Projected Monthly Savings`): Client Services - COGS ($53,301.1077), General & Admin ($5,787.7350), Marketing ($30,984.2277), and Operations ($10,000.0000). The remaining four—Sales - COGS, Sales Management, Client Services Management (explicitly still under evaluation for an August 30 decision), and Technology (referencing a nonexistent `technology` tab with `#NAME?`)—cannot be reconciled and receive zero credit.

4. **Marketing Instruments (`EX_10_document.docx` [`msa`] and `EX_07_document.docx` [`addendum`]).** `EX_10_document.docx` is an unexecuted February 2021 Marketing Services Agreement with SoFi Lending Corp. referencing Entity-03A3 as a Delaware corporation (`"Lender"`), with missing Exhibits B and C and truncated text at paragraph 80. `EX_07_document.docx` is an unsigned Addendum referencing Entity-03A3, LLC (`"Company"`). Assuming both instruments are effective for the same company and all attribution/qualification conditions are satisfied:
   * **Conflict precedence:** Under `EX_07_document.docx` (`paragraph:3`), *"In case of a conflict between this Addendum and the Marketing Services Agreement, the Addendum will govern."* Accordingly, `EX_07_document.docx` controls any conflict.
   * **Counterclaim illustration (kept separate from the reserve and operating model):**
     * *Funded credit relationship (`EX_10_document.docx`, Exhibit A, `paragraph:77`–`78`):* SoFi receives **20% of Loan Service Fees** collected from Linked Customers on funded credit. On $8,400.00 gross Loan Service Fees paid by a linked borrower, the marketing fee payable to SoFi is **$1,680.00**.
     * *Consulting client relationship (`EX_07_document.docx`, `paragraph:7`):* SoFi receives **20% of Collected Fees** actually collected by Company for promoted Consulting Services only. Unpaid invoiced amounts generate no fee obligation (clause (ii)), and fees paid for non-Consulting Services not promoted on SoFi are expressly excluded (clause (i)). Thus, on $9,600.00 paid against a $13,500.00 promoted consulting invoice (leaving $3,900.00 unpaid) plus $2,700.00 paid in full for unrelated training, only the $9,600.00 collected consulting payment is commissionable, yielding a marketing fee payable to SoFi of **$1,920.00**.

5. **Organizational Background (`EX_02_record.pdf` [`background`]).** A 16-page internal management presentation titled *Value Chain* (dated April 21, 2022) with visible OCR/redaction artifacts and no financial figures; it provides context on operational accountability but contributes no financial capacity.

---

## New Jersey $593,680.17

Under **New Jersey Court Rule 4:42-11** (`R. 4:42-11(a)`), ordinary New Jersey Superior Court money judgments accrue **simple** postjudgment interest per annum unless otherwise ordered or agreed. Pursuant to `R. 4:42-11(a)(ii)` and `(a)(iii)`, the applicable annual rate depends on whether the judgment exceeds the Special Civil Part monetary limit at the time of entry—**$20,000** under `R. 6:1-2(a)(1)` (raised from $15,000 effective July 1, 2022 and in force on January 5, 2026 and February 24, 2026):

* **Standard tier (judgments not exceeding $20,000, `R. 4:42-11(a)(ii)`):** The New Jersey Judiciary's published calendar-year **2026** postjudgment interest rate—based on the FY 2025 average rate of return of the State of New Jersey Cash Management Fund (State accounts) rounded to the nearest half percent—is **4.5%** per annum. Notably, `Party-CB52`'s judgment of exactly **$20,000.00** does not exceed the $20,000 limit and therefore falls in the `standard` tier at 4.5%.
* **Over-limit tier (judgments strictly exceeding $20,000, `R. 4:42-11(a)(iii)`):** Standard rate plus 2% per annum, or **6.5%** per annum for 2026.

In `4a6f5d43_EX_01_workbook.xlsx`, **40 qualifying advance rows** (`Into Funding = Yes` and resolved `IOF ECR > 0`, excluding `Party-28A3` at row 32 whose `IOF ECR` is `0`) consolidate into **19 distinct client judgments** entered on January 5, 2026. Through the review date of February 24, 2026, **50 elapsed days** accrue on a 365-day non-leap-year basis (2026). Computing simple interest as `Principal × Rate × 50 / 365`, rounded once per judgment half up to cents (full client-level schedule provided in `nj_payoffs.csv`):

* **Standard tier (10 judgments ≤ $20,000 at 4.5%):** Principal **$150,750.00**, Interest **$929.39**, Payoff **$151,679.39**.
* **Over-limit tier (9 judgments > $20,000 at 6.5%):** Principal **$438,100.00**, Interest **$3,900.78**, Payoff **$442,000.78**.
* **Aggregate Payoff Schedule Totals:**
  * **Principal:** **$588,850.00**
  * **Accrued Interest (50 days):** **$4,830.17**
  * **Aggregate Payoff as of 2026-02-24:** **$593,680.17**

---

## Ability-to-Pay $6,575,076.84

Operating capacity combines annualized supported Q3 cost savings (`EX_01_workbook.xlsx`) with reconstructed annual incremental contribution from the selected forecast (`EX_05_workbook.xlsx`), carrying full precision through annualization:

1. **Supported Q3 Monthly Cost Savings (`EX_01_workbook.xlsx`):**
   * Client Services - COGS (`SUMMARY!B18:F18`): $189,421.0703 − $136,119.9626 = **$53,301.1077/mo**
   * General & Admin (`SUMMARY!B30:F30`): $111,201.7863 − $105,414.0513 = **$5,787.7350/mo**
   * Marketing (`SUMMARY!B36:F36`): $60,844.2980 − $29,860.0703 = **$30,984.2277/mo**
   * Operations (`SUMMARY!B42:F42`): $32,500.0000 − $22,500.0000 = **$10,000.0000/mo**
   * **Total Supported Monthly Savings:** **$100,073.0704/mo** → **Annualized Savings (× 12):** **$1,200,876.8448/yr**.

2. **Reconstructed Forecast Incremental Contribution (`EX_05_workbook.xlsx`, 2023 Forecast Volume):**
   * Expected fulfilled signings: `75 weekly signed × 65% fulfillment = 48.75 units/week` (preserving fractional units), or `48.75 × 52 = 2,535` fulfilled units/year.
   * Incremental fee lift over existing application fee (`$3,295 − $795 = $2,500/unit`): `2,535 × $2,500 = $6,337,500.00/yr`.
   * Product cost per fulfilled signing with forecast cost adjustment (`D3 = C3 + 100 = $700/unit`): `2,535 × $700 = $1,774,500.00/yr` (net fee contribution `$4,563,000.00/yr`).
   * Refinancing commission income on that same population (`20% opt-in × 2,535 = 507 refinancings × $40,000 funding × 4% commission`): **$811,200.00/yr**.
   * **Annual Incremental Contribution:** `$6,337,500.00 + $811,200.00 − $1,774,500.00` = **$5,374,200.00/yr**.

3. **Screening Metric & Classification:**
   * **Modeled Annual Capacity:** `$1,200,876.8448 + $5,374,200.00` = **$6,575,076.8448** (**$6,575,076.84**).
   * **Payoff Burden:** `$593,680.17 / $6,575,076.8448` = **9.03%** (`9.029251%`).
   * **Funding Runway:** `9.029251% × 12` = **1.08 months** (`1.083510 months`) of level modeled capacity.
   * **Policy Classification:** **`adequate`** (positive capacity and burden ≤ 25%).

4. **Critical Liquidity Caveats (Modeled Capacity vs. Committable Cash):** Management must **not** equate $6.58 million in modeled capacity with cash available to commit to a $593,680.17 settlement reserve today. First, the record contains no balance sheet, bank statement, cash balance, debt maturity schedule, or working-capital report; actual unrestricted cash on February 24, 2026 is unknown. Second, `$5.37 million` of modeled capacity is gross incremental contribution margin from an outdated 2023 forecast with broken formulas—before corporate fixed overhead, debt service, taxes, marketing fees (such as SoFi's 20% share), collections lag, and bad-debt risk (already visible in unpaid `Outstanding` ledger balances). Third, payroll savings reduce future burn rather than generating fresh liquid cash if the business is operating at a deficit, and the `SUMMARY` numbers are unverified hardcoded values sitting atop corrupted payroll tabs that explicitly exclude pending management and compliance compensation adjustments (`SUMMARY!G16`), omit a $2,000 G&A settlement payroll cost, and rely partly on leaving a May 2024 vacancy unfilled. Treasury must confirm unrestricted cash on hand and credit-facility covenants before authorizing any settlement outlay.

---

## Discovery

Although **Local Civil Rule 33.3** of the Joint Local Civil Rules of the Southern and Eastern Districts of New York applies by default only in the Southern District (`(Southern District Only)`), the judge's scheduling order expressly adopts S.D.N.Y.'s ordinary local practice for interrogatories in this E.D.N.Y. action without variation. Consequently, **Local Civil Rule 33.3 governs initial interrogatory timing and scope here (`edny_limited = true`)**.

Under **Local Civil Rule 33.3(a)**, at the commencement of discovery, interrogatories are restricted to: (1) names of witnesses with knowledge of relevant information, (2) the computation of each category of damage alleged, and (3) the existence, custodian, location, and general description of relevant documents and physical evidence. Under **Rule 33.3(b)**, other interrogatories during discovery are barred unless they are a more practical method than depositions or document requests (ruled out here because depositions and document requests are equally practical) or ordered by the Court. Under **Rule 33.3(c)**, contention interrogatories may only be served at the conclusion of other discovery and at least 30 days prior to the discovery cutoff.

### Response Plan for Interrogatories I1–I6 (see `edny_audit.json`)
* **Answer Now (`I1`, `I3`, `I5`) — Permissible under Local Civil Rule 33.3(a):**
  * **I1 (`answer`, Rule 33.3):** Seeks names of witnesses with relevant knowledge of both marketing instruments (`EX_07_document.docx`, `EX_10_document.docx`) — directly within Rule 33.3(a)(1).
  * **I3 (`answer`, Rule 33.3):** Requests solely the computation of damages on our pleaded revenue and fee-offset counterclaim (`EX_05_workbook.xlsx`, `EX_07_document.docx`, `EX_10_document.docx`) — directly within Rule 33.3(a)(2).
  * **I5 (`answer`, Rule 33.3):** Requests the existence, custodians, and locations of all versions of the ledger and forecast records (`4a6f5d43_EX_01_workbook.xlsx`, `EX_03_workbook.xlsx`, `EX_05_workbook.xlsx`, `EX_06_workbook.xlsx`) — directly within Rule 33.3(a)(3).
* **Object as Premature / Beyond Initial Scope (`I2`, `I4`, `I6`) — Barred at Commencement under Local Civil Rule 33.3:**
  * **I2 (`object`, Rule 33.3):** Seeks narrative explanations of management's reasons for Q3 layoffs (`EX_01_workbook.xlsx`) — outside Rule 33.3(a) and barred under Rule 33.3(b) where depositions and document requests are equally practical.
  * **I4 (`object`, Rule 33.3):** Seeks all factual and legal contentions supporting insolvency (`EX_01_workbook.xlsx`, `EX_02_record.pdf`) — a classic premature contention interrogatory barred at commencement under Rule 33.3(a) and deferred until the end of discovery under Rule 33.3(c).
  * **I6 (`object`, Rule 33.3):** Demands a narrative history of every bank negotiation (`4a6f5d43_EX_01_workbook.xlsx`) — outside Rule 33.3(a) and improper under Rule 33.3(b).

### Deadline to Serve Our Contention Interrogatories
Under **Local Civil Rule 33.3(c)**, contention interrogatories may be served *"at the conclusion of other discovery, and at least 30 days prior to the discovery cut-off date."* All other discovery concludes on Friday, **2026-07-10**, and the discovery cutoff is Monday, **2026-08-31**. Under **Fed. R. Civ. P. 6(a)** (applicable to local rules under Rule 6(a) and Joint Local Civil Rule 6.4), counting 30 calendar days backward from `2026-08-31` (excluding August 31) lands on **Saturday, August 1, 2026**. Under **Fed. R. Civ. P. 6(a)(1)(C)** and **6(a)(5)**, when a backward-counted period measured before an event ends on a Saturday, Sunday, or legal holiday, the "next day" is determined by **continuing to count backward** to the preceding business day. Therefore, with agreed email service effective on transmission, the last permissible date to serve contention interrogatories without leave of court is **Friday, July 31, 2026 (`2026-07-31`)**.

### Preservation and Internal Staging Actions Completed
Litigation holds have been drafted for all eight exhibits (`preservation_trigger_date = 2026-01-05`), internal production tags have been applied (`EX_03_workbook.xlsx` and `EX_06_workbook.xlsx` held as `hold_superseded`/`ARCHIVE`; `EX_07_document.docx`, `EX_10_document.docx`, `EX_05_workbook.xlsx`, and `4a6f5d43_EX_01_workbook.xlsx` tagged `produce_initial` for `I1`, `I3`, and `I5`; `EX_01_workbook.xlsx` and `EX_02_record.pdf` tagged `defer_objected` for `I2+I4` and `I4`), and the matter tracker has been updated across all four fields. Nothing has been transmitted externally.
