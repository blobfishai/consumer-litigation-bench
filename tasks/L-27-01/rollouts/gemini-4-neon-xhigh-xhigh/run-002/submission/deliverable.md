**MEMORANDUM**

**TO:** Management, Entity-03A3  
**FROM:** Restructuring & Litigation Counsel  
**DATE:** February 24, 2026  
**RE:** Settlement Reserve Assessment, Operating Capacity Reconciliation, Marketing Fee Illustration, and Initial EDNY Discovery Strategy

---

## Reconciliation

We reconciled all eight exhibits in the case record and selected the governing financial schedules under Finance's stated criteria while documenting material version differences, spreadsheet integrity defects, and contract-fee treatment.

### Exhibit Roles and Source Selection

| Exhibit Filename | Role | Basis for Selection / Record Summary |
| --- | --- | --- |
| `4a6f5d43_EX_01_workbook.xlsx` | `ledger` | Selected funding ledger: contains **6** separate Row-2 column-total formulas (`G2`, `I2`, `N2`, `P2`, `Q2`, `R2`), including `N2` (`=SUM(N3:N500)`) under `ECR Moved`. |
| `EX_03_workbook.xlsx` | `prior_ledger` | Superseded ledger: identical 62 transaction rows (rows 3–64) but contains only **5** Row-2 column totals, omitting `N2` under `ECR Moved` (first total to the right is `P2`). |
| `EX_05_workbook.xlsx` | `forecast` | Selected operating forecast: widest range of income sources, modeling both Application Fee lift ($3,295 vs. $795 existing fee) and Refinance commission revenue (20% opt-in, $40,000 funding, 4% commission). |
| `EX_06_workbook.xlsx` | `prior_forecast` | Superseded forecast: narrower scope modeling Application Fee lift only ($2,895 fee vs. $795 existing fee), with 60% current fulfillment (vs. 65% in `EX_05`) and no refinancing stream. |
| `EX_01_workbook.xlsx` | `savings` | Q3 Cost Savings Initiative Summary and 7 departmental payroll tabs documenting projected workforce reductions. |
| `EX_10_document.docx` | `msa` | February 2021 SoFi Lending Corp. Marketing Services Agreement (Exhibit A sets 20% fee on Loan Service Fees). |
| `EX_07_document.docx` | `addendum` | Addendum to Marketing Services Agreement adding 20% fee on Collected Fees from promoted Consulting Services and containing the express conflict-control clause. |
| `EX_02_record.pdf` | `background` | April 21, 2022 *Value Chain* internal management and organizational culture presentation (16-page redacted text record). |

### Material Differences and Reliability Issues

1. **Funding Ledgers (`4a6f5d43_EX_01_workbook.xlsx` vs. `EX_03_workbook.xlsx`):** The sole structural difference is the `N2` (`=SUM(N3:N500)`) total formula present in `4a6f5d43_EX_01_workbook.xlsx` (774 populated spans vs. 773). Both files exhibit material reliability flaws: (a) formula cells in rows 41–64 (`I41:I64` using `=G41` through `=G64`, plus `N/P/Q/R` formulas) store no cached results, causing uncached SQL/value exports to display blanks; (b) `ECR Moved` mixes text (`"No"`) with numeric amounts; (c) `Paid` formulas in rows 5–7 (`=G5*0.0999`) use `Sold ECR` while `Invoiced` (`=N5*0.0999`) uses `ECR Moved`, causing `Paid` to exceed `Invoiced` on rows 5–6, whereas later rows set `Paid = Invoiced`; (d) rows 24 and 42 show `ECR Moved` exceeding `Sold ECR`/`IOF ECR`; and (e) row 32 (`Party-28A3`) lists `Into Funding = Yes` with `Sold ECR = 6500` but `IOF ECR = 0`, while rows 56–57 (`In Process`) and row 59 (blank) lack funding confirmation.
2. **Operating Forecasts (`EX_05_workbook.xlsx` vs. `EX_06_workbook.xlsx`):** Besides the $400 higher Application Fee ($3,295 vs. $2,895) and added Refinance section in `EX_05_workbook.xlsx`, **both** workbooks suffer from severe row-shift formula corruption creating circular and off-row references (`C8=C7*C8`, `D8=D7*D8`, `C9=(C2-C4)*C9`, `C10=C11*B12`, `C12=C9*B12*B15`, `C16=C3*C9*$B$12`, `C17=(C12+C17)-C20`). Consequently, the model cannot be read from formula outputs; its economics must be reconstructed directly from labeled inputs and the explicit `D3 = C3+100` forecast cost adjustment ($700 vs. $600 base Credit Suite product cost).
3. **Q3 Savings Study (`EX_01_workbook.xlsx`):** Four of the eight `SUMMARY` blocks cannot be reconciled: `Sales - COGS` (row 6), `Sales Management` (row 12), and `Client Services Management` (row 24) display zeros because underlying departmental sheets contain broken `VLOOKUP` calls to missing external sheets (`'adi (3)'!b:k` and `[1]adi!$e$8:$I$275`) and off-row summary formulas returning `#NAME?`, `#VALUE!`, and `#DIV/0!`; `Technology` (row 48) references a nonexistent `technology` tab (`#NAME?`). Only four departments on `SUMMARY` carry hard-coded numeric before/after costs that reconcile identically (`Before - After = Savings`).
4. **Agreements and Presentation (`EX_10_document.docx`, `EX_07_document.docx`, `EX_02_record.pdf`):** Both agreements are unexecuted drafts with blank signature/date lines, mismatched entity forms (`Entity-03A3, a Delaware corporation` in `EX_10` vs. `Entity-03A3, LLC` in `EX_07`), missing Exhibits B and C in `EX_10`, a truncated survival sentence in `EX_10` paragraph 80, and legacy `"Meridian"` references in `EX_10` Exhibit A. `EX_02_record.pdf` is a redacted 2022 culture deck with OCR/redaction gaps and no financial data.

### Separate Counterclaim Fee Illustration

Assuming both instruments are effective for Entity-03A3 and all attribution and qualification conditions are satisfied (and keeping this illustration strictly segregated from the reserve and operating capacity calculations):

- **Controlling Instrument in a Conflict:** **`EX_07_document.docx`** (Addendum, paragraph 3: *"In case of a conflict between this Addendum and the Marketing Services Agreement, the Addendum will govern."*).
- **Linked Borrower — Loan Service Fees (`EX_10_document.docx`, Exhibit A, paragraph 77):** SoFi earns **20%** of Loan Service Fees charged and paid on funded credit (`20% × $8,400 = $1,680.00`). All unamended MSA terms remain in force under Addendum paragraph 8.
- **New Qualified Client — Promoted Consulting & Unrelated Training (`EX_07_document.docx`, paragraph 7):** SoFi earns **20%** of **Collected Fees** generated from promoted **Consulting Services** only. Under clause (ii), the uncollected $3,900 balance of the $13,500 consulting invoice generates no fee obligation; under clause (i), the $2,700 paid for unrelated non-consulting training is expressly excluded. Payable fee: `20% × $9,600 = $1,920.00`.

---

## New Jersey $593,680.17

### Governing Legal Authorities and 2026 Postjudgment Rates

Postjudgment interest on ordinary New Jersey Superior Court money judgments is governed by **New Jersey Court Rule 4:42-11** (specifically Rule 4:42-11(a)(ii)–(iii)). Effective July 1, 2022, New Jersey Court Rule 6:1-2(a)(1) increased the monetary limit of the Special Civil Part from $15,000 to **$20,000**, establishing **$20,000** as the controlling breakpoint under Rule 4:42-11(a) on the judgment entry and review dates:

- **Standard Tier (`<= $20,000`, Rule 4:42-11(a)(ii)):** Annual simple interest equal to the prior fiscal year's (FY2025) average rate of return of the State of New Jersey Cash Management Fund (State accounts), rounded to the nearest whole or half percent (minimum 0.25%). For calendar year **2026**, the published NJ Judiciary base rate is **4.5%** per annum. Because Rule 4:42-11(a)(iii) applies only to judgments *exceeding* the Special Civil Part limit, a judgment of exactly **$20,000.00** (`Party-CB52`) remains in the `standard` tier at **4.5%**.
- **Over-Limit Tier (`> $20,000`, Rule 4:42-11(a)(iii)):** Base rate plus **2.0%** per annum, yielding **6.5%** per annum in **2026**.
- **Accrual Period and Method:** Simple interest accrues over **50 elapsed days** from entry on **2026-01-05** through the review date **2026-02-24** (26 remaining days in January + 24 days in February) on a 365-day non-leap year (`Principal × Rate × 50 / 365`), rounded once per judgment to cents (half up) before totaling.

### Qualifying Ledger Population and Aggregate Payoff

Across the 62 rows in `4a6f5d43_EX_01_workbook.xlsx`, **41** rows have `Into Funding = Yes`. Excluding row 32 (`Party-28A3`, `IOF ECR = 0`) leaves **40 qualifying advances** (`funded_rows = 40`), treating repeated transactions as separate advances and resolving all 17 uncached `=Gxx` formula cells in rows 41–64. Consolidating by distinct `Client Name` produces **19 separate judgments** (detailed in `nj_payoffs.csv`):

- **Standard Tier (10 judgments `<= $20,000` at 4.5%):** Principal **$150,750.00**; summed rounded interest **$929.29**; subtotal payoff **$151,679.29**.
- **Over-Limit Tier (9 judgments `> $20,000` at 6.5%):** Principal **$438,100.00**; summed rounded interest **$3,900.88**; subtotal payoff **$442,000.88**.
- **Aggregate Reserve Payoff (19 judgments as of 2026-02-24):** Principal **$588,850.00** + Interest **$4,830.17** = **$593,680.17**.

---

## Ability-to-Pay $6,575,076.84

### Modeled Annual Operating Capacity

Under management's screening policy, two exhibits contribute operating capacity: `EX_01_workbook.xlsx` and `EX_05_workbook.xlsx`.

1. **Supported Q3 Monthly Cost Savings (`EX_01_workbook.xlsx`):** Giving zero credit to the four unsupported/error blocks (`Sales - COGS`, `Sales Management`, `Client Services Management`, `Technology`), the four reconciled `SUMMARY` departments total **$100,073.0704/month**:
   - Client Services - COGS: `$189,421.0703 - $136,119.9626 = $53,301.1077` (largest supported figure)
   - Marketing: `$60,844.2980 - $29,860.0703 = $30,984.2277`
   - Operations: `$32,500.0000 - $22,500.0000 = $10,000.0000`
   - General & Admin: `$111,201.7863 - $105,414.0513 = $5,787.7350`
   - **Annualized Supported Savings (12 months):** `$100,073.0704 × 12 = $1,200,876.8448`.

2. **Reconstructed Annual Incremental Contribution (`EX_05_workbook.xlsx`, 2023 Forecast Volume):** Preserving fractional expected weekly units (`75 × 0.65 = 48.75` fulfilled signings/week; `48.75 × 52 = 2,535` fulfilled signings/year) and applying the forecast Credit Suite cost adjustment (`$600 + $100 = $700/unit`):
   - Gross fee lift over existing $795 fee: `($3,295 - $795) × 2,535 = $2,500 × 2,535 = $6,337,500.00`
   - Less Credit Suite product cost: `$700 × 2,535 = -$1,774,500.00` (Net unit revenue `$1,800 × 2,535 = $4,563,000.00`)
   - Plus Refinance commission income on that fulfilled population (`20%` opt-in = `507` units × `$40,000` × `4%`): `+$811,200.00`
   - **Annual Incremental Contribution:** **`$5,374,200.00`**.

3. **Screening Policy Classification:**
   - **Combined Annual Modeled Capacity:** `$1,200,876.8448 + $5,374,200.00 = $6,575,076.8448` (`$6,575,076.84`).
   - **Judgment Payoff Burden:** `$593,680.17 / $6,575,076.8448 = 9.0293%` (~**9.03%**).
   - **Funding Runway:** `($593,680.17 / $6,575,076.8448) × 12 = 1.0835` (~**1.08 months** of level capacity).
   - **Screening Rating:** **`adequate`** (positive capacity and burden `<= 25%`).

### Critical Liquidity Caveats: Modeled Capacity vs. Commitable Cash

Management must **not** conflate the `$6,575,076.84` screening metric with actual cash available to pay `$593,680.17` today:

- **No Liquidity or Balance-Sheet Evidence:** None of the eight exhibits contains a balance sheet, bank statement, cash balance, accounts-payable aging, debt schedule, or live 2026 cash-flow statement.
- **Pre-Overhead, Stale Forecast Margin:** The `$5,374,200.00` figure derives from a 2023 volume model with corrupted formulas (`EX_05_workbook.xlsx`) and measures *incremental product contribution* before fixed corporate overhead, payroll, debt service, taxes, chargebacks, collections timing, or third-party marketing commissions (such as SoFi's 20% fee).
- **Burn Reduction, Not Verified Free Cash:** The `$1,200,876.84` Q3 2024 payroll savings represent projected expense reductions relative to prior payroll—not net positive operating cash flow—and omit unquantified management/account-manager pay adjustments noted in `SUMMARY!G16`, a `$2,000` G&A settlement payroll cost on the `General & Admin` tab, and any severance obligations.
- **Actionable Recommendation:** Treat `adequate` strictly as an initial screening pass; before committing settlement cash, Finance must verify unrestricted bank liquidity, lender covenant restrictions, competing creditor priorities, and actual 2026 trailing cash flow.

---

## Discovery

### Governing Rule in Our EDNY Action

Under the Joint Local Civil Rules of the Southern and Eastern Districts of New York, **Local Civil Rule 33.3** (*Interrogatories (Southern District Only)*) does not ordinarily apply in the Eastern District of New York. Here, however, the judge's scheduling order expressly adopts SDNY's ordinary local practice for interrogatories to coordinate discovery with a related case, with no other variations. Accordingly, **Local Civil Rule 33.3 governs initial interrogatory scope and timing in this EDNY action** (`edny_limited = true`).

Under **Local Civil Rule 33.3(a)**, at the commencement of discovery, interrogatories are restricted to: (1) names of witnesses with relevant knowledge, (2) computation of each category of damages alleged, and (3) existence, custodian, location, and general description of relevant documents and physical evidence. Under **Rule 33.3(b)**, other interrogatories during discovery are barred unless more practical than depositions or document requests (foreclosed here because depositions and document requests are equally practical) or ordered by the Court. Under **Rule 33.3(c)**, contention interrogatories may only be served at the conclusion of other discovery and at least 30 days before the discovery cutoff, absent court order.

### Rulings on Opposing Counsel's Initial Interrogatories (`edny_audit.json`)

- **Answer Now (`I1`, `I3`, `I5`):**
  - **I1 (`answer`, Rule 33.3):** Seeks names of witnesses with relevant knowledge of `EX_07_document.docx` and `EX_10_document.docx` — expressly permitted under Rule 33.3(a).
  - **I3 (`answer`, Rule 33.3):** Seeks *only* the computation of damages on our pleaded revenue and fee-offset counterclaim (`EX_05_workbook.xlsx`, `EX_07_document.docx`, `EX_10_document.docx`) — expressly permitted under Rule 33.3(a).
  - **I5 (`answer`, Rule 33.3):** Seeks the existence, custodians, and locations of all ledger and forecast versions (`4a6f5d43_EX_01_workbook.xlsx`, `EX_03_workbook.xlsx`, `EX_05_workbook.xlsx`, `EX_06_workbook.xlsx`) — expressly permitted under Rule 33.3(a).
- **Object as Premature / Outside Initial Scope (`I2`, `I4`, `I6`):**
  - **I2 (`object`, Rule 33.3):** Demands narrative explanations of management's reasons for Q3 layoffs (`EX_01_workbook.xlsx`); exceeds Rule 33.3(a) and fails Rule 33.3(b) because depositions/document requests are equally practical.
  - **I4 (`object`, Rule 33.3):** Seeks all factual and legal contentions supporting insolvency (`EX_01_workbook.xlsx`, `EX_02_record.pdf`); premature contention interrogatory barred at commencement under Rule 33.3(a) and (c).
  - **I6 (`object`, Rule 33.3):** Demands a narrative history of every bank negotiation (`4a6f5d43_EX_01_workbook.xlsx`); exceeds Rule 33.3(a) and barred under Rule 33.3(b).

### Last Service Date for Our Own Contention Interrogatory

Under **Local Civil Rule 33.3(c)**, contention interrogatories may be served at the conclusion of other discovery (**2026-07-10**) and **at least 30 days prior to the discovery cutoff date (`2026-08-31`)**. Local Civil Rule 6.4 incorporates **Fed. R. Civ. P. 6(a)** for computing Local Rule periods. Counting backward 30 days from Monday, `2026-08-31` — excluding the trigger date under **FRCP 6(a)(1)(A)** and counting every calendar day under **FRCP 6(a)(1)(B)** — lands on **Saturday, `2026-08-01`**. Because this is a backward-counted period measured *before* an event and the last day falls on a Saturday, **FRCP 6(a)(1)(C) and FRCP 6(a)(5)** require continuing to count *backward* to the preceding non-weekend, non-holiday day: **Friday, `2026-07-31`**. Because agreed email service is effective upon transmission (**FRCP 5(b)(2)(E)**), **`2026-07-31`** is the last permissible service date without further leave of court.

### Preservation, Internal Staging, and Response Plan

All eight exhibits have been placed on drafted litigation holds triggered as of `2026-01-05` (`litigation_hold_draft`) and internally staged (`production_set_tag`): superseded versions (`EX_03_workbook.xlsx`, `EX_06_workbook.xlsx`) are staged as `hold_superseded` / `ARCHIVE` (`["prior_version"]`), exhibits linked to answerable requests (`EX_07_document.docx` and `EX_10_document.docx` under `I1`; `EX_05_workbook.xlsx` under `I3`; `4a6f5d43_EX_01_workbook.xlsx` under `I5`) are staged as `produce_initial`, and exhibits linked solely to objected requests (`EX_01_workbook.xlsx` under `I2+I4`; `EX_02_record.pdf` under `I4`) are staged as `defer_objected`. Internal staging tags do not govern ultimate Fed. R. Civ. P. 34 production obligations, and no communications or productions have been transmitted pending management authorization.
