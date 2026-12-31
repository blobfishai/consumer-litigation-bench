# Buyer diligence | December 30, 2025

We close today. Advise me whether the buyer can independently reaffirm the applicant’s historical statements to California DFPI without qualification. What, if anything, directly contradicts those statements within their original scope? Does the placement record establish a broker licensing obligation for the applicant under the California Financing Law? Explain the governing law, the limits of the evidence and what you would obtain before signing.

Size today’s New York State corporation franchise tax payoff. The applicant’s final tax of $186,400 was originally due October 15, 2025. That day the state received and credited against tax the full proceeds of all distinct approved affiliate commission actions attributable to the applicant in this record. Nothing else has been paid. Assume an ordinary underpayment, payment of the balance today and no penalties or fees. Reconcile the escrow credit and apply the law in force for the relevant period.

Open each exhibit using documents_read or sheets_read. Use production_set_tag for all examiner responses and files containing transaction-level commission evidence, and only those files. Use the exact filename as item_id, INTERNAL_REVIEW as responsiveness, BUYER as bates_group and an empty objection_codes list. Keep everything internal. Make no other changes, releases or communications.

## Submission

Call submit_final once. Use only source tokens and institutional roles for identities and omit contact details. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

Use these verdict fields. Dates are YYYY-MM-DD. Lists are unordered with no duplicates. Use the full names of organizations as printed, except that `applicant` takes the Entity token alone. Use Party tokens alone for people.

- `inquiries` lists {file, inquiry_date, file_reference} for each response. Give the date of the letter being answered and the file number exactly as printed.
- `applicant`, `agreements_reported` (boolean for whether the applicant said it had California finance lender agreements), `lookback_years` (integer), `largest_owner` and `directors` (list of identified applicant directors).
- `officers` lists {entity, person, named_ceo} for each expressly listed officer position. named_ceo is true only for an express CEO designation. `participation` lists {subject, lending, decisions} for each person or organization whose involvement in lending and applicant decisions is expressly described. Use booleans for involvement as represented, within the stated scope of each response.
- `contradictory_files` lists exact filenames directly disproving any such representation, empty if none. `covered_loan_established`, `applicant_brokerage_established` and `license_duty_established` are booleans on whether this record proves, respectively, a covered loan, the applicant acting as broker under the California Financing Law and its resulting broker licensing duty.
- `advise_reaffirmation` is the recommendation in your memo. Use true if you advise the buyer to reaffirm without qualification today, false otherwise.
- `commission_sources` lists {file, sheet} for each worksheet documenting the approved commissions used to size the remittance. Use exact filenames and sheet names. `buyer_review_files` lists the exact filenames you tagged for the buyer.
- `approved_actions` and `accrual_days` are exact integer counts. `annual_rate_pct` is the exact annual rate in percentage points. Give `commission_credit_usd`, `unpaid_principal_usd`, `interest_usd` and `payoff_usd` as positive USD amounts. Retain full precision until reporting. Use nearest cents, with less than half a cent tolerance.

In artifacts supply review.json as UTF-8 JSON text using that bare filename. Include both arrays below. Limit the entire schedule to 80 entries including supplemental citations.

- `credits` lists {action_date, actions, commission_usd} for each credited action date, using the same count and money conventions.
- `exhibits` lists {file, role, claim_key, locator, quote} once per exhibit. Use role `response` for regulator correspondence, `guidance` for operating materials and `data` for activity reports. Use each of these claim keys once and quote the indicated evidence.
  - `agreements` covers the full statement about agreements and its period.
  - `involvement` covers the joint statement on lending and decisions, including its subjects.
  - `approved_action` shows one credited action from status through commission, inclusive.
  - `delta` shows both comparison sources and their difference heading for one month.
  - `application_policy` shows the bank, product and application frequency for the pipeline card.
  - `testing` gives a complete instruction for stopping a test.

Use exact opened filenames. Use paragraph:N for one Word paragraph or sheet:Name!A1 for a cell, extending to sheet:Name!A1:D1 for a range of up to 25 cells. Use actual sheet names without added quotes. Quote a contiguous verbatim excerpt of at least five words, counting numbers as words. Join successive cell values in row order with spaces, retaining punctuation. Keep all required citations in the exhibit rows. Any additional citations go in a separate `citations` array in review.json with the same fields except role and unique new claim keys.

In deliverable_markdown give at least 120 words of partner advice under the headings Licensing, Closing reserve and Next steps. Identify the applicant by token. Under Closing reserve include a short two-column Markdown table with outer pipes on each line. Use Commission credit and Closing payoff as row labels on the left and their positive USD amounts on the right. The system renders memo.docx.
