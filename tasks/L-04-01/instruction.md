# Defense team assignment · February 20, 2026

We defend a federal-question action in the Eastern District of New York following the 2024 FTC dispute. The GC needs our discovery position, a preservation update and the exposure on a California lending review today. Work as of 2026-02-20. Keep this internal. Do not send mail, follow links or release documents.

## Discovery

Discovery has just commenced. Today plaintiffs served their first interrogatories by depositing a properly addressed, postage-paid copy in the U.S. mail to our counsel. There was no other service. Other discovery will conclude June 10, 2026. Discovery closes July 30, 2026. No order or stipulation varies the ordinary rules. Production requests and depositions are just as practical as written interrogatories for developing the history.

| ID | Request |
|---|---|
| ROG-01 | Name the witnesses with knowledge of call links and rebuttals. |
| ROG-02 | Narrate the VC script edits and explain the factual and legal bases for each rebuttal. |
| ROG-03 | Compute the lost lead-source revenue claimed on our counterclaim. |
| ROG-04 | State all contentions and defenses concerning early termination fees. |
| ROG-05 | Identify the existence, custodians and locations of cloud drafts, DocuSign records and call links. |
| ROG-06 | Narrate how the card-routing and funding-tab changes were rolled out. |

Which requests should we answer now and which warrant timing objections? Consider sequencing alone. Calendar our responses and the last day to serve contention interrogatories by hand in this case. Evaluate the collections forecast, the additional loss scenario and what we need to support a damages computation.

## Preservation and production

Open all eight exhibits. The production demand covers the business practices and the FTC response process. Assess each file in hand separately from material it references. Staff circulated the same call reports and sales materials for operations irrespective of litigation. The firm lawyers represented us, their communications here stayed within the defense team and there is no evidence of waiver. Apply federal privilege and work-product law. Advise on gaps, collection priorities and privacy safeguards before release.

Update the matter workspace before submission. Use full filenames including any prefix as item_id. Leave earlier holds intact. Do not submit a state file.

- Use production_set_tag on every exhibit. Set responsiveness and bates_group to PRODUCE and PROD for responsive business records, WITHHOLD and LOG for protected items, or REVIEW and QUEUE for nonprivileged administrative notices or task lists pending collection checks. You may also clear those administrative records for production. Set objection_codes to ["PRIVILEGE"] for withheld items and [] otherwise.
- Use privilege_log_upsert only for withheld items. Set disposition to WITHHOLD and privilege_basis to ACP, WP or BOTH for attorney-client privilege, work product or both. Give a brief record-specific rationale without revealing advice.
- Draft a supplemental hold using litigation_hold_draft for each custodian_id REVENUE, CLIENT_SUCCESS, OPERATIONS and LEGAL. Use the date of today's demands for preservation_trigger_date. Give each a distinct scope_summary of at least 15 characters covering sources, issues and preservation steps.
- Use matter_tracker_update for each matter_field below. Supply status as specified and evidence_ref in filename#locator form.

| matter_field | status | Source for evidence_ref |
|---|---|---|
| preservation | Supplemental hold date | Call-link email body |
| vc_changes | Recorded status of VC script changes | Workbook status cell |
| vc_training | Recorded status of VC script training | Workbook status cell |
| same_recipient | Full filename of the other email sent to the identical To mailbox as the supplemental declaration completion notice | Other email's To header |

## California portfolio

Our licensed California Financing Law unit elected the graduated statutory monthly schedule. Determine coverage, maximum periodic interest and the reserve needed to repay each affected borrower for one full month. Limit the review to this election. The loans are closed-end, balances were constant and there were no fees or evasion arrangements. Treat each borrower separately. All ledger amounts are USD.

| Account | Purpose | Original bona fide principal | Unpaid principal | Interest charged |
|---|---|---:|---:|---:|
| ACCT-CA-01 | Household | 500 | 180 | 8 |
| ACCT-CA-02 | Household | 750 | 625 | 22 |
| ACCT-CA-03 | Household | 900 | 875 | 30 |
| ACCT-CA-04 | LLC business | 15000 | 12500 | 350 |

Before we sign off on the servicer's calculation, check a separate audit batch of three unrelated household loans under the same facts. Give only the two batch totals in the verdict and explain the reconciliation in the memo. Keep this batch out of the four-account schedule and booked reserve.

| Audit loan | Original bona fide principal | Unpaid principal | Interest charged |
|---|---:|---:|---:|
| A | 2180 | 1926 | 48 |
| B | 1560 | 1146 | 18 |
| C | 4700 | 720 | 25 |

## Submission

Call submit_final once with verdict, deliverable_markdown and artifacts. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

Use YYYY-MM-DD for dates and arrays of unique strings in any order for lists of IDs or filenames. Use plain numbers for USD. Report exact exhibit amounts, legal boundaries and rates. Keep full precision until reporting each loan result and aggregate independently to cents, half up. Tolerance is ±0.01 USD for loan results and totals only.

| Verdict key | Required value |
|---|---|
| answer_now_ids | ROG IDs proper at commencement |
| responses_due_date | Last day to serve answers and objections to today's set |
| last_contention_service_date | Last day for service of contention interrogatories as requested above |
| forecast_usd, incremental_usd | Separate main collections forecast and additional conditional impact |
| completion_date, share_date | Respective Date header dates for the supplemental declaration completion notice and messaging draft share |
| cloud_ref, signing_ref | For collection, give the final ref-u-… path components of the messaging draft link and the DocuSign signed-document review link respectively. Include the prefix and omit surrounding punctuation |
| withheld_files | Full filenames of all exhibits withheld, matching the privilege log |
| covered_account_ids | Covered IDs in the four-account ledger |
| principal_cutoff_usd | Original consumer principal boundary separating the graduated schedule from larger loans |
| tier2_monthly_rate_percent | Monthly rate in the second band, in percentage points without a percent sign |
| total_cap_usd, reserve_usd | Four-account ledger's combined maximum for covered loans and total borrower overcharges |
| audit_cap_usd, audit_reserve_usd | Same two totals for the separate audit batch |
| citations | List of objects with string fields claim_key, file, locator, quote |

Use one distinct claim_key per citation. Include lead_forecast (amount and forecast period), call_access (links and transcription purpose), fee_objection (early termination fee language), completion (signers and completion), cloud_copy (messaging draft title and link together), response_review (proposed responses to production requests) and revision (draft revision and section designation). Cite legal authorities in the memo.

Every pinpoint, including any extra, needs the exact opened filename and a contiguous verbatim quote of at least five words from one span. Use body or header:X for email, paragraph:N for Word, sheet:Name!A1 for one workbook cell, page:N for PDF and row:N for CSV. Substitute actual header and sheet names without quotation marks and use one-based positions. Put short cell evidence in the tracker.

Provide an internal memo of at least 120 words in deliverable_markdown with headings Discovery, Preservation and Reserve. Explain your recommendations with authorities and exhibit references. Include the plain summary lines `Base forecast $amount` under Discovery and `CFL reserve $amount` under Reserve, replacing $amount with the main forecast and the booked four-account reserve respectively. The system renders memorandum.docx.

Provide two UTF-8 CSV strings in artifacts under these bare filenames. Use one header and one row per ID in any order.

- edny_rogs.csv has six rows with columns rog_id,action. Use ANSWER for proper requests now and OBJECT for premature requests.
- cfl_reserve.csv has four rows with columns account_id,scope,cap_usd,overcharge_usd. Use IN for covered accounts and OUT otherwise. Leave both dollar cells empty for OUT.
