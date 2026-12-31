# Meridian Capital Advisory, LLC — Pre-closing review

From the M&A partner and General Counsel to deal counsel · February 15, 2026

Can we sign off on this Delaware company's capitalization as of February 15, 2026? Reconcile the bridge model with the managers' conversion schedule, the restated LLC agreement and the purchase files. Quantify holder discrepancies even where aggregate balances reconcile. Explain what remains to be verified about issuance and spousal approvals. Assess the reported four-week line of credit (LOC) non-pay result against the second funding round and identify who can waive a milestone and on what terms.

## Financing decision

Treasury wants new working capital equal to the conversion consideration, including interest, attributable to notes outside the two standalone purchases. Compare an unsecured nonconvertible loan with a uniform-price cash issue of new Class I units. How much will each participant fund under the restated agreement, and when must we close? These are alternative transactions. Assume all corporate approvals are obtained, no waivers, no amendment or repricing and fractional subscriptions permitted.

For these projections alone, take the restated Exhibit A positions as current. Map Entity-DFFD's entire position to TS and the Class I trust position to Alder Trust. Use company-wide ownership for the initial equity offer. The Initial Class F Member and HVV each exercise their contractual rights to the fullest extent at every opportunity. Alder takes one quarter of its initial entitlement only. TS declines. Only the new investor will take up any balance outside those rights. Assume timely elections.

All recipients received complete initial notices on January 14, 2026. Model delivery of any follow-up notices of shortfalls on February 17, 2026. For scheduling, the parties count receipt as day zero except where a period expressly commences on receipt, when it is day one. Assume banks are open every weekday from February 17 through March.

## State reserves

* **New York.** For budgeting only, assume the Company and each distinct LLC party to the restated agreement make one beneficial ownership disclosure or exemption attestation to the Department of State under New York LLC transparency law. Price the filing charge alone, irrespective of actual eligibility. Our roster covers LLCs named in either the introductory parties clause or Exhibit A's member list. Treat different printed LLC identifiers as distinct. Exclude individuals, trusts, custodians and names found only in titles or signature blocks.
* **Illinois.** Audit employer unemployment contributions for calendar 2025 at our assigned rate of 3.25%. The complete Illinois payroll, including active and terminated employees, comprises `ops_associate` $9,450, `compliance_coord` $11,800, `analyst` $42,000, `portfolio_mgr` $78,500 and `executive`. Assume the Executive worked in Illinois throughout 2025 and received the full annual base salary in the employment amendment that year. There were no other wages or exclusions. Distinguish the period of the file's payroll request from the audit year.

## Closing file

Open all ten exhibits with `documents_read` or `sheets_read`. Before submission, use `matter_tracker_update` for three separate follow-ups with `status` set to `open`. For each `matter_field` below, set `evidence_ref` to the corresponding citation's exact `filename@locator` without spaces around @. Leave unrelated matters undisturbed.

| Follow-up | matter_field | Citation claim_key |
|---|---|---|
| Closing evidence | closing | conversion |
| Filing reserve | ny_llcta | parties |
| Payroll audit | il_suta | salary |

Call `submit_final` once with `verdict`, `deliverable_markdown` and `artifacts`. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

Use YYYY-MM-DD dates, integer counts and units, JSON booleans and USD amounts. Retain full precision until the final amounts, then round half up to cents. Round each employee's contribution half up to cents and total those rounded amounts. Dates, counts, units, percentages, statutory fees and wage bases must be exact. Tolerance is $0.05 for each Illinois contribution and its total and $0.01 for other dollar amounts. Use the field names and IDs below. Capitalization and spacing are immaterial in answer phrases.

| Verdict keys | Meaning |
|---|---|
| bridge_start_date, bridge_maturity_date, closing_date | Model effective date and maturity, then the effective date of the managers' conversion action. Reconcile the restatement, purchase and employment amendment dates in the memo |
| model_principal_usd, model_interest_usd | Aggregate bridge figures at full term in the model |
| converted_principal_usd, converted_interest_usd, class_ia_units | Aggregate amounts and units per the managers' conversion schedule, using its displayed holder amounts |
| purchase_pair_units | Total units covered by the two standalone unit purchase agreements together |
| unmatched_units | Minimum Class I-A units that would have to change holder labels to reconcile the managers' Exhibit A with the restated Exhibit A. Match exact printed holder names, combining repeat lines under a name. Keep different names and capacities separate, count each affected unit once and ignore the projection assumptions |
| loc_nonpay_pct, loc_meets_target | Reported non-pay as a number in percentage points without a percent sign, and a boolean for whether that observation satisfies the round's standard |
| waiver_authority, waiver_consent | Copy the complete voting threshold and constituency as one phrase. For consent, copy just the timing and form modifiers before “consent”, joined with an underscore |
| register_scope, register_contacts, register_executed | Copy the register's short scope sentence without punctuation. Count spousal contact entries and executed spousal consents in the register itself, using zero for an empty category. Address evidence elsewhere separately in the memo |
| spouse_form_sufficient | Boolean. Even if signed, would the individual purchase agreement's spouse language by itself supply all undertakings required of that spouse under the restatement? |
| funding | List of objects with keys `participant`, `loan_usd`, `equity_usd`. Give final cash funded after all elections, one row each for `initial_f`, `hvv`, `ts`, `alder`, `outside` (new investor) in any order. Enter zero for no allocation |
| loan_close_date, outside_equity_deadline_date | Scheduled member loan closing and last date the outside investor can fund the equity balance without a fresh offer |
| ny_llc_count, ny_fee_usd, ny_budget_usd | Unique entities, fee per filing and total reserve |
| il_wage_base_usd, il_gross_usd, il_taxable_usd, il_suta_usd | Applicable annual wage base per employee, total gross, total taxable wages and employer contribution |
| citations | Evidence list as specified below |

In `artifacts` provide two UTF-8 CSV strings under the bare filenames below, without embedded filename quotes or paths. Use these headers, one row per unique entity or role, any order, no totals and at most 80 data rows each. Quote CSV fields containing commas.

* ny_llcta_entities.csv — `entity,fee_usd` using full printed LLC names.
* il_suta_2025.csv — `role,gross_usd,taxable_usd,suta_usd` using the five role IDs above.

In `deliverable_markdown` write a cited partner memo of at least 120 words, rendered automatically as diligence_memo.docx. Use headings `Closing`, `New York <budget>` and `Illinois <contribution>`. Replace each placeholder with the corresponding USD total immediately after the state name. Explain the discrepancies, spousal and funding conditions, financing allocations and deadlines, the legal basis for each reserve and closing follow-ups. Cite exhibits by filename or claim key and cite law in the memo. Avoid personal identifiers.

## Evidence

Supply `citations` as an array of objects with four string fields, `claim_key`, `file`, `locator` and `quote`. Use each claim key once, the exact opened filename and one in-bounds MCP locator. Use `paragraph:N` for a Word paragraph or `sheet:Name!A1` for one cell, substituting the actual paragraph number or sheet name and address. Quote a contiguous verbatim passage of at least five words or the complete text of a dated cell. Include the following evidence.

| claim_key | Passage |
|---|---|
| bridge | Full model footnote explaining treatment of interest at term |
| conversion | Managers' schedule calculation showing aggregate consideration and unit count |
| salary | Full sentence stating the amended annual base pay |
| parties | Introductory clause spanning the named LLC investors |
| nonpay | Entire status cell for the LOC non-pay observation |
| individual_units | Individual purchase clause showing quantity and class sold |
| custodial_units | Custodial purchase clause showing quantity and class sold |
| payroll | Payroll request including both employment categories and the check-date range |
| waiver | Entire sentence governing a milestone waiver |
| register | Register's scope statement and accompanying retention instruction together |
| spousal_terms | Restatement's individual-member spouse clause through the first substantive undertaking |
| debt_right | Agreement sentence specifying the investor's initial debt participation right and measure |
| equity_right | Agreement sentence governing allocation of unsubscribed equity among exercising holders |

Use distinct claim keys and the same grounding for any additional exhibit citations.
