**Entity-03A3 | Internal partner memorandum | February 24, 2026**

Reserve **$593,680.17** for immediate satisfaction of the assumed New Jersey judgments. Annual projections cover the exposure under management’s screen. Condition any cash commitment on a treasury review. In the Eastern District of New York, answer I1, I3 and I5 now and object to I2, I4 and I6 as premature.

## Reconciliation

**Funding records.** Use `4a6f5d43_EX_01_workbook.xlsx`. Sheet1 has six separate totals in G2, I2, N2 and P2 through R2. Superseded `EX_03_workbook.xlsx` has five. It omits the ECR Moved sum in N2, leaving P2 as the first total from column N onward. All other populated cells agree. Only the selected ledger enters the reserve.

**Operating records.** Use `EX_05_workbook.xlsx` because it includes application income and refinance commissions. Superseded `EX_06_workbook.xlsx` models application income alone. The selected model raises the application fee from $2,895 to $3,295. At 62 current weekly signings, assumed fulfillment rises from 60% to 65%. Both forecast columns use 75 weekly signings at 65%. Both carry a $795 existing fee and add $100 to the $600 product cost for forecast volume. In both sheets D8 and D9 refer to themselves, and D10 multiplies by B12 even though B10 holds the 52-week input. The selected contribution formula in D17 also refers to itself. Rebuilding from labels puts the earlier case at $3,549,000 annually. The price change adds $1,014,000 and refinancing adds $811,200.

The Q3 study in `EX_01_workbook.xlsx` supplies the supported cost reductions below. The April 21, 2022 *Value Chain* presentation in `EX_02_record.pdf` (pp. 1, 3, 15) illustrates responsibilities and workflows. It supplies organizational context for I4 without quantifying savings or establishing insolvency.

**Separate counterclaim illustration.** The instruments describe a corporation and an LLC, refer to Meridian and lack complete execution details. Per instructions, assume both bind the same company and all attribution and qualification conditions are met. The addendum, `EX_07_document.docx` (¶¶ 3, 7–8), controls conflicts and preserves the remaining terms of `EX_10_document.docx`. Apply each percentage once to gross eligible receipts.

- **Funded credit.** Under the agreement (Exhibit A, ¶¶ 77–79), the company owes SoFi 20% of Loan Service Fees, excluding bona fide interest. The $8,400 paid yields **$1,680**. The 11.9% and 9.9% examples concern the underlying customer charge.
- **Promoted consulting.** SoFi earns 20% of the $9,600 collected, or **$1,920**. Exclude the unpaid $3,900 of the $13,500 invoice and the entire $2,700 training payment for unpromoted services.

Neither illustration enters the reserve or capacity calculation.

## New Jersey $593,680.17

Of 62 transactions on the selected ledger’s Sheet1 (rows 3–64), 41 show “Yes” in Into Funding. Row 32 has zero IOF ECR and drops out. The 23 positive typed amounts total $294,150. Another 17 IOF ECR cells refer directly to column G and contribute $294,700 despite blank query values (rows 41–42, 44–47, 51–55, 58 and 60–64). I counted repeated advances separately and combined the balances by exact Client Name. This yields **40 advances and 19 judgments**, one per qualifying client, all entered January 5, 2026. By assumption, no payments, costs, special orders or agreements change the calculation.

N.J. Court Rule 4:42-11(a)(ii)–(iii) imposes simple postjudgment interest on the full principal of each judgment, with the tier determined at entry. The Special Civil Part limit under Rule 6:1-2(a)(1) was $20,000. The published 2026 rates are 4.5% through that amount and 6.5% above it. [New Jersey Supreme Court order](https://www.njcourts.gov/sites/default/files/notices/2022/05/n220511d.pdf#page=4) · [Judiciary’s 2026 rate notice](https://www.njcourts.gov/sites/default/files/notices/2025/07/n250721b.pdf#page=1)

Party-CB52 stays at 4.5% on exactly $20,000. Party-4252’s $19,000 and $13,000 advances together draw 6.5% on $32,000. Excluding January 5 and including February 24 gives 50 days. Multiply each principal by its annual rate and 50/365, round interest half up to cents once per judgment, then sum `nj_payoffs.csv`.

| Annual rate | Judgments | Principal | Interest | Payoff |
| --- | ---: | ---: | ---: | ---: |
| 4.5% | 10 | $150,750.00 | $929.29 | $151,679.29 |
| 6.5% | 9 | $438,100.00 | $3,900.88 | $442,000.88 |
| **Total** | **19** | **$588,850.00** | **$4,830.17** | **$593,680.17** |

Update the payoff through the actual payment date if settlement is delayed. Unchanged principal accrues about $96.60 per day in 2026 before individual rounding.

## Ability-to-Pay $6,575,076.84

**Supported savings.** Only four Q3 SUMMARY rows reconcile projected monthly savings in D to cost before in C less cost after in F. Amounts below retain source precision.

| Department and SUMMARY row | Before ($) | After ($) | Monthly savings ($) |
| --- | ---: | ---: | ---: |
| Client Services – COGS, 18 | 189,421.0703 | 136,119.9626 | 53,301.1077 |
| General and Admin, 30 | 111,201.7863 | 105,414.0513 | 5,787.7350 |
| Marketing, 36 | 60,844.2980 | 29,860.0703 | 30,984.2277 |
| Operations, 42 | 32,500.0000 | 22,500.0000 | 10,000.0000 |
| **Total** | **393,967.1546** | **293,894.0842** | **100,073.0704** |

The overall projection in M3 returns `#DIV/0!`. Rows 6, 12 and 24 link beyond the populated Sales COGS, Sales Management and Client Services Management schedules and display zeros. Row 48 references a missing Technology tab. Give these four departments no credit. Twelve months of supported reductions yield **$1,200,876.8448**.

**Incremental contribution.** Use the selected Sheet1 column D labeled 2023 Forecast Volume and the inputs in B2:B4, B10 and B12:B14. Weekly expected fulfillments are 75 × 65% = 48.75, or 2,535 over 52 weeks.

| Annual component | Computation | USD |
| --- | --- | ---: |
| Application fee increase | 2,535 × ($3,295 − $795) | $6,337,500 |
| Credit Suite cost | 2,535 × ($600 + $100) | ($1,774,500) |
| Refinance commission | 2,535 × 20% × $40,000 × 4% | $811,200 |
| **Incremental contribution** | **2,535 × $2,120** | **$5,374,200** |

The 507 expected refinancings generate $20.28 million of funded volume. Only the 4% commission counts as refinance income. Adding annual savings gives $6,575,076.8448, or $547,923.0704 a month if earned evenly. The payoff consumes **9.03%** of annual capacity, equivalent to **1.08 months** at that pace. The screen is **adequate** because capacity is positive and the burden is at or below 25%.

**Cash available today is indeterminate.** The model assumes full implementation, sustained volume and collections. Historical plans cannot verify current payroll, conversion or cash receipts. Before promising funds, confirm unrestricted bank balances and committed credit, reconcile actual savings and receipts, and test a 13-week cash forecast against payroll, taxes, working capital, debt service and covenant limits. Seek installments if a lump sum would leave a shortfall.

## Discovery

**The scheduling order imposes the restriction.** Local Civil Rule 33.3 ordinarily applies only in the Southern District. The judge adopted that practice here under the court’s power to manage discovery. Federal Rule 33(a)(2) generally permits contentions about facts or the application of law to fact and allows the court to defer them. [Joint Local Rules effective January 2, 2026, p. 32](https://www.nysd.uscourts.gov/sites/default/files/local_rules/2026-01-02%20-%20EDNY%20and%20SDNY%20Joint%20Local%20Rules%20As%20Amended.pdf#page=42) · [Fed. R. Civ. P. 16(b)(3)(B)(ii)](https://www.law.cornell.edu/rules/frcp/rule_16) · [Rule 33](https://www.law.cornell.edu/rules/frcp/rule_33)

At commencement, paragraph (a) limits interrogatories to witness names, damages computations, identification and general description of documents or physical evidence, and similar information.

| Request | Initial ruling | Scope under adopted Rule 33.3 |
| --- | --- | --- |
| I1 | Answer | Identify knowledgeable witnesses for both instruments under (a). |
| I2 | Object | Reasons for each layoff require a management narrative outside (a). |
| I3 | Answer | Compute the pleaded revenue damages and fee offsets under (a). Keep forecasts and illustrative receipts distinct from proven losses. |
| I4 | Object | The insolvency theory and effects of staffing and organizational changes seek comprehensive contentions reserved for (c). |
| I5 | Answer | Identify existence, custodians and locations for both versions of each ledger and forecast under (a). |
| I6 | Object | A history of every bank negotiation exceeds the record identification allowed by (a). |

Under (b), broader interrogatories during discovery require a practical advantage over depositions or document requests, or a court order. Both alternatives are equally practical here, and the judge gave no separate authorization. Rule 33(b) gives us 30 days after service to respond. Prepare separate answers for the company representative to sign under oath and specific objections for counsel to sign.

**Friday, July 31, 2026, is the last day to serve our contention interrogatory without leave.** Rule 33.3(c) allows service once other discovery concludes on July 10 and at least 30 days before the August 31 cutoff. Exclude August 31 and count all calendar days backward. Day 30 falls on Saturday, August 1. Continue backward to Friday under Rule 6(a)(1) and (5). Agreed email service is effective on transmission. Rule 6(d) adds no days. [Fed. R. Civ. P. 5(b)(2)(E)](https://www.law.cornell.edu/rules/frcp/rule_5) · [Rule 6](https://www.law.cornell.edu/rules/frcp/rule_6)

The file links in `edny_audit.json` support internal review. All eight holds were drafted using January 5, 2026 as the trigger. Both superseded files are tagged for the archive. Assess production obligations independently of all staging tags. Nothing was sent.