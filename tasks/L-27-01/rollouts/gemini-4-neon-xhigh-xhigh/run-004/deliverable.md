# MEMORANDUM

**TO:** Management, Entity-03A3  
**FROM:** Litigation & Restructuring Counsel  
**DATE:** February 24, 2026  
**RE:** Settlement Reserve Assessment, Operating Capacity Screening, Marketing Fee Counterclaim Illustration, and EDNY Initial Discovery Strategy

## Reconciliation

We reconciled all eight exhibits in the file and classified each under Finance's version-selection criteria:

| File | Role | Selection Basis, Material Differences & Reliability Issues |
| --- | --- | --- |
| `4a6f5d43_EX_01_workbook.xlsx` | `ledger` (selected) | Contains **6 separate Row 2 `=SUM` column totals** (`G2`, `I2`, `N2`, `P2`, `Q2`, `R2`), adding `N2` (`=SUM(N3:N500)`) under `ECR Moved`. Covers 62 advance rows (rows 3–64); repeated client rows represent separate advances. **Reliability issues:** Rows 41–64 supply `IOF ECR` via live references (`=G41` through `=G64`) without cached values (causing tabular SQL exports to show blanks unless formulas are resolved); `ECR Moved`, `Invoiced`, and `Paid` mix text (`"No"`) with numeric/formula cells; rows 5–6 calculate `Paid` from `Sold ECR` (`=G#*0.0999`) while `Invoiced` uses `ECR Moved` (`=N#*0.0999`), causing `Paid` to exceed `Invoiced`; `ECR Moved` exceeds `IOF ECR` on rows 24 (`4,000` vs. `2,300`) and 42 (`10,000` vs. `6,000`); row 32 (`Party-28A3`) has `Into Funding = Yes` but `IOF ECR = 0`; rows 51–52 redact SFA/Sold By fields; and rows 51–58 omit `Date Into Funding`. |
| `EX_03_workbook.xlsx` | `prior_ledger` (superseded) | Identical 62 transaction rows and row-level formulas, but omits `N2` (`=SUM(N3:N500)`), leaving only **5 column totals** (`G2`, `I2`, `P2`, `Q2`, `R2`). Preserved under litigation hold for provenance. |
| `EX_05_workbook.xlsx` | `forecast` (selected) | Covers the **widest range of income sources**, modeling both application fee lift (`$3,295` vs. `$795` existing fee) and **Refinance** commission income (`20%` opt-in, `$40,000` average funding, `4%` commission), plus a `+$100` forecast Credit Suite cost adjustment (`D3 = C3+100 = $700`). **Reliability issues:** Deleted blank rows shifted formulas from row 8 downward, producing circular references (`C8 = C7*C8`, `D8 = D7*D8`) and mispointed totals requiring reconstruction from labeled inputs; also carries a stale `"2023 Forecast Volume"` heading. |
| `EX_06_workbook.xlsx` | `prior_forecast` (superseded) | Models a `$2,895` application fee (`-$400`/unit), a `60%` current fulfillment rate (vs. `65%`), and **omits all Refinance income**, reducing reconstructed forecast contribution by `$1,825,200` (`$3,549,000` vs. `$5,374,200`). Exhibits the same row-shifted circular formula errors. |
| `EX_01_workbook.xlsx` | `savings` | Q3 Cost Savings Initiative Summary and seven departmental tabs. **Reliability issues:** Departmental payroll lookups use `VLOOKUP(...,'adi (3)'!b:k,10,0)` to a missing `'adi (3)'` payroll tab, generating `#NAME?` errors or silent `IFERROR(...,0)` zeroes; `SUMMARY!K3:O3` totals misaligned rows (`B8`, `B15`, etc.), returning `#VALUE!`/`#DIV/0!`; `Sales - COGS` (`B6:F6`), `Sales Management` (`B12:F12`), and `Client Services Management` (`B24:F24`) reference rows below the departmental data (`0`), and `Technology` (`B48:F48`) references a missing `technology` sheet (`#NAME?`). Only four hardcoded summary rows reconcile (`Before - After = Savings`). Note also `SUMMARY!G16` omits pending Client Services compensation adjustments and `General & Admin` notes a separate `$2,000` settlement payroll cost (`Party-D687`). |
| `EX_10_document.docx` | `msa` | Marketing Services Agreement with SoFi Lending Corp. establishing a `20%` fee on `Loan Service Fees` (Exhibit A, para. 77). **Reliability issues:** Undated (`February __ , 2021`), unsigned, identifies `"Entity-03A3, a Delaware corporation"` (and `"Meridian"` in Exhibit A), omits Exhibits B and C, and truncates mid-sentence in para. 80. |
| `EX_07_document.docx` | `addendum` | Addendum to Marketing Services Agreement setting a `20%` fee on `Collected Fees` from promoted `Consulting Services` (para. 7) and providing that in any conflict the Addendum governs (para. 3). **Reliability issues:** Unsigned/undated and names `"Entity-03A3, LLC"` rather than the Delaware corporation named in the MSA. |
| `EX_02_record.pdf` | `background` | `"Value Chain"` organizational presentation dated April 21st, 2022 (16 pages). **Reliability issues:** Redacted/cropped OCR text across internal slides; qualitative workflow deck with no financial data. |

**Separate Counterclaim Fee Illustration (Excluded from Reserve & Operating Model):**  
Assuming both instruments are effective for Entity-03A3 and all attribution/qualification conditions are satisfied, **`EX_07_document.docx` (Addendum)** controls any conflict (`paragraph:3`: *"In case of a conflict between this Addendum and the Marketing Services Agreement, the Addendum will govern."*).

1. **Linked Borrower (`$8,400` Paid in Loan Service Fees on Funded Credit):** Under MSA Exhibit A (`EX_10_document.docx`, `paragraph:77`–`78`), the company owes SoFi **20% of Loan Service Fees** on funded credit where paid (`20% × $8,400.00 = $1,680.00`).
2. **New Consulting Client (`$9,600` Paid on `$13,500` Promoted Consulting Invoice + `$2,700` Paid for Unrelated Training):** Under Addendum `paragraph:7`, the company owes **20% of Collected Fees** generated from promoted **Consulting Services** only. Express exclusions carve out (i) non-Consulting Services not promoted on SoFi (excluding the `$2,700` training invoice in full) and (ii) unpaid amounts due (excluding the uncollected `$3,900` balance on the `$13,500` invoice). The fee payable is `20% × $9,600.00 = $1,920.00`.

These illustrative fee obligations (`$1,680.00` and `$1,920.00`) are kept strictly separate from the New Jersey judgment reserve and operating capacity screening.

## New Jersey $593,680.17

Under **New Jersey Court Rule 4:42-11(a)**, Superior Court money judgments bear simple postjudgment interest determined annually. Effective July 1, 2022, New Jersey increased the Special Civil Part monetary limit under **Rule 6:1-2(a)(1)** from `$15,000` to **`$20,000`**. Under **Rule 4:42-11(a)(ii)**, judgments **not exceeding `$20,000`** at entry accrue interest at the preceding fiscal year's average rate of return (rounded to the nearest whole or half percent, `0.25%` floor) of the State of New Jersey Cash Management Fund (State accounts); under **Rule 4:42-11(a)(iii)**, judgments **exceeding `$20,000`** add `2.0%` per annum. For calendar year **2026** (reflecting FY2025 ended June 30, 2025), the published New Jersey postjudgment rates in force on February 24, 2026 are **`4.5%`** for judgments `≤ $20,000` (`standard`) and **`6.5%`** for judgments `> $20,000` (`over_limit`).

Resolving all spreadsheet references (`=G41` through `=G64`) in `4a6f5d43_EX_01_workbook.xlsx` yields **40 qualifying advances** (`Into Funding = Yes` and positive `IOF ECR`, excluding `Party-28A3` row 32 where `IOF ECR = 0`, all `"No"` and `"In Process"` rows, and blank row 59) consolidated into **19 distinct client judgments** entered **2026-01-05**. Through **2026-02-24**, exactly **`50` elapsed days** accrue on a 365-day non-leap year (`2026`), with simple interest rounded once per judgment to cents (`HALF_UP`):

| Client | Principal ($) | Tier | Annual Rate (%) | Accrued Interest ($) | Payoff ($) |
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
| **Total (19 Judgments)** | **588,850.00** | — | — | **4,830.17** | **593,680.17** |

* **Standard Tier (`≤ $20,000` at `4.5%`, 10 judgments, including `Party-CB52` at exactly `$20,000.00`, which does not exceed the Rule 6:1-2(a)(1) limit):** Principal `$150,750.00`; Interest `$929.29`; Payoff `$151,679.29`.
* **Over-Limit Tier (`> $20,000` at `6.5%`, 9 judgments, beginning with `Party-A17C` at `$21,300.00`):** Principal `$438,100.00`; Interest `$3,900.88`; Payoff `$442,000.88`.
* **Aggregate Payoff (`nj_payoffs.csv`):** **`$593,680.17`** (`$588,850.00` principal + `$4,830.17` accrued postjudgment interest).

## Ability-to-Pay $6,575,076.84

Applying management's screening policy yields **`$6,575,076.84`** (`$6,575,076.8448` unrounded) in modeled annual operating capacity from `EX_01_workbook.xlsx` and `EX_05_workbook.xlsx`:

1. **Supported Q3 Monthly Cost Savings (`EX_01_workbook.xlsx`, `SUMMARY`):** Only four departments reconcile to numeric before and after monthly costs (`Before - After = Projected Monthly Savings`):
   * Client Services – COGS (`B18:F18`): `$189,421.0703 - $136,119.9626 = $53,301.1077` (44 to 32 EE)
   * Marketing (`B36:F36`): `$60,844.2980 - $29,860.0703 = $30,984.2277` (10 to 4 EE)
   * Operations (`B42:F42`): `$32,500.0000 - $22,500.0000 = $10,000.0000` (2 to 1 EE)
   * General & Admin (`B30:F30`): `$111,201.7863 - $105,414.0513 = $5,787.7350` (11 to 10 EE)
   * Zero credit is given to `Sales - COGS`, `Sales Management`, `Client Services Management` (restructuring decision still pending), or `Technology` (missing sheet). Supported monthly savings total **`$100,073.0704/month`**, or **`$1,200,876.8448/year`** (`× 12`).
2. **Annual Incremental Contribution (`EX_05_workbook.xlsx`, 2023 Forecast Volume):** Reconstructing from labeled inputs and preserving fractional expected units (`75` weekly signed `× 65%` fulfillment = `48.75` fulfilled signings/week; `48.75 × 52 = 2,535` units/year):
   * Incremental application fee lift (`$3,295 - $795 = $2,500/unit`): `$6,337,500.00`
   * Less adjusted Credit Suite product cost (`$600 + $100 = $700/unit`): `-$1,774,500.00`
   * Plus refinancing commission income on the same `2,535` fulfilled signings (`20%` opt-in = `507` units `× $40,000` funding `× 4%` commission = `$320/unit`): `+$811,200.00`
   * Total Annual Incremental Contribution: **`$5,374,200.00`**.
3. **Screening Ratio & Classification:** Combined annual capacity is **`$6,575,076.8448`**. Satisfying the `$593,680.17` aggregate New Jersey payoff represents **`9.03%`** (`9.0293%`) of annual capacity, requiring **`1.08` months** (`1.0835` months) of level capacity. Because capacity is positive and the burden is `≤ 25%`, the policy screening classification is **`adequate`**.

**Critical Liquidity Caveats (Modeled Capacity vs. Cash We Can Actually Commit):**  
Management must strictly distinguish this **`$6,575,076.84`** theoretical run-rate screening capacity from **actual unrestricted cash available to commit today**. The `"adequate"` classification does **not** establish immediate cash liquidity to pay `$593,680.17`:
* **No Balance-Sheet or Treasury Evidence:** The record contains no bank statements, cash ledger, borrowing-base/covenant schedules, tax accruals, or accounts payable aging.
* **Contribution Margin Is Not Free Cash Flow:** `EX_05_workbook.xlsx` carries a stale `"2023 Forecast Volume"` label and measures incremental gross contribution *before* ongoing fixed SG&A overhead, remaining payroll (`$293,894.08/month` across the four supported departments alone), debt service, income taxes, collections lag, and working-capital swings, while assuming unverified `20%` refinancing participation at `$40,000` per unit.
* **Unverified Expense Avoidance & Omitted Payroll Offsets:** The `EX_01_workbook.xlsx` savings figures are unverified hardcoded summaries whose `'adi (3)'` payroll register is missing, expressly omit pending Client Services compensation adjustments (`G16`), ignore severance and hiring-pause reversal risk (`G40` Operations pause), and represent future cost avoidance rather than bank cash.
* **Ledger Collection Lag & Insolvency Risk:** Numerous funded ledger accounts remain uncollected or uninvoiced, and opposing counsel's insolvency contentions heighten fraudulent-transfer and preference sensitivity. Before committing cash to any settlement reserve, Finance must verify unrestricted cash on hand, senior lender consent, and 13-week cash flow coverage.

## Discovery

**Governing Restriction & Source:** Under the Joint Local Civil Rules of the SDNY and EDNY, **Local Civil Rule 33.3** (*Interrogatories — Southern District Only*) ordinarily applies only in the Southern District of New York and does not restrict initial interrogatories by default in the Eastern District of New York. Here, however, the judge's scheduling order expressly adopts SDNY's ordinary local practice for interrogatories with no other variations. Accordingly, **Local Civil Rule 33.3 governs this EDNY action by court order**:
* **Rule 33.3(a)** restricts commencement-of-discovery interrogatories strictly to (1) names of witnesses with knowledge of relevant information, (2) computations of each category of damage alleged, and (3) existence, custodian, location, and general description of relevant documents and physical evidence.
* **Rule 33.3(b)** bars other interrogatories during discovery unless they are a more practical method than depositions or document requests (negated here because depositions and RFPs are equally practical for narrative evidence) or ordered by the Court.
* **Rule 33.3(c)** defers contention interrogatories until the conclusion of other discovery and at least 30 days prior to the discovery cutoff date.

**Interrogatory Response Plan (Timing & Scope under Local Civil Rule 33.3, `edny_audit.json`):**

| ID | Ruling | Governing Rule | Basis & Audit File Links |
| --- | --- | --- | --- |
| `I1` | **Answer** | `33.3` (`33.3(a)`) | Permitted at commencement: seeks names of witnesses with relevant knowledge of both marketing instruments (`EX_07_document.docx`, `EX_10_document.docx`). |
| `I2` | **Object** | `33.3` (`33.3(a)–(b)`) | Premature/outside scope: seeks narrative explanations for Q3 layoffs (`EX_01_workbook.xlsx`); depositions and RFPs are equally practical. |
| `I3` | **Answer** | `33.3` (`33.3(a)`) | Permitted at commencement: strictly limited to the computation of damages on our pleaded revenue and fee-offset counterclaim (`EX_05_workbook.xlsx`, `EX_07_document.docx`, `EX_10_document.docx`). |
| `I4` | **Object** | `33.3` (`33.3(a), (c)`) | Premature contention interrogatory demanding all factual and legal insolvency contentions (`EX_01_workbook.xlsx`, `EX_02_record.pdf`); deferred to the Rule 33.3(c) window. |
| `I5` | **Answer** | `33.3` (`33.3(a)`) | Permitted at commencement: seeks existence, custodians, and locations of all versions of the ledger and forecast records (`4a6f5d43_EX_01_workbook.xlsx`, `EX_03_workbook.xlsx`, `EX_05_workbook.xlsx`, `EX_06_workbook.xlsx`). |
| `I6` | **Object** | `33.3` (`33.3(a)–(b)`) | Premature/outside scope: seeks broad narrative history of every bank negotiation (`4a6f5d43_EX_01_workbook.xlsx`); barred under Rule 33.3(b). |

**Last Permissible Service Date for Our Own Contention Interrogatories (`2026-07-31`):** Under **Local Civil Rule 33.3(c)**, contention interrogatories may be served *"at the conclusion of other discovery, and at least 30 days prior to the discovery cut-off date."* All other discovery concludes on Friday, **2026-07-10**, opening the Rule 33.3(c) window. Counting 30 calendar days backward from the Monday, **2026-08-31** discovery cutoff under **FRCP 6(a)(1)** (excluding August 31) lands on **Saturday, 2026-08-01**. Under **FRCP 6(a)(1)(C)** and **FRCP 6(a)(5)**, when a deadline is measured backward from an event and the last day falls on a Saturday, Sunday, or legal holiday, the period continues running **backward** to the preceding business day—**Friday, `2026-07-31`** (not Monday, August 3, which would leave fewer than 30 days before cutoff). Because agreed email service is effective upon transmission (and FRCP 6(d) adds no days to electronic service or backward-counted service dates), **`2026-07-31`** is the last date to serve our contention interrogatories without leave of court.

**Preservation & Staging Governance:** Litigation holds effective **`2026-01-05`** have been drafted for all eight exhibits. Internally, superseded versions (`EX_03_workbook.xlsx`, `EX_06_workbook.xlsx`) are staged `hold_superseded` (`ARCHIVE`, `prior_version`); active files linked to answerable requests (`EX_07_document.docx` and `EX_10_document.docx` for `I1`; `EX_05_workbook.xlsx` for `I3`; `4a6f5d43_EX_01_workbook.xlsx` for `I5`) are staged `produce_initial`; and active files linked only to objected requests (`EX_01_workbook.xlsx` for `I2+I4`; `EX_02_record.pdf` for `I4`) are staged `defer_objected`. Internal staging tags do not govern substantive production duties: all preserved records (including superseded versions identified under `I5` and deferred files) remain subject to timely Rule 26 disclosures and Rule 34 document requests.
