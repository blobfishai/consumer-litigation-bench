**PRIVILEGED AND CONFIDENTIAL: ATTORNEY WORK PRODUCT**

**Entity-03A3: settlement reserve and first discovery responses, as of February 24, 2026**

**Bottom line**

- **Reserve.** Satisfying the 19 assumed New Jersey judgments today would cost **$593,680.17**: $588,850.00 principal plus $4,830.17 interest. Each later day in 2026 adds about $96.60.
- **Projected capacity.** The operating projections support a modeled **$6,575,076.84** a year. The payoff is 9.03% of that, or 1.08 months of level capacity, which the screening policy classifies as **adequate**.
- **Cash.** That capacity is a projection. No exhibit shows what the company could pay today, so we should not offer a lump sum on the strength of this screen.
- **Discovery.** Answer I1, I3 and I5 now. Object to I2, I4 and I6 as premature. The last day to serve our own contention interrogatory is **Friday, July 31, 2026**.

# Analysis

## Reconciliation

| Exhibit | Role | Use here | Main reliability issue |
| --- | --- | --- | --- |
| 4a6f5d43_EX_01_workbook.xlsx | Ledger (selected) | Judgment principal | 17 of 40 qualifying amounts are references that look blank in a query |
| EX_03_workbook.xlsx | Ledger (superseded) | None; preserved | Lacks the ECR Moved total |
| EX_05_workbook.xlsx | Forecast (selected) | Incremental contribution | Formulas point to the wrong rows; labeled 2023 |
| EX_06_workbook.xlsx | Forecast (superseded) | None; preserved | Lower fee; no refinancing income |
| EX_01_workbook.xlsx | Savings study | Monthly savings | Only four of eight departments are supported |
| EX_10_document.docx | Marketing Services Agreement | Loan fee | Unsigned copy; Exhibit B missing |
| EX_07_document.docx | Addendum | Consulting fee; conflict clause | Unsigned, undated copy |
| EX_02_record.pdf | Organizational presentation | Background to I4 | April 2022 culture deck with no financial data |

**Ledgers.** The selected ledger totals six columns and the superseded one totals five. The extra total, ECR Moved (cell N2), is the only difference between the files, so the choice of version does not change the reserve. Four points on reliability:

- Seventeen of the 40 qualifying amounts, worth $294,700.00, are references to the Sold ECR cell in the same row. They look blank in a query but resolve to real amounts, so they count. Dropping them would cut the principal in half.
- Six qualifying advances worth $67,400.00 (Party-397C, Party-80D4 and Party-CA69) are marked Yes but show no funding date. They meet the instructed test, but finance should confirm them.
- Party-28A3 (marked Yes with zero IOF ECR), Party-43F6 (In Process) and Party-A23D (no status) do not qualify.
- ECR Moved totals $295,700.00, about half of IOF ECR. The reserve follows IOF ECR as instructed; finance should explain the gap.

**Forecasts.** The selected forecast covers two income sources, the application fee and refinancing commissions. The superseded one covers only the fee. Both assume 75 signings a week and 65% fulfillment, or 2,535 fulfilled signings a year. The fee is $3,295 in the selected version and $2,895 in the other. On the same method the superseded version yields $3,549,000.00 a year against $5,374,200.00. The $1,825,200.00 difference is $1,014,000.00 from the higher fee and $811,200.00 from refinancing. In both files the formulas point to rows that do not match their labels, and some refer to themselves. We therefore rebuilt the result from the labeled inputs, including the $100 increase in product cost in the forecast column.

**Savings study.** Four departments show monthly costs before and after that reconcile to the projected savings:

| Department | Monthly cost before | Projected monthly savings | Monthly cost after |
| --- | --- | --- | --- |
| Client Services - COGS | $189,421.0703 | $53,301.1077 | $136,119.9626 |
| General and Admin | $111,201.7863 | $5,787.7350 | $105,414.0513 |
| Marketing | $60,844.2980 | $30,984.2277 | $29,860.0703 |
| Operations | $32,500.0000 | $10,000.0000 | $22,500.0000 |
| **Total** | **$393,967.1546** | **$100,073.0704** | **$293,894.0842** |

The other four get no credit. Sales - COGS, Sales - Management and Client Services - Management point to empty cells and show zero. Technology points to a tab that is not in the workbook. The study's own grand total is an error.

The four supported figures still need backup. They are typed into the summary, and the department tabs behind them look up a payroll sheet that is missing from the file. Marketing's starting headcount of 10 also includes three people its own tab shows as already gone.

**Marketing fees (illustration only).** The Addendum controls any conflict (¶3). It adds a consulting fee and leaves the rest of the Agreement in force (¶8), so each relationship has its own fee:

- Loan client: 20% of the $8,400.00 in Loan Service Fees, or **$1,680.00** (Agreement ¶77, Exhibit A).
- Consulting client: 20% of the $9,600.00 actually collected, or **$1,920.00** (Addendum ¶7). The unpaid $3,900.00 earns no fee unless it is collected. The $2,700.00 training payment is excluded because it is unrelated to the promoted consulting.

Neither amount is in the reserve or the operating model. As instructed, we assumed both instruments are effective for the same company. Before relying on them in a served answer we need signed copies. Ours are unsigned, the Agreement names a Delaware corporation while the Addendum names an LLC, and the attribution exhibit (Exhibit B) is missing. The Agreement also sends disputes to courts in New York County (¶63), where the Eastern District does not sit. That is outside these rulings but needs a separate look.

## New Jersey $593,680.17

New Jersey Court Rule 4:42-11(a) sets simple postjudgment interest on ordinary money judgments. A judgment that does not exceed the Special Civil Part limit when entered bears the published annual rate (R. 4:42-11(a)(ii)). A larger one bears that rate plus two percentage points (R. 4:42-11(a)(iii)). The limit is $20,000 (R. 6:1-2(a)) and the published rate for 2026 is 4.5%, so the two rates are 4.5% and 6.5%. January 5 to February 24 is 50 elapsed days in a 365-day year.

The limit applies to each judgment separately, after combining that client's advances. Party-CB52, at exactly $20,000.00, does not exceed it and stays at 4.5%.

| Tier | Judgments | Principal | Annual rate | Interest | Payoff |
| --- | --- | --- | --- | --- | --- |
| Standard | 10 | $150,750.00 | 4.5% | $929.29 | $151,679.29 |
| Over limit | 9 | $438,100.00 | 6.5% | $3,900.88 | $442,000.88 |
| **Total** | **19** | **$588,850.00** | | **$4,830.17** | **$593,680.17** |

Interest was rounded once per judgment, half up, and then added. The Schedule below lists every judgment and matches nj_payoffs.csv. As instructed, the reserve includes no costs, fees, payments or special orders. For a later payment date, add about $96.60 a day through December 31, 2026, when the published rate resets. On payment we should obtain a filed warrant of satisfaction for each judgment.

## Ability-to-Pay $6,575,076.84

| Component | Annual amount |
| --- | --- |
| Supported savings: $100,073.0704 × 12 | $1,200,876.84 |
| Fee above the existing $795: 2,535 × $2,500 | $6,337,500.00 |
| Refinancing: 2,535 × 20% × $40,000 × 4% | $811,200.00 |
| Product cost: 2,535 × $700 | ($1,774,500.00) |
| **Modeled annual capacity** | **$6,575,076.84** |

Incremental contribution is $5,374,200.00 of that total. The payoff uses 9.03% of annual capacity, or 1.08 months at $547,923.07 a month. The policy treats anything up to 25% as adequate.

**What the company could actually commit is unknown on this record.** The exhibits contain no bank balance, cash-flow statement, debt schedule or list of other creditors. Reasons not to treat the model as cash:

- The forecast supplies 82% of capacity. It measures contribution before payroll, overhead, tax and debt service, is labeled 2023, and has not been compared with results.
- Its volume looks high against the ledger. Sales dated October 1 to 12, 2024 put 20 clients into funding, about 12 a week against the model's 48.75. That comparison assumes the ledger is complete and measures the same activity.
- The ledger's Paid column works out to about $19,985 for those sales. It is a formula, not a bank record.
- The savings were projected for Q3 2024. Avoided cost is not cash on hand and may already be in the current run rate. The study also says it leaves out later pay adjustments.
- On savings alone, the payoff would take 49.44% of annual capacity and 5.93 months, which is strained. The adequate result needs about $2,374,720.68 a year to materialize, or 36% of the model.

Before any offer, get current bank balances, a 13-week cash forecast, a debt and lien schedule, and actual signings and refinancing income for 2025 and 2026. If cash is tight, propose installments tied to verified receipts.

We also need one position on solvency. If we contend insolvency in the New York case (the subject of I4), a settlement pitch built on $6.58 million of capacity would be quoted against us.

## Discovery

**A subject restriction governs this case, and it comes from the scheduling order.** Local Civil Rule 33.3 by its own terms applies only in the Southern District. It reaches this Eastern District action because the judge's scheduling order adopts Southern District practice for interrogatories, which the court may do under Fed. R. Civ. P. 16(b)(3) and 26(b)(1). Cite the order first and the rule second. Without the order, no local rule would limit the subjects of these six requests.

At the commencement of discovery, Rule 33.3(a) permits interrogatories seeking the names of witnesses, the computation of each category of damages, and the existence, custodian, location and general description of relevant documents. Rule 33.3(b) permits others only when they are a more practical method than a document request or deposition, or when the court orders them. Those methods are equally practical here, and no such order applies. Rule 33.3(c) holds contention interrogatories until other discovery concludes. A request is not improper merely because it asks for a contention (Fed. R. Civ. P. 33(a)(2)), so the I4 objection should rest on timing under the order and Rule 33.3(c).

| ID | Ruling now | Reason | Files for our audit |
| --- | --- | --- | --- |
| I1 | Answer | Names of witnesses, 33.3(a) | EX_10_document.docx; EX_07_document.docx |
| I2 | Object | Narrative reasons, 33.3(b) | EX_01_workbook.xlsx |
| I3 | Answer | Computation of damages, 33.3(a) | EX_05_workbook.xlsx; EX_10_document.docx; EX_07_document.docx |
| I4 | Object | Contentions, 33.3(c) | EX_01_workbook.xlsx; EX_02_record.pdf |
| I5 | Answer | Existence, custodians and locations, 33.3(a) | 4a6f5d43_EX_01_workbook.xlsx; EX_03_workbook.xlsx; EX_05_workbook.xlsx; EX_06_workbook.xlsx |
| I6 | Object | Narrative history, 33.3(b) | 4a6f5d43_EX_01_workbook.xlsx |

**Response plan**

1. Calendar the response date. Answers and objections are due 30 days after service (Fed. R. Civ. P. 33(b)(2)), and the file does not show when we were served.
2. I1: the client must supply names, because our copies of the instruments identify no individuals.
3. I3: give only the computation, matched to the pleading and to our Rule 26(a)(1)(A)(iii) disclosure, neither of which is in the file. The forecast is an input, not a damages figure, and the fee illustration above is not our claim.
4. I5: identify all four ledger and forecast files, including the superseded versions, with real custodians and storage locations. The custodian IDs in our hold drafts are filenames, not people.
5. I2, I4 and I6: object specifically to timing and scope (Fed. R. Civ. P. 33(b)(4)), and say we will respond if the requests are renewed when Rule 33.3 or the court permits.
6. An officer or agent of the company signs the answers under oath, and counsel signs the objections (Fed. R. Civ. P. 33(b)(1), (3) and (5)).

**Our contention interrogatory.** Rule 33.3(c) requires service after other discovery concludes (July 10) and at least 30 days before the August 31 cutoff. Thirty days back from August 31 is Saturday, August 1. Fed. R. Civ. P. 6(a)(1)(C) and 6(a)(5) carry a backward count on to the previous day that is not a weekend or holiday, which is **Friday, July 31, 2026**. Answers to a July 31 request would fall due on August 31 itself, leaving no time for a motion, so serve soon after July 10.

**File handling.** Holds are drafted for all eight exhibits with January 5, 2026 as the trigger date, and the production tags and matter tracker are updated. Nothing was transmitted. The staging tags are internal: deferred and superseded files must still be preserved, and produced if a document request reaches them.

**Cite-check before use.** No legal database was available for this memo. Confirm the 2026 New Jersey rate, the $20,000 limit and the current text of Local Civil Rule 33.3 against official sources. A half-point change in the published rate would move total interest by about $403.

# Schedule

New Jersey judgments entered January 5, 2026, with interest for 50 days through February 24, 2026.

| Client | Principal | Tier | Annual rate | Interest | Payoff |
| --- | --- | --- | --- | --- | --- |
| Party-EC3C | $127,000.00 | over_limit | 6.5% | $1,130.82 | $128,130.82 |
| Party-8772 | $66,800.00 | over_limit | 6.5% | $594.79 | $67,394.79 |
| Party-EA00 | $58,300.00 | over_limit | 6.5% | $519.11 | $58,819.11 |
| Party-E42E | $42,000.00 | over_limit | 6.5% | $373.97 | $42,373.97 |
| Party-AC0A | $36,300.00 | over_limit | 6.5% | $323.22 | $36,623.22 |
| Party-397C | $32,400.00 | over_limit | 6.5% | $288.49 | $32,688.49 |
| Party-4252 | $32,000.00 | over_limit | 6.5% | $284.93 | $32,284.93 |
| Party-7757 | $22,000.00 | over_limit | 6.5% | $195.89 | $22,195.89 |
| Party-A17C | $21,300.00 | over_limit | 6.5% | $189.66 | $21,489.66 |
| Party-CB52 | $20,000.00 | standard | 4.5% | $123.29 | $20,123.29 |
| Party-80D4 | $19,000.00 | standard | 4.5% | $117.12 | $19,117.12 |
| Party-1544 | $18,000.00 | standard | 4.5% | $110.96 | $18,110.96 |
| Party-31FC | $16,600.00 | standard | 4.5% | $102.33 | $16,702.33 |
| Party-2EC4 | $16,000.00 | standard | 4.5% | $98.63 | $16,098.63 |
| Party-CA69 | $16,000.00 | standard | 4.5% | $98.63 | $16,098.63 |
| Party-688A | $14,400.00 | standard | 4.5% | $88.77 | $14,488.77 |
| Party-7A7F | $11,500.00 | standard | 4.5% | $70.89 | $11,570.89 |
| Party-4BCA | $10,700.00 | standard | 4.5% | $65.96 | $10,765.96 |
| Party-409A | $8,550.00 | standard | 4.5% | $52.71 | $8,602.71 |
| **Total (19)** | **$588,850.00** | | | **$4,830.17** | **$593,680.17** |
