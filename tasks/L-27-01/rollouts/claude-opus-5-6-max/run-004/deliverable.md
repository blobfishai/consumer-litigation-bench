# Entity-03A3: New Jersey Reserve, Ability to Pay and First Discovery Responses

Partner memorandum. Review date: February 24, 2026. Privileged and confidential attorney work product.

## Short Answers

- **Cost today:** Satisfying the 19 assumed New Jersey judgments costs $593,680.17: $588,850.00 of principal plus $4,830.17 of interest. Each day after February 24 adds about $96.60.
- **Modeled capacity:** The projections support $6,575,076.84 a year. The payoff is 9.03% of that, or 1.08 months of level capacity. Our screening policy classifies that burden as adequate.
- **Cash we could commit:** Not shown. No exhibit contains a cash balance or cash flow, so this file does not establish how much the company could pay today.
- **Interrogatories:** Answer I1, I3 and I5 now. Object to I2, I4 and I6 as premature. The restriction comes from the scheduling order, which adopts Southern District Local Civil Rule 33.3.
- **Our contention interrogatory:** The last day to serve it without further leave is Friday, July 31, 2026.

# Analysis

## Reconciliation

All eight exhibits were reviewed and used as follows.

| File | Role | Use |
|---|---|---|
| 4a6f5d43_EX_01_workbook.xlsx | Selected ledger | Six column totals; source of the judgment principal |
| EX_03_workbook.xlsx | Superseded ledger | Five column totals; no total for ECR Moved |
| EX_05_workbook.xlsx | Selected forecast | Application fee and refinance commission income |
| EX_06_workbook.xlsx | Superseded forecast | Application fee income only |
| EX_01_workbook.xlsx | Q3 savings study | Four departmental projections supported |
| EX_10_document.docx | Marketing Services Agreement | Loan fee terms |
| EX_07_document.docx | Addendum | Consulting fee terms; governs a conflict |
| EX_02_record.pdf | Value Chain presentation, April 21st, 2022 | Background; no financial data |

**Ledgers.** Both versions contain the same 62 rows with the same entries. The only difference is the ECR Moved total in cell N2 of the selected version, so the choice does not change the reserve. Forty advances for 19 clients qualify. Seventeen of those amounts, totaling $294,700, are same-row references such as `=G41` that look blank in a query. They count at the referenced amount. Party-28A3 is marked Yes but has zero IOF ECR, so it is excluded, as are rows marked No, In Process or blank.

The ledger needs support before anyone relies on it as an accounting record:

- It does not define IOF ECR. We used that column as the judgment amount because you instructed us to.
- Only $295,700 of ECR is recorded as moved, against $588,850 of qualifying IOF ECR.
- In rows 24 and 42, the amount moved exceeds the IOF ECR.
- Paid amounts in rows 5 and 6 are computed on sold ECR rather than moved ECR, so paid plus outstanding exceeds invoiced by about $35.

**Forecasts.** At the same forecast volume, the superseded model yields $3,549,000 a year. The selected model adds $1,825,200: $1,014,000 because the application fee rises from $2,895 to $3,295, and $811,200 from refinance commissions. The selected model also raises the current-volume fulfillment rate from 60% to 65%, which does not affect the forecast column. Neither workbook calculates as exported. The row references are displaced, and some cells refer to themselves (D8 is `=D7*D8`). The economics below are rebuilt from the labeled inputs. Both models are labeled 2023 and should be tested against actual results.

**Savings study.** Four departments show numeric before, savings and after amounts that tie exactly. Amounts are rounded for display; calculations use full precision.

| Department | Monthly cost before | Projected monthly savings | Monthly cost after |
|---|---|---|---|
| Client Services - COGS | $189,421.07 | $53,301.11 | $136,119.96 |
| General and Admin | $111,201.79 | $5,787.74 | $105,414.05 |
| Marketing | $60,844.30 | $30,984.23 | $29,860.07 |
| Operations | $32,500.00 | $10,000.00 | $22,500.00 |
| Supported total | $393,967.15 | $100,073.07 | $293,894.08 |

Sales - COGS, Sales - Management, Client Services - Management and Technology get no credit. Their summary figures are zeros or errors drawn from empty cells or a missing tab, and the study's company-wide total is also an error. The four supported figures are typed into the summary. The department tabs behind them no longer calculate, so they cannot be traced to payroll.

**Marketing fees (illustration only).** The addendum states that it governs in a conflict. It leaves the agreement's loan fee in place and adds a fee on promoted consulting.

| Relationship | Governing text | Fee base | Fee payable |
|---|---|---|---|
| Linked borrower | Agreement, Exhibit A(a) | 20% of $8,400 in Loan Service Fees | $1,680.00 |
| New consulting client | Addendum | 20% of $9,600 in Collected Fees | $1,920.00 |

The consulting fee follows cash collected, so it applies to the $9,600 paid and not the $13,500 invoiced. The $2,700 for unrelated training is not promoted consulting and earns no fee. Neither fee is included in the reserve or the operating model.

As instructed, this assumes that both instruments are effective for the same company. The file copies do not prove it. Neither shows a signature, the agreement's effective date is incomplete, and the agreement names a Delaware corporation while the addendum names an LLC. The agreement copy also ends mid-sentence and omits Exhibit B, the attribution terms. Those gaps matter to the counterclaim.

## New Jersey $593,680.17

The 19 judgments are a reserve assumption; no judgment appears in the file. New Jersey Court Rule 4:42-11(a) governs postjudgment interest. It sets simple interest at an annual rate published for each calendar year. The dividing line is the monetary limit of the Special Civil Part, the state's smaller-claims court, when judgment is entered. That limit is $20,000 under Rule 6:1-2(a).

- A judgment of $20,000 or less bears the 2026 rate of 4.5%, whichever court the case was filed in (Rule 4:42-11(a)(ii)).
- A judgment above $20,000 bears two more points, or 6.5% (Rule 4:42-11(a)(iii)).

The test applies to each judgment, not to the total. Party-CB52's judgment is exactly $20,000, so it takes the lower rate. Interest runs 50 days, excluding January 5 and including February 24, on a 365-day year. It is rounded once per judgment.

| Tier | Judgments | Principal | Rate | Interest | Payoff |
|---|---|---|---|---|---|
| Standard, $20,000 or less | 10 | $150,750.00 | 4.5% | $929.29 | $151,679.29 |
| Over limit, above $20,000 | 9 | $438,100.00 | 6.5% | $3,900.88 | $442,000.88 |
| Total | 19 | $588,850.00 | | $4,830.17 | $593,680.17 |

**Recommended reserve:** $593,680.17, plus $96.60 for each day after February 24. The daily figure holds only through December 31, 2026, because the rate resets each year. If cash is short, pay the nine over-limit judgments first. They generate about $78 of the daily interest.

## Ability-to-Pay $6,575,076.84

| Step | Calculation | Result |
|---|---|---|
| Fee increase over existing fee | $3,295 - $795 | $2,500 |
| Product cost at forecast volume | $600 + $100 | $700 |
| Refinance commission | 20% x $40,000 x 4% | $320 |
| Contribution per fulfilled signing | $2,500 - $700 + $320 | $2,120 |
| Fulfilled signings a year | 75 x 65% x 52 | 2,535 |
| Annual incremental contribution | $2,120 x 2,535 | $5,374,200.00 |
| Annual supported savings | $100,073.0704 x 12 | $1,200,876.84 |
| Annual modeled capacity | Contribution plus savings | $6,575,076.84 |

The payoff is 9.03% of annual modeled capacity and would take 1.08 months of level capacity to fund. Our policy treats a burden up to 25% as adequate.

**Modeled capacity is not committable cash.** The amount we could commit today cannot be determined from these exhibits:

- The file has no bank balance, receivables aging, debt schedule or tax data. The only receipts it records are about $19,985 of ledger Paid amounts, and those are formulas rather than bank-confirmed deposits.
- The contribution is a lift over the existing fee. It does not deduct overhead, debt service, taxes, refunds or marketing fees.
- It assumes 75 signings a week, while the model's current volume is 62.
- The layoffs date from mid-2024. Any savings should already be in the current run rate and may not be new cash. The study also says it leaves out later compensation adjustments.
- On supported savings alone, the payoff would be 49.44% of annual capacity and take 5.93 months, which is strained. The adequate result depends on the revenue forecast.

Before management commits to an amount or date, Finance should supply bank balances, a 13-week cash forecast, receivables aging and any lender restrictions. Adequate is a screening label, not a solvency opinion. Check it against any insolvency position in the Eastern District case before it is used outside the firm.

## Discovery

**Yes, a subject restriction governs this case, but only because of the scheduling order.** Local Civil Rule 33.3 applies by its terms only in the Southern District. Without the order, Federal Rules of Civil Procedure 26 and 33 would govern, and they set no initial subject limit. A scheduling order may modify the extent of discovery under Federal Rule 16(b)(3)(B), and this one adopts the Southern District practice without variation.

Rule 33.3(a) limits interrogatories at the commencement of discovery to witness names, the computation of each category of damages, and the existence, custodian, location and general description of relevant documents, or similar information. Rule 33.3(b) allows others during discovery only if they are more practical than a document request or deposition, or if the court orders them. Rule 33.3(c) holds contention interrogatories until other discovery concludes, and at least 30 days before the discovery cutoff.

| ID | Ruling now | Timing and scope reason |
|---|---|---|
| I1 | Answer | Witness names are within Rule 33.3(a) |
| I2 | Object as premature | Reasons for layoffs are narrative. Depositions and document requests are equally practical, so Rule 33.3(b) is not met |
| I3 | Answer | Damages computation is within Rule 33.3(a). Confine the answer to the computation |
| I4 | Object as premature | Contentions wait for the conclusion of other discovery under Rule 33.3(c) |
| I5 | Answer | Document existence, custodians and locations are within Rule 33.3(a). Identify all four ledger and forecast versions |
| I6 | Object as premature | Narrative history, for the same reason as I2 |

**Response plan**

1. Confirm the service date, which is not in the file. Answers and objections are due 30 days after service under Federal Rule 33(b)(2).
2. Get what the answers need from the client: witness names for I1, the pleaded damages figures for I3, and custodians and locations for I5. The $1,680 and $1,920 fees above are hypothetical and are not a damages computation.
3. State the timing and scope ground for each objection specifically. A ground not raised in time is waived unless the court excuses it (Federal Rule 33(b)(4)).
4. Address I2 and I6 through depositions or document requests. Opposing counsel can serve I4 again once other discovery concludes on July 10, 2026.
5. Serve our own contention interrogatory from July 10 through July 31, 2026. Thirty days before the August 31 cutoff is Saturday, August 1. Because the period is counted backward, Federal Rule 6(a)(5) moves the deadline to Friday, July 31, not forward to Monday. Agreed email service is complete on transmission and adds no days (Federal Rules 5(b)(2)(E) and 6(d)). Answers to a July 31 service would fall due on August 31 itself, so earlier service is safer.

**Preservation and staging.** Litigation holds are drafted for all eight files, using the January 5, 2026 trigger date you supplied. Nothing has been sent. The production tags are internal staging only and do not decide whether a document must be produced. The superseded versions must still be preserved and identified in the I5 answer.

**Check before relying on this memo.** The scheduling order, the court rules and New Jersey's 2026 rate notice are not in the file, and they were not checked against a live source. The order's terms come from your description. Cite-check the rules and the 4.5% and 6.5% rates before serving responses or paying a judgment. Each half point of difference in the published rate would change the payoff by about $403.

# Schedule

Payoff by judgment through February 24, 2026. The same rows are in nj_payoffs.csv.

| Client | Advances | Principal | Tier | Rate | Interest | Payoff |
|---|---|---|---|---|---|---|
| Party-4252 | 2 | $32,000.00 | over_limit | 6.5% | $284.93 | $32,284.93 |
| Party-409A | 1 | $8,550.00 | standard | 4.5% | $52.71 | $8,602.71 |
| Party-AC0A | 2 | $36,300.00 | over_limit | 6.5% | $323.22 | $36,623.22 |
| Party-688A | 1 | $14,400.00 | standard | 4.5% | $88.77 | $14,488.77 |
| Party-4BCA | 2 | $10,700.00 | standard | 4.5% | $65.96 | $10,765.96 |
| Party-1544 | 2 | $18,000.00 | standard | 4.5% | $110.96 | $18,110.96 |
| Party-2EC4 | 2 | $16,000.00 | standard | 4.5% | $98.63 | $16,098.63 |
| Party-31FC | 2 | $16,600.00 | standard | 4.5% | $102.33 | $16,702.33 |
| Party-A17C | 2 | $21,300.00 | over_limit | 6.5% | $189.66 | $21,489.66 |
| Party-E42E | 1 | $42,000.00 | over_limit | 6.5% | $373.97 | $42,373.97 |
| Party-7A7F | 1 | $11,500.00 | standard | 4.5% | $70.89 | $11,570.89 |
| Party-8772 | 5 | $66,800.00 | over_limit | 6.5% | $594.79 | $67,394.79 |
| Party-7757 | 2 | $22,000.00 | over_limit | 6.5% | $195.89 | $22,195.89 |
| Party-CB52 | 1 | $20,000.00 | standard | 4.5% | $123.29 | $20,123.29 |
| Party-EA00 | 3 | $58,300.00 | over_limit | 6.5% | $519.11 | $58,819.11 |
| Party-CA69 | 2 | $16,000.00 | standard | 4.5% | $98.63 | $16,098.63 |
| Party-397C | 3 | $32,400.00 | over_limit | 6.5% | $288.49 | $32,688.49 |
| Party-80D4 | 1 | $19,000.00 | standard | 4.5% | $117.12 | $19,117.12 |
| Party-EC3C | 5 | $127,000.00 | over_limit | 6.5% | $1,130.82 | $128,130.82 |
| Total | 40 | $588,850.00 | | | $4,830.17 | $593,680.17 |
