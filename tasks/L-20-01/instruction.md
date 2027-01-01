# L-20-01 | Payoff review and cost objections

I need a payoff recommendation as of 2026-02-05 for our postjudgment matter in the U.S. District Court for the Central District of California. Our Client is the applicant in the Underwriting Department’s transaction history. The Consultant’s demand prices a separate consulting fee at the upper end of the Client’s original funding quote. Review all five files with `documents_read`. Which terms explain the demand, what funding amount and fee did the Consultant use, and how much of that fee can we authorize today? Address the effect of the later paperwork.

The Consultant also served Applications to the Clerk to Tax Costs in two related civil actions. Our docket team indexed completed CM/ECF service by the two flat consulting rates in the engagement files. Service occurred on January 29, 2026 in the lower-rate action and February 2, 2026 in the higher-rate action. The Clerk has yet to tax costs. No special order changes the timetable. Determine and calendar our deadline to file and serve the Client’s written objections. Firm policy recognizes only holidays observed on the federal or California judicial calendars for docketing. Discuss any uncertainty about the legal deadline separately.

## Return to the team

Use `matter_tracker_update` before submitting. Set `matter_field` to `cost_objections_due`, `status` to the date in `file_and_serve_by` alone, and `evidence_ref` to `<terms_id>#page:N` pointing to a page that states the Client’s consulting rate. Make no external filing or communication.

Call `submit_final` once. Use YYYY-MM-DD for structured dates, exact PDF filenames including extensions for IDs, and USD amounts exact to the cent. Equivalent decimal formatting and any schedule order are fine.

Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

- `terms_id` is the filename of the PDF containing the terms underlying this demand. Give `client_quote_max_usd` as the numeric upper end of the Client’s original funding quote, reconciled to the schedule, and `rate_pct` as an exact number in percentage points.
- `timely_assent_shown` and `qualifying_approval_shown` are JSON booleans indicating whether the file documents timely Client assent and a funding approval qualifying for that fee, respectively.
- `demanded_usd` and `supported_usd` are numbers for the fee demanded and the amount cleared for release now.
- `service_date`, `objection_days` and `file_and_serve_by` give the applicable service date, the rule’s objection period in days (JSON integer) and the date to enter on the firm’s calendar.
- Support the fee findings in `citations`, an array of objects with four string fields, `claim_key`, `file`, `locator` and `quote`. Use a distinct claim key per entry. Include `offer` for the Client’s funding range and both offer dates, `fee_trigger` for the percentage and contractual fee base, `history` for the dated creation entry and its originator, and `addendum` for its funding range or treatment of additional fees. Every entry, including any extra support, must give the exact opened filename, a one-based `page:N` locator and at least five contiguous verbatim words from that page as returned by `documents_read`. Line breaks may become spaces. Omit personal details.

In `artifacts`, supply only **quotes.csv** as UTF-8 CSV text under that bare filename. Give one row per dated funding estimate or addendum across the files (80 rows maximum), with header `doc_id,issue_date,valid_until,maximum_usd,included_in_client_quote`. Use the PDF filename, the offer’s issue and expiration dates and the document’s own quoted maximum. Leave an unstated expiry blank. Use true or false for whether the document supplies part of the original quote used to price this Client’s demand.

Write the partner memo in `deliverable_markdown` for automatic rendering as **partner.docx**. Use at least 120 words in total under the headings **Fee decision** and **Cost objections**. Open the fee section with two short finance lines in the form `Demand USD <amount>` and `Release USD <amount>` (digits or words). Explain your recommendation and what would change it. In the costs section identify the service event, give the period and deadline, cite the governing rules and explain what we need to do.
