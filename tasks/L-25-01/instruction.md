# Internal collections review

From the Managing Partner, Collections and Regulatory Compliance  
As of February 20, 2026

Review all eight exhibits before we approve a demand or release filing funds. I need a New Jersey payoff, a New York filing reserve and advice on which client files we can rely on. Keep the matter internal.

## Questions for counsel

**New Jersey enforcement.** Model a separate ordinary New Jersey Superior Court money judgment entered at the close of January 2, 2026 for each positive, finalized annual Net Income figure in the portfolio. Assume no payments, costs, stays or special interest orders. Determine the applicable postjudgment rates, per diem and interest through the close of February 20, 2026, counting actual days on a 365-day year.

The settlement team also wants a comparison with older judgments. Suppose each of those amounts had instead been entered as its own New Jersey Superior Court judgment at the close of March 15 in the year after its income year. The debtors kept postjudgment interest current through the close of December 31, 2024. All later interest remains unpaid. One payment equal to 60% of each original award cleared at the close of January 16, 2026, credited exclusively to principal by agreement. Otherwise keep the same assumptions. What payoff would discharge each judgment at the February 20 close? Keep the two scenarios separate from the ledger. Count distinct New Jersey accounts there by Business Name and Client State regardless of balance.

**New York filings.** Budget one initial Department of State beneficial ownership disclosure or exemption attestation per candidate LLC, regardless of actual coverage. Include the operating LLCs in the expert caption, expressly named portfolio LLCs and expressly named LLC accounts with New York Client State. Count each name once unless distinct formations are identified. Give the caption priority, then the portfolio. Disregard aliases, unnamed clients and unstated entity forms. Separately assess actual New York authorization and filing duties under the Department's guidance.

Reconcile what was invoiced and paid on those New York LLC accounts. For a separate estimate pending registry returns, assume all candidates are authorized in New York. Keep caption formations as shown. Assume the remaining portfolio LLCs were formed in Delaware and the client LLCs in Canada. For this estimate only, the client with the largest invoiced shortfall qualifies for an exemption from disclosing owners. No other entity has an exemption. Identify what each would need to submit and the combined initial filing cost.

**Billing and preservation.** Reconcile the DocuSign exports with enrollment, the liquidation plan and our collections manual. Use Status on Signer rows for the base Funding Estimate Agreement (FEA) and Verification Call Questionnaire (VCQ) only. Exclude copies, addenda and other forms. Assess repeat sends, incomplete enrollment trails and the delay between signatures. Advise whether to invoice or pursue early termination fees. Identify what to preserve and obtain before reliance.

## Submission

After the matter updates below, call submit_final once with verdict, deliverable_markdown and artifacts. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

Use JSON numbers for quantities and percentage points for annual rates. For each factual quantity or classification, report the true underlying value, or null if indeterminate from the record. Use USD, retaining precision until each final result. Report money to cents. The absolute tolerance is USD 0.02 for each per diem, interest and payoff figure including aggregates. Other values are exact.

- `nj_accounts`, `nj_judgments`, `nj_principal_usd`, `nj_interest_usd` give the distinct account count, judgment count, original principal and total accrued interest. Use the January entries for all judgment fields except `nj_alternate_payoff_usd`, the combined payoff for the older comparison judgments. Give the distinct annual rates applied to the January entries as a numeric array `nj_rates_pct`.
- `ny_llcs`, `ny_fee_usd`, `ny_budget_usd`, `ny_authorized_llcs` give the candidate count, per-filing fee, all-candidate reserve and actual number of candidates authorized to do business in New York. Give the separate estimate under the assumed registry facts as `ny_scenario_usd`.
- `fea_completed`, `fea_voided`, `vcq_completed`, `vcq_voided` are signer row counts. For the file review, match by exact Recipient Email across exports. Count distinct addresses with a voided FEA and no completed FEA as `void_without_completion`. Count distinct addresses with a completed FEA but no subsequent completed VCQ as `unpaired_signers`. For paired addresses report `median_lag_seconds`, the median elapsed seconds from the earliest completed FEA signature to the first strictly later completed VCQ signature per address. Use Sign Date and Time as recorded. Keep recipient details out of the submission.
- Give `plan_funding_usd` for the plan's total funding, `invoice_term_days` for the manual's standard net term and `net_2024_usd` for aggregate 2024 net income across all numbered blocks. For completed base agreement signers give `approved_invoices` for the actual number of approved Xero invoices and `etf_due_usd` for actual unpaid early termination fees due.
- List every null verdict field once by name in `abstentions`. Include the `citations` array described below.

Send two UTF-8 CSV strings in artifacts with these bare filenames. Include headers and quote fields containing commas. Row and column order are immaterial. Leave null or inapplicable cells empty.

- nj_judgment_interest_schedule.csv (up to 30 data rows) uses `tranche_id,principal_usd,rate_pct,per_diem_usd,interest_usd,alternate_payoff_usd`. Use only blocks with an express Net Income column. Number them P1, P2 and so on in appearance order including blocks without awards. Use IDs of the form Pn-YYYY. Include each January judgment once with the payoff of its older comparison judgment in the last column. Add a 2024 line for each block without a 2024 judgment. For those exceptions, in principal_usd report the true underlying value, or null if indeterminate from the record. Leave all other financial cells on exceptions empty.
- ny_llc_filing_schedule.csv (up to 40 data rows) uses `entity_name,source_group,fee_usd,filing_required,shortfall_usd,scenario_filing`. Give each candidate's exact displayed name including LLC and punctuation. Append a space and the two-letter formation state in parentheses for caption entries. Use PARENT for caption entities, PORTFOLIO for other portfolio entities and CLIENT for accounts. Give the all-candidate unit fee on each row. For filing_required on the actual record, report the true underlying value, or null if indeterminate from the record. Use YES or NO for whether either initial filing is required, irrespective of prior compliance. For CLIENT only give the amount invoiced less the amount paid, irrespective of balance flags. For scenario_filing under the assumed registry facts use DISCLOSURE, ATTESTATION or NONE.

Write at least 120 words of partner advice in deliverable_markdown. Use plain Markdown headings **New Jersey principal**, **New York reserve** and **Billing evidence**. Append a space and the corresponding USD amount to each heading (original principal, all-candidate reserve and total plan funding respectively). Explain the governing authorities, payoff differences, reserve assumptions, proof limits and next steps. Cite the record by claim key. The system renders the Word file.

## Record support and matter updates

Each citation must have a distinct `claim_key`, exact opened `file`, `locator` and contiguous verbatim `quote`. Use paragraph:N for Word, page:N for PDF and sheet:Name!A1 for a workbook cell, with the exact unquoted sheet name. For adjacent cells in one row use sheet:Name!A1:B1 and join values in order with spaces, skipping blanks. Preserve text and numeric precision as displayed by the read tools. Use at least five words (counting numbers and components of hyphenated IDs) or a complete currency figure with its label. Include these claim keys, one quote each.

- `income` — first portfolio block's name, 2024 year and reported income entries together.
- `account` — one New York LLC account's contact business name with amounts due, invoiced and paid.
- `caption` — operating LLC names and formation jurisdictions together.
- `agreement` and `questionnaire` — the full Subject cell for each base form in its recipient report.
- `approval` — the manual's invoice approval requirement and effect.
- `waiver` — enrollment language on waiver of the early termination fee.
- `funding` — the plan's Total Funding label and amount.

Use production_set_tag on all eight files for internal review. Use the exact filename as item_id, RESPONSIVE as responsiveness and an empty list for objection_codes. Set bates_group to INCOME for earnings, ACCOUNTS for the account ledger, SIGNATURES for recipient exports, PROCESS for operating procedures, EXPERT for the expert report and PLAN for client planning material.

A separate fee dispute first became reasonably foreseeable on January 2, 2026. Use litigation_hold_draft for custodian IDs COLLECTIONS and ENROLLMENT with that preservation_trigger_date and distinct scope_summary texts of at least 15 characters specifying relevant records and period. Use matter_tracker_update for matter_field approved_invoices, ny_authorized_llcs and unpaired_signers. Set status to the count as digits or UNKNOWN if indeterminate. Use evidence_ref in the form file@locator matching the approval, caption and agreement citations respectively. Make no other tag, hold or tracker entries and keep everything internal.
