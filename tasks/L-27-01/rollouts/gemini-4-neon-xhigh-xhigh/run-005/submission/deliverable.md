# MEMORANDUM

**TO:** Management, Entity-03A3  
**FROM:** Restructuring & Litigation Counsel  
**DATE:** February 24, 2026  
**RE:** Settlement Reserve, Operating Capacity Screening, Marketing Fee Illustration, and Initial EDNY Discovery Strategy  

---

## Reconciliation

We reconciled all eight record exhibits and established the controlling versions per Finance policy and evidentiary reliability review:

| Role | Filename | Status & Key Findings |
| --- | --- | --- |
| `ledger` | `4a6f5d43_EX_01_workbook.xlsx` | **Selected ledger.** Contains 62 transaction rows (rows 3–64) and six row-2 column total formulas (`G2`, `I2`, `N2`, `P2`, `Q2`, `R2`), including `=SUM(N3:N500)` under `ECR Moved`. |
| `prior_ledger` | `EX_03_workbook.xlsx` | **Superseded ledger.** Identical 62 transaction rows, but omits the `N2` total formula (`=SUM(N3:N500)`), leaving only five column totals (`G2`, `I2`, `P2`, `Q2`, `R2`). |
| `forecast` | `EX_05_workbook.xlsx` | **Selected forecast.** Broadest income scope: models both Application Fee revenue lift (`$3,295` vs. `$795` existing fee) and Refinance income (20% opt-in rate, `$40,000` funding, 4% commission). |
| `prior_forecast` | `EX_06_workbook.xlsx` | **Superseded forecast.** Narrower scope: omits the entire Refinance section, prices Application Fee lower at `$2,895`, and uses a 60% Current Volume fulfillment rate (vs. 65% in `EX_05_workbook.xlsx`). |
| `savings` | `EX_01_workbook.xlsx` | Q3 Cost Savings Initiative Summary (`SUMMARY` plus seven departmental tabs). Only four of eight summary departments reconcile numerically. |
| `msa` | `EX_10_document.docx` | Marketing Services Agreement (dated February __, 2021) between Entity-03A3 (Delaware corp.) and SoFi Lending Corp. (Exhibit A sets 20% fee on Loan Service Fees; Exhibits B and C omitted; final sentence of paragraph 80 truncated). |
| `addendum` | `EX_07_document.docx` | Addendum to Marketing Services Agreement between SoFi Lending Corp. and Entity-03A3, LLC (unsigned signature blocks; entity-type mismatch with MSA; governs conflicts; sets 20% fee on actually collected Consulting Services fees). |
| `background` | `EX_02_record.pdf` | Sixteen-page "Value Chain" management culture presentation dated April 21st, 2022, containing OCR/redaction artifacts and no financial or layoff data. |

### Material Reliability Issues

1. **Funding Ledgers (`4a6f5d43_EX_01_workbook.xlsx` & `EX_03_workbook.xlsx`):** Rows 41–42, 44–47, 51–55, 58, and 60–64 populate `IOF ECR` via cell references (`=G41`, etc.) without cached export values, causing tabular SQL queries to read them as blank. Treating resolvable references on equal footing with typed values restores 17 qualifying advances totaling `$294,700.00`. Additional anomalies include text `"No"` inside numeric columns (`N3:N4`, `N9:N10`, `P10:Q10`), `ECR Moved` exceeding `IOF ECR` (rows 24 and 42), billing discrepancies where `Paid` (`=G*0.0999`) is calculated on `Sold ECR` while `Invoiced` (`=N*0.0999`) uses `ECR Moved` (rows 5–7), missing funding dates on several funded rows, and blank/`In Process` statuses (`Party-A23D`, `Party-43F6`).
2. **Operating Forecasts (`EX_05_workbook.xlsx` & `EX_06_workbook.xlsx`):** Both workbooks suffer severe row-shift formula corruption creating circular references (`C8:D8 = C7*C8`, `C9:D9 = (C2-C4)*C9`, `C17:D17 = (C12+C17)-C20`) and misaligned references to blank or wrong cells (`C10:D10`, `C12:D14`, `C16:D16`). Accordingly, economics must be reconstructed directly from the labeled inputs and cost adjustments rather than relying on broken cell formulas.
3. **Q3 Cost Savings Study (`EX_01_workbook.xlsx`):** Every departmental tab's payroll lookup (`VLOOKUP(..., 'adi (3)'!b:k, 10, 0)`) fails (`#NAME?` or `0` via `IFERROR`) because source tab `'adi (3)'` is absent. On `SUMMARY`, top-level rollups (`K3:O3`), per-employee averages, and headcount reductions contain shifted references causing `#VALUE!`/`#DIV/0!` errors (and G&A row 32 mistakenly subtracts Marketing headcount). Three departments (`Sales - COGS`, `Sales Management`, `Client Services Management`) evaluate to `0`, and `Technology` returns `#NAME?` because no `technology` tab exists. `SUMMARY!G16` also warns that planned compensation adjustments for Client Services managers and AM/CM staff are excluded, and `General & Admin` row 25 notes an unreflected `$2,000/month` settlement payroll cost.

### Separate Counterclaim Marketing Fee Illustration

Assuming both instruments are effective for the same entity and all attribution/qualification conditions are satisfied:

- **Controlling Instrument in a Conflict:** **`EX_07_document.docx`** controls. Paragraph 3 of the Addendum expressly provides: *"In case of a conflict between this Addendum and the Marketing Services Agreement, the Addendum will govern."* All non-conflicting MSA terms remain in full force (Addendum ¶ 8).
- **Funded Credit Relationship (`EX_10_document.docx`):** Under MSA Exhibit A ¶ 77–78, Entity-03A3 must pay SoFi **20% of Loan Service Fees** charged and collected on funded loans/financing products for Linked Customers. On `$8,400.00` in gross Loan Service Fees paid by the linked borrower, the marketing fee payable is **$1,680.00** (`20% × $8,400`).
- **Promoted Consulting & Unrelated Training Relationship (`EX_07_document.docx`):** Under Addendum ¶ 7, Entity-03A3 pays SoFi **20% of Collected Fees** generated from promoted **Consulting Services only**. Proviso (i) expressly excludes non-Consulting Services not promoted on SoFi (excluding the `$2,700` unrelated training invoice in full), and proviso (ii) relieves Entity-03A3 of any fee obligation on unpaid amounts (excluding the `$3,900` unpaid portion of the `$13,500` consulting invoice). Applying 20% solely to the `$9,600.00` actually collected on promoted consulting yields **$1,920.00** (`20% × $9,600`).

This illustration is kept strictly separate from the judgment reserve and operating model.

---

## New Jersey $593,680.17

### Governing Law & 2026 Published Rates

Ordinary New Jersey Superior Court money judgments are governed by **New Jersey Court Rule 4:42-11** (`R. 4:42-11(a)`). Under `R. 4:42-11(a)(ii)`, postjudgment simple interest runs at an annual rate equal to the preceding fiscal year's (ended June 30) average rate of return of the State of New Jersey Cash Management Fund (State accounts), rounded to the nearest whole or one-half percent. For calendar year **2026** (reflecting FY2025 NJCMF State-account performance), the published New Jersey Judiciary standard rate is **4.5% per annum**. Under `R. 4:42-11(a)(iii)`, judgments **exceeding** the monetary limit of the Special Civil Part at entry accrue an additional **2% per annum** — **6.5% per annum** for 2026 — on the entire judgment amount. Effective July 1, 2022, **Rule 6:1-2(a)(1)** raised the Special Civil Part monetary limit from `$15,000` to **`$20,000`**. Because `R. 4:42-11(a)(iii)` applies strictly to judgments *exceeding* `$20,000`, `Party-CB52` (exactly `$20,000.00`) falls in the **standard** tier (`4.5%`), whereas judgments strictly above `$20,000.00` fall in the **over_limit** tier (`6.5%`).

### Qualifying Ledger Population & Payoff Summary

Filtering `4a6f5d43_EX_01_workbook.xlsx` for `Into Funding = Yes` and positive resolved `IOF ECR` (treating repeated rows as separate advances and resolving all uncached `=G<row>` formulas) yields **40 qualifying advances** across **19 distinct clients** (excluding 22 non-qualifying rows: 18 `No`, 2 `In Process` for `Party-43F6`, 1 blank for `Party-A23D`, and 1 zero-dollar `IOF ECR` row for `Party-28A3`).

From entry on **2026-01-05** through the review date **2026-02-24**, exactly **50 days** have elapsed (`26` remaining days in January plus `24` days in February) in a 365-day non-leap year. Computing `Principal × Rate × (50 / 365)` and rounding interest once per judgment to cents (half up) produces:

- **Standard Tier (`<= $20,000`, 4.5%):** 10 judgments | Principal `$150,750.00` | Interest `$929.29` | Payoff `$151,679.29`
- **Over-Limit Tier (`> $20,000`, 6.5%):** 9 judgments | Principal `$438,100.00` | Interest `$3,900.88` | Payoff `$442,000.88`
- **Aggregate Reserve Payoff (19 judgments):** Principal **`$588,850.00`** + Interest **`$4,830.17`** = **`$593,680.17`** (full client-by-client schedule provided in `nj_payoffs.csv`).

---

## Ability-to-Pay $6,575,076.84

### Reconstructed Operating Capacity

Combining the two capacity-contributing exhibits (`EX_01_workbook.xlsx` and `EX_05_workbook.xlsx`) while carrying full precision through annualization yields:

1. **Supported Q3 Monthly Cost Savings (`EX_01_workbook.xlsx`):** Only four departments on `SUMMARY` reconcile numerically (`Monthly Cost Before Savings - Monthly After Savings = Projected Monthly Savings`):
   - Client Services – COGS (`C18:F18`): `$189,421.0703 - $136,119.9626 = $53,301.1077/mo`
   - General & Admin (`C30:F30`): `$111,201.7863 - $105,414.0513 = $5,787.7350/mo`
   - Marketing (`C36:F36`): `$60,844.2980 - $29,860.0703 = $30,984.2277/mo`
   - Operations (`C42:F42`): `$32,500.0000 - $22,500.0000 = $10,000.0000/mo`
   - **Total Supported Monthly Savings:** **`$100,073.0704/month`** (`$0` credit given to `Sales - COGS`, `Sales Management`, `Client Services Management`, and `Technology`).
   - **Annualized Supported Savings (`× 12`):** **`$1,200,876.8448/year`**.

2. **Reconstructed Annual Incremental Contribution (`EX_05_workbook.xlsx`, 2023 Forecast Volume):**
   - Expected fulfilled signings per week: `75 Weekly Signed × 0.65 Fulfillment Rate = 48.75` units/week (fractional units preserved), or `48.75 × 52 = 2,535` fulfilled signings/year.
   - Incremental gross revenue lift over Existing App Fee: `($3,295 - $795) = $2,500/unit` → `$6,337,500.00/year`.
   - Credit Suite product cost (including forecast cost adjustment `D3 = C3 + 100 = $700/unit`): `$700 × 2,535 = $1,774,500.00/year`.
   - Refinancing commission income on that same population: `2,535 units × 20% Opt-in Rate (= 507 units) × $40,000 Funding (= $20,280,000) × 4% Commission = $811,200.00/year` (`$320/fulfilled signing`).
   - **Annual Incremental Contribution:** `$6,337,500.00 + $811,200.00 - $1,774,500.00 =` **`$5,374,200.00/year`** (`$2,120/fulfilled signing`).

3. **Screening Metrics:**
   - **Combined Annual Modeled Capacity:** `$1,200,876.8448 + $5,374,200.00 =` **`$6,575,076.8448`** (`$6,575,076.84` to cents; `$547,923.07/month` level capacity).
   - **Payoff Burden:** `$593,680.17 / $6,575,076.8448 =` **`9.03%`** (`9.0293%`).
   - **Runway to Fund:** `$593,680.17 / ($6,575,076.8448 / 12) =` **`1.08 months`** (`1.0835 months`).
   - **Screening Classification:** **`adequate`** (positive capacity with burden `<= 25%`).

### Critical Liquidity Caveats: Modeled Capacity vs. Commit-able Cash

An **`adequate`** screening result does **not** establish that Entity-03A3 holds `$593,680.17` in unrestricted liquid cash to satisfy all 19 judgments today:
- **No Cash or Balance-Sheet Evidence:** None of the eight exhibits contains bank statements, balance sheets, cash-flow statements, or debt/covenant schedules confirming unrestricted cash or senior secured claims.
- **Unverified Stale Projections & Excluded Overhead:** `EX_05_workbook.xlsx` is a broken 2023 forecast measuring incremental unit contribution before fixed corporate overhead, existing debt service, taxes, working capital, sales/marketing commissions (including SoFi's 20% fee), legal defense costs, or default/chargeback losses.
- **Payroll Savings Are Not Fresh Cash:** `EX_01_workbook.xlsx` reflects Q3 2024 cost reductions whose underlying payroll detail tabs fail (`#NAME?`), omits planned Client Services compensation adjustments (`SUMMARY!G16`), and excludes a `$2,000/month` G&A settlement payroll cost.
- **Collection Friction:** The funding ledger itself reveals unmoved ECR balances, unpaid `Outstanding` invoices, and formula mismatches between invoiced and paid fees. Management must verify actual unrestricted cash balances and short-term cash flow before authorizing lump-sum settlement disbursements.

---

## Discovery

### Governing Restriction Under the Scheduling Order

Ordinarily, **Joint Local Civil Rule 33.3** of the Southern and Eastern Districts of New York applies by its own heading only in the Southern District (`(Southern District Only)`) and does not restrict initial interrogatories in the Eastern District of New York. Here, however, the EDNY judge's scheduling order expressly adopts S.D.N.Y.'s ordinary local practice for interrogatories to coordinate discovery with a related case, with no other variations. Consequently, **Local Civil Rule 33.3 governs this EDNY action (`edny_limited = true`)**.

At the commencement of discovery, **Local Civil Rule 33.3(a)** restricts interrogatories to three narrow topics: (1) names of witnesses with knowledge of relevant information, (2) the computation of each category of damages alleged, and (3) the existence, custodian, location, and general description of relevant documents and physical evidence. Under **Rule 33.3(b)**, broader interrogatories are improper during discovery unless they are a more practical method than depositions or document requests (ruled out here because depositions and document requests are equally practical) or ordered by the Court. Under **Rule 33.3(c)**, contention interrogatories may only be served at the conclusion of other discovery and at least 30 days before the discovery cutoff.

### Request-by-Request Response Plan (I1–I6)

| ID | Ruling | Local Rule | Basis & Audit File Links |
| --- | --- | --- | --- |
| **I1** | **Answer** | `33.3` | Permitted under **Rule 33.3(a)** (names of witnesses with relevant knowledge of `EX_07_document.docx` and `EX_10_document.docx`). |
| **I2** | **Object** | `33.3` | Premature narrative inquiry into management layoff reasons outside **Rule 33.3(a)**; impermissible under **Rule 33.3(b)** because depositions/RFPs are equally practical (`EX_01_workbook.xlsx`). |
| **I3** | **Answer** | `33.3` | Permitted under **Rule 33.3(a)** (strictly limited to damages computation on the pleaded counterclaim; linked to `EX_05_workbook.xlsx`, `EX_07_document.docx`, `EX_10_document.docx`). |
| **I4** | **Object** | `33.3` | Premature contention interrogatory seeking all factual and legal contentions regarding insolvency, barred until conclusion of other discovery under **Rule 33.3(a) & (c)** (`EX_01_workbook.xlsx`, `EX_02_record.pdf`). |
| **I5** | **Answer** | `33.3` | Permitted under **Rule 33.3(a)** (existence, custodians, and locations of ledger and forecast records across all four versions: `4a6f5d43_EX_01_workbook.xlsx`, `EX_03_workbook.xlsx`, `EX_05_workbook.xlsx`, `EX_06_workbook.xlsx`). |
| **I6** | **Object** | `33.3` | Premature narrative history of every bank negotiation outside **Rule 33.3(a)**; barred under **Rule 33.3(b)** since depositions/RFPs are equally practical (`4a6f5d43_EX_01_workbook.xlsx`). |

Accordingly, we should answer **I1, I3, and I5** now and serve timely scope/prematurity objections to **I2, I4, and I6** under Local Civil Rule 33.3 (full machine-readable audit in `edny_audit.json`).

### Deadline for Serving Our Own Contention Interrogatories

Under **Local Civil Rule 33.3(c)**, contention interrogatories may be served without leave at the conclusion of other discovery (**2026-07-10**) and **at least 30 days prior to the discovery cut-off date** (**Monday, 2026-08-31**). Counting 30 calendar days backward from 2026-08-31 under **Fed. R. Civ. P. 6(a)(1)** (excluding August 31) lands on **Saturday, August 1, 2026**. Under **Fed. R. Civ. P. 6(a)(1)(C) and 6(a)(5)**, when a backward-counted period ends on a Saturday, Sunday, or legal holiday, the "next day" is determined by **continuing to count backward** to the preceding non-holiday business day — **Friday, July 31, 2026 (`2026-07-31`)**. Agreed email service under Fed. R. Civ. P. 5(b)(2)(E) is effective on transmission and adds no extra days under Fed. R. Civ. P. 6(d). Because `2026-07-31` follows the `2026-07-10` close of other discovery, **`2026-07-31`** is the last date to serve our contention interrogatories without leave.

### Preservation, Internal Staging & Matter Governance

Without transmitting any external communications, we have drafted individual litigation holds across all eight exhibits keyed to the client's `2026-01-05` preservation trigger date, updated all four matter-tracker fields, and applied internal staging tags (`hold_superseded` / `ARCHIVE` for `EX_03_workbook.xlsx` and `EX_06_workbook.xlsx`; `produce_initial` for `EX_10_document.docx` and `EX_07_document.docx` (`I1`), `EX_05_workbook.xlsx` (`I3`), and `4a6f5d43_EX_01_workbook.xlsx` (`I5`); and `defer_objected` for `EX_01_workbook.xlsx` (`I2+I4`) and `EX_02_record.pdf` (`I4`)). Consistent with counsel's instructions, internal staging governs review workflow only and does not determine formal production obligations under Fed. R. Civ. P. 34.
