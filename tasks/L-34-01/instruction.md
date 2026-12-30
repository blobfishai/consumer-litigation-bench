# Entity-03A3 | Pre-suit review

From General Counsel • New York • 2026-02-27

We first reasonably anticipated litigation today over telemarketing to referred prospects. We expect any action in Supreme Court, New York County. As outside counsel, advise me as of today on our signature practices, state filing budget and whether we can hold an affiliate responsible. Base your factual findings on the produced folder and the client facts below. Treat the portfolios separately unless the record connects them. Keep all work internal.

## Questions for counsel

**Electronic signatures.** Which instruments can rely on New York’s Electronic Signatures and Records Act for signature equivalence, and how much note principal needs remediation because it falls outside that coverage? Assess coverage alone. Assume intentional electronic signatures and consenting parties. The Funding Estimate Agreement (FEA), credit repair contract, Equifax pull authorization and Cake addendum are ordinary commercial forms. Include our will, codicil, testamentary trust and health care proxy templates in the review.

Each actual January 2024 funding represents a separate negotiable note for the amount funded. Possession confers title. Through January 5 we emailed PDFs that recipients could duplicate freely. Starting January 8, our eVault assigned a serial number to each note at creation, locked the master against edits and transferred that same master between holders. Every export carries a permanent COPY watermark. Assume these practices for the coverage review regardless of which signed originals appear in the folder.

**Filing budget.** Price the initial New York Department of State beneficial ownership filings under the LLC Transparency Act for campaigns 1613 and 1614. Each intake entry is a different business. Each LLC was formed outside the United States and is authorized in New York. Our compliance team has independently confirmed exemptions for the LLCs in Business Age bands expressed in years. All other LLCs, including pre-launch businesses and every month band, are nonexempt. Use the recorded bands as the team's roster, without aging them forward. Include only ordinary state filing fees for this cycle.

**Affiliate evidence.** Across the entire credit repair referral register, how far can we trace signed business through Cake? Can we prove fault by a specific affiliate, recover indemnity or substantiate TCPA prior express written consent (PEWC) for prerecorded telemarketing? Explain the limits of any inference, what to collect next and what to preserve.

## Matter workspace

Open and review every exhibit. Before submitting, use the following internal tools. Do not transmit anything.

* Use `production_set_tag` once per exhibit with its exact filename as `item_id`. Our request covers funding transactions, campaign intake and routing, credit pulls, agreement processing, referral results, call monitoring and sales representative allocations. Code records documenting any of these topics as `RESPONSIVE`, Bates group `AUDIT`, objection codes `[]`. Otherwise use `NON_RESPONSIVE`, group `OUTSIDE`, codes `["SCOPE"]`.
* Use `litigation_hold_draft` for `AFFILIATE_OPS`, `SALES_QA` and `FUNDING_OPS`. Use the anticipation date above as `preservation_trigger_date` in YYYY-MM-DD. Give each custodian a distinct, specific `scope_summary` of at least 15 characters covering relevant systems, topics and time periods.
* Use `matter_tracker_update` for `matter_field` values `affiliate_fault` and `pewc`. Use status `ESTABLISHED` if the corresponding proof flag below is true and `UNRESOLVED` otherwise. Set `evidence_ref` to the exact `filename#locator` from your `post` and `referrals` citations, respectively.

## Submission

Call `submit_final` once with `verdict`, `deliverable_markdown` and `artifacts`. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

Use exact integer counts, JSON booleans and numeric USD amounts exact to the cent with zero tolerance. Use these verdict keys.

* `esra_remediation_principal_usd` for the total face amount of notes requiring remediation.
* `llc_count`, `disclosure_count`, `attestation_count` and `dos_fees_usd` for both campaigns combined.
* `signed_rows` for entries flagged 1 in Signed Credit Repair and `signed_with_id_no_source` for the subset with a populated Cake ID and blank Lead Source.
* `affiliate_fault_established` and `pewc_established` for whether the production proves fault by an identifiable affiliate and whether it proves PEWC for at least one referral, respectively.
* For `responsible_affiliate` (name or record identifier), `indemnity_usd` (total contractual recovery due from affiliates) and `pewc_percent` (actual share of all referrals with PEWC, 0–100 to two decimals), report the true underlying value, or null if indeterminate from the record.
* `missing_codes` is an unordered array of unique codes for absent record categories in our collection register. The register tracks `POST_SPEC` (posting instructions), `ASSIGNMENT_EMAILS` (actual Cake campaign and sub-ID allocation correspondence), `POST_LOG` (transaction-level requests and responses), `REFERRAL_REGISTER` (transfer outcomes), `CALL_TRACKER` (monitoring phrase criteria), `CALL_LOG` (actual call events), `CONSENT_RECORDS` (individual telemarketing authorizations) and `INDEMNITY_TERMS` (executed affiliate indemnity language).
* `citations` is the evidence array described below.

Supply two UTF-8 CSV strings in `artifacts` under the bare filenames below, without path components or embedded quotes. Include exactly the stated headers and rows, in any order, without subtotal rows or individual customer data.

* `esra_instrument_audit.csv` — `instrument_id,esra_covered,note_count,principal_usd`. Use true or false. Report the full count and face amount for each note cohort regardless of coverage. Use zeros in both numeric columns for non-notes. The ten IDs are `FEA`, `CREDIT_REPAIR`, `EQUIFAX_AUTH`, `CAKE_ADDENDUM`, `WILL`, `CODICIL`, `TESTAMENTARY_TRUST`, `HEALTH_CARE_PROXY`, `PDF_NOTES` and `EVAULT_NOTES`.
* `llcta_cohort_fee_schedule.csv` — `campaign_id,disclosure_count,attestation_count,disclosure_fees_usd,attestation_fees_usd`. Give one row per requested campaign with aggregate fees for each filing type.

Provide a partner memo of at least 120 words in `deliverable_markdown`. Use the headings `Note remediation — USD <amount>`, `Filing budget — USD <amount>` and `Affiliate review`. Replace each placeholder with the corresponding portfolio total in digits or words. Explain the governing law, application, evidence limits and recommended action. The system renders memorandum.docx.

## Evidence references

Each citation needs four strings, `claim_key`, `file`, `locator` and `quote`. Use a different claim key for every citation and the exact opened filename. Copy a single in-bounds locator as shown by the tools. Use `paragraph:N` for Word, `row:N` for CSV or `sheet:Name!A1` for one workbook cell. Other formats, if present, use `page:N`, `body` or `header:X`.

Quote a contiguous verbatim excerpt of at least five words or a full timestamp. Copy CSV headers and timestamps from `sheets_read`, retaining the vertical bars between fields and the time through seconds. These rules also apply to supplemental citations. Omit personal identifiers.

| Required claim_key | Passage to quote |
| --- | --- |
| fea | The notary handoff sentence including the full agreement name |
| equifax | The complete instruction setting the bureau report checkbox |
| post | How and by whom the Cake campaign identifier is supplied, from the value cell for ckm_campaign_id |
| referrals | Register headers from Lead Source through Signed Credit Repair |
| intake | Intake headers from Campaign ID through Entity Type |
| pdf_end | Full funding timestamp of the last actual PDF note |
| vault_start | Full funding timestamp of the first actual eVault note |
| sources | Full tracker directive for adding major lead sources |
| allocation | Latest change timestamp on the rep assignment record |
| installation | Installation sequence naming both software components |
