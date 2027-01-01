# Entity-03A3 | Restructuring and litigation

I’m advising management on a settlement reserve and our first discovery responses as of 2026-02-24. What would it cost to satisfy the New Jersey judgments today, what do the operating projections support, and which interrogatories should we answer in our Eastern District of New York case? Reconcile all eight exhibits. Distinguish modeled capacity from cash we could actually commit. Apply the rules and published rates in force on the review date.

## Client instructions

Finance uses the ledger with the most separate column totals and the forecast covering the widest range of income sources. Treat the other version of each as superseded. Explain the material differences and any reliability issues. Repeated transactions within a ledger represent separate advances. An amount supplied by a resolvable spreadsheet reference has the same standing as a typed amount, even where a query shows the cell blank because the export holds no cached result.

Assume the marketing agreement and addendum are effective for the same company and all attribution and qualification conditions are met. For a separate counterclaim illustration, a linked borrower paid $8,400 in Loan Service Fees on funded credit. A new client paid $9,600 expressly against a $13,500 invoice for promoted consulting and paid a separate $2,700 invoice for unrelated training in full. All receipts are gross amounts paid to the company before marketing fees. Identify the instrument controlling a conflict and the marketing fee payable on each relationship. Keep this illustration separate from the reserve and the operating model.

For reserve purposes, assume one ordinary New Jersey Superior Court money judgment against the company per distinct Client Name with qualifying advances. Each was entered 2026-01-05 for that client's combined positive IOF ECR where Into Funding is Yes in the selected ledger. No other amounts, payments, special orders or agreements affect the judgments. Determine the governing postjudgment terms and payoff through the review date. Round interest once per judgment to cents, half up, then total the schedule.

Use the Q3 management summary's departmental projections that can be reconciled to numeric before and after monthly costs. Give no credit for unsupported savings. Use the selected model's forecast volume, preserving fractional expected units. Reconstruct the economics from the labeled inputs and applicable cost adjustments. Measure incremental contribution over the existing application fee, with product cost per fulfilled signing and any refinancing income at the stated participation and commission assumptions on that same population. Carry full precision through annualization.

Our screening policy combines a full year of those monthly savings with annual incremental contribution. Report the payoff as a percentage of that annual capacity and the months of level capacity needed to fund it. With positive capacity, classify a burden up to 25% as adequate, above 25% through 100% as strained and above 100% as impaired. Nonpositive capacity is impaired.

## Discovery and file handling

Opposing counsel served the following interrogatories at the commencement of discovery in our civil action in the Eastern District of New York. To coordinate discovery with a related case, the judge's scheduling order adopts the Southern District of New York's ordinary local practice for interrogatories in this action. There are no other variations. Depositions and document requests are equally practical for obtaining narrative evidence.

Does a restriction on the subjects of initial interrogatories govern this case? Tell me which requests to answer now and which, if any, to object to as premature. Explain where any restriction comes from. Limit the rulings to timing and scope. Use the file links below for our internal audit.

| ID | Request | File links for our audit |
| --- | --- | --- |
| I1 | Name the witnesses with relevant knowledge of the two marketing instruments. | Both instruments |
| I2 | Explain management's reasons for each Q3 layoff. | Savings study |
| I3 | Give only the computation of damages on our pleaded revenue and fee-offset counterclaim. | Selected forecast and both instruments |
| I4 | State all factual and legal contentions supporting insolvency, including the impact of workforce and organizational changes. | Savings study and organizational presentation |
| I5 | Identify the existence, custodians and locations of ledger and forecast records. | All versions of both |
| I6 | Narrate the history of every bank negotiation in the funding program. | Selected ledger |

Separately from I1 through I6, what is the last date we can serve an interrogatory seeking the other side’s claims and contentions without further leave? Assume all other discovery concludes on 2026-07-10, the discovery cutoff is 2026-08-31, and service by agreed email is effective on transmission. Count the time as the federal rules require.

Use the matter tools before submitting. Do not transmit anything. Our internal staging policy does not determine whether documents must be produced.

* Draft a litigation hold for each exhibit using litigation_hold_draft. Use its full filename as the archive custodian_id, 2026-01-05 as the preservation_trigger_date supplied by the client, and a distinct, file-specific scope_summary of at least 15 characters.
* Apply production_set_tag to each filename as item_id. Superseded copies take precedence with responsiveness hold_superseded, bates_group ARCHIVE and objection_codes `["prior_version"]`. For the rest, assign both agreements to I1, the savings study to I2 and I4, the forecast to I3, the presentation to I4 and the ledger to I5. Use these IDs as bates_group, joined by + in ascending order. If any assigned request is answerable now, use produce_initial and an empty objection_codes array. Otherwise use defer_objected and the assigned IDs as objection_codes.
* Use matter_tracker_update for each matter_field below. Set evidence_ref to the matching verdict citation as filename@locator.

| matter_field | status | Citation key |
| --- | --- | --- |
| initial_answers | Answer-now IDs in ascending order joined by commas, or none | msa |
| preservation | drafted | background |
| nj_payoff | Aggregate USD payoff as a plain decimal string | ledger |
| ability_to_pay | Screening classification | forecast |

## Submission

Use submit_final once. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

Use exact filenames including extensions and prefixes. Express amounts in USD, percentages in percentage points and time to fund in months, with absolute tolerance 0.01 in each unit. Use exact rates, legal limits, dates, integer counts, identifiers and lower-case codes. Lists are unordered and duplicate-free. For each numeric field, report the true underlying value, or null if indeterminate from the record.

| Verdict keys | Contents |
| --- | --- |
| sources | Array of {"file": "...", "role": "..."} with one entry per exhibit. Use each role once. Use ledger and forecast for the selected versions, prior_ledger and prior_forecast for the superseded versions, and savings, msa, addendum and background for the remaining files. |
| conflict_file, loan_fee_usd, consulting_fee_usd | Controlling filename in a conflict and the two illustrative fees payable to the marketer |
| funded_rows, monthly_savings_usd, annual_contribution_usd | Count of qualifying advances before consolidation, supported monthly savings and annual incremental contribution |
| nj_rule, nj_breakpoint_usd, accrual_days | Governing interest rule number only as a string without subdivisions, applicable monetary dividing line and elapsed days |
| principal_usd, interest_usd, payoff_usd | Aggregate judgment figures |
| edny_limited, answer_now | JSON boolean indicating whether a local subject-matter limit applies at commencement in this case under the scheduling order, and an array of IDs to answer now |
| contention_service_date | Last permissible service date for our own contention interrogatory, YYYY-MM-DD |
| capacity_files, annual_capacity_usd, burden_pct, runway_months, ability_to_pay | Array of filenames contributing operating capacity, annual USD, payoff percentage, funding months and screening classification |
| citations | Array of {"claim_key": "...", "file": "...", "locator": "...", "quote": "..."} |

Open each exhibit. Use its source role as the claim_key for one citation. Quote at least five words or tokens verbatim and contiguously. For each ledger include the ECR movement heading and the first column total formula at or to the right of that heading. For each forecast include the application fee and base product cost with labels and amounts. For savings include the projected monthly savings heading and largest supported departmental figure. For each instrument quote its percentage and fee base together. For the presentation quote the cover title and date. Any extra citations must also be grounded with unique keys.

Use `page:N` for PDF, `paragraph:N` for Word and `sheet:Name!A1` or `sheet:Name!A1:B2` for Excel, substituting actual sheet names and addresses. Use one-based numbers and in-bounds rectangular ranges of at most 25 cells. Assemble ranges from the individual cells returned by sheets_read. Read ranges left to right, then down, joining nonempty cell texts with spaces, including displayed formulas. Keep punctuation and internal characters intact.

Supply two UTF-8 text entries in artifacts using bare filenames without embedded quotes or paths. Limit each schedule to 80 data rows.

* nj_payoffs.csv has exactly these columns in any order — `client,principal_usd,tier,rate_pct,interest_usd,payoff_usd`. Use one row per judgment with the exact Client Name, tier standard or over_limit, and the annual rate in percentage points. Use plain numbers without currency or percent signs. Omit totals.
* edny_audit.json is an object keyed by I1 through I6. Each value has ruling (use `answer` or `object` at this stage), rule (the local rule number governing initial scope under our order as a string without subdivisions, or `none` if inapplicable) and files (array of filenames per the audit table). Include the governing rule for each decision, including requests you would answer.

Provide the partner memo in deliverable_markdown for automatic rendering to memorandum.docx. Use at least 120 words and four headings. Use `## Reconciliation`, `## New Jersey $<aggregate payoff>`, `## Ability-to-Pay $<annual capacity>` and `## Discovery`. Replace each placeholder including angle brackets with the amount to cents. Explain the source choices, fee treatment, legal authorities, liquidity caveats and response plan.
