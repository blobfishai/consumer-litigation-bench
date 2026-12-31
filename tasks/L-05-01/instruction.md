# Entity A | Discovery and payroll reimbursement

Litigation partner to case team · February 20, 2026

We defend Entity A in a commercial and payroll reimbursement action in the U.S. District Court for the Eastern District of New York. Please advise me which requests to answer now, what to preserve and produce, and how much of the plaintiff's demand to dispute. Reconcile the Exchange collection and the tax figures so I can use them in our conference. Apply the law as of 2026-02-20. Keep all work internal. Draft only and never send mail.

## Matter file

On January 14, 2026 we received a written demand unequivocally threatening this suit. There was no earlier warning. That day outside counsel privately emailed our general counsel (gc_entity_a@meridiancap-example.test) advice on exposure and how to defend the case. The message, tracked as GC_COUNSEL_EMAIL_20260114, went only to the GC. It enclosed unchanged copies of EX_01_1_exchange.eml and 186db44e_EX_01_1_exchange.eml. The business archive independently holds the five June exports sent to our commercial adversary. The January communication and payroll facts are supplied here. Only the five exports are in the mail repository.

Discovery opened February 9, 2026. Under a coordination order with a related action in the Southern District of New York, both actions follow that district's local provisions for written discovery. There are no other special orders, stipulations or extensions. Other discovery will finish June 12 and the discovery cutoff is July 29, 2026.

On February 11, 2026 plaintiff served the following initial interrogatories by email with written consent and confirmed receipt. That same day it mailed a separate document request by ordinary U.S. mail to counsel's proper address, seeking the January message with attachments and all five archive exports.

| ID | Request |
|---|---|
| ROG_1 | Name the witnesses with relevant knowledge. |
| ROG_2 | Give the computation of each claimed damage category, including the disputed 2025 Illinois unemployment contribution. |
| ROG_3 | Identify the existence, custodian, location and general description of responsive Exchange records. |
| ROG_4 | Narrate the entire course of the 2024–2025 financial-provider dispute and explain the business decisions made. |
| ROG_5 | State all facts and contentions supporting each defense. |
| ROG_6 | Explain counsel's strategic reasons for selecting particular exports for defense review, including the legal advice conveyed to the GC. |

Assess subject matter, timing and protection. Set aside burden and drafting objections. Records and depositions are readily available for the business history. Calendar our written responses and the last ordinary date to serve a fresh contention interrogatory electronically.

Plaintiff seeks reimbursement of unemployment contributions calculated on all gross pay. Entity A's all-in Illinois employer unemployment contribution rate for 2025 is 3.825%. These are the only wages paid by this employer to these six covered employees, all in Illinois, with no special exclusions or credits. Finance also needs the fourth quarter component of our annual exposure.

| Employee | Paid through Sept 30 (USD) | Full 2025 (USD) |
|---|---:|---:|
| IL-EMP-01 | 5,500 | 7,400 |
| IL-EMP-02 | 9,600 | 11,850 |
| IL-EMP-03 | 13,750 | 29,600 |
| IL-EMP-04 | 39,900 | 54,000 |
| IL-EMP-05 | 62,100 | 86,500 |
| IL-EMP-06 | 89,000 | 124,000 |

## Workspace

Open every export with `mail_read`. Record final decisions in the workspace before submitting. Use the following office codes.

* Record only withheld items with `privilege_log_upsert`. Use the tracking ID or full filename as `item_id`, `WITHHOLD_FULL` for an entire item or family and `SPLIT_WITHHOLD_PARENT` for withholding the message while releasing its enclosures. In `privilege_basis` give every applicable basis using `Attorney-Client Privilege` and/or `Work Product`, joined by ` / ` if both. Give a factual `rationale` of at least 15 characters.
* Use `production_set_tag` on the five exports only. Each `item_id` is the exact filename. Use `RESPONSIVE`, `RESPONSIVE_PRIVILEGED` or `NON_RESPONSIVE` for `responsiveness`, and `ENTITYA_PST_VOL01` for production or `PRIV_HOLD_VOL01` for withheld material as `bates_group`. List applicable `objection_codes` from `ACP_PRIVILEGED`, `WORK_PRODUCT`, `LOCAL_RULE_SCOPE` and `PROPORTIONALITY`. For none use [] or ["NONE"].
* Use `litigation_hold_draft` for the archive custodian and GC only. Use their exact email addresses as `custodian_id`, the ISO `preservation_trigger_date` and distinct role-specific `scope_summary` texts of at least 15 characters each.
* Use `matter_tracker_update` once per field below. Enter your decision code in `status` and a single reference in `evidence_ref`.

| matter_field | status codes | evidence_ref |
|---|---|---|
| edny_interrogatory_posture | LOCAL_COMMENCEMENT_LIMIT_APPLIES or NO_LOCAL_COMMENCEMENT_LIMIT | Any export filename responsive to ROG_3 |
| pst_privilege_split_posture | WITHHOLD_PARENT_AND_ATTACHED_SHARDS, SPLIT_WITHHOLD_PARENT_PRODUCE_SHARDS or PRODUCE_ALL_RECORDS_AND_PARENT_EMAIL | One exact filename enclosed with the January email |
| il_suta_2025_damages_rebuttal | UNCAPPED_GROSS_PAYROLL_BASE_APPLIES or STATUTORY_WAGE_BASE_CAP_APPLIES | il_suta_2025_schedule.csv |

## Submission

Call `submit_final(verdict=..., deliverable_markdown=..., artifacts=...)` once. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

Use ISO dates (YYYY-MM-DD), JSON booleans and unordered arrays of unique strings for ID lists. For each field report the true underlying value, or null if indeterminate from the record. Use USD amounts without currency symbols in data files. The per-employee base, day counts and byte figures are exact. Give other dollar amounts to cents (±0.01), rounding half up at each reported result using unrounded inputs for totals. Overstatement is positive when plaintiff asks for more. Treat archive ranges as start-inclusive and end-exclusive in a common address space. Report the represented bytes, independent of email file size.

### Verdict fields

* `task_id` is L-05-01 and `as_of_date` is the review date.
* `edny_initial_interrogatory_limit_applies` is a boolean for whether a local subject-matter restriction governs this case at commencement. Partition all six ROG IDs between `permitted_initial_interrogatories` and `objectionable_initial_interrogatories`. Also list the subset that necessarily calls for privileged communications or protected work product in `privilege_barred_interrogatories`.
* Give `interrogatory_response_date` and `production_response_date` for the last timely written responses or objections. Give the corresponding total calendar days after service, including any service allowance, as `interrogatory_response_days` and `production_response_days`. Give `last_contention_service_date` and `minimum_contention_lead_days` for fresh electronic service before cutoff. All day counts are exact integers.
* Give numbers for `il_suta_2025_wage_base_usd` (annual per employee), `il_suta_2025_total_gross_wages_usd`, `il_suta_2025_total_taxable_wages_usd`, `il_suta_2025_total_excess_wages_usd`, `il_suta_2025_employer_tax_usd`, `il_suta_2025_plaintiff_claimed_tax_usd`, `il_suta_2025_tax_overstatement_usd` and `il_suta_2025_q4_employer_tax_usd`. Only the last amount covers Q4 alone.
* Give `pst_custodian_address` and `pst_counterparty_address` as the common sender and recipient addresses, `pst_total_reconciled_bytes` and `pst_largest_shard_bytes` as integers, `pst_largest_shard_file` as an exact filename and `pst_any_byte_overlap` as a boolean.
* Give `family_treatment_differs` as a boolean indicating whether the January message and its enclosures call for different production decisions, `withhold_and_log_ids` and `produce_non_privileged_shard_files` as ID lists, and `preservation_trigger_date` as a date.
* `citations` is an array of objects with string fields `claim_key`, `file`, `locator` and `quote`. Every citation, including extras, needs a distinct claim key, exact opened filename and a contiguous verbatim excerpt. Use `body` or `header:X` where X is From, To, Date, Subject or Message-ID. Quote complete header values without labels. Use `shard_NN_byte_span` for each export, replacing NN with its two-digit subject number and quoting the complete bracketed range from its body. Also use `pst_custodian_header` for From and `pst_counterparty_header` for To from any export. Supplemental quotes should give the full header value or complete range.

### Schedules

In `artifacts` provide the following two UTF-8 CSV strings. Use the bare filenames as keys without embedded quotes. Include headers, one row per ID, no totals. Column and row order are immaterial.

**pst_shard_schedule.csv** · Five rows. Use exact filenames, integer shard numbers and offsets, complete Message-ID values including angle brackets, true/false attachment flags and either PRODUCE_NON_PRIVILEGED or WITHHOLD_PRIVILEGED.

`file,shard_number,message_id,start_byte,end_byte,byte_length,attached_to_gc_email,production_tag`

**il_suta_2025_schedule.csv** · Six rows. Give annual figures except for the last two columns, which report only wages taxable and employer tax attributable to Q4.

`employee_id,gross_wages_usd,taxable_wages_usd,excess_wages_usd,employer_suta_tax_usd,plaintiff_claimed_tax_usd,tax_overstatement_usd,q4_taxable_wages_usd,q4_employer_tax_usd`

### Partner memo

In `deliverable_markdown` write at least 120 words for automatic rendering to partner_memo.docx. Use the five headings below. Explain the governing authorities, response dates, calculation, family and production decisions, and preservation steps. Include the annual wage base and identify the largest export by filename. In the summary give two standalone financial lines in the form `Label $amount`, to cents. Spelled-out dollars and cents are fine. Use `Employer tax` for the annual liability and `Overstatement` for the annual variance. Match the corresponding verdict amounts.

- Executive Summary
- Interrogatory Scope Analysis
- Exchange Records and Privilege
- 2025 Illinois Unemployment Tax Computation
- Preservation Hold and Action Plan
