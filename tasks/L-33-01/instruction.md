# Pre-closing review for Entity-03A3, LLC

Please advise the closing committee of Entity-03A3, LLC as of February 20, 2026. Assess California consumer privacy exposure, reconcile the Illinois unemployment contribution and prepare our internal discovery set. Our first indication of a dispute came on February 17, 2026, when we received a written demand threatening suit in federal court in California over lead handling and funding calls. No case has been filed. Keep all work inside the matter and send nothing externally.

## California

Assess current CCPA business coverage separately for each for-profit company. All operate in California and decide how to collect and use California consumers’ personal information. There is no common branding, joint venture or voluntary certification. Annual purchases, sales and sharing of personal information together involve only a few thousand consumers or households across the group, including joint activity. No affiliate earns revenue from sales or sharing of personal information.

Finance reports the following gross revenues for the preceding calendar year.

| Affiliate | Gross revenue USD |
|---|---:|
| AFF-01 | 19,400,000 |
| AFF-02 | 24,150,000 |
| AFF-03 | 25,850,000 |
| AFF-04 (Entity-03A3) | 31,200,000 |

Distinguish what the record supports from the committee’s reserve scenario. For each covered business, model one current incident affecting 250 California adults, assuming all conditions for private statutory recovery are satisfied and no greater actual damages. Separately budget maximum administrative fines for ten unintentional and four intentional violations involving adults per covered business.

The buyer also wants an independent incident response exercise for AFF-04. Keep this hypothetical out of the reserves, actual findings and matter updates. Suppose that on February 10, 2026 we first discovered that an intruder had exploited our inadequate security the previous evening and downloaded a copy of one AFF-04 electronic archive to an outside server. AFF-04 owned the data. No earlier notice, exemption or ground for delay applies. All data were nonpublic, unencrypted and unredacted. Everyone was an adult California resident. Assume all procedural prerequisites to eventual private recovery are met and no one suffered actual damages.

Use the exhibits to size the archive. These are disjoint populations and the only data copied for each.

- The approval file represented one person per distinct Salesforce ID with at least one application showing Status of Approved and an Application Date on or after the updated Marketing Fee start date in the addenda. Each record contained a full name and driver’s license number.
- Each advisor activity row represented a different person. Those with Qualified Lead Status equal to Qualified had only a non-email username and working password for an online account. All other rows held only a name and phone number.
- The responsive dialer file contributed one person per distinct ANI across all outbound Prime campaigns for the lead generator named in the EX_03 campaign overview. Each had only an email address and working password for an online account.

Apply California’s security breach notification law to resident notices and any Attorney General filing. Assume all required resident notices went out together on February 18, 2026. Give the statutory outside dates even for completed actions. Also assess the maximum private statutory damages under the CCPA for this exercise.

## Illinois

Payroll reports the following wages paid in 2025 by our single Illinois employer, in USD. These are all payments. Apply the employer’s stipulated all-in state UI rate of 3.50%. The first three quarters were settled correctly. Finance remitted $587.30 for Q4. Determine the principal adjustment at closing, excluding interest and penalties.

| Employee | Q1 | Q2 | Q3 | Q4 |
|---|---:|---:|---:|---:|
| IL-01 | 0 | 0 | 2100 | 4300 |
| IL-02 | 0 | 3650 | 3900 | 3700 |
| IL-03 | 3120 | 3550 | 3230 | 3690 |
| IL-04 | 3200 | 3300 | 3450 | 3800 |
| IL-05 | 3100 | 3580 | 3610 | 3626 |
| IL-06 | 4050 | 4470 | 4880 | 5000 |
| IL-07 | 8300 | 10600 | 10800 | 12900 |
| IL-08 | 17500 | 19200 | 19900 | 21800 |

## Record review and preservation

Open all eight exhibits. The demand covers every version of the lead purchase terms, funding and application transcripts, the full approval and advisor activity histories, and calendar 2024 dialer exports. The date restriction applies only to dialer exports. Classify each file as a whole. For the ESI reconciliation count all data rows including repeats, omitting headers.

Before submission, make the following workspace updates.

- Use production_set_tag only for responsive items. Use the exact filename as item_id and the appropriate bates_group of CONTRACTS, TRANSCRIPTS, APPROVALS, ACTIONS or CALLS. Set responsiveness to RESPONSIVE with objection_codes [] for producible material. For any privileged material use RESPONSIVE_PRIVILEGED with ACP or WORK_PRODUCT codes as applicable. Use privilege_log_upsert only for actual privilege withholdings with disposition WITHHOLD, privilege_basis and a rationale. Confidentiality safeguards are handled separately.
- Use litigation_hold_draft for LEAD_OPS and CALL_ADMIN with the matter’s preservation_trigger_date in YYYY-MM-DD. Give each custodian a distinct scope_summary of at least 15 characters addressing sources, period and subject matter.
- Use matter_tracker_update for matter_field application_privacy. Set status to your privacy assessment below. Set evidence_ref to the exact filename and locator of your application_fields citation joined by @.

## Closing package

Call submit_final once. Supply verdict, deliverable_markdown and artifacts. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

Use these verdict keys. Use USD numbers with a $0.01 absolute tolerance, exact integer counts, YYYY-MM-DD dates and exact identifiers. Lists and schedule rows may be in any order.

- California coverage and units — ca_threshold_usd (annual revenue), covered_ids (array of affiliate IDs), private_min_usd and private_max_usd per consumer per incident, ordinary_fine_usd and intentional_fine_usd as maximum fines per violation.
- Combined reserve scenario across covered businesses — private_reserve_min_usd, private_reserve_max_usd, admin_reserve_usd.
- Actual record — actual_consumer_incidents (consumer and incident pairs), actual_violations (violation count) and actual_exposure_usd (total California exposure). For each, report the true underlying value, or null if indeterminate from the record. Use application_privacy for the application call assessment. Our tracker codes are NO_INDICATOR for no personal data concern, RISK_ONLY for a handling risk without evidence of a qualifying breach, and BREACH_SUPPORTED for evidence supporting such a breach.
- Independent exercise only — drill_notice_count for residents legally requiring notice, drill_private_max_usd for the aggregate CCPA statutory damages ceiling, drill_resident_due and drill_ag_due for the respective notice and filing deadlines. For each deadline report the true underlying value, or null if indeterminate from the record. Also use null if no fixed deadline applies.
- Illinois — il_wage_base_usd per employee, il_taxable_usd and il_tax_usd for the full year before payments, and il_adjustment_usd for the signed principal balance, positive for a shortfall and negative for a credit.
- Records — csv_roles as an array of {"file": "exact filename", "role": "code"}, one per CSV. Use APPROVALS, ACTIONS, CALLS or EXCLUDED. For the committee’s ESI heading, report bundle_file_count as the number of distinct exhibits across all formats recommended for production after any privilege withholdings.
- Approval and advisor histories — approved_rows and approved_usd for the count and total of Total Approval Amount where Status is Approved. Give action_rows for all advisor activity and terminated_rows for those with FA Team equal to TERMINATED.
- Dialer reconciliation — call_rows for all responsive traffic including system calls, distinct_agents for distinct responsive AGENT identifiers excluding blanks and [None], and dummy_rows for responsive rows with a dummy call disposition. Give excluded_dummy_rows for the corresponding dummy count outside the request.
- citations — an array of {"claim_key": "unique key", "file": "exact opened filename", "locator": "single span", "quote": "verbatim excerpt"}. Use campaign_02 and campaign_03 for the respective addenda, quoting who will generate and deliver leads in each campaign overview. Use fee_start for the Marketing Fee date in EX_02, including the fee label and full date. Use review_topic for the question about walking through a particular evaluation, including whose evaluation, and application_fields for the passage listing both phone types and email. Identify the supporting transcript for each. Each quote, including any additional support, must be at least five consecutive words from one span. Preserve punctuation and any intervening transcript line numbers. Use the tool’s one-based paragraph:N for DOCX, page:N for PDF and row:N for CSV, where N is a positive integer. Keep legal authorities in the memo.

In artifacts provide two UTF-8 CSV strings under the bare filenames below, with no embedded quotes in filenames. Use the exact headers shown, one row per ID and no totals. Round dollar amounts to cents.

- ca_affiliate_schedule.csv (four rows) — affiliate_id,revenue_usd,covered,private_min_usd,private_max_usd,admin_max_usd. Use true or false for covered and the affiliate’s reserve totals in the last three columns, zero where outside coverage.
- il_suta_schedule.csv (eight rows) — employee_id,gross_usd,taxable_usd,tax_usd,q4_taxable_usd. Report annual gross wages, annual taxable wages, annual contribution before payments and the portion of taxable wages attributable to Q4.

Write the committee memo in deliverable_markdown (at least 120 words). It renders to partner_memo.docx. Use four Markdown headings in the committee’s format. Replace each bracketed label with the corresponding verdict value in digits or words. Use USD for the two dollar amounts.

- Executive Summary
- California — [admin_reserve_usd]
- Illinois — [il_taxable_usd]
- ESI — [bundle_file_count] files

Explain the recommendation, controlling authority, coverage, reserves and payroll adjustment. Summarize the exercise by population and explain the calendar. Address what the records show about data handling, the limits of the figures, privilege and preservation. Omit personal identifiers.
