# Coverage file review for the insured

As of 2026-02-20, advise the general counsel and litigation partner on our pending D&O/E&O matter in the Central District of California. We need a calendar for the opening motion and court trial, instructions on the service waivers and a defensible presentation of preservation hosting costs to the insurer. Use neutral roles and exhibit IDs throughout, including in the matter file. Omit personal and firm names, contact details and signatures, even in excerpts. Send nothing.

Determine whether the firm discussing its engagement had authority to sign a waiver or accept service. Assess whether the record establishes either agency or a common legal interest protecting counsel advice shared externally. Address the reimbursement correspondence, including any conflict in dates, what it proves about insurer approval and what we still need to obtain.

Reconcile the full hosting bills. Before we present them, I need to know how much net spend lacks individual account support in this file. Treat a linked allocation as supported for this purpose only if the same bill includes a separate service breakdown for that account. Match within each bill by net allocation where identifiers are unavailable. This is a documentation review, separate from any opinion on recoverability.

## Compliance review

Identify the provisions that control these two questions under the law in force on the review date.

* For a covered New York commercial sale, assume a New York licensed insurance producer gave the purchaser a written compensation disclosure on the sent date of the standalone preservation software reimbursement request. Use the outer Date header of that request for this assumption. No agreement transfers recordkeeping. What minimum retention applies to the producer’s copy? Report the anniversary date on which the minimum ends and whether it is still running on the review date.
* For a potential exclusion, apply only California’s statutory Do Not Call list currency requirement. Leave federal timing out of this analysis. Assume a covered solicitor obtained one FTC list snapshot at the start of the earliest hosting service period and used it on the 15th of every billed service month. Determine the maximum age and the last calendar date that snapshot was current. Classify each wave. How much net hosting falls in months that fail, and how much of that amount also lacks individual account support? Within that unsupported amount, isolate the combined net cost of the two services billed as Elastic Compute Cloud and Simple Storage Service. Operations needs that figure to prioritize follow-up. Distinguish this scenario from evidence of actual calls or coverage.

## Matter file

Open the exhibits with documents_read or mail_read. Use exact filenames as item_id. Limit the privilege log and production tags to the service-waiver correspondence, court orders and hosting invoices. The separate reimbursement exchange is outside that review.

* Screen for counsel communications that require review for possible loss of privilege through further distribution. Use privilege_log_upsert only for items requiring that review, with disposition REVIEW, privilege_basis ACP for an attorney-client issue and a concise rationale. Keep those items out of production pending review.
* For the remaining producible items in scope use production_set_tag with responsiveness RESPONSIVE, bates_group SERVICE, COURT or HOSTING according to record type and objection_codes [].
* Use litigation_hold_draft for CLOUD_OPS and LEGAL_FILES. Use the assumed disclosure date above as our administrative preservation_trigger_date for both. Give each custodian a distinct scope_summary of at least 15 characters covering systems, subjects and period.
* Use matter_tracker_update for the two court dates. Use the corresponding verdict key as matter_field, the ISO date as status and the order pinpoint as evidence_ref in plain text in the form filename#page:N.

## Submission

Call submit_final once with verdict, deliverable_markdown and artifacts. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

Use YYYY-MM-DD dates, integer counts and periods, and JSON booleans. For each governing section supply the section number as a JSON string, even if it consists entirely of digits. Retain any decimal point and omit titles and subdivisions. Identify the NYCRR section imposing copy retention and the California Business and Professions Code section prescribing list age. Use decimal USD to cents, with positive credit magnitudes and absolute tolerance $0.01 per amount. Other answers are exact.

| Type | Verdict keys |
| --- | --- |
| Governing section | ny_producer_retention_section, ca_dnc_list_age_section |
| Date | ny_producer_disclosure_date, ny_producer_retention_end_date, dnc_list_snapshot_date, ca_dnc_last_current_date, cd_cal_opening_motion_deadline, cd_cal_court_trial_date |
| Integer | ny_producer_retention_years, ca_dnc_statute_max_list_age_months, ca_dnc_compliant_wave_count, ca_dnc_noncompliant_wave_count, hosting_invoice_count |
| Boolean | ny_producer_retention_active_as_of_date, disclaiming_firm_has_service_authority, record_establishes_external_recipient_privilege_agency (either protective relationship), record_establishes_insurer_reimbursement_approval |
| USD | total_hosting_gross_charges_usd, total_hosting_credits_usd, total_hosting_net_due_usd, total_net_without_detail_usd, noncompliant_months_net_hosting_usd, noncompliant_net_without_detail_usd, noncompliant_compute_storage_without_detail_usd (combined amount for the two named services) |

For the required key insurer_approved_hosting_usd, report the true underlying value, or null if indeterminate from the record. The record_establishes booleans ask whether the file proves the proposition.

Include citations as an array in verdict. Each object has four string fields, claim_key, file, locator and quote. Use each required claim_key below once. For file give the exact opened filename. For quote use a contiguous verbatim excerpt from the cited location with at least five words or a complete structured value.

Use page:N for a PDF page, counting from one. A positive page number may have leading zeros, including in tracker references. For mail use body or header:X, replacing X with the actual header name. Use plain text for filenames, required keys and tracker references. Surrounding whitespace is ignored. Additional citations may use any distinct, nonempty string as claim_key and must meet the same source and quotation requirements.

| claim_key | Passage to quote |
| --- | --- |
| calendar | Order text spanning the opening motion and trial dates |
| forward | Forwarded recommendation about the reservation and invoices |
| authority | Firm’s sentence addressing its authority to accept service |
| routing | Follow-up sentence about who will respond for each defendant |
| sent | Complete Date header value of the standalone request |
| preservation | Request sentence explaining the litigation preservation purpose |
| submission | For privacy, quote only the sentence in the reimbursement reply beginning “If he believes” and ending “the invoices.” Omit all surrounding text. |
| invoice_YYYY_MM | One per service month, substituting its year and two-digit month. Quote the invoice summary spanning gross charges, credit and net total. |
| allocation | For the largest invoice by net due, quote the account allocation summary from the first credited account’s net amount through the total allocated. |

In artifacts supply one UTF-8 text entry with the bare filename hosting_reimbursement_and_ca_dnc_schedule.csv. Use the ten distinct columns below and one row of ten cells per invoice, six rows in all. Give the exact filename, inclusive service dates, net spend lacking individual account detail for that bill and true or false for list currency.

```csv
file,invoice_date,period_start,period_end,gross_charges_usd,credits_usd,net_due_usd,net_without_detail_usd,wave_date,ca_dnc_statutory_compliant
```

Write a partner memo of at least 120 words in deliverable_markdown with headings Analysis and Schedule. Explain your advice and next steps with legal authorities and exhibit pinpoints. Under Schedule include a two-column Markdown table with a header, separator and outer pipes on every line. Label the two data rows All months and Flagged months. The latter covers service months whose calling wave fails the California list currency requirement. Give only the corresponding full net USD amount in the adjacent cell, including spend that lacks account detail. The system renders coverage_reimbursement_and_compliance_memo.docx.
