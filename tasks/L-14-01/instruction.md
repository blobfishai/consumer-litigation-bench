# Brokerage group | Partner assignment

As of 2026-02-10, I need a response position for our brokerage client in the Eastern District of New York class action and an exposure estimate for the parallel California privacy inquiry. Please review all eight records through documents_read. Keep client identifiers out of the work product. The call exhibits are inspection records only.

## Discovery

Discovery is just commencing. There is no modifying order, stipulation or special practice. Assess only the timing and subject matter of these first interrogatories under the applicable local rules. Tell me which we should answer now and which warrant an objection at this stage.

| ID | Request |
|---|---|
| ROG-1 | Name the witnesses with relevant knowledge of fees, plan preparation or the call vault. |
| ROG-2 | Set out all facts and contentions supporting each affirmative defense. |
| ROG-3 | Identify the custodians and locations of the agreements, appendices and call archives. |
| ROG-4 | Explain the policies and business reasons for using personal cards in business plans and for charging termination fees. |
| ROG-5 | Provide the computation of each claimed category of damages, including numerical offsets in that computation. |
| ROG-6 | Explain the rationale for the referral bonus and recount the substance of all communications about volume. |

## California

Assess each affiliate separately under California's consumer privacy law. Each is a for-profit doing business in California that collects residents' personal information and determines its use. They have distinct brands and do not exchange personal information. Each handles fewer than 5,000 consumers and households combined annually, earns nothing from selling or sharing data and has never opted into coverage. Assume no industry or data exemptions. Annual gross revenues in each of 2024 and 2025 were $18.45 million for ENT-1, $24.10 million for ENT-2, $25.85 million for ENT-3 and $32.75 million for ENT-4.

In one November 2025 incident, ENT-4's failure to maintain reasonable security allowed intruders to access and exfiltrate unencrypted, unredacted names paired with Social Security numbers of 215 adult California residents. Assume notice requirements have been met and no cure occurred. Estimate aggregate private statutory damages if plaintiffs prevail. Exclude actual damages.

Separately, the agency challenges ENT-4's November 2025 data processing. Model its maximum administrative fines if it proves one unintentional violation per audited recording without an embedded recording timestamp and one intentional violation per personal card in the May 2023 plan. All subjects are adults. Use the historical exhibits to count alleged violations. Distinguish the agency's assumptions from what the records prove.

## Economics

Reconcile the May 2023 plan's approved funding by card type, the broker invoice and any cash gap between the overview's liquid capital allocation and the checks specified in the detailed plan. Use the April 2023 questionnaire as the pricing agreement for this exercise. Include the standard application charge and selected services at their listed prices. Assume timely payment, no conditions work, no cancellation and no separate concessions. Exclude third-party charges. Compare the standard fallback underwriting charges in the two earlier agreements in the memo.

Price the same referral business for January 2022 and May 2023. In each calendar month this referrer generated $980,000 in qualifying funding with a $100,000 commissionable fee pool. The relationship ran throughout, with no changes beyond the supplied appendix. Identify the contractual cutoff used and explain the two payouts.

## Matter file

The first credible threat of this class litigation was a written demand received on 2025-10-20. Before submitting, make these internal updates. Do not send anything.

- Draft holds via litigation_hold_draft for custodian_id FUNDING_OPS, REFERRALS and CALL_VAULT. Give each the preservation_trigger_date in YYYY-MM-DD. For scope_summary select the record class to preserve. Use one of the production group codes below or its short label (CLIENT = Funding files, CHANNEL = Referral files, MEDIA = Calls and logs). Put any further preservation instructions in the memo.
- Use production_set_tag on each exhibit with its full filename as item_id. Assess responsiveness (RESPONSIVE or NON_RESPONSIVE) to a request for all customer funding agreements, questionnaires and plans, referral terms and call inspection records. Use bates_group CLIENT for customer materials, CHANNEL for referral terms and MEDIA for call inspections. Leave objection_codes as [] for this internal review.
- Use matter_tracker_update with at least one supporting exhibit pinpoint in evidence_ref. Give the full filename followed by page:N for a PDF or line:N for a text file. You can add section titles, amounts and further pinpoints. Repeat the filename when switching sources. For matter_field plan_cash, give status BELOW, EQUAL or ABOVE for detailed cash relative to the allocation. For recording_times, give ALL, SOME or NONE for the share with embedded timestamps.

## Return package

Use submit_final once. Supply the memo in deliverable_markdown for automatic rendering as partner_memorandum.docx. Write at least 120 words with headings Discovery, California, Economics and Preservation. Explain the controlling authorities, recommendations and evidence limits. Include the total approved funding and combined agency maximum in full dollars.

Make the memo's first table the operative decision schedule. Use a two-column Markdown table with a header and outer pipes. Use the following row labels once each in any order, with just the indicated value in the second column. Give the reasoning in prose and keep the operative positions in the table. Use whole USD for this table.

- Local limit — YES or NO for the local subject-matter restriction.
- ROG-1 through ROG-6 — one row per ID, using the same rulings as edny_rogs.csv.
- Approved funding and Agency maximum — the respective dollar totals.
- Agency basis — MODEL if the violations depend on assumptions or RECORD if established by the exhibits alone.
- January 2022 fallback and September 2022 fallback — the two standard underwriting charges. In place of September 2022 fallback you may use September 2022 change with the signed dollar difference from January.

Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

Use the following keys. Dollar values are USD numbers or decimal strings, rounded to cents with $0.01 absolute tolerance. Counts are exact integers. ID lists are unordered arrays of unique strings.

| Subject | Required keys |
|---|---|
| Discovery | local_scope_limit (boolean for whether a local subject-matter restriction applies now), answer_now and object_now (ROG ID lists dividing all six) |
| Coverage | revenue_threshold_usd, covered_entities (ENT ID list) |
| Private claim | statutory_min_usd, statutory_max_usd (incident totals) |
| Agency | calls_without_time, personal_cards (counts), call_fines_usd and card_fines_usd (category maxima), agency_max_usd (combined) |
| May plan | personal_funding_usd, business_funding_usd, total_funding_usd, consulting_fee_usd, invoice_usd (all broker charges), cash_shortfall_usd (nonnegative) |
| Referral | appendix_start (contractual date, YYYY-MM-DD), jan_2022_payout_usd, may_2023_payout_usd |
| Record support | citations (array described below) |

Each citation is an object with four string fields, claim_key, file, locator and quote. Use the exact opened filename and a contiguous verbatim excerpt with at least five words, preserving punctuation. Use page:N for PDFs and line:N for text files, where N is the positive integer returned by documents_read. Supply one entry per required claim_key. Additional support may use distinct keys. Cite only existing pages or lines in the exhibits.

- january_application and september_application cover the respective 2022 agreements' standard application and underwriting labels and amounts in the discount terms.
- package covers the questionnaire's package label, selected price and election together.
- card_mix covers the May plan's card type heading and entries showing the mix.
- bonus_effective covers the referral appendix's effective date label and value.
- metadata_02, metadata_03 and metadata_05 cover the respective call audits' recorded timestamp metadata label and value.

Put two UTF-8 CSV strings in artifacts. Use the bare filenames below without paths or embedded quotation marks. Include headers. Row order is immaterial.

- edny_rogs.csv — six rows, columns rog_id,ruling. Use ANSWER or OBJECT for the present disposition.
- media_audit.csv — one row per inspection, three rows total, columns file,sha256_prefix,size_bytes,duration_seconds,bitrate_bps,timestamp_embedded. Use the audit filename, the source recording's reported hash prefix, byte count, seconds to two decimals, bits per second and true or false for embedded recording time. Match reported values exactly. Do not infer a recording date from the index.
