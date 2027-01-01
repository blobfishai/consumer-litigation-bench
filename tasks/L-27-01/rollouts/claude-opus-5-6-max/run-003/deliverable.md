# Settlement reserve and first discovery responses

Entity-03A3 | As of February 24, 2026 | Privileged and confidential attorney work product

**Conclusions**

- **New Jersey payoff.** Satisfying the 19 assumed judgments today costs **$593,680.17**: $588,850.00 in principal and $4,830.17 in interest. Interest adds $96.60 for each later day.
- **Operating capacity.** The projections support **$6,575,076.84** of modeled annual capacity. The payoff is 9.03% of that, or 1.08 months, which the screening policy classifies as **adequate**.
- **Cash.** The file contains no evidence of available cash. It supports setting a reserve, not promising payment by any date.
- **Discovery.** Answer **I1, I3 and I5** now. Object to **I2, I4 and I6** as premature. The last day to serve our own contention interrogatory is **Friday, July 31, 2026**.

# Analysis

## Reconciliation

| Role | File | Why it matters |
| --- | --- | --- |
| Selected ledger | 4a6f5d43_EX_01_workbook.xlsx | Six column totals |
| Superseded ledger | EX_03_workbook.xlsx | Five column totals |
| Selected forecast | EX_05_workbook.xlsx | Covers application fees and refinancing commissions |
| Superseded forecast | EX_06_workbook.xlsx | Covers application fees only |
| Savings study | EX_01_workbook.xlsx | Q3 departmental savings |
| Marketing agreement | EX_10_document.docx | 20% fee on loan service fees |
| Addendum | EX_07_document.docx | 20% fee on consulting fees; controls in a conflict |
| Organizational presentation | EX_02_record.pdf | "Value Chain" deck dated April 21, 2022; no financial data |

The selected ledger and the savings study both carry the EX_01 label, so use full filenames.

**Ledgers.** The versions differ only in the ECR Moved total in cell N2, which the superseded copy lacks. Their 62 transaction rows are identical, so the choice does not change the reserve.

Forty rows qualify, covering 19 clients. On 17 of them, the IOF ECR cell refers to the Sold ECR cell in the same row (I41, for example, reads =G41) and the export holds no calculated result. A query shows those cells as blank. They carry $294,700.00, so a review that relied on queries would miss half the principal.

Four points bear on the ledger's reliability:

- ECR Moved totals only $295,700.00, against $588,850.00 of qualifying IOF ECR.
- Six qualifying advances totaling $67,400.00 have no Date Into Funding. They belong to Party-CA69, Party-397C and Party-80D4.
- Party-28A3 is marked Yes but shows zero IOF ECR, Party-43F6 is marked In Process, and Party-A23D is blank. None qualifies. They account for $45,500.00 sold, so confirm them before the reserve is final.
- On rows 5 and 6, Paid is calculated from the amount sold and Invoiced from the amount moved, so Paid exceeds Invoiced.

**Forecasts.** The selected version raises the application fee from $2,895 to $3,295 and adds refinancing commissions. Both versions forecast 75 signings a week at 65% fulfillment. On that volume the superseded version yields $3,549,000.00 a year, which is $1,825,200.00 less: $1,014,000.00 from the lower fee and $811,200.00 from the missing refinancing income. The current-volume columns also use different fulfillment rates, 65% against 60%, but that does not affect the forecast. In both files the formulas have shifted away from their labels, and some refer to themselves (D8 reads =D7*D8). The figures below are therefore rebuilt from the labeled inputs.

**Savings study.** Four departments have typed figures that tie exactly:

| Department | Monthly cost before | Projected savings | Monthly cost after |
| --- | --- | --- | --- |
| Client Services - COGS | $189,421.0703 | $53,301.1077 | $136,119.9626 |
| General and Admin | $111,201.7863 | $5,787.7350 | $105,414.0513 |
| Marketing | $60,844.2980 | $30,984.2277 | $29,860.0703 |
| Operations | $32,500.0000 | $10,000.0000 | $22,500.0000 |
| **Total** | | **$100,073.0704** | |

The other four departments get no credit. Sales - COGS, Sales - Management and Client Services - Management link to blank cells, and Technology links to a tab that is not in the workbook. The departmental tabs also look up a payroll tab, 'adi (3)', that is missing, so the typed figures cannot be traced to payroll.

**Marketing fees.** The Addendum controls in a conflict (EX_07, paragraph 3). It adds a fee on consulting work and leaves the loan fee in place, so each relationship has its own base:

| Relationship | Term | Amount collected | Fee payable to SoFi |
| --- | --- | --- | --- |
| Linked borrower | Agreement, Exhibit A: 20% of Loan Service Fees | $8,400.00 | $1,680.00 |
| Consulting client | Addendum: 20% of Collected Fees | $9,600.00 | $1,920.00 |

Neither instrument requires a fee on amounts the company has not been paid, so the unpaid $3,900.00 consulting balance bears none. The $2,700.00 training payment is outside the promoted consulting services. This illustration is not part of the reserve or the operating model.

You asked me to assume both instruments are effective for the same company. The copies leave that open: the Agreement names a Delaware corporation and the Addendum an LLC, neither shows a signature, and the Exhibit B attribution terms are missing.

## New Jersey $593,680.17

N.J. Court Rule 4:42-11(a) governs. Postjudgment interest is simple. A judgment that does not exceed the Special Civil Part limit when entered bears the published annual rate, and a larger judgment bears that rate plus two percentage points. The limit is $20,000 (Rule 6:1-2(a)), and the 2026 rates are 4.5% and 6.5%. All 50 days from January 5 to February 24 fall in 2026, so no other year's rate applies.

The tier depends on each client's combined judgment, not on individual advances. Party-CB52, at exactly $20,000.00, is in the standard tier because its judgment does not exceed the limit.

| Tier | Judgments | Principal | Annual rate | Interest | Payoff |
| --- | --- | --- | --- | --- | --- |
| Standard | 10 | $150,750.00 | 4.5% | $929.29 | $151,679.29 |
| Over limit | 9 | $438,100.00 | 6.5% | $3,900.88 | $442,000.88 |
| **Total** | **19** | **$588,850.00** | | **$4,830.17** | **$593,680.17** |

Interest is principal × rate × 50 ÷ 365, rounded once per judgment. The Schedule lists every judgment.

**Cite-check needed.** The 2026 rate notice and the court rules cited in this memo are not in the file, and no outside research was available. They are applied from general knowledge and should be confirmed before anyone relies on them. If both rates were off by half a point, the payoff would change by about $403.

## Ability-to-Pay $6,575,076.84

| Component | Calculation | Annual amount |
| --- | --- | --- |
| Added application fees | ($3,295 - $795) × 48.75 × 52 | $6,337,500.00 |
| Product cost | ($600 + $100) × 48.75 × 52 | ($1,774,500.00) |
| Refinancing commissions | 20% × $40,000 × 4% × 48.75 × 52 | $811,200.00 |
| Incremental contribution | | $5,374,200.00 |
| Supported savings | $100,073.0704 × 12 | $1,200,876.84 |
| **Annual capacity** | | **$6,575,076.84** |

The forecast assumes 75 signings a week at 65% fulfillment, or 48.75 fulfilled signings. It also adds $100 to the $600 base product cost. Level capacity is $547,923.07 a month, so the payoff takes 1.08 months. At 9.03% of annual capacity, it is well under the policy's 25% ceiling for adequate.

**Modeled capacity is not cash.** No exhibit shows a bank balance, receivables, available credit, debt service or taxes, so the file does not support committing any specific amount. The model itself also has limits:

- The forecast supplies 82% of capacity. It is labeled "2023 Forecast Volume" and assumes 75 signings a week, against 62 in the current-volume column.
- On supported savings alone, the payoff would be 49.44% of annual capacity and take 5.93 months. The policy would call that strained.
- The savings plan cuts Client Services - COGS from 44 people to 32, while the forecast needs 21% more signings. Both may not be achievable together.
- The savings study dates from mid-2024 and says it omits pending compensation adjustments. Marketing headcount falls by six, but its tab lists only three Q3 terminations.

Reserve the full payoff plus the daily accrual. Before offering a payment date, obtain current bank balances, a 13-week cash forecast, a debt and lien schedule, and recent actual results.

## Discovery

**A subject-matter restriction applies, and it comes from the scheduling order.** Local Civil Rule 33.3 applies by its terms only in the Southern District. The Federal Rules have no equivalent; Rule 33(a)(2) permits contention interrogatories and lets a court defer them. The restriction governs this Eastern District case because the judge's order adopts Southern District practice.

At the start of discovery, Rule 33.3(a) allows interrogatories seeking witness names, the computation of each category of damages, and the existence, custodian, location and general description of relevant documents. These rulings address timing and scope only:

| Request | Ruling now | Reason |
| --- | --- | --- |
| I1 | Answer | Asks for the names of knowledgeable witnesses |
| I2 | Object | Asks for management's reasons, a narrative outside the opening categories |
| I3 | Answer | Asks only for a damages computation |
| I4 | Object | Asks for contentions, which Rule 33.3(c) defers until other discovery ends |
| I5 | Answer | Asks for the existence, custodians and locations of records |
| I6 | Object | Asks for a narrative history, also outside the opening categories |

I2 and I6 will not become proper simply because discovery moves forward. Rule 33.3(b) requires an interrogatory to be the more practical method unless the court orders otherwise, and depositions and document requests are equally practical here.

**Response plan**

1. Serve answers and objections together within 30 days of service (Fed. R. Civ. P. 33(b)(2)). The file does not show the service date, so confirm and calendar it now.
2. State each objection specifically: premature under Local Civil Rule 33.3(a), as adopted by the scheduling order. Any other ground, such as privilege or burden, belongs in the same response or may be waived (Rule 33(b)(4)). Those grounds have not been assessed.
3. In I3, give the computation of the pleaded counterclaim, not the fee illustration above, and match our Rule 26(a)(1)(A)(iii) disclosure.
4. In I5, identify all four ledger and forecast files, including the superseded copies.
5. Before anyone later answers I4, reconcile our insolvency position with this memo's "adequate" result.

**Our contention interrogatory.** Rule 33.3(c) allows it once other discovery concludes, if served at least 30 days before the cutoff. Other discovery ends July 10, 2026. Thirty days before August 31 is Saturday, August 1. Under Fed. R. Civ. P. 6(a)(1)(C) and 6(a)(5), a deadline counted backward moves to the preceding day that is not a weekend or legal holiday, which is Friday, July 31, 2026. Responses would then be due on August 31 itself, so serve soon after July 10 if possible.

**Forum.** The Agreement sends disputes to state or federal courts in New York County (EX_10, paragraph 63), which is outside the Eastern District (28 U.S.C. § 112). This is beyond the rulings requested, but check whether the point has been raised or waived before answering on the counterclaim.

**File handling.** Litigation holds are drafted for all eight exhibits with the January 5, 2026 trigger date, but they have not been issued. Issuing them is the next step. The two instruments, selected forecast and selected ledger are tagged for initial production. The savings study and presentation are deferred, and the superseded copies are archived. These tags are internal and do not decide what must be produced. Nothing has been transmitted.

# Schedule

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
| **Total** | **$588,850.00** | | | **$4,830.17** | **$593,680.17** |