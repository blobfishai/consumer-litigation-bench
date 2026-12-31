# Meridian Capital Advisory | Litigation partner assignment

As of 2026-02-20, we defend Meridian in a new federal civil action in the Eastern District of New York. Discovery has just opened after the parties’ planning conference. Opposing counsel confirmed that today they properly served their first interrogatories solely by depositing them in the U.S. mail addressed to our counsel. No order, stipulation or individual practice changes the ordinary limits or timing. Tell me what we must answer now, when to serve our response and which records to preserve. Apply the federal and local rules in force in this court on the review date.

Counsel reused the numbered California interrogatories in our file. Treat every distinct numbered question actually reproduced, including those embedded in responses or workbooks, as addressed to Meridian. The earlier service papers and any expedited procedure belong to the other case. Index each printed number once regardless of subparts. The following clarifications are part of today's set.

* The training request seeks only the location and custodians of the training manuals.
* The requests about scripts and advertising seek only names of participants with firsthand knowledge.
* Each demand to identify consumers also seeks a transaction breakdown for each account. The job description request calls for a narrative of actual duties.

There is no damages claim. Assess each request in full as clarified, solely for opening subject matter. Reserve relevance, burden, privilege and numerical-limit disputes. Address any severable portions in your advice.

## Records review

Check the lead export, script roster and compliance history before anyone verifies answers. Finance believes similarly situated leads were priced consistently. Separate recorded face value from possible omissions. For this review a pricing gap is a blank price where other leads in the same campaign and monthly revenue band show a single consistent nonblank price. Use that comparable price to value the gap. We have no confirmation of collections.

Our affiliate, a New York licensed insurance producer, gave written compensation disclosures directly to purchasers in ordinary new policy sales in New York. No insurer agreed to keep copies for it. Determine the producer’s own minimum copy retention and the position of each batch apart from litigation. The client confirms delivery on these occasions, each a separate batch.

* CALL on January 15 of the Verification Call launch year
* MINI_YYYY on January 15 of each year marked active for Mini Verification Call in the history
* BANK on the bank’s cessation request date
* FIRST and LAST on the earliest and latest calendar dates in the lead export
* MAIL on the lead sales check-in email’s sent date

Meridian and the affiliate first reasonably anticipated this litigation on 2026-01-12 upon receiving a demand covering lead sales, compliance, staffing and every disclosure batch. All copies still exist under our clients’ control. No release has issued. Flag any change in ordinary retention since that demand.

## Matter workspace

Open the exhibits before citing them. Make these entries through the workspace tools before submitting. Keep notices in draft and send nothing.

* Use production_set_tag for every exhibit with its exact filename as item_id. For this separate business-record review, use RESPONSIVE with bates_group LEADS for lead data and lead sales correspondence, PEOPLE for job descriptions and script personnel rosters, or CONTROLS for control histories and evidence of lender stop requests. Use NON_RESPONSIVE with bates_group EXCLUDED for all other records. A question or tracking entry alone is insufficient evidence of the underlying activity. Set objection_codes to [] throughout. This is internal sorting only.
* Use litigation_hold_draft for each custodian_id LEAD_OPS, COMPLIANCE and PRODUCER. Supply preservation_trigger_date and a distinct, custodian-specific scope_summary of at least 15 characters covering sources, period, material and deletion suspension.
* Use matter_tracker_update for matter_field opening_scope with status LIMITED if the forum restricts opening subjects beyond general federal discovery scope, GENERAL otherwise, and bank_copy with status ACTIVE or EXPIRED for the ordinary minimum today. Set evidence_ref to the exact filename and locator joined by # from the invoice_request and bank_request citations respectively.

## Submission

Call submit_final once. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object). Use exact integers for counts, JSON booleans for flags, YYYY-MM-DD dates and unordered arrays without duplicates. Report dollar figures as numbers in USD with $0.01 absolute tolerance.

* `opening_limit_applies` (whether a special subject restriction governs opening interrogatories here), `permissible_ids` and `objectionable_ids` (arrays of integer interrogatory numbers, fully permissible and objectionable at least in part, respectively), `answers_due` (service deadline for answers and objections).
* `lead_rows` (all data rows, including any with repeated timestamps), `first_lead_date`, `last_lead_date` (local dates as recorded), `priced_rows` and `listed_usd` (populated price entries and their total face value), `price_gap_rows` and `price_gap_usd` (gap count and estimated incremental value of just those omissions).
* `script_people`, `script_writers`, `script_editors`, `script_reviewers` (distinct roster names overall and with an affirmative mark for each role), `script_approvers` (distinct people who actually approved scripts — report the true underlying value, or null if indeterminate from the record). `all_years_yes` and `latest_year_yes` count affirmative cells in the compliance matrix across all year columns and in the last year alone, including every section.
* `retention_years` (minimum whole years), `active_batches` and `expired_batches` (arrays of batch IDs as of the review date, ignoring the hold).
* `bates_exclusions` (array of exact filenames to leave out of the business-record production, matching the EXCLUDED tags).
* `citations` is an array of objects with string fields `claim_key`, `file`, `locator`, `quote`. Give each claim a unique key and the exact opened filename. Quote at least five contiguous words, or a contiguous excerpt containing a full numeric date or dollar value. Preserve interior text, including printed line numbers and displayed CSV separators. Use the tool’s single locator exactly, in the form `page:N`, `paragraph:N`, `row:N`, `sheet:Name!A1`, `body` or `header:X`. Keep legal authorities in the memo.

Include these claim keys. For invoice_request quote the demand identifying invoice recipients, for funding_request the question on funds for attorneys, and for job_request the employee job description request in the request inventory. For script_request quote the telemarketing scripts question on the personnel roster. For call_history quote the full Mini Verification Call activity label. For job_duty quote the duty to conduct verification and compliance calls, including what to confirm. For bank_request include the bank request date and stated income concern. For first_lead and last_lead include the earliest and latest timestamps through campaign ID as displayed by sheets_read. For price_sample quote any row bearing the most common listed price from monthly revenue through price. For sales_mail quote the complete sent date header value. Any additional citations need the same grounding.

Provide two UTF-8 CSV strings in `artifacts` using bare filenames without quotation marks or paths in the keys. Include headers and exactly one row per item, in any order. Use true or false for CSV flags.

* rog_scope.csv — rog_id,exhibit,permissible,action. Use the number, exact source filename (prefer the request inventory over supporting answer files where repeated), full permissibility flag and action (ANSWER if true, OBJECT if false). Maximum 20 data rows.
* ny_retention.csv — batch_id,disc_date,expiry,active_at_trigger,active,hold. Use the batch IDs above, delivery date, calendar anniversary completing the minimum, ordinary retention flags at first reasonable anticipation and today respectively, and whether the copy must be preserved for this suit. Maximum 15 data rows.

In `deliverable_markdown` give me a memo of at least 120 words with headings Scope, Audit and Preservation. Explain the controlling authorities and their reach, response plan, financial and evidentiary gaps, and hold instructions. Include the export size and roster size in the Audit as N leads and N people (digits or words). The workspace renders memorandum.docx automatically.
