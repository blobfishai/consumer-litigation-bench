# Funding fees and the examination calendar

Please advise me as of February 27, 2026. Can we pursue collection on INV-23366? Reconcile the approvals, percentage charges, other fees, credits and payments. Compare what the percentage component would cost under each dated funding estimate, the standalone consulting terms and the verification questionnaire. For each comparison use the invoiced approvals as one engagement with timely payment. How much turns on the choice of terms, and can we tell which instrument governed? Identify the court in the litigation papers and assess whether those papers establish a California state judgment for these fees.

## Contingency planning

Separately, assume California Superior Court entered a separate unsecured contract judgment against each purchaser on February 5, 2026 for the deferred price of the consulting services. These are civil enforcement proceedings outside small claims. In each case the first examination of the judgment debtor is set for April 23, 2026. No third party is being examined.

Cover the invoiced entity purchasing for its operations. For each card category in the verification questionnaire, also cover two individual purchasers, one buying the services exclusively for household needs and one exclusively to obtain business inventory. Each assumed contract reflects that purpose. All individuals are unmarried, have no domestic partner and can truthfully swear that all income and assets are exempt.

Who can secure relief from attendance by disclosing finances in writing? Calendar the last permissible dates, including the creditor's opportunity to challenge a response completed on the last permissible day. Assume accurate applications, personal service throughout, self-represented creditors and no local variations. For the attendance decision assume timely compliance wherever relief is available, no objection and no further order. Apply the California Code of Civil Procedure, California Rules of Court and Judicial Council civil enforcement forms in force on the review date.

## File handling and submission

Open the exhibits with documents_read. Update our matter tracker with matter_tracker_update before submitting. Set `matter_field` to INV-23366, `status` to the closing invoice balance as a plain USD decimal string and `evidence_ref` to the source of that balance in exact filename@locator format.

Keep this advice anonymous. Refer to the parties, counsel and lenders by role. Identify the approvals by amount or sequence. Omit personal and business names, initials, product brands, contact details, account and docket numbers, signature blocks and placeholder identities. In the memo use the court type, short exhibit IDs, the invoice number and official form codes. Cite law by section and rule number, spelling out the authority names. Omit dotted abbreviations, case names and legislative history. Confine direct quotations to the citations array, retaining redaction labels within the required spans.

Use submit_final once with `verdict`, `deliverable_markdown` and `artifacts`. The system saves verdict.json and renders partner_memo.docx. Supply only exam_plan.csv in `artifacts`.

## Verdict

Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

Include every key. For record facts, report the true underlying value, or null if indeterminate from the record. Give USD amounts as JSON numbers or decimal strings, exact to the cent. Equivalent decimal scales are fine.

- Give total approved credit in `approved_usd`, billed percentage charges in `percentage_charges_usd` and net nonpercentage fees in `ancillary_usd`. Report any fee credits included in that net figure as a negative amount in `adjustments_usd`. Give `invoice_total_usd`, `net_payments_usd` (positive magnitude) and `balance_usd`.
- Give `pricing` as an unordered array of objects with `file` (exact filename), `role` and `fee_usd` (ordinary percentage charge alone). Use earlier_estimate and later_estimate by issue date, standalone and questionnaire, once each. Give the largest absolute difference between billed percentage charges and any alternative percentage fee in `billing_spread_usd`. For `governing_file`, report the exact filename of the pricing instrument controlling this invoice, or null if indeterminate from the record.
- Give `caption_court` as the full court name including geographic district from the captions. Use a JSON boolean for `state_fee_judgment` indicating whether these papers establish the state fee judgment.
- Give `appearance_ids` as an unordered array of unique case_id strings for those who must attend on April 23. Use an empty array if none. For the memo index give `advice_form`, the financial statement form code headlining Examination Advice, or null if no purchaser qualifies.
- Give `citations` as an array of objects with string fields `claim_key`, `file`, `locator`, `quote`. Every citation, including any extra, needs a distinct claim key, exact opened filename and a single tool locator. Use page:N for PDF or paragraph:N for DOCX, including table-cell paragraphs. N is the one-based number returned by documents_read. Quote a contiguous verbatim span of at least five words or numeric tokens, or a complete short fee entry. Preserve intervening line numbers and punctuation. Whitespace may be collapsed.
- Use `invoice` for closing net payments through amount due, including both amounts. Use each pricing role as a claim key for its applicable ordinary tier including direction, breakpoint and rate. Use `cards` for both category names together in the questionnaire and `court_1` and `court_2` for the full court headings in ascending filename order.

## Examination schedule

Supply a UTF-8 CSV string under the bare filename exam_plan.csv in `artifacts`. Use this header and one row per scenario in any order, without summary rows.

```
case_id,order_form,order_days,order_by,eligible,disclosure_form,notice_form,court_packet,creditor_packet,debtor_days,debtor_by,objection_form,attachment_form,objection_days,objection_by,attend
```

- Build `case_id` as capacity_product_purpose in lowercase. Capacity is entity or individual. Product is the single category word from the questionnaire, matching the invoiced cards for the entity. Purpose is operations, household or inventory.
- Give the initial examination order form, the required personal service interval and the last service date on the debtor. Use true or false for `eligible` (written relief available) and `attend` (debtor or representative must appear).
- For the debtor's response give the financial statement in `disclosure_form` and related notice in `notice_form`. In `court_packet` list what the debtor files with the court, using form codes and the token proof once for any required proof of service. In `creditor_packet` list the substantive forms the debtor serves on the creditor, excluding proofs. Separate items with | in any order, without duplicates. Give the interval and deadline to complete both filing and service in `debtor_days` and `debtor_by`.
- For a possible challenge give the creditor's motion form, any debtor form required as an attachment, the interval for objecting to the debtor's filing and the last date to file that objection. Assume a sufficiently late motion hearing.
- Use hyphenated Judicial Council codes throughout, giving only the enforcement-of-judgment code for dual-numbered forms. Give each `_days` interval as a positive integer under the applicable statute and each `_by` date as YYYY-MM-DD. Enter literal null in every inapplicable field.

## Partner memo

Write at least 120 words in `deliverable_markdown`. Keep the advice concise and limited to the two questions above. Use these two Markdown headings in either order. Replace each bracketed placeholder with just its value from the verdict.

- `# Record and Fees — [billing_spread_usd]` Identify the invoice by number, give total approved credit, explain the comparison and evidentiary limits with exhibit pinpoints, and recommend a collection position.
- `# Examination Advice — [advice_form]` Explain who must appear, how to secure any relief and the risks of a missed step or challenge. Cite controlling authority.
