# Payoff and benefits records review

From General Counsel, Entity-03A3, LLC

Please advise us and our New York licensed benefits producer as of 2026-02-20. What should Treasury remit today to satisfy each judgment? Finance also wants to check its reserves against the two drafts we turned down last fall. Identify which written compensation disclosures the producer must keep and document the preservation and production decisions in the matter workspace. Send nothing externally.

## Matter facts

New Jersey Superior Court entered five separate money judgments on 2026-01-05. All remain unpaid. There are no special interest terms, costs, credits or stays. Quote through the close of the review date. The judgments incorporate these award measures by reference.

| account | Award measure |
|---|---|
| SEV | Gross severance for file 201 in the March 2024 payroll calculation. |
| FUND | All January 2024 saved-file commissions, including EFT, plus the manager's final January funding awards inclusive of spiffs. |
| HOURS | All approved time for ID-D82985. The court adopted the sales trainer agreement's annual base as a valuation benchmark for a 2,080-hour year and awarded time and a half for the hours allocated to overtime. The booked daily split controls. |
| COMM | Party-3EFE's entire January 2025 commission on itemized monthly collections under the same incentive scale as the September 2024 statement. No regular pay. |
| ANNUAL | Party-45DA's 2023 grand total including employer benefits, keyed by the name in the underlying annual data. |

Reconcile the itemized January collections to the monthly statement summary and the saved-file workbook's reported grand total value to the customer detail. Separately audit payroll attribute DED CD 31 by void status across the complete extract. Report transaction counts and dollars, using zero for an empty category. Check the dated Catchup installments against each enrollee's Total Due and identify any corrections to the schedule. These benefit items are outside the five judgments.

## Reserve comparison

Price each rejected draft as if it alone had become a single New Jersey Superior Court money judgment on 2025-10-17 in place of all five. Assume no special interest provisions, costs, stays or payments after entry. We need the outstanding payoff today under each draft, separate from the live payment request.

Both drafts start with the same five award amounts, each already rounded to cents. Party-45DA's COMP and Party-3EFE's stated first-half commission would have been paid before entry. Only the largest saved-file commission per customer would have been allowed. The manager's final awards would have stood. The drafts also provide restitution of all nonvoid code 31 deductions.

BASE stops there. RIDER also reimburses scheduled catch-up installments up to each individual's Total Due. This reimbursement is independent of code 31. The schedule would have gone into the draft as booked, before any corrections. No pooling between enrollees.

## Producer file

The producer sold the coverage directly to the purchaser in New York. The insurer has no agreement to keep the producer's copies. Before each January 1 plan renewal from 2021 through 2026 inclusive, the purchaser asked for details of the producer's compensation on the preceding business day. The producer delivered the full written compensation disclosure at each renewal.

The purchaser also received a separate written producer compensation disclosure at each new sale on the individual's enrollment date in the contribution workbook. Where scheduled catch-up differed from Total Due by any amount, the producer delivered a corrected written compensation disclosure on the first calendar day of the month following that enrollee's last positive scheduled catch-up installment.

All copies remain on hand. Calendar the New York insurance minimum for each delivery, independently of the litigation hold. The producer files all enrollment disclosures and corrections in one archive and keeps renewals separately. When will the last minimum period in that archive end?

Both clients first received notice of the threatened litigation on 2025-04-14. The preservation demand and pending discovery cover all compensation records underlying the awards, comparator statements and agreements, benefits deductions and catch-up records, and this entire disclosure series. The demand remains in force. A protective order resolves privacy objections. Assess privilege on the face of the records.

## Workspace record

- Use production_set_tag for each exhibit, with its full filename as item_id. Use bates_group PAY for compensation, BENEFITS for deductions and enrollments. Set responsiveness to RESPONSIVE, RESPONSIVE_PRIVILEGED or NON_RESPONSIVE as warranted. Use objection_codes [] absent a privilege objection, otherwise a one-element array containing ACP or WP.
- Use privilege_log_upsert for each record bearing email transmission headers, regardless of format. Use the full filename as item_id. Record disposition PRODUCE or WITHHOLD and privilege_basis NONE, ACP or WP with a brief rationale. Limit the log to those records.
- Use litigation_hold_draft for custodian_id PAYROLL and PRODUCER. Give the preservation_trigger_date and distinct, custodian-specific scope_summary text of at least 15 characters each, covering sources, dates and subject matter.
- Use matter_tracker_update with matter_field funding_release for the manager's communication (status PRODUCE or WITHHOLD) and disclosure_minimum for the full series under the regulatory minimum (status ALL_ACTIVE, MIXED or NONE_ACTIVE). For evidence_ref join the exact filename and locator with @ using your funding_awards and enrollment citations respectively.
- Also record matter_field catchup_repair. Use status COLLECT for additional deductions only, REFUND for refunds only, MIXED for both or CLEAR for neither. Link evidence_ref to the catchup citation in the same format.

## Return package

Call submit_final once with verdict, deliverable_markdown and artifacts. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

Use JSON numbers for amounts and rates and integers for counts, days and years.

- `judgments` is an array of five objects with the same fields and values as nj_payoff.csv.
- `principal_total`, `interest_total`, `payoff_total` are the portfolio sums of the rounded judgment lines. `accrual_days` is the common interest period in days.
- `consent_quotes` is an array of two objects with keys `version` (BASE or RIDER), `principal`, `rate_2025_pct`, `rate_2026_pct`, `interest` (full period) and `payoff`. Exclude both quotes from portfolio sums.
- `collections_difference` is January 2025 itemized collections less the monthly summary figure. `saved_value_difference` is the reported grand total value less the sum of all customer line values, including OTT and EFT, before any negotiated changes.
- Report `ded31_active_count` and `ded31_active_usd` for nonvoid transactions and `ded31_void_count` and `ded31_void_usd` for void transactions. `catchup_adjustments` is an array of exceptions only, each with `event` (the enrollee ID) and `adjustment_usd` (positive to collect, negative to refund).
- `ny_min_years` is the insurance minimum in years. `ny_active_count` and `ny_expired_count` count all individual disclosures still within and past that minimum on the review date, independently of the litigation hold. `archive_minimum_end` is the last minimum end date for the enrollment archive alone, including its corrections.
- `citations` is an array of objects with string fields `claim_key`, `file`, `locator`, `quote`. Follow the evidence requirements below.

In artifacts, use the two bare filenames below as keys and UTF-8 CSV text as values. Include the headers shown and unique first-column identifiers. Row order is immaterial.

- nj_payoff.csv — `account,principal,rate_pct,interest,payoff`. One line per account. Use annual percentage points without a percent sign.
- ny_retention.csv — `event,disclosed,minimum_end,active,hold,active_at_notice`. One line per disclosure, at most 20. Use R-YYYY for renewals, the exact enrollee ID for enrollments and C- followed by that ID for revisions. Keep same-date deliveries separate. Give the delivery date and the calendar anniversary marking completion of the minimum without shifting to a workday. Use true or false for whether the minimum is running and whether the hold separately covers the copy on the review date. For active_at_notice report whether the copy had been given and its minimum was still running on the preservation trigger date.

Use YYYY-MM-DD, annual percentage points and plain USD numbers. Treasury quotes elapsed time on an Actual/365 basis through the stated closing date. Carry precision through each award, round principal to cents before computing interest, then round the full interest charge once per judgment to cents, half up. The draft principals and catch-up adjustments must be exact to the cent. Allow $0.01 absolute variance on live principal and other audit amounts and $0.02 on interest and payoff, including totals. Rates, dates, counts and flags are exact.

Write at least 120 words in deliverable_markdown for automatic rendering to memo.docx. Use headings Payroll audit, New Jersey payoff, New York retention and Preservation. Use the labels File 201 and Code 31 in the audit. Give Treasury two plain-text labels in New Jersey payoff, Interest and Payoff, each immediately followed by a space and its live portfolio dollar amount. Explain the reconciliations and reserve comparison, cite the controlling law, advise on funding and retention, and summarize workspace actions.

## Evidence requirements

Open each cited exhibit. Use exact filenames and unique claim keys, including for any supplemental citations. Quote a single contiguous passage at the locator, preserving punctuation, with whitespace folding allowed. For supplemental citations use at least five words or a currency amount or calendar date. Use sheet:Name!A1 with the actual unquoted tab name for a spreadsheet cell. To cite a range of up to 25 cells, append a colon and the last cell address. Read the individual cells and join nonblank cell texts in row order with spaces. Use page:N for PDFs, paragraph:N or table:N:row:N for Word, row:N for CSV (header is first), body or header:X for native mail. Use the workspace span numbering and preserve displayed table and CSV separators.

Include these claim keys once each. Quote the specified evidence together for each key.

| claim_key | Evidence to include |
|---|---|
| september | September statement's Commission Due Total label and amount |
| annual | Annual detail year, Party-45DA and grand total |
| deduction | Any complete code 31 transaction with its void flag and value |
| funding_awards | Both January spiff entries and their reported totals |
| monthly | Commissions label with month and true-up amounts |
| base | Agreement's base wages language with annual figure |
| severance | Severance earnings label and gross amount |
| saved | Workbook grand totals block with both value and commission labels and figures |
| customer | The saved-file customer ID and all its transaction values supporting the draft limitation |
| hours | Employee subtotal with overall, ordinary and overtime hours |
| enrollment | Any one enrollee ID and corresponding enrollment date |
| catchup | One adjustment case's Catchup label, Total Due amount and scheduled installments together |
