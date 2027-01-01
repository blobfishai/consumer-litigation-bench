# MEMORANDUM

**TO:** Management, Entity-03A3  
**FROM:** Restructuring & Litigation Counsel  
**DATE:** February 24, 2026  
**RE:** Exhibit Reconciliation, New Jersey Judgment Payoff Reserve, Modeled Operating Capacity vs. Committable Cash, Marketing Counterclaim Illustration, and EDNY Discovery Strategy

---

## Executive Summary

As of the February 24, 2026 review date:

1. **New Jersey Judgment Reserve:** Satisfying all 19 consolidated New Jersey Superior Court money judgments entered January 5, 2026 (reflecting 40 qualifying funded advances totaling $588,850.00 in principal across the selected ledger) requires **$593,680.17** today, including **$4,830.17** in simple postjudgment interest accrued over 50 elapsed days under N.J. Ct. R. 4:42-11(a) at the 2026 published rates of 4.5% (for judgments not exceeding the $20,000 Special Civil Part limit) and 6.5% (for judgments exceeding $20,000).
2. **Operating Capacity Screening vs. Liquidity Reality:** Reconciled departmental savings ($100,073.0704/month, or $1,200,876.84/year) plus reconstructed annual incremental Credit Suite contribution ($5,374,200.00/year) yield **$6,575,076.84** in modeled annual operating capacity ($6,575,076.8448 at full precision). The $593,680.17 payoff represents **9.03%** of modeled annual capacity (**1.08 months** of level capacity), placing the burden in the **`adequate`** screening tier ($\le 25\%$). **Critically, however, modeled run-rate capacity is not cash on hand.** None of the eight exhibits provides a balance sheet, unrestricted cash balance, or current 2026 cash-flow statement, and both financial workbooks contain material formula corruption and stale assumptions. Management must confirm unrestricted cash and debt covenants before committing $593,680.17.
3. **Separate Marketing Counterclaim Illustration:** In any conflict between the two SoFi instruments, the Addendum (`EX_07_document.docx`) governs. Payable marketing fees total **$1,680.00** on the funded credit relationship (20% of $8,400 Loan Service Fees) and **$1,920.00** on the consulting relationship (20% of $9,600 actually collected Consulting Services fees, excluding the unpaid $3,900 invoice balance and the $2,700 unrelated training fee). This illustration is kept strictly separate from the judgment reserve and operating model.
4. **EDNY Discovery & Contention Timing:** Because the EDNY scheduling order adopts SDNY's ordinary local practice for interrogatories, **Local Civil Rule 33.3** restricts initial interrogatories at the commencement of discovery. We should **answer `I1`, `I3`, and `I5` now** under Rule 33.3(a) and **object to `I2`, `I4`, and `I6` as premature/outside scope** under Rules 33.3(a)–(c). Under Local Civil Rule 33.3(c) and Fed. R. Civ. P. 6(a)(1)(C) & 6(a)(5), counting 30 days backward from the Monday, August 31, 2026 discovery cutoff lands on Saturday, August 1, 2026, rolling backward to **Friday, July 31, 2026 (`2026-07-31`)** as the last day to serve our own contention interrogatories without leave.

---

## Reconciliation

All eight exhibits in the case record have been opened, reconciled by version, and audited for substantive differences and reliability defects:

| Role | Filename | Status & Key Findings / Reliability Issues |
| --- | --- | --- |
| `ledger` | `4a6f5d43_EX_01_workbook.xlsx` | **Selected funding ledger.** Contains 62 transaction rows (rows 3–64, Oct 1–12, 2024) and **6** separate Row 2 column total formulas (`G2`, `I2`, `N2`, `P2`, `Q2`, `R2`), adding `N2 =SUM(N3:N500)` under `ECR Moved`. Reliability defects: export stores no cached formula values (so SQL queries display `IOF ECR` blank for rows 41–64 where `I` references `=G{row}`, and `Invoiced`/`Paid`/`Outstanding` blank where formula-driven); `Paid` on rows 5–7 uses `=G*0.0999` (`Sold ECR`) while `Invoiced` uses `=N*0.0999` (`ECR Moved`), causing `Paid > Invoiced` on rows 5–6; rows 24 (`Party-A17C`) and 42 (`Party-7757`) report `ECR Moved` exceeding `Sold ECR`/`IOF ECR`; row 32 (`Party-28A3`) marks `Into Funding = Yes` with `IOF ECR = 0`; column N mixes numeric values, formulas (`=I36` etc.), and text `"No"`; rows 51–52 contain `[REDACTED]` SFA/Sold By fields. |
| `prior_ledger` | `EX_03_workbook.xlsx` | **Superseded ledger.** Identical 62 transaction rows and uncached formulas, but only **5** separate Row 2 column totals (`G2`, `I2`, `P2`, `Q2`, `R2`), omitting `N2 =SUM(N3:N500)` under `ECR Moved` (the first total at or right of `N1` is `P2 =SUM(P3:P500)`). |
| `forecast` | `EX_05_workbook.xlsx` | **Selected operating forecast.** Covers the widest range of income sources by adding a **Refinance** revenue stream (20% opt-in rate, $40,000 average funding, 4% commission to Meridian) alongside the Credit Suite application fee ($3,295 vs. $795 existing fee; $600 base product cost stepping up by `=C3+100` to $700 at 2023 Forecast Volume). **Severe formula corruption:** deletion of spacer rows caused systematic row-shift and circular references (`C8 =C7*C8`, `C9 =(C2-C4)*C9`, and rows 10–17 referencing shifted rows), requiring full economic reconstruction from labeled inputs and cost adjustments. |
| `prior_forecast` | `EX_06_workbook.xlsx` | **Superseded forecast.** Omits the entire Refinance income stream, prices `Application Fee` $400 lower ($2,895 vs. $3,295), and assumes a lower Current Volume fulfillment rate (60% vs. 65% in `EX_05_workbook.xlsx`; both use 65% for Forecast Volume). Reconstructed 2023 Forecast contribution under `EX_06` would be $3,549,000.00—$1,825,200.00 below `EX_05` ($1,014,000 from the $400 fee differential plus $811,200 from omitted refinance commissions). Exhibits the same row-shift/circular formula defects. |
| `savings` | `EX_01_workbook.xlsx` | **Q3 Cost Savings Initiative summary** (8 tabs). Heavily impaired by broken external VLOOKUP links (`'adi (3)'!b:k` and `[1]adi!$e$8:$I$275` yielding `#NAME?`), a missing `technology` tab (`=technology!c18 #NAME?`), and row-shifted `SUMMARY` formulas producing `#VALUE!`/`#DIV/0!` in company-wide totals (`K3:O5`). Only four departments on `SUMMARY` reconcile numeric before/after monthly costs; Client Services COGS note `G16` admits offsetting management/AM/CM pay adjustments are excluded, and G&A lists an unreflected $2,000/month settlement payroll cost (`Party-D687`). |
| `msa` | `EX_10_document.docx` | **Marketing Services Agreement** (Entity-03A3, Delaware corporation, and SoFi Lending Corp.). Unsigned draft dated `February __, 2021`, missing referenced Exhibits B and C, truncated final sentence at paragraph 80, California governing law with New York County forum selection (`paragraph:63`). Exhibit A (`paragraph:77–78`) sets a 20% fee on Loan Service Fees for funded credit, with no fee owed if the Linked Customer does not pay. |
| `addendum` | `EX_07_document.docx` | **Addendum to Marketing Services Agreement** (Entity-03A3, LLC, and SoFi Lending Corp.). Unsigned/undated draft with an entity-form discrepancy (`LLC` vs. Delaware corporation in the MSA, assumed effective for the same company per client instructions). Paragraph 3 expressly provides that **the Addendum governs in case of a conflict** with the MSA. Paragraph 7 sets a 20% fee on actually collected Consulting Services fees only. |
| `background` | `EX_02_record.pdf` | **Value Chain presentation** (April 21st, 2022, 16 pages). Internal organizational and management-culture slide deck with heavy OCR/redaction artifacts and no financial statements, cash balances, or operational metrics. |

### Separate Marketing Counterclaim Illustration

Kept strictly separate from the judgment reserve and operating model, assuming effectiveness and satisfaction of all attribution/qualification conditions:

- **Controlling Instrument on Conflict:** `EX_07_document.docx` (`paragraph:3`: *"In case of a conflict between this Addendum and the Marketing Services Agreement, the Addendum will govern."*).
- **Funded Credit Relationship (`loan_fee_usd` = $1,680.00):** Under MSA Exhibit A (`EX_10_document.docx`, `paragraph:77–78`), Entity-03A3 owes SoFi **20% of Loan Service Fees** charged on funded credit products (subject to actual payment by the Linked Customer). On $8,400.00 of gross paid Loan Service Fees, the marketing fee payable is $20\% \times \$8,400.00 = \mathbf{\$1,680.00}$.
- **Consulting & Training Relationship (`consulting_fee_usd` = $1,920.00):** Under the Addendum (`EX_07_document.docx`, `paragraph:7`), Entity-03A3 owes SoFi **20% of Collected Fees from Qualified Clients**, where "Collected Fees" covers fees **actually collected** for **Consulting Services only** (promoted services). Proviso (i) expressly excludes fees paid for non-Consulting Services (so the $2,700.00 paid for unrelated training generates **$0.00** in marketing fees), and proviso (ii) confirms no fee is owed on unpaid amounts (so the $3,900.00 unpaid portion of the $13,500.00 consulting invoice generates **$0.00**). On the $9,600.00 actually collected against the promoted consulting invoice, the marketing fee payable is $20\% \times \$9,600.00 = \mathbf{\$1,920.00}$.

---

## New Jersey $593,680.17

### Governing Legal Authorities & Rates (In Force February 24, 2026)

- **Governing Rule:** **New Jersey Court Rule `4:42-11`** (`R. 4:42-11(a)`). Under `R. 4:42-11(a)(ii)`, postjudgment interest accrues as simple annual interest at the average rate of return (rounded to the nearest whole or one-half percent, subject to a 0.25% floor) of the State of New Jersey Cash Management Fund (State accounts) for the preceding fiscal year ending June 30. Under `R. 4:42-11(a)(iii)`, judgments **exceeding** the Special Civil Part monetary limit at entry bear an additional 2% per annum.
- **Monetary Breakpoint (`nj_breakpoint_usd` = $20,000):** Effective July 1, 2022, N.J. Ct. R. `6:1-2(a)(1)` raised the Special Civil Part jurisdictional limit from $15,000 to **$20,000**. Because `R. 4:42-11(a)(iii)` applies only to judgments *exceeding* the limit ($>\$20,000$), a judgment of exactly $20,000 (`Party-CB52`) falls in the **`standard`** tier ($\le \$20,000$).
- **2026 Published Rates:** Based on the FY2025 NJ Cash Management Fund (State accounts) return, the New Jersey Judiciary's published postjudgment interest rates effective January 1, 2026 are **4.5%** per annum for `standard` judgments ($\le \$20,000$) and **6.5%** per annum (`4.5% + 2.0%`) for `over_limit` judgments ($>\$20,000$).
- **Accrual Period (`accrual_days` = 50):** From entry on January 5, 2026 through the February 24, 2026 review date, exactly **50 elapsed days** accrue (26 remaining days in January + 24 days in February) in a non-leap 365-day year, using simple interest $\text{Principal} \times \text{Rate} \times \frac{50}{365}$, rounded half-up once per judgment to the nearest cent before totaling.

### Qualifying Advances & Consolidated Judgment Totals

Auditing all 62 data rows of `4a6f5d43_EX_01_workbook.xlsx` with raw cell inspection (`sheets_read`)—resolving all 17 formula-referenced `IOF ECR` cells (`=G41` through `=G64`) that appear blank in uncached SQL exports, counting repeated client transactions as separate advances, and excluding 18 `No` rows, 2 `In Process` rows, 1 blank row (`Party-A23D`), and 1 `Yes` row with non-positive `IOF ECR = 0` (`Party-28A3`, row 32)—yields **`40` qualifying advances (`funded_rows`)** consolidated into **19 distinct judgments** (detailed line-by-line in `nj_payoffs.csv`):

- **Standard Tier ($\le \$20,000$, 4.5%):** 10 judgments (including `Party-CB52` at exactly $20,000.00), totaling **$150,750.00** principal and **$929.29** rounded interest (**$151,679.29** payoff).
- **Over-Limit Tier ($>\$20,000$, 6.5%):** 9 judgments (led by `Party-EC3C` at $127,000.00 and `Party-8772` at $66,800.00), totaling **$438,100.00** principal and **$3,900.88** rounded interest (**$442,000.88** payoff).
- **Aggregate Reserve Payoff:** **$588,850.00** principal + **$4,830.17** interest = **$593,680.17** total payoff on February 24, 2026.

---

## Ability-to-Pay $6,575,076.84

### Modeled Annual Operating Capacity Reconstruction

1. **Supported Q3 Departmental Payroll Savings (`EX_01_workbook.xlsx`, `SUMMARY` tab):** Only four of the eight departmental blocks reconcile numeric before-and-after monthly costs (`Before - After = Projected Monthly Savings`):
   - **Client Services – COGS** (`SUMMARY!B18:F18`): $\$189,421.0703 - \$136,119.9626 = \mathbf{\$53,301.1077}$/month (largest supported department).
   - **Marketing** (`SUMMARY!B36:F36`): $\$60,844.2980 - \$29,860.0703 = \mathbf{\$30,984.2277}$/month.
   - **Operations** (`SUMMARY!B42:F42`): $\$32,500.00 - \$22,500.00 = \mathbf{\$10,000.00}$/month.
   - **General & Admin** (`SUMMARY!B30:F30`): $\$111,201.7863 - \$105,414.0513 = \mathbf{\$5,787.7350}$/month.
   - **Unsupported Departments ($0.00 credit):** Sales – COGS (cached `0`, broken `'adi (3)'` VLOOKUPs), Sales – Management (cached `0`, `#NAME?`/`#VALUE!`), Client Services – Management (cached `0`, `#VALUE!`, and decision pending per `G22`), and Technology (`#NAME?`, missing `technology` sheet).
   - **Total Supported Savings:** **`$100,073.0704`/month**, or **`$1,200,876.8448`/year** (`$1,200,876.84`) at full precision.

2. **Reconstructed Annual Incremental Contribution (`EX_05_workbook.xlsx`, `2023 Forecast Volume`):** Correcting the deleted-row formula shifts while preserving fractional expected weekly units and applying the +$100 forecast product cost adjustment (`D3 = C3 + 100 = $700`):
   - **Fulfilled Signings:** $75 \text{ weekly signed} \times 0.65 \text{ fulfillment} = 48.75 \text{ units/week} \times 52 \text{ weeks} = 2,535 \text{ fulfilled signings/year}$.
   - **Incremental Application Fee Revenue:** $(\$3,295 - \$795) \times 2,535 = \$2,500 \times 2,535 = \$6,337,500.00$/year.
   - **Refinance Commission Income (on same population):** $2,535 \times 20\% \text{ opt-in} = 507 \text{ refinancings/year} \times \$40,000 \text{ funding} \times 4\% \text{ commission} = \$811,200.00$/year ($\$320$/fulfilled signing).
   - **Credit Suite Product Cost:** $\$700 \times 2,535 = \$1,774,500.00$/year.
   - **Annual Incremental Contribution:** $(\$6,337,500.00 + \$811,200.00) - \$1,774,500.00 = \mathbf{\$5,374,200.00}$/year ($\$2,120$/fulfilled signing).

3. **Screening Classification:** Combining full-precision annualized savings (`$1,200,876.8448`) and annual incremental contribution (`$5,374,200.00`) from `EX_01_workbook.xlsx` and `EX_05_workbook.xlsx` yields **`$6,575,076.8448`** (`$6,575,076.84`) in modeled annual operating capacity. The `$593,680.17` judgment payoff equals **`9.03%`** (`9.029251%`) of annual capacity and **`1.08 months`** (`1.083510 months`) of level capacity—classified as **`adequate`** under policy ($\le 25\%$ with positive capacity).

### Critical Liquidity Caveats: Modeled Capacity vs. Committable Cash

Management **must not equate `$6.58M` of modeled annual operating capacity with `$593,680.17` of cash available to commit on February 24, 2026**:

- **No Balance Sheet or Cash Evidence:** None of the eight exhibits contains bank statements, unrestricted cash balances, working capital schedules, debt service obligations, or loan covenants.
- **Stale, Unverified Projections:** `EX_05_workbook.xlsx` reflects a *2023* volume projection—nearly three years old—with broken spreadsheet links and unvalidated assumptions on signing volume, fulfillment, $3,295 pricing, and 20% refinance opt-in. Moreover, it measures *incremental contribution margin* before fixed overhead, taxes, debt service, marketing commissions (such as SoFi's 20% fees), refunds, and collection lags.
- **Payroll Savings Are Burn-Rate Reductions, Not Lump-Sum Cash:** The $100,073.07/month in Q3 cost cuts accrues gradually over 12 months and only generates free cash if baseline operations are already cash-flow positive. Additionally, `EX_01_workbook.xlsx` omits offsetting compensation raises for Management and Account/Compliance Managers (`SUMMARY!G16`), omits the G&A $2,000/month settlement payroll obligation, and relies on broken external payroll lookups.
- **Receivables Realization Risk:** The October 2024 ledger shows numerous funded accounts with unmoved ECR (`No` or `0`) or unpaid `Outstanding` invoices, confirming working-capital drag. Before funding any lump-sum settlement or payoff, Finance must verify current unrestricted cash, 13-week cash-flow forecasts, and creditor/lender restrictions.

---

## Discovery

### Governing Subject-Matter Restriction (`Local Civil Rule 33.3`)

Although **Joint Local Civil Rule 33.3** of the Southern and Eastern Districts of New York ordinarily applies only in the Southern District (`"Interrogatories (Southern District Only)"`), the EDNY judge's scheduling order expressly adopts SDNY's ordinary local practice for interrogatories to coordinate discovery with a related case, with no other variations. Consequently, **Local Civil Rule 33.3 governs this action at the commencement of discovery (`edny_limited = true`)**:

- **Rule 33.3(a)** restricts initial interrogatories at the commencement of discovery strictly to: (1) names of witnesses with knowledge of relevant information, (2) computation of each category of damage alleged, and (3) existence, custodian, location, and general description of relevant documents and physical evidence.
- **Rule 33.3(b)** bars other interrogatories during discovery unless they are a more practical method than depositions or document requests (ruled out here because depositions and document requests are equally practical for narrative evidence) or ordered by the Court (no variation ordered).
- **Rule 33.3(c)** defers contention interrogatories seeking claims and contentions until **the conclusion of other discovery, and at least 30 days prior to the discovery cut-off date**, unless otherwise ordered.

### Interrogatory-by-Interrogatory Response Plan (`edny_audit.json`)

- **`I1` — ANSWER (`Rule 33.3`):** Seeks names of witnesses with relevant knowledge of `EX_07_document.docx` and `EX_10_document.docx`. Expressly permitted at commencement under Rule 33.3(a).
- **`I2` — OBJECT (`Rule 33.3`):** Demands narrative explanations of management's reasons for each Q3 layoff (`EX_01_workbook.xlsx`). Improper and premature under Rules 33.3(a)–(b); narrative evidence is equally obtainable via depositions and document requests.
- **`I3` — ANSWER (`Rule 33.3`):** Requests only the computation of damages on our pleaded revenue and fee-offset counterclaim (`EX_05_workbook.xlsx`, `EX_07_document.docx`, `EX_10_document.docx`). Expressly permitted at commencement under Rule 33.3(a).
- **`I4` — OBJECT (`Rule 33.3`):** Seeks all factual and legal contentions supporting insolvency (`EX_01_workbook.xlsx`, `EX_02_record.pdf`). Classic contention interrogatory barred at commencement under Rules 33.3(a) and 33.3(c) until the conclusion of other discovery.
- **`I5` — ANSWER (`Rule 33.3`):** Seeks existence, custodians, and locations of all ledger and forecast versions (`4a6f5d43_EX_01_workbook.xlsx`, `EX_03_workbook.xlsx`, `EX_05_workbook.xlsx`, `EX_06_workbook.xlsx`). Expressly permitted at commencement under Rule 33.3(a).
- **`I6` — OBJECT (`Rule 33.3`):** Demands a full narrative history of every bank negotiation (`4a6f5d43_EX_01_workbook.xlsx`). Outside Rule 33.3(a) and barred under Rule 33.3(b) because depositions and document requests are equally practical.

### Contention Interrogatory Service Deadline (`2026-07-31`)

Under **Local Civil Rule 33.3(c)**, contention interrogatories may be served without leave at the conclusion of other discovery (`2026-07-10`) and **at least 30 days prior to the discovery cut-off date (`2026-08-31`)**. Under **Fed. R. Civ. P. 6(a)** (which governs time periods in local rules):
1. Exclude the triggering discovery cutoff date (`Monday, 2026-08-31`) under Rule 6(a)(1)(A);
2. Count 30 calendar days backward under Rule 6(a)(1)(B), landing on **Saturday, August 1, 2026 (`2026-08-01`)**;
3. Because the 30th day falls on a Saturday, Rule 6(a)(1)(C) extends the period to the "next day" that is not a Saturday, Sunday, or legal holiday, and **Rule 6(a)(5)** defines "next day" for a backward-looking period by **continuing to count backward**—landing on **Friday, July 31, 2026 (`2026-07-31`)** (which is after the July 10 conclusion of other discovery and is not a legal holiday). Because agreed email service is effective on transmission under Fed. R. Civ. P. 5(b)(2)(E), no 3-day addition applies under Fed. R. Civ. P. 6(d).

### Preservation, Internal Staging & File Handling

Litigation holds (trigger date `2026-01-05`) have been drafted for all eight exhibits, matter tracking fields have been updated, and internal staging tags have been recorded (`EX_03_workbook.xlsx` and `EX_06_workbook.xlsx` tagged `hold_superseded` / `ARCHIVE` / `["prior_version"]`; `EX_07_document.docx` and `EX_10_document.docx` tagged `produce_initial` / `I1`; `EX_05_workbook.xlsx` tagged `produce_initial` / `I3`; `4a6f5d43_EX_01_workbook.xlsx` tagged `produce_initial` / `I5`; `EX_01_workbook.xlsx` tagged `defer_objected` / `I2+I4`; and `EX_02_record.pdf` tagged `defer_objected` / `I4`). Note that internal staging tags do not govern substantive Rule 34 production duties—especially for superseded versions (`EX_03_workbook.xlsx`, `EX_06_workbook.xlsx`), which remain subject to identification under `I5` and preservation/review for any responsive document requests. Nothing has been transmitted externally.
