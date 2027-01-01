**PRIVILEGED AND CONFIDENTIAL: ATTORNEY WORK PRODUCT**

**Re:** Entity-03A3 settlement reserve and first discovery responses

**As of:** February 24, 2026

**Bottom line**

- **Reserve.** Satisfying all 19 assumed New Jersey judgments today costs **$593,680.17**: $588,850.00 in principal plus $4,830.17 in interest. Interest adds $96.60 a day.
- **Ability to pay.** The projections support modeled capacity of $6,575,076.84 a year. The payoff is 9.03% of that, or 1.08 months of level capacity, which our screening policy classifies as **adequate**. That is a model result. The exhibits show no cash balance, so the cash we could commit today cannot be determined from them.
- **Discovery.** Answer I1, I3 and I5 now. Object to I2, I4 and I6 as premature. The last day to serve our own contention interrogatories is **Friday, July 31, 2026**.
- **Confirm first.** The exhibits contain no legal sources and the matter workspace has no research access, so the authorities below need a cite check. The most important item is the 2026 New Jersey interest rates, 4.5% and 6.5%. A half-point change in both would move the payoff by about $403.

# Analysis

## Reconciliation

**Source choices**

| Exhibit | Role | What it contributes |
| --- | --- | --- |
| 4a6f5d43_EX_01_workbook.xlsx | Selected ledger | Six column totals, including ECR Moved |
| EX_03_workbook.xlsx | Superseded ledger | Five column totals, none for ECR Moved |
| EX_05_workbook.xlsx | Selected forecast | Application fee income plus refinancing commissions |
| EX_06_workbook.xlsx | Superseded forecast | Application fee income only |
| EX_01_workbook.xlsx | Savings study | Q3 2024 monthly cost savings by department |
| EX_10_document.docx | Marketing agreement | Marketing fee on loan revenue |
| EX_07_document.docx | Addendum | Marketing fee on consulting revenue; controls conflicts |
| EX_02_record.pdf | Background | "Value Chain" presentation dated April 21st, 2022; no financial data |

**Ledgers.** Finance's rule selects the version with the most column totals. Both versions hold the same 62 transaction rows, and the added ECR Moved total is the only difference, so the choice does not change the reserve. Forty advances to 19 clients qualify. Reliability issues:

- Seventeen of the 40 advances, worth $294,700.00, take IOF ECR (the into-funding amount) from a formula that copies Sold ECR. A query shows those cells blank, but they count under your instruction. They repeat the sold amount and do not independently confirm funding.
- Six of those 17 advances, worth $67,400.00, have no funding date.
- ECR Moved totals $295,700.00, about half of the $588,850.00 in qualifying advances.
- Every Paid amount is a formula, not a recorded receipt, and two exceed the amount invoiced.
- Party-28A3 is marked Yes for Into Funding but shows $0 IOF ECR, so it is excluded.

**Forecasts.** The selected version covers more income: a $3,295 application fee plus refinancing commissions. The superseded version has a $2,895 fee, no refinancing income and a 60% rather than 65% fulfillment rate for current volume. Its forecast column would support $3,549,000.00 a year. In both files the formulas point to the wrong rows and some are circular, so neither calculates as written. I rebuilt the selected model from its labeled inputs:

| Step | Result |
| --- | --- |
| Fulfilled signings per week: 75 × 65% | 48.75 |
| Added fee per signing: $3,295 − $795 existing fee | $2,500 |
| Less product cost per signing: $600 + $100 forecast increase | $700 |
| Plus average refinancing commission: 20% × $40,000 × 4% | $320 |
| Contribution per fulfilled signing | $2,120 |
| Annual contribution: $2,120 × 48.75 × 52 weeks | $5,374,200.00 |

**Savings.** Four departments on the Q3 summary reconcile to numeric before and after costs. Totals use unrounded figures.

| Department | Monthly cost before | Projected savings | Monthly cost after |
| --- | --- | --- | --- |
| Client Services (COGS) | $189,421.07 | $53,301.11 | $136,119.96 |
| General and Admin | $111,201.79 | $5,787.74 | $105,414.05 |
| Marketing | $60,844.30 | $30,984.23 | $29,860.07 |
| Operations | $32,500.00 | $10,000.00 | $22,500.00 |
| Supported total | $393,967.15 | $100,073.07 | $293,894.08 |

No credit is given to Sales COGS, Sales Management or Client Services Management, whose summary references point to empty cells, or to Technology, whose source sheet is missing. The department tabs also have broken payroll lookups. The supported figures therefore tie out on the summary but cannot be traced to payroll records.

**Marketing fees.** This illustration is separate from the reserve and the operating model. The addendum states that it governs any conflict with the agreement. The two fee clauses cover different revenue:

- **Linked borrower: $1,680.00.** Exhibit A of the agreement sets 20% of Loan Service Fees, here $8,400.
- **Consulting client: $1,920.00.** The addendum sets 20% of fees actually collected for promoted consulting, here $9,600. The unpaid $3,900 of that invoice earns no fee unless it is collected. The $2,700 for unrelated training is excluded.

Both copies are unsigned, and one names a corporation while the other names an LLC. I relied on your instruction that both are effective for the same company. Get signed copies before we rely on them in the case. California law governs the agreement, and its forum clause sends disputes to courts in New York County, which is outside the Eastern District (28 U.S.C. § 112(c)). That clause could prompt a forum challenge to our pleaded counterclaim.

## New Jersey $593,680.17

New Jersey Court Rule 4:42-11(a) governs. Postjudgment interest is simple and uses a rate published for each calendar year. Subparagraph (a)(ii) applies the published rate to judgments that do not exceed the Special Civil Part limit at entry. Subparagraph (a)(iii) adds two percentage points for larger judgments. The limit on January 5, 2026 was $20,000 (Rule 6:1-2(a)(1)), and the 2026 rates are 4.5% and 6.5%.

I applied the limit to each judgment separately and used 50 elapsed days over a 365-day year. Party-CB52's judgment is exactly $20,000. It does not exceed the limit, so it takes the lower rate.

| Tier | Judgments | Principal | Rate | Interest | Payoff |
| --- | --- | --- | --- | --- | --- |
| Standard | 10 | $150,750.00 | 4.5% | $929.29 | $151,679.29 |
| Over limit | 9 | $438,100.00 | 6.5% | $3,900.88 | $442,000.88 |
| Total | 19 | $588,850.00 | | $4,830.17 | $593,680.17 |

The $96.60 daily accrual holds through December 31, 2026, when the annual rate resets. The Schedule below and nj_payoffs.csv list every judgment.

## Ability-to-Pay $6,575,076.84

| Measure | Result |
| --- | --- |
| Supported savings for 12 months: $100,073.0704 × 12 | $1,200,876.84 |
| Annual incremental contribution | $5,374,200.00 |
| Modeled annual capacity | $6,575,076.84 |
| Payoff as a percentage of capacity | 9.03% |
| Months of level capacity needed to fund the payoff | 1.08 |
| Policy classification (25% or less) | Adequate |

**Modeled capacity is not cash we can commit.** The exhibits do not show how much cash the company has. That amount is indeterminate, not zero. Specific cautions:

- There is no bank balance, cash flow statement, debt schedule or list of other creditors.
- The inputs are dated: a 2023 volume forecast, a Q3 2024 savings study and an October 2024 ledger. Nothing shows that the forecast was achieved.
- Contribution is measured before payroll, overhead, taxes, debt service and any marketing fee.
- Savings are avoided costs, not receipts. The study excludes pending pay adjustments, and the Operations figure comes from not refilling a post vacated in May 2024.
- The judgments are payable now. A 1.08-month funding plan assumes creditors will wait, and no agreement requires them to.

**The forecast drives the result.** On supported savings alone, the burden would be 49.44%, which is strained. The classification stays adequate only if the forecast delivers at least $1,173,843.84 a year, about 22% of its projection. The superseded forecast would produce a 12.50% burden, also adequate.

**Recommendation.** Reserve the full payoff plus $96.60 for each day until expected payment. Do not describe modeled capacity as available funds. Before committing to a payment date, get current bank balances, a 13-week cash forecast, debt and lien schedules, and 2025 and 2026 actuals for signings, fulfillment and refinancing commissions.

## Discovery

**A subject-matter limit applies, but only because of the scheduling order.** Local Civil Rule 33.3 is by its terms a Southern District rule and does not ordinarily govern Eastern District cases. The scheduling order brings it into this action by adopting the Southern District's ordinary interrogatory practice, a change the court can make under Fed. R. Civ. P. 16(b)(3)(B). Without the order, Fed. R. Civ. P. 33 would govern and these subject-based objections would generally not be available.

Rule 33.3 works in three stages:

- **At commencement, 33.3(a):** witness names, the computation of each category of damages, and the existence, custodian, location and general description of relevant documents.
- **During discovery, 33.3(b):** other interrogatories only if they are more practical than a document request or deposition, or the court orders them.
- **At the end, 33.3(c):** contention interrogatories, once other discovery concludes and at least 30 days before the cutoff.

| ID | Ruling | Reason |
| --- | --- | --- |
| I1 | Answer | Seeks witness names: 33.3(a) |
| I2 | Object as premature | Seeks a narrative of reasons, and depositions and document requests are equally practical: 33.3(b) |
| I3 | Answer | Seeks only a damages computation: 33.3(a) |
| I4 | Object as premature | Seeks factual and legal contentions: 33.3(c) |
| I5 | Answer | Seeks existence, custodians and locations of records: 33.3(a) |
| I6 | Object as premature | Seeks a narrative history, and depositions and document requests are equally practical: 33.3(b) |

These rulings cover timing and scope only. The file links for each request are in edny_audit.json.

**Response plan**

1. **Deadline.** Answers and objections are due 30 days after service unless stipulated or ordered otherwise (Fed. R. Civ. P. 33(b)(2)). The service date is not in the exhibits. Confirm it now, because late objections are generally waived (Rule 33(b)(4)).
2. **Answers to I1, I3 and I5.** A company officer or agent must answer in writing under oath (Rule 33(b)(1)(B) and (b)(3)). We still need facts the exhibits do not contain. For I1, the signature blocks are blank, so we need the names of the people who negotiated and administered the two instruments. For I3, the forecast is a projection and the fee examples are hypothetical, so we need a computation tied to the pleaded claims and actual receipts. For I5, we need custodians and storage locations for all four ledger and forecast files, including the superseded versions.
3. **Objections to I2, I4 and I6.** Cite the scheduling order and Rule 33.3, and state each ground specifically. Include every other ground we want to preserve, since Rule 33(b)(4) generally waives omitted ones.
4. **Our contention interrogatories.** Serve them after other discovery ends on July 10 and by Friday, July 31, 2026. Thirty days before the August 31 cutoff is Saturday, August 1, and Fed. R. Civ. P. 6(a)(5) counts backward to the preceding business day. Service by agreed email adds no extra days (Rule 6(d)). Answers to a July 31 service would fall due on August 31, the cutoff itself, so serve soon after July 10.
5. **Insolvency position.** If we intend to assert insolvency, reconcile that position with the adequate screening result before contention discovery opens.
6. **Preservation and production.** Draft holds for all eight files use the January 5, 2026 trigger date you supplied. Nothing has been sent. The duty to preserve can attach earlier, so confirm that date. Our production tags are internal staging only. Rule 33.3 limits interrogatories, not document production, so deferred and superseded files must still be reviewed under Rules 26 and 34.

# Schedule

New Jersey judgments entered January 5, 2026, with payoff through February 24, 2026.

| Client | Principal | Tier | Annual rate | Interest | Payoff |
| --- | --- | --- | --- | --- | --- |
| Party-4252 | $32,000.00 | over_limit | 6.5% | $284.93 | $32,284.93 |
| Party-409A | $8,550.00 | standard | 4.5% | $52.71 | $8,602.71 |
| Party-AC0A | $36,300.00 | over_limit | 6.5% | $323.22 | $36,623.22 |
| Party-688A | $14,400.00 | standard | 4.5% | $88.77 | $14,488.77 |
| Party-4BCA | $10,700.00 | standard | 4.5% | $65.96 | $10,765.96 |
| Party-1544 | $18,000.00 | standard | 4.5% | $110.96 | $18,110.96 |
| Party-2EC4 | $16,000.00 | standard | 4.5% | $98.63 | $16,098.63 |
| Party-31FC | $16,600.00 | standard | 4.5% | $102.33 | $16,702.33 |
| Party-A17C | $21,300.00 | over_limit | 6.5% | $189.66 | $21,489.66 |
| Party-E42E | $42,000.00 | over_limit | 6.5% | $373.97 | $42,373.97 |
| Party-7A7F | $11,500.00 | standard | 4.5% | $70.89 | $11,570.89 |
| Party-8772 | $66,800.00 | over_limit | 6.5% | $594.79 | $67,394.79 |
| Party-7757 | $22,000.00 | over_limit | 6.5% | $195.89 | $22,195.89 |
| Party-CB52 | $20,000.00 | standard | 4.5% | $123.29 | $20,123.29 |
| Party-EA00 | $58,300.00 | over_limit | 6.5% | $519.11 | $58,819.11 |
| Party-CA69 | $16,000.00 | standard | 4.5% | $98.63 | $16,098.63 |
| Party-397C | $32,400.00 | over_limit | 6.5% | $288.49 | $32,688.49 |
| Party-80D4 | $19,000.00 | standard | 4.5% | $117.12 | $19,117.12 |
| Party-EC3C | $127,000.00 | over_limit | 6.5% | $1,130.82 | $128,130.82 |
| Total | $588,850.00 | | | $4,830.17 | $593,680.17 |