# Oregon sales departures

From the employment litigation partner, February 27, 2026

Our client is considering an injunction in Oregon state court against four former employees. Before we recommend filing, tell me whose noncompete we can invoke as signed, what a written pay commitment could accomplish and what it would cost. Apply Oregon law as of February 27, 2026. Limit the opinion to statutory eligibility. We will evaluate breach, equitable relief and common-law reasonableness separately.

Reconcile the six Gong exports under the client terms below. Payroll also wants to know how much of the transcript record has no corresponding tracker entry. Compare the signed agreements with a scenario in which the employer made a binding written payment commitment at signing covering the entire restricted period. Keep all other facts unchanged. Price the full term for everyone whose covenant would become enforceable only in that scenario.

## Client file (Matter.md, included here)

Payroll assigned the following portfolios for the commission year January 16, 2025 through January 15, 2026. These are each employee's fixed annual salaries throughout the year and at separation. The rider supplies the only additional compensation.

| Employee | Annual base (USD) | Assigned Gong tracker | First delivery of signed terms after separation |
| --- | ---: | --- | --- |
| A | 118,000 | 6d10ffc8_EX_02_structured.csv | January 20, 2026 |
| B | 130,000 | 54511ff3_EX_02_structured.csv | January 20, 2026 |
| C | 125,000 | EX_02_structured.csv | January 20, 2026 |
| D | 128,000 | ccf034e8_EX_02_structured.csv | February 24, 2026 |

The rider covers every tracker call irrespective of export dates. EX_01_structured.csv and ccb933d5_EX_01_structured.csv supply context only and generate no commissions. Each distinct Call ID is a string assigned once to the first tracker containing it in A through D order. Within that tracker each reading is the maximum recorded for that ID in its column. Blanks have no reading and zero is an observed value.

A positive SFA Compliance reading makes a call a candidate. A candidate with zero SFA Multiple Banks earns credit. Other candidates are excluded unless positive JFA Monthly Revenue reinstates them for credit. The commission is one dollar per credited call. Only A has a cap, $1,000 per commission year.

All four started in January 2024. Each received a written offer making the noncompete a condition of employment three weeks before starting and signed at hire. The agreements bar rival sales of like services in Oregon for six months after separation and promise no payments during that period. All four had access to the client's confidential sales plans and competitively sensitive pricing data, restricted to authorized staff. Employment ended January 15, 2026 for all four. The delivery dates above reflect actual receipt of complete signed written copies.

A, C and D each ran a sales department, spent almost all their time managing staff, regularly directed several full-time employees and independently made hiring, dismissal and budget decisions. B performed routine inside sales from a script, supervised nobody and referred every discretionary decision to a manager. All four received their full fixed salary regardless of hours or sales.

## Return to the partner

Use submit_final once. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

- `unique_count` is the number of distinct credited calls across all portfolios. Separately, `unmatched_transcript_count` counts distinct digit-only callId strings across both transcript files combined that appear in none of the four trackers, regardless of credit. Ignore redaction markers for this coverage figure.
- `gross_usd` maps each employee ID to annual gross salary and commissions at separation. `threshold_usd` is the applicable published annual compensation benchmark. `top_up_usd` maps each ID to the smallest additional annual base pay, in penny increments, needed to meet the pay test alone with commissions unchanged. Use zero where already satisfied.
- `offer_notice_days` and `copy_days` give the minimum advance offer notice and the post-separation signed-copy period in days. `copy_due` is the common calendar deadline for private delivery in YYYY-MM-DD.
- `unpaid` lists IDs enforceable as signed. `guarantee_usd` maps only IDs enforceable solely under the written payment scenario to the minimum annualized guarantee for each. `neither` lists IDs eligible under neither scenario. Account for each ID exactly once across these three fields.
- `budget_usd` is the combined minimum cost of six months of payments to everyone in `guarantee_usd`. Report one total for the recommendation. Use whole months with no interim rounding. Exclude litigation expenses.
- `citations` is an array of tracker examples. Use `claim_key` values `excluded` for one final exclusion and `reinstated` for one reinstatement. Each object also needs `file` (exact owning tracker filename), `call_id` (exact string), `locator` (`row:N`, counting the header as one) and `quote` (complete verbatim row as displayed by sheets_read or in CSV, preserving empty fields). Use distinct claim keys and the same format for any additional tracker citations. Open each cited file directly.

Use JSON arrays for lists and objects keyed by A, B, C or D for maps. Counts and days are exact integers. Give monetary figures as JSON numbers in USD exact to the cent, with no rounding tolerance. Row and list order are immaterial.

In `artifacts` supply commission_audit.csv as UTF-8 text. Use that bare filename and the header `doc_id,candidate,excluded,reinstated,credited`. Give one row per tracker using its exact filename as doc_id and distinct assigned call counts. Report only final exclusions in excluded and include reinstatements in credited.

In `deliverable_markdown` write a partner memo of at least 120 words for automatic rendering as partner.docx. Use the headings `# Enforcement — <annual benchmark in USD>`, `# Compensation — <unique credited count>` and `# Recommendation`, replacing the placeholders with the figures. Explain the controlling law, employee outcomes and supporting records. Include the full-term budget and recommended next action in the recommendation. No separate binary attachment is needed.
