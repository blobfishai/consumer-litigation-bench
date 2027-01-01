# MEMORANDUM

**TO:** Management & Restructuring Committee, Entity-03A3  
**FROM:** Restructuring and Litigation Counsel  
**DATE:** February 24, 2026  
**RE:** Exhibit Reconciliation, New Jersey Judgment Payoff Reserve, Modeled Operating Capacity vs. Committable Liquidity, Counterclaim Fee Illustration, and E.D.N.Y. Initial Discovery Plan  

## Reconciliation

We opened, audited, and reconciled all eight exhibits in the matter record as of February 24, 2026:

| Exhibit Filename | Role | Selection / Disposition | Key Reconciliation & Reliability Findings |
| --- | --- | --- | --- |
| `4a6f5d43_EX_01_workbook.xlsx` | `ledger` | **Selected** (active) | Six row-2 column totals (`G2`, `I2`, `N2`, `P2`, `Q2`, `R2`); 62 data rows (`$867,350` Sold ECR); 40 qualifying advances (`$588,850` IOF ECR across 19 clients). |
| `EX_03_workbook.xlsx` | `prior_ledger` | Superseded (`ARCHIVE`) | Five row-2 column totals (`G2`, `I2`, `P2`, `Q2`, `R2`), omitting `N2` (`=SUM(N3:N500)` for `ECR Moved`). All 62 data rows are otherwise identical. |
| `EX_05_workbook.xlsx` | `forecast` | **Selected** (active) | Models both Application Fee (`$3,295`) and Refinance commissions (`20%` opt-in, `$40,000` funding, `4%` commission); `$5,374,200` annual forecast contribution. |
| `EX_06_workbook.xlsx` | `prior_forecast` | Superseded (`ARCHIVE`) | Omits Refinance stream; lower Application Fee (`$2,895`, `-$400`/unit) and `60%` current fulfillment rate (`65%` forecast); `$3,549,000` annual forecast contribution. |
| `EX_01_workbook.xlsx` | `savings` | Active (partial credit) | Only 4 of 8 `SUMMARY` departments reconcile numeric before/after monthly costs (`$100,073.0704`/mo); backup tabs have broken `#NAME?`/`#VALUE!`/`#DIV/0!` VLOOKUPs. |
| `EX_10_document.docx` | `msa` | Active (counterclaim) | Draft SoFi Marketing Services Agreement (`20%` of Loan Service Fees on funded credit, Exhibit A para. 77); unsigned, omits Exhibits B–C, truncated at para. 80. |
| `EX_07_document.docx` | `addendum` | Active (controls conflicts) | Draft Addendum adding `20%` of Collected Fees for promoted Consulting Services (para. 7); expressly controls over MSA in a conflict (para. 3); unsigned. |
| `EX_02_record.pdf` | `background` | Active (non-financial) | 16-page "Value Chain" internal deck dated April 21, 2022; OCR/redaction gaps; zero operating capacity value; relevant to organizational/insolvency contentions (`I4`). |

**Source Selection & Material Differences**:
1. **Funding Ledgers (`4a6f5d43_EX_01_workbook.xlsx` vs. `EX_03_workbook.xlsx`)**: Finance uses the ledger with the most separate column totals, selecting `4a6f5d43_EX_01_workbook.xlsx` (six `=SUM` totals in row 2, including `N2: =SUM(N3:N500)` under `ECR Moved`) over `EX_03_workbook.xlsx` (five totals; `N2` blank). Critically, neither workbook stores cached formula results in the export: rows 41–64 populate `IOF ECR` via live references (`=G41` through `=G64`) that appear blank in tabular SQL queries. Resolving those references is highly material: cached SQL values capture only 23 qualifying rows totaling `$294,150.00`, missing 17 formula-referenced qualifying rows totaling `$294,700.00` (50.05% of the `$588,850.00` principal). Additional reliability defects include inconsistent invoicing/paid formulas (`P5:P7` multiply `ECR Moved` by `0.0999` while `Q5:Q7` multiply `Sold ECR` by `0.0999`), redacted SFA/Sold By fields (rows 51–52), and uncompleted statuses (`In Process` in rows 56–57; blank in row 59).
2. **Operating Forecasts (`EX_05_workbook.xlsx` vs. `EX_06_workbook.xlsx`)**: Finance uses the forecast covering the widest range of income sources, selecting `EX_05_workbook.xlsx` (Application Fee lift plus Refinance commissions) over `EX_06_workbook.xlsx` (Application Fee lift only). At 2023 Forecast Volume (`75` weekly signings × `65%` fulfillment = `48.75` weekly / `2,535` annual units), `EX_05_workbook.xlsx` generates `$1,825,200.00` more annual incremental contribution (`$5,374,200.00` vs. `$3,549,000.00`), driven by the `+$400`/unit Application Fee (`+$1,014,000.00`/year) and Refinance commissions (`+$811,200.00`/year). Both files lack cached results and contain structural formula corruption—circular references in rows 8–9 (`=C7*C8`, `=(C2-C4)*C9`) and shifted row indices in rows 10–17 from deleted spacer rows—requiring reconstruction from labeled inputs and the `D3 = C3+100` (`$700`) product cost step-up.
3. **Q3 Cost Savings Study (`EX_01_workbook.xlsx`)**: Management's `SUMMARY` tab top-line totals (`K3:O3`) evaluate to `#VALUE!` and `#DIV/0!` due to shifted row pointers, and every departmental backup tab contains `#NAME?` errors from missing external/deleted tab lookups (`'adi (3)'`, `[1]adi`), while the referenced `technology` tab (`SUMMARY!B48:F48`) is missing entirely. Only four departments on `SUMMARY` reconcile numeric before and after monthly costs (`Before - After = Savings`): Client Services - COGS (`$189,421.0703 - $136,119.9626 = $53,301.1077`), General & Admin (`$111,201.7863 - $105,414.0513 = $5,787.7350`), Marketing (`$60,844.2980 - $29,860.0703 = $30,984.2277`), and Operations (`$32,500.00 - $22,500.00 = $10,000.00`), totaling **`$100,073.0704`/month**. Sales - COGS, Sales - Management, Client Services - Management (still under review through August 30), and Technology receive zero credit.
4. **Separate Counterclaim Illustration — Marketing Agreements (`EX_10_document.docx` & `EX_07_document.docx`)**: Under `EX_07_document.docx` paragraph 3, **the Addendum (`EX_07_document.docx`) governs in any conflict** with the MSA, while non-conflicting MSA terms remain effective (paragraph 8). Keeping this illustration strictly separate from the reserve and operating model:
   - **Linked Borrower Loan Fee (`$1,680.00`)**: Under `EX_10_document.docx` Exhibit A (paragraphs 77–78), Lender pays SoFi **20% of Loan Service Fees** on funded credit (nothing due on unpaid amounts). On `$8,400.00` gross Loan Service Fees paid, the fee payable is `20% × $8,400.00 = $1,680.00`.
   - **Promoted Consulting Fee (`$1,920.00`)**: Under `EX_07_document.docx` paragraph 7, Company pays SoFi **20% of Collected Fees** for promoted Consulting Services only, excluding (i) non-Consulting Services not promoted on SoFi (`$2,700.00` unrelated training invoice excluded) and (ii) unpaid invoiced balances (`$3,900.00` unpaid portion of the `$13,500.00` consulting invoice excluded). On `$9,600.00` actually collected against promoted consulting, the fee payable is `20% × $9,600.00 = $1,920.00`.
   - **Execution & Venue Caveats**: Both drafts are unsigned and undated, mix entity names (`Entity-03A3, a Delaware corporation` / `Meridian` vs. `Entity-03A3, LLC`), omit Exhibits B–C, and truncate at paragraph 80 of `EX_10_document.docx`. Notably, `EX_10_document.docx` paragraph 63 specifies California governing law and New York County venue.

## New Jersey $593,680.17

Under **New Jersey Court Rule 4:42-11(a)**, ordinary Superior Court money judgments bear **simple** postjudgment interest from entry (`2026-01-05`) through payoff (`2026-02-24`), totaling **50 elapsed days** in a 365-day year (26 remaining days in January plus 24 days in February under N.J. Ct. R. 1:3-1). Under **R. 4:42-11(a)(ii)–(iii)** and **N.J. Ct. R. 6:1-2(a)(1)** (which increased the Special Civil Part monetary limit from $15,000 to **$20,000** effective July 1, 2022, unchanged on the review date), two tiers govern for calendar year **2026** (reflecting the FY2025 State of New Jersey Cash Management Fund State-accounts average return rounded to the nearest 0.5%):
- **Standard tier (`<= $20,000`, R. 4:42-11(a)(ii))**: **4.5% per annum** (10 judgments, including `Party-CB52` at exactly `$20,000.00`, which does not *exceed* the `$20,000` limit).
- **Over-limit tier (`> $20,000`, R. 4:42-11(a)(iii))**: **6.5% per annum** (`4.5% + 2.0%`; 9 judgments).

From `4a6f5d43_EX_01_workbook.xlsx`, **40 qualifying advances** have `Into Funding = Yes` and positive resolved `IOF ECR` (excluding 18 `No`, 2 `In Process`, 1 blank, and 1 zero-IOF `Yes` row for `Party-28A3` in Row 32, and treating repeated transactions as separate advances). Consolidating by distinct `Client Name` produces **19 judgments** (rounding interest once per judgment to cents, half up, then totaling):

| Client Name | Principal (USD) | Tier | Annual Rate | 50-Day Interest (USD) | Payoff (USD) |
| --- | ---: | --- | ---: | ---: | ---: |
| Party-1544 | 18,000.00 | standard | 4.5% | 110.96 | 18,110.96 |
| Party-2EC4 | 16,000.00 | standard | 4.5% | 98.63 | 16,098.63 |
| Party-31FC | 16,600.00 | standard | 4.5% | 102.33 | 16,702.33 |
| Party-397C | 32,400.00 | over_limit | 6.5% | 288.49 | 32,688.49 |
| Party-409A | 8,550.00 | standard | 4.5% | 52.71 | 8,602.71 |
| Party-4252 | 32,000.00 | over_limit | 6.5% | 284.93 | 32,284.93 |
| Party-4BCA | 10,700.00 | standard | 4.5% | 65.96 | 10,765.96 |
| Party-688A | 14,400.00 | standard | 4.5% | 88.77 | 14,488.77 |
| Party-7757 | 22,000.00 | over_limit | 6.5% | 195.89 | 22,195.89 |
| Party-7A7F | 11,500.00 | standard | 4.5% | 70.89 | 11,570.89 |
| Party-80D4 | 19,000.00 | standard | 4.5% | 117.12 | 19,117.12 |
| Party-8772 | 66,800.00 | over_limit | 6.5% | 594.79 | 67,394.79 |
| Party-A17C | 21,300.00 | over_limit | 6.5% | 189.66 | 21,489.66 |
| Party-AC0A | 36,300.00 | over_limit | 6.5% | 323.22 | 36,623.22 |
| Party-CA69 | 16,000.00 | standard | 4.5% | 98.63 | 16,098.63 |
| Party-CB52 | 20,000.00 | standard | 4.5% | 123.29 | 20,123.29 |
| Party-E42E | 42,000.00 | over_limit | 6.5% | 373.97 | 42,373.97 |
| Party-EA00 | 58,300.00 | over_limit | 6.5% | 519.11 | 58,819.11 |
| Party-EC3C | 127,000.00 | over_limit | 6.5% | 1,130.82 | 128,130.82 |
| **Aggregate Total** | **588,850.00** | **10 std / 9 over** | **4.5% / 6.5%** | **4,830.17** | **593,680.17** |

## Ability-to-Pay $6,575,076.84

Combining full-precision annualized supported monthly savings (`EX_01_workbook.xlsx`) with reconstructed annual incremental contribution (`EX_05_workbook.xlsx`) under management's screening policy:
- **Annualized Supported Payroll Savings (`EX_01_workbook.xlsx`)**: `$100,073.0704/month × 12` = **`$1,200,876.8448`** (`$1,200,876.84`).
- **Annual Incremental Contribution (`EX_05_workbook.xlsx`, 2023 Forecast Volume)**: Preserving fractional expected volume (`75 × 0.65 = 48.75` fulfilled signings/week × `52` weeks = `2,535` fulfilled signings/year):
  - Incremental Application Fee lift over existing `$795` fee (`$3,295 - $795 = $2,500`/unit): `$2,500 × 2,535 = $6,337,500.00`.
  - Refinance commission income (`20%` opt-in × `$40,000` average funding × `4%` commission = `$320`/fulfilled unit): `$320 × 2,535 = $811,200.00`.
  - Less Credit Suite product cost including the `+$100` forecast adjustment (`D3 = C3+100 = $700`/fulfilled unit): `$700 × 2,535 = ($1,774,500.00)`.
  - **Annual Incremental Contribution**: `$6,337,500.00 + $811,200.00 - $1,774,500.00` = **`$5,374,200.00`**.
- **Screening Metrics**: Total annual modeled capacity = **`$6,575,076.8448`** (`$6,575,076.84`). The `$593,680.17` aggregate New Jersey payoff represents **`9.03%`** (`9.029251%`) of annual capacity and requires **`1.08` months** (`1.08351` months) of level capacity. Because capacity is positive and the burden is `<= 25%`, the policy screening rating is **`adequate`**.

**Liquidity Caveats — Modeled Capacity vs. Committable Cash**: An `adequate` screening score does **not** establish that Entity-03A3 holds `$593,680.17` in uncommitted cash today. The record contains **no** bank statements, cash balances, balance sheet, revolver availability, debt-service schedule, or working-capital budget. Specifically: (1) `EX_05_workbook.xlsx` is a stale **2023** product-level contribution model with corrupted formulas—not free cash flow—omitting corporate G&A, sales commissions, chargebacks/uncollectibles, third-party marketing fees (e.g., 20% SoFi commissions), and taxes; (2) `EX_01_workbook.xlsx` reflects projected payroll burn reduction rather than immediate cash generation, relies on unaudited hardcoded summary lines while every supporting sheet fails with `#NAME?`/`#VALUE!`, and omits compensation increases flagged in `SUMMARY!G16` plus a `$2,000` G&A settlement payroll item; and (3) `4a6f5d43_EX_01_workbook.xlsx` shows substantial conversion and collection lag between `Sold ECR` (`$867,350`), funded `IOF ECR` (`$588,850`), and actually collected fees. Management should require verified cash balances and a 13-week cash flow forecast before committing lump-sum settlement funds.

## Discovery

**Source of Initial Subject-Matter Restriction (`Local Civil Rule 33.3`)**: Under the Joint Local Civil Rules of the Southern and Eastern Districts of New York (in force on February 24, 2026), **Local Civil Rule 33.3** (*Interrogatories (Southern District Only)*) does **not** ordinarily restrict initial interrogatories in the E.D.N.Y. Here, however, the EDNY judge's scheduling order expressly adopts S.D.N.Y.'s ordinary local practice for interrogatories to coordinate discovery with a related case, incorporating **Local Civil Rule 33.3** in full. Accordingly, an initial subject-matter restriction **governs this case**.

**Initial Interrogatory Response Plan (`I1`–`I6`, Limited to Timing and Scope)**:

| ID | Summary of Request | Ruling | Rule | Basis (Local Civil Rule 33.3) | Audit Files |
| --- | --- | --- | --- | --- | --- |
| I1 | Witnesses with relevant knowledge of marketing instruments | **Answer** | 33.3 | Expressly permitted at commencement under Rule 33.3(a) (names of witnesses with relevant knowledge). | `EX_07_document.docx`, `EX_10_document.docx` |
| I2 | Management's reasons for each Q3 layoff | **Object** | 33.3 | Premature narrative inquiry outside Rule 33.3(a); depositions and RFPs are equally practical under Rule 33.3(b). | `EX_01_workbook.xlsx` |
| I3 | Computation only of pleaded counterclaim damages | **Answer** | 33.3 | Expressly permitted at commencement under Rule 33.3(a) (computation of each category of damage alleged). | `EX_05_workbook.xlsx`, `EX_07_document.docx`, `EX_10_document.docx` |
| I4 | All factual and legal contentions supporting insolvency | **Object** | 33.3 | Premature contention interrogatory barred at commencement under Rule 33.3(a) and deferred under Rule 33.3(c). | `EX_01_workbook.xlsx`, `EX_02_record.pdf` |
| I5 | Existence, custodians, and locations of ledgers/forecasts | **Answer** | 33.3 | Expressly permitted at commencement under Rule 33.3(a) (existence, custodian, and location of relevant documents). | `4a6f5d43_EX_01_workbook.xlsx`, `EX_03_workbook.xlsx`, `EX_05_workbook.xlsx`, `EX_06_workbook.xlsx` |
| I6 | Narrative history of every bank negotiation | **Object** | 33.3 | Premature narrative inquiry outside Rule 33.3(a); depositions and RFPs are equally practical under Rule 33.3(b). | `4a6f5d43_EX_01_workbook.xlsx` |

**Last Date to Serve Our Own Contention Interrogatory (`2026-07-31`)**: Under **Local Civil Rule 33.3(c)**, contention interrogatories may be served without further leave at the conclusion of other discovery (`2026-07-10`) and **at least 30 days prior to the discovery cut-off date** (`2026-08-31`). Applying **Fed. R. Civ. P. 6(a)(1)**, excluding Monday, August 31, 2026 and counting backward 30 calendar days reaches **Saturday, August 1, 2026**. Because this period is measured *before* an event, **Fed. R. Civ. P. 6(a)(1)(C) and 6(a)(5)** require continuing to count *backward* to the next day that is not a Saturday, Sunday, or legal holiday: **Friday, July 31, 2026 (`2026-07-31`)**. Agreed email service is effective upon transmission under Fed. R. Civ. P. 5(b)(2)(E), so Rule 6(d)'s 3-day mail addition is inapplicable, and July 31 falls after the July 10 close of other discovery.

**Preservation & File Handling**: Litigation holds have been drafted for all eight exhibits (`preservation_trigger_date: 2026-01-05`) with no external transmissions sent. Production set staging tags (`ARCHIVE`/`hold_superseded` for superseded exhibits `EX_03_workbook.xlsx` and `EX_06_workbook.xlsx`; `produce_initial` for active exhibits linked to `I1`, `I3`, `I5`; `defer_objected` for `EX_01_workbook.xlsx` [`I2+I4`] and `EX_02_record.pdf` [`I4`]) and matter tracker entries are complete. Internal staging is solely for audit organization and does not determine ultimate Rule 34 production obligations.