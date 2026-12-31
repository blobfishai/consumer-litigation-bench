# Meridian | Joint defense partner assignment

As of February 20, 2026, we represent the original defendants in a related federal-question action in the Southern District of New York. The original defense team was jointly retained. Opposing counsel wants one in-person organizational deposition in the original action’s district for each entity that answered the FTC’s first production requests.

Identify the appearances and match each organization to its response and verification. Can we invoke a local travel provision in the pending action to seek advance payment of our counsel fees and attendance expenses? Advise me where and on what terms we can seek relief, what to propose to opposing counsel and how to proceed if talks fail.

Clear the complete responsive collection for production. Open every exhibit, assess all applicable attorney-client and work-product protections, and address waiver, including its scope. Review only the supplied items. Leave unseen attachments and hypothetical travel bills out of the analysis. Use roles in place of personal names and omit contact details and the substance of any confidential advice.

## Production workspace

Use exact filenames including extensions as IDs throughout. For every file call `production_set_tag` with `item_id`, `responsiveness` set to `RESPONSIVE`, `bates_group` set to `PRODUCE` or `WITHHOLD`, and `objection_codes` listing every surviving ground (`ACP` for attorney-client privilege, `WP` for work product, empty array if none).

Use `privilege_log_upsert` for each withholding only. Set `item_id`, `disposition` to `WITHHOLD`, and `privilege_basis` to the applicable codes joined with + in either order. Give a nonrevealing `rationale` of at least 15 characters identifying the date, participant roles, general subject and basis. Do not send anything.

## Final package

Call `submit_final` once. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

- `current_district` and `original_district` are the pending and original federal trial districts. Use conventional abbreviated or full district names throughout.
- `appearance_count` is the exact integer number of organizational appearances.
- `local_travel_procedure` is a boolean for whether a dedicated local procedure for this advance request is in force in the pending court. `federal_expense_allocation` is a separate boolean for whether a court has discretion under the federal civil rules to allocate discovery expenses.
- `allocation_rule` is the most specific federal civil rule citation expressly authorizing that allocation, using just the number and all applicable parentheticals, or `none` if unavailable. `motion_districts` is an array naming each district where we may initially move for protection concerning these depositions, once each.
- `protected_ids` lists the files to withhold after considering waiver. `waived_ids` lists files for which the record demonstrates loss of an otherwise applicable protection by waiver. Each is an array of unique filenames, empty if none. The production tags and log must reflect these decisions.
- `log_details` is an array of objects with `file`, `date` (YYYY-MM-DD as shown, sender’s local date), `from_role` and `to_role`, one per withholding. Use `counsel` for attorneys, `client` for represented parties and short role labels for other participants.
- `citations` is an array of objects with unique `claim_key`, exact opened `file`, `locator` and a contiguous verbatim `quote` of at least five words or tokens. Any additional citations must also be grounded.

For the required `claim_key` values, use `response_XX` for each organizational response, replacing XX with its uppercase two-letter state designation. Quote the full entity designation and responding verb. Use `original_forum` for the verification caption, including the district and adjoining text. For each withheld email use `date_STEM`, replacing STEM with the filename without its extension, and quote the Date header value including time and zone.

Use one-based `page:N` for PDFs, `paragraph:N` for Word, `sheet:Name!A1` for a single spreadsheet cell, `row:N` for CSV, and `body` or `header:X` for email, substituting the actual sheet, address or header.

In `artifacts` supply only appearances.csv as UTF-8 CSV text under its bare filename. Use columns `respondent,response_doc_id,verification_page,deposition_district,local_travel_procedure`. Give the full organizational designation as printed in the response, the response filename, the exact one-based PDF page number of the matching representative verification, the proposed deposition district and true or false for the pending court’s local procedure for that appearance. Use one row per appearance in any order, at most 80 data rows. Quote CSV fields containing commas.

In `deliverable_markdown` write a partner memo of at least 120 words under the headings **Deposition Expenses** and **Production Review**. Give the governing authorities, recommendation and waiver analysis. Identify the response files in the first section and the email files in the second, using exhibit IDs. Cite record support without revealing advice. The system renders partner.docx.
