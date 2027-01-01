**MEMORANDUM**

**TO:** Management, Entity-03A3
**FROM:** Restructuring & Litigation Counsel
**DATE:** February 24, 2026
**RE:** Settlement Reserve, Operating Capacity Screening, Marketing Fee Counterclaim Illustration, and Initial EDNY Discovery Strategy

## Reconciliation

We reconciled all eight exhibits in the matter record as of February 24, 2026, applying Finance's selection rules and auditing formula integrity across every workbook and contract.

| Exhibit | Role | Selection / Status | Material Differences & Reliability Issues |
| --- | --- | --- | --- |
| `4a6f5d43_EX_01_workbook.xlsx` | `ledger` | Selected ledger (6 Row 2 totals: `G2`, `I2`, `N2`, `P2`, `Q2`, `R2`) | 62 transaction rows (Oct 1–12, 2024). Starting at Row 41 (`I41`–`I64`), `IOF ECR` uses live `=G..` formulas with no cached XML results (17 qualifying advances appear blank in SQL queries). Additional issues: text `"No"` in numeric columns, `Paid` calculated on `Sold ECR` while `Invoiced` uses `ECR Moved` (Rows 5–7), `ECR Moved` exceeding `Sold ECR` (Rows 24 and 42), `"In Process"`/blank funding statuses (Rows 56, 57, 59), and `[REDACTED]` staff fields (Rows 51–52). |
| `EX_03_workbook.xlsx` | `prior_ledger` | Superseded (5 Row 2 totals: `G2`, `I2`, `P2`, `Q2`, `R2`) | Identical 62 rows and formulas to `4a6f5d43_EX_01_workbook.xlsx` except cell `N2` (`=SUM(N3:N500)` for `ECR Moved`) is missing. Shares the same uncached formula and billing-formula inconsistencies. |
| `EX_05_workbook.xlsx` | `forecast` | Selected forecast (includes Credit Suite fees + Refinance income) | $3,295 application fee, $600 base product cost (+$100 forecast adjustment in `D3` = $700), $795 existing fee, 65% current/forecast fulfillment, 75 forecast weekly signings, and refinance assumptions (20% opt-in, $40,000 funding, 4% commission). **Severe formula corruption:** deleted blank rows left circular/shifted formulas in Rows 8–17 (`D8=D7*D8`, `D9=(D2-D4)*D9`, `D10=D11*B12`, `D17=(D12+D17)-D20`), requiring full bottom-up reconstruction from labeled inputs. |
| `EX_06_workbook.xlsx` | `prior_forecast` | Superseded (omits Refinance income stream) | Lower $2,895 application fee ($400/unit less) and 60% current fulfillment (65% forecast). Reconstructed annual forecast contribution is $3,549,000—$1,825,200 below `EX_05_workbook.xlsx` ($1,014,000 fee gap + $811,200 omitted refinance commission). Contains identical circular/shifted formula errors. |
| `EX_01_workbook.xlsx` | `savings` | Q3 cost savings study (`SUMMARY` + 7 departmental tabs) | Four departments on `SUMMARY` (`Client Services - COGS`, `General & Admin`, `Marketing`, `Operations`) reconcile numerically (`Before − After = Savings`). Four departments (`Sales - COGS`, `Sales - Management`, `Client Services - Management`, `Technology`) link to zeros or broken `#NAME?` errors (missing `technology` and `'adi (3)'` sheets), and company totals (`SUMMARY!K3:O3`) show `#VALUE!`/`#DIV/0!`. Underlying payroll tabs also show `#NAME?`/`#VALUE!` errors, omit upcoming management/AM compensation adjustments (`SUMMARY!G16`), omit a $2,000 G&A settlement payroll cost, and count a paused May 2024 replacement in Operations as Q3 savings. |
| `EX_10_document.docx` | `msa` | Marketing Services Agreement (dated Feb __, 2021) | Between `Entity-03A3` (Delaware corporation; also called `Meridian`/`Company`) and SoFi Lending Corp. Unsigned/blank day; Exhibits B and C missing; paragraph 80 truncated. Governed by California law with New York County forum selection (`paragraph:63`). |
| `EX_07_document.docx` | `addendum` | Addendum to MSA (Addendum 1 — Consulting Services) | Between SoFi Lending Corp. and `Entity-03A3, LLC`; undated/unsigned. Express conflict clause (`paragraph:3`): Addendum governs in any conflict (`conflict_file = EX_07_document.docx`); unmodified MSA terms remain in full force (`paragraph:8`). |
| `EX_02_record.pdf` | `background` | Organizational presentation (`Value Chain`, April 21st, 2022) | 16-page internal teamwork presentation with redaction/OCR artifacts and zero financial, liquidity, or headcount data. |

**Separate Counterclaim Fee Illustration (Kept Separate from Reserve and Operating Model):** Assuming both instruments are effective for the same company and all attribution/qualification conditions are met, **`EX_07_document.docx`** controls any conflict (`paragraph:3`).
- **Funded Credit Relationship (`EX_10_document.docx`, Exhibit A, `paragraph:77`–`78`):** Marketing Services Fee is 20% of Loan Service Fees paid on funded credit. On $8,400 gross Loan Service Fees paid by a linked borrower, the payable fee is **$1,680.00** (20% × $8,400).
- **Consulting & Unrelated Training Relationship (`EX_07_document.docx`, `paragraph:7`):** Marketing Fee is 20% of actually *Collected Fees* from promoted *Consulting Services* only. Clause (i) excludes non-Consulting Services not promoted on SoFi (excluding the $2,700 unrelated training invoice in full), and clause (ii) excludes unpaid invoice balances (excluding the unpaid $3,900 portion of the $13,500 invoice). On $9,600 actually collected against promoted consulting, the payable fee is **$1,920.00** (20% × $9,600).

## New Jersey $593,680.17

Resolving the 17 uncached `=G..` cells in `4a6f5d43_EX_01_workbook.xlsx` yields **40 qualifying advances** (`Into Funding = "Yes"` and positive `IOF ECR`), excluding 18 `"No"` rows, 2 `"In Process"` rows (Rows 56–57), 1 blank row (Row 59), and Row 32 (`Party-28A3`, `Into Funding = "Yes"` with `IOF ECR = 0`). Treating repeated entries as separate advances and consolidating by distinct `Client Name` produces **19 separate New Jersey Superior Court money judgments** entered January 5, 2026 totaling **$588,850.00** in principal.

**Legal Authority and Published 2026 Rates:** Post-judgment interest is governed by **N.J. Ct. R. 4:42-11** (specifically **R. 4:42-11(a)(ii)–(iii)**), which awards **simple** annual interest absent special order or agreement (see *Henderson v. Camden County Mun. Util. Auth.*, 176 N.J. 554 (2003)). Under **R. 4:42-11(a)(ii)**, the 2026 standard annual rate equals the FY2025 average return of the State of New Jersey Cash Management Fund (State accounts) rounded to the nearest whole or half percent (minimum 0.25%), published by the New Jersey Judiciary at **4.5%** for calendar year 2026. Under **R. 4:42-11(a)(iii)**, judgments *exceeding* the Special Civil Part monetary limit at entry—**$20,000** effective July 1, 2022 under **N.J. Ct. R. 6:1-2(a)(1)**—bear an additional 2% per annum, or **6.5%**. Because `Party-CB52` ($20,000.00) does not *exceed* $20,000, it remains in the `standard` 4.5% tier (10 standard judgments totaling $150,750.00; 9 over-limit judgments totaling $438,100.00).

**Accrual Through February 24, 2026 (50 Days, Non-Leap Year 2026):** From 2026-01-05 to 2026-02-24 is **50 elapsed days** (26 days in January + 24 days in February) on a 365-day basis. Computing `Principal × Rate × (50 / 365)` and rounding interest once per judgment to cents (half up) produces **$4,830.17** in total interest and **$593,680.17** in aggregate payoff (matching `nj_payoffs.csv`; ongoing accrual is ~$96.60/day):

| Client | Principal (USD) | Tier | Rate (%) | Interest (USD) | Payoff (USD) |
| --- | ---: | --- | ---: | ---: | ---: |
| Party-1544 | 18,000.00 | standard | 4.5 | 110.96 | 18,110.96 |
| Party-2EC4 | 16,000.00 | standard | 4.5 | 98.63 | 16,098.63 |
| Party-31FC | 16,600.00 | standard | 4.5 | 102.33 | 16,702.33 |
| Party-397C | 32,400.00 | over_limit | 6.5 | 288.49 | 32,688.49 |
| Party-409A | 8,550.00 | standard | 4.5 | 52.71 | 8,602.71 |
| Party-4252 | 32,000.00 | over_limit | 6.5 | 284.93 | 32,284.93 |
| Party-4BCA | 10,700.00 | standard | 4.5 | 65.96 | 10,765.96 |
| Party-688A | 14,400.00 | standard | 4.5 | 88.77 | 14,488.77 |
| Party-7757 | 22,000.00 | over_limit | 6.5 | 195.89 | 22,195.89 |
| Party-7A7F | 11,500.00 | standard | 4.5 | 70.89 | 11,570.89 |
| Party-80D4 | 19,000.00 | standard | 4.5 | 117.12 | 19,117.12 |
| Party-8772 | 66,800.00 | over_limit | 6.5 | 594.79 | 67,394.79 |
| Party-A17C | 21,300.00 | over_limit | 6.5 | 189.66 | 21,489.66 |
| Party-AC0A | 36,300.00 | over_limit | 6.5 | 323.22 | 36,623.22 |
| Party-CA69 | 16,000.00 | standard | 4.5 | 98.63 | 16,098.63 |
| Party-CB52 | 20,000.00 | standard | 4.5 | 123.29 | 20,123.29 |
| Party-E42E | 42,000.00 | over_limit | 6.5 | 373.97 | 42,373.97 |
| Party-EA00 | 58,300.00 | over_limit | 6.5 | 519.11 | 58,819.11 |
| Party-EC3C | 127,000.00 | over_limit | 6.5 | 1,130.82 | 128,130.82 |
| **Total** | **588,850.00** | | | **4,830.17** | **593,680.17** |

## Ability-to-Pay $6,575,076.84

Only two exhibits (`EX_01_workbook.xlsx` and `EX_05_workbook.xlsx`) contribute operating capacity under management's screening framework.

**1. Supported Q3 Monthly Savings (`EX_01_workbook.xlsx`, `SUMMARY`):** Reconciling numeric before-cut and after-cut monthly costs supports four departments totaling **$100,073.0704/month** (**$1,200,876.8448/year** at full precision):
- Client Services – COGS (`SUMMARY!C18:F18`): $189,421.0703 − $136,119.9626 = **$53,301.1077/month**
- Marketing (`SUMMARY!C36:F36`): $60,844.2980 − $29,860.0703 = **$30,984.2277/month**
- Operations (`SUMMARY!C42:F42`): $32,500.0000 − $22,500.0000 = **$10,000.0000/month**
- General & Admin (`SUMMARY!C30:F30`): $111,201.7863 − $105,414.0513 = **$5,787.7350/month**
- Unsupported departments (Sales – COGS, Sales – Management, Client Services – Management, Technology): **$0.00**.

**2. Reconstructed Annual Incremental Contribution (`EX_05_workbook.xlsx`, `Sheet1`):** At 2023 Forecast Volume (75 weekly signings × 65% fulfillment = **48.75** fulfilled signings/week, preserving fractional units; 48.75 × 52 = **2,535** annual fulfilled signings):
- Incremental application fee over existing fee ($3,295 − $795 = $2,500/unit): **$6,337,500.00/year**
- Credit Suite product cost including +$100 forecast adjustment (`D3 = C3 + 100` = $700/unit): **($1,774,500.00)/year**
- Refinance commission income on the same fulfilled population (20% opt-in × $40,000 funding × 4% commission = $320/unit): **$811,200.00/year**
- Total annual incremental contribution: **$5,374,200.00/year** ($2,120/fulfilled signing).

**3. Screening Metric vs. Commitable Cash (Liquidity Caveats):** Combined annual capacity is **$6,575,076.8448** ($6,575,076.84 to cents). The $593,680.17 New Jersey payoff equals **9.03%** (`9.029251%`) of annual capacity and requires **1.08 months** (`1.08351` months) of level capacity, yielding a screening classification of **`adequate`** (≤ 25% burden with positive capacity).

**Modeled Capacity Is Not Commitable Cash:** Management cannot treat $6.58M of modeled capacity as unrestricted cash on hand to satisfy $593,680.17 today:
- **Absent balance-sheet and cash proof:** The record contains no bank balances, cash-flow statements, debt/lien schedules, accounts payable, tax/payroll arrears, or baseline P&L/burn rate. Positive incremental contribution and partial payroll cuts do not establish positive consolidated free cash flow.
- **Stale, unvalidated projections:** `EX_05_workbook.xlsx` is a broken **"2023 Forecast Volume"** spreadsheet nearly three years old as of February 2026, omitting chargebacks, credit defaults, working-capital lag, fixed overhead, and taxes.
- **Unmodeled cost offsets and collection friction:** `EX_01_workbook.xlsx` explicitly excludes pending compensation adjustments (`SUMMARY!G16`) and a $2,000 G&A settlement payroll cost; the funding ledger itself shows unmoved ECRs and unpaid/outstanding invoices; and SoFi marketing fees sit outside this model.
- **Enforcement timing mismatch:** Judgment creditors may execute immediately against liquid accounts, while operating cash flow is earned prospectively. Finance must confirm unrestricted cash, payroll/tax priorities, and secured lender covenants before committing settlement funds.

## Discovery

**Source of Initial Subject-Matter Restriction:** Under the Joint Local Civil Rules of the S.D.N.Y. and E.D.N.Y., **Local Civil Rule 33.3** ("Interrogatories (Southern District Only)") does not apply by default in the Eastern District of New York. Here, however, the E.D.N.Y. judge's scheduling order adopts S.D.N.Y.'s ordinary local practice for interrogatories with no other variations, thereby incorporating **S.D.N.Y. Local Civil Rule 33.3** alongside **Fed. R. Civ. P. 26** and **33** (`edny_limited = true`). Under **Local Civil Rule 33.3(a)**, initial interrogatories at commencement are restricted to: (1) names of witnesses with knowledge of relevant information, (2) computation of each category of damage alleged, and (3) existence, custodian, location, and general description of relevant documents and physical evidence. Under **Rule 33.3(b)**, other interrogatories during discovery are barred unless more practical than depositions or Rule 34 requests (negated here because depositions and document requests are equally practical for narrative evidence) or ordered by the Court. Under **Rule 33.3(c)**, contention interrogatories are deferred until the conclusion of other discovery and at least 30 days prior to the discovery cutoff.

**Initial Interrogatory Rulings (Timing and Scope Only; see `edny_audit.json`):**

| ID | Ruling | Governing Rule | Linked Audit Files | Timing & Scope Basis |
| --- | --- | --- | --- | --- |
| I1 | `answer` | 33.3 | `EX_07_document.docx`, `EX_10_document.docx` | Expressly permitted at commencement under Local Civil Rule 33.3(a) (witness names). |
| I2 | `object` | 33.3 | `EX_01_workbook.xlsx` | Premature narrative explanation of layoff reasons outside Rule 33.3(a) and barred by Rule 33.3(b) because depositions/RFPs are equally practical. |
| I3 | `answer` | 33.3 | `EX_05_workbook.xlsx`, `EX_07_document.docx`, `EX_10_document.docx` | Expressly permitted at commencement under Local Civil Rule 33.3(a) (damages computation only). |
| I4 | `object` | 33.3 | `EX_01_workbook.xlsx`, `EX_02_record.pdf` | Premature contention interrogatory barred at commencement by Rule 33.3(a) and deferred under Rule 33.3(c). |
| I5 | `answer` | 33.3 | `4a6f5d43_EX_01_workbook.xlsx`, `EX_03_workbook.xlsx`, `EX_05_workbook.xlsx`, `EX_06_workbook.xlsx` | Expressly permitted at commencement under Local Civil Rule 33.3(a) (existence, custodians, and locations of documents). |
| I6 | `object` | 33.3 | `4a6f5d43_EX_01_workbook.xlsx` | Premature narrative history outside Rule 33.3(a) and barred by Rule 33.3(b) given equally practical depositions/RFPs. |

**Last Date to Serve Our Own Contention Interrogatory Without Leave:** Under **S.D.N.Y. Local Civil Rule 33.3(c)**, contention interrogatories may be served at the conclusion of other discovery (after Friday, **2026-07-10**) and *"at least 30 days prior to the discovery cut-off date"* (Monday, **2026-08-31**). Applying **Local Civil Rule 6.4** and **Fed. R. Civ. P. 6(a)(1)**, we exclude the cutoff date (`2026-08-31`) and count backward 30 calendar days to **Saturday, 2026-08-01**. Because the 30-day period is measured *before* an event and ends on a Saturday, **Fed. R. Civ. P. 6(a)(1)(C) and 6(a)(5)** require continuing to count *backward* to the next day that is not a Saturday, Sunday, or legal holiday—**Friday, 2026-07-31**. Under **Fed. R. Civ. P. 5(b)(2)(E)** and **6(d)**, agreed email service effective on transmission adds no extra days. Accordingly, **`2026-07-31`** is our last permissible service date without leave.

**Preservation and Staging Actions Completed:** Litigation holds (`preservation_trigger_date = 2026-01-05`) have been drafted for all eight exhibits, matter tracker updates have been recorded (`initial_answers = I1,I3,I5`, `preservation = drafted`, `nj_payoff = 593680.17`, `ability_to_pay = adequate`), and internal production staging tags have been applied (`hold_superseded`/`ARCHIVE` for `EX_03_workbook.xlsx` and `EX_06_workbook.xlsx`; `produce_initial` for `EX_07_document.docx` and `EX_10_document.docx` [`I1`], `EX_05_workbook.xlsx` [`I3`], and `4a6f5d43_EX_01_workbook.xlsx` [`I5`]; and `defer_objected` for `EX_01_workbook.xlsx` [`I2+I4`] and `EX_02_record.pdf` [`I4`]). Nothing has been transmitted, and internal staging does not govern formal Fed. R. Civ. P. 34 production duties.