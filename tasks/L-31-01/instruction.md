# Commercial Brokerage | Deputy General Counsel

As of February 15, 2026, IT is ready to apply its two-year deletion policy to the 2023 mail archive. Can I authorize the entire purge today? Give IT a release calendar, tell Compliance what we can substantiate about Harper and advise HR on the proposed D.C. non-competes.

We are the New York insurance producer. Compliance confirms that each entry marked `Email Sent` = 1 in the four EX_01 exports represents a separate required written producer compensation disclosure given to a New York purchaser on the local `Send Date`. Deletion would destroy our only copies. No insurer agreed to retain them for us. Address the producer's minimum retention duty for those writings alone. Use the calendar date the minimum period expires, without a business-day adjustment or extra processing day. Separately, does the record establish delivery of that kind of writing to Harper?

HR adopted EX_03 as our pre-transfer roster despite its template caption. Give me the distinct headcount across all NY teams on that roster. Rep-24DB, Rep-EBFD, Rep-9FA7, Rep-72A5, Rep-9111 and Rep-EA87 now work four of their five equal workdays each week in our District of Columbia office. These ordinary brokerage employees would be restricted from working for competitors after leaving us. Who may be asked to sign a new agreement under the District's 2026 compensation test alone? Total annual compensation from us, both earned and reasonably expected, is fixed by roster team.

| Team | Annual USD |
| --- | ---: |
| NY Team A | 184,000 |
| NY Team B | 166,400 |
| NY Team C | 160,800 |
| NJ Team | 148,000 |
| UT Team Startup | 155,500 |

## Matter file

Use `main` as the ID of EX_01_structured.csv. For each other export use the filename prefix `469a4f04`, `5d2faff3` or `f09d893a` as its ID. Use YYYY-MM-DD dates. Make only the following entries with the matter tools before submitting. Do not send anything or delete records.

* Tag each export with `production_set_tag`. Use the full filename as `item_id`, RESPONSIVE for `responsiveness` and [] for `objection_codes`. Set `bates_group` to NY_HOLD if any send in it requires preservation today or NY_CLEAR otherwise.
* If a purge exception is needed, use `litigation_hold_draft` once for each `custodian_id`, IT_MAIL (mail store) and COMPLIANCE (disclosure files). For this administrative hold set both `preservation_trigger_date` values to the earliest provision date requiring preservation across the exports. Give each custodian a distinct `scope_summary` of at least 15 characters addressing its material and date range.
* For each export use `matter_tracker_update` with `matter_field` set to `ny_expiry_<ID>` using the export ID. Enter its latest expiry date as `status` and `filename#row:N` for its latest qualifying send by timestamp as `evidence_ref`. The last date across the tracker entries must agree with the overall calendar.

## Submission

Call `submit_final` once with `verdict`, `deliverable_markdown` and `artifacts`. Use whole counts and annual USD. Values are exact except for the cutoff tolerance below. Lists and schedule rows may be in any order.

Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

* `ny_retention_yrs` (integer minimum years), `first_expiry` and `last_expiry` (earliest and latest expiry across all qualifying sends), `purge_permitted` (boolean for the entire purge today).
* `ny_reps` (integer NY headcount), `exc_cnt` (integer count of individual sends that must be excepted from today's purge).
* `dc_2026_cutoff` (number, minimum qualifying annual USD for these employees, within $500 inclusive), `dc_barred` and `dc_eligible` (disjoint arrays of exact Rep IDs covering the six transfers, applying the actual legal cutoff).
* `harper_written_delivery` (boolean, true if the record establishes delivery of a written producer compensation disclosure to Harper, false otherwise), `harper_exhibits` (array of exact filenames of all calls featuring Harper), `citations` (array described below). List each ID or filename once per list.

### Evidence

Each citation is an object with string fields `claim_key`, `file` (exact opened filename), `locator` and `quote`. Every claim key must be distinct, including any supplemental citations. Quote a contiguous span as displayed by the tools, preserving interior punctuation, separators and line numbers. Whitespace may vary. Include at least five words (a hyphenated Rep ID counts as two) or a complete send timestamp. Substitute the export ID or two-digit exhibit number in these claim keys.

* `latest_<ID>` for each export, quoting its latest qualifying Send Date with the time to the second. Use `row:N` counting the header as the first row.
* `transfer_roster` for any transferee. Quote the team heading and entries down through that ID, extending to the next Rep if necessary for length. Use a vertical range of at most 25 populated cells in `sheet:Name!<start>:<end>` notation, with A1-style cell references. Join the displayed cell values with whitespace in order. The read tool accepts single cells in `sheet:Name!A1` notation.
* `harper_<NN>` for each PDF in `harper_exhibits`. Use `page:N` counting the cover as the first page. Include the Harper speaker label in each passage. For the initial inquiry, quote the type or purpose of the funding sought or the specific product offered. For the access discussion, capture the signing platform by name. For the signature exchange, capture the full agreement title.

### Work product

Supply two UTF-8 CSV strings in `artifacts` under these bare filenames without embedded quotes or paths.

* disclosure_retention_schedule.csv — `send_date,send_count,expiry_date,status`. Give one row per distinct qualifying Send Date (calendar day) across all four exports combined, at most 40 rows. Count individual sends. Use HOLD if retention is still required today or RELEASE otherwise.
* dc_noncompete_audit.csv — `rep_id,team,annual_usd,status`. Give one row per transferee with the exact roster team and BARRED or ELIGIBLE under the compensation test.

Write a practical advisory of at least 120 words in `deliverable_markdown` for rendering as compliance_advisory_memo.docx. Explain the controlling law, the limits of the evidence and what each department should do next. Use these three headings with counts that agree with your verdict. Replace each N with a number in digits or words.

* `New York retention (N sends)` uses the count in `exc_cnt`.
* `Harper evidence` addresses what the calls establish.
* `D.C. transfers (N eligible)` uses the number of Rep IDs in `dc_eligible`.
