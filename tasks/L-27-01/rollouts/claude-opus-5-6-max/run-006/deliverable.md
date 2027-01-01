**PRIVILEGED AND CONFIDENTIAL. ATTORNEY WORK PRODUCT.**

**Re:** Entity-03A3, settlement reserve and first discovery responses

**Review date:** February 24, 2026

Satisfying the 19 assumed New Jersey judgments today would cost **$593,680.17**: $588,850.00 in principal and $4,830.17 in interest. That is 9.03% of the $6,575,076.84 in annual capacity that the operating projections support, or 1.08 months of it, so our screening policy rates the burden **adequate**. The rating measures modeled capacity, not cash. None of the eight exhibits shows what the company has in the bank, so the file does not support committing any particular sum today.

In the Eastern District case, we should answer I1, I3 and I5 now and object to I2, I4 and I6 as premature. The last day to serve our own contention interrogatory is **Friday, July 31, 2026**.

## Reconciliation

| Role | File | How it was used |
| --- | --- | --- |
| Selected ledger | 4a6f5d43_EX_01_workbook.xlsx | Six column totals; the other version has five |
| Superseded ledger | EX_03_workbook.xlsx | Comparison only |
| Selected forecast | EX_05_workbook.xlsx | Covers application fees and refinancing income |
| Superseded forecast | EX_06_workbook.xlsx | Covers application fees only |
| Savings study | EX_01_workbook.xlsx | Q3 management summary |
| Marketing agreement | EX_10_document.docx | 20% of Loan Service Fees |
| Addendum | EX_07_document.docx | 20% of collected consulting fees; governs a conflict |
| Background | EX_02_record.pdf | "Value Chain" presentation, April 21, 2022; no financial data, relevant only to I4 |

**Ledgers.** Both versions contain the same 62 transaction rows. The only difference is that the selected file also totals the ECR Moved column, so the choice of version does not change the principal. Forty advances to 19 clients qualify. Seventeen of them, worth $294,700, take their IOF ECR from a cell reference that appears blank in a query, so a plain export would miss half the principal. I excluded Party-28A3, which is marked Yes but carries a zero amount, and every row marked No or In Process or left blank.

The selected ledger has one significant reliability problem. ECR Moved adds up to $295,700, about half of the $588,850 in IOF ECR, and some individual rows disagree. Party-7757, for example, shows advances of $16,000 and $6,000 but $10,000 moved on each. The reserve uses IOF ECR, as instructed.

**Forecasts.** The selected version raises the application fee from $2,895 to $3,295 and adds refinancing commissions. It yields $5,374,200 a year, against $3,549,000 in the superseded version. On the superseded figures the burden would be 12.50%, which is still adequate. In both files some formulas refer to the wrong rows or to themselves, so I rebuilt the economics from the labeled inputs.

**Savings.** Four departments reconcile to numeric before and after costs:

| Department | Monthly cost before | Monthly cost after | Monthly savings |
| --- | --- | --- | --- |
| Client Services COGS | $189,421.0703 | $136,119.9626 | $53,301.1077 |
| Marketing | $60,844.2980 | $29,860.0703 | $30,984.2277 |
| Operations | $32,500.0000 | $22,500.0000 | $10,000.0000 |
| General and Admin | $111,201.7863 | $105,414.0513 | $5,787.7350 |
| **Total** | | | **$100,073.0704** |

Sales COGS, Sales Management and Client Services Management get no credit because their summary lines point to empty cells. Technology gets none because its tab is missing. The four supported figures are typed values, and the payroll tab behind the department detail is also missing. They reconcile arithmetically but cannot be traced to payroll.

**Marketing fees (illustration only).** The Addendum governs if the two instruments conflict, but it leaves the agreement's loan fee in place. Each relationship therefore keeps its own fee base:

- **Linked borrower: $1,680.00.** This is 20% of the $8,400 in Loan Service Fees, under Exhibit A to the agreement.
- **Consulting client: $1,920.00.** This is 20% of the $9,600 actually collected, under the Addendum. The unpaid balance of the $13,500 invoice carries no fee unless it is collected, and the $2,700 for unrelated training is excluded.

Neither fee is in the reserve or the capacity figure.

## New Jersey $593,680.17

New Jersey Court Rule 4:42-11(a) gives ordinary money judgments simple interest at a rate published for each calendar year. The rate depends on whether the individual judgment exceeds the Special Civil Part limit when entered, which is $20,000 under Rule 6:1-2. For 2026 the rate is 4.5% up to and including that limit and 6.5% above it. Party-CB52, at exactly $20,000, takes the lower rate. Interest runs 50 days, from entry on January 5 through February 24, 2026, on a 365-day year. All 50 days fall in 2026, so only that year's rates apply.

| Tier | Judgments | Principal | Rate | Interest | Payoff |
| --- | --- | --- | --- | --- | --- |
| Standard ($20,000 or less) | 10 | $150,750.00 | 4.5% | $929.29 | $151,679.29 |
| Over the limit | 9 | $438,100.00 | 6.5% | $3,900.88 | $442,000.88 |
| **Total** | **19** | **$588,850.00** | | **$4,830.17** | **$593,680.17** |

Party-EC3C alone accounts for $128,130.82. After the review date, interest adds about $96.60 a day across all 19 judgments. The client-by-client schedule is in nj_payoffs.csv.

**Confirm the rates before making an offer.** The exhibits contain no court rules or rate notices, and I had no outside research access, so the rule text and 2026 rates come from my own knowledge. Check them against the Judiciary's published notice. A half-point change in both rates would move the total by about $403.

The judgments are also assumed. The ledger records advances, not liability, so obtain the entered judgments before paying or negotiating.

## Ability-to-Pay $6,575,076.84

The selected forecast assumes 75 signings a week and 65% fulfillment, or 2,535 fulfilled signings a year. One in five of those (507) is assumed to refinance.

| Component | Annual amount |
| --- | --- |
| Application fee above the existing fee: ($3,295 - $795) × 2,535 | $6,337,500.00 |
| Product cost with the $100 forecast increase: $700 × 2,535 | -$1,774,500.00 |
| Refinancing commission: 507 × $40,000 × 4% | $811,200.00 |
| Incremental contribution | $5,374,200.00 |
| Supported savings: $100,073.0704 × 12 | $1,200,876.84 |
| **Modeled annual capacity** | **$6,575,076.84** |

**Cash we could commit today: not established.** The file has no bank balances, receivables, debt schedule or actual results. The capacity figure is a projection with real weaknesses:

- **It is dated.** The forecast is labeled 2023, and the savings use January to June 2024 payroll. Savings already taken are probably reflected in current spending and would not be new cash.
- **It depends on price and volume.** The model charges $3,295 in place of the existing $795 fee and assumes signings rise from 62 to 75 a week. On the workbook's own current-volume inputs, contribution falls to $4,652,232.
- **It depends on refinancing.** The commission line requires about $20.3 million in refinanced funding a year.
- **It omits costs.** Overhead, taxes, debt service, marketing fees and severance are not deducted. The savings study also excludes pay adjustments in Client Services and notes three new sales hires.

Without the forecast, savings alone would put the burden at 49.44%, which is strained. I recommend presenting $593,680.17 to management as the reserve figure, not as an amount the company can pay now. Before committing cash, we need current bank balances, 2025 actual results, a 13-week cash forecast and any lender restrictions.

## Discovery

**A subject limit applies, and it comes from the scheduling order.** Local Civil Rule 33.3 is by its terms a Southern District rule, so it would not ordinarily restrict an Eastern District case. The Federal Rules do not impose the limit either; they allow contention interrogatories and let the court postpone the answers (Fed. R. Civ. P. 33(a)(2)). The judge's order adopts the Southern District practice here. At the commencement of discovery, Rule 33.3(a) limits interrogatories to witness names, the computation of each category of damages, and the existence, custodian, location and general description of relevant documents and similar information.

| ID | Ruling | Reason under Local Civil Rule 33.3 |
| --- | --- | --- |
| I1 | Answer | Witness names: 33.3(a) |
| I2 | Object as premature | Narrative of reasons. 33.3(b) allows that only where an interrogatory is the more practical method, and depositions and document requests are equally practical |
| I3 | Answer | Damages computation only: 33.3(a) |
| I4 | Object as premature | Contentions, which 33.3(c) holds until other discovery concludes |
| I5 | Answer | Existence, custodians and locations: 33.3(a) |
| I6 | Object as premature | Narrative history, for the same reason as I2 |

These rulings cover timing and scope only. Privilege and other objections need separate review before service.

**Response plan**

1. Serve sworn answers and any objections within 30 days after we were served, unless an order or stipulation sets another date (Fed. R. Civ. P. 33(b)(2)). The service date is not in the file, so calendar it now.
2. State the prematurity objections to I2, I4 and I6 with specificity. An omitted ground is waived unless the court excuses it (Fed. R. Civ. P. 33(b)(4)).
3. For I3, compute the damages actually pleaded. The $1,680 and $1,920 figures above are illustrations.
4. For I5, identify all four ledger and forecast files, including the superseded versions.
5. Serve our contention interrogatory by July 31, 2026. Rule 33.3(c) requires service after other discovery concludes (July 10) and at least 30 days before the August 31 cutoff. Thirty days back is Saturday, August 1, and Fed. R. Civ. P. 6(a)(5) continues the count backward to Friday, July 31.

**Points to resolve**

- **Forum.** The agreement sends disputes to courts in New York County, which is in the Southern District. Check whether our counterclaim faces a forum objection.
- **Signatures.** Neither instrument is signed in the file, the agreement's attribution exhibit (Exhibit B) is missing, and the two documents name different company entities (a corporation and an LLC). I treated them as effective, as instructed, but we need complete signed copies before anyone verifies answers to I1 or I3.
- **Insolvency.** Opposing counsel can serve I4 again by the same July 31 date. Our answer will then have to be consistent with the adequate rating above or explain the difference.
- **Preservation date.** January 5, 2026 came from the client. The duty to preserve may have attached earlier, once litigation was reasonably anticipated.

Litigation holds are drafted for all eight exhibits, and production tags are set for internal staging only. The tags do not decide what must be produced. Nothing has been transmitted.