# FTC litigation team | Funding representations

As of February 12, 2026, advise me on filing in the U.S. District Court for the Eastern District of Texas. We plan one opposed motion for summary judgment on the deceptive funding representations claim alone. All other claims and remedies remain for trial. Apply ordinary district practice without special orders or leave. For calendaring, assume the opposition is served through CM/ECF on February 19, 2026.

The opening has eight argument pages plus a page-for-page annotated reproduction of the entire declaration packet in the body, including all enclosures and separators. The reply has two argument pages plus one inline analysis page per distinct source recording in the file. Clean copies of cited exhibits are separate attachments. Those are the complete plans.

Tell me whether to proceed, how much editing we need and when to file the reply. Assess the applicant's account of the funding pitch, the written terms, the disputed charge and the evidence of informed approval. Which recordings can we rely on for that pitch, and what further proof should we obtain?

## Matter file

Open each exhibit with documents_read before submission. Use the exact workspace filename including any prefix and extension for every document ID. Use roles in place of names. Keep the review internal.

Use production_set_tag only for audits whose underlying recording still requires source authentication before we can use it to prove the pitch. For each such item use its audit filename as item_id, responsiveness RESPONSIVE, bates_group AUDIO_REVIEW and objection_codes ["AUTHENTICATION"]. These are our internal review codes.

## Submission

Call submit_final once with verdict, deliverable_markdown and artifacts.

Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

- `classification` is the local page-limit category in lower_snake_case, omitting the word “motion”.
- `motion_limit_pages`, `motion_planned_pages`, `motion_cut_pages`, `reply_limit_pages`, `reply_planned_pages`, `reply_cut_pages` give each filing's ordinary cap, countable planned length and minimum cut to comply. Use exact whole pages, with zero for no cut.
- `reply_period_days` is the ordinary reply period in whole days and `reply_due_date` is the last timely date in YYYY-MM-DD format.
- `fee_difference_usd` gives the absolute difference in illustrative consultation fees on the two disputed bases below under the stated rates alone, before caps, add-ons or adjustments. Give a number in USD, exact to the cent.
- `authentication_count` gives the exact number of distinct recordings requiring source authentication, as an integer.

In deliverable_markdown write a partner memo of at least 120 words under the headings Filing and Proof. Identify the controlling authority and give practical advice. In Filing include a small Markdown table matching the verdict's page budget with columns Brief, Limit, Planned, Cut in that order. Use plain row labels Opening and Reply and bare counts in digits or words. The system renders memorandum.docx.

Supply one artifact under the bare filename evidence.json as a UTF-8 JSON string. Its object has the following keys. Use exact JSON numbers, USD to the cent, and rates in percentage points. Allow at most 80 rows across the two schedules, in any order.

- `approval_files` is an array of filenames that establish this declarant completed the verification questionnaire and knowingly approved the funding type. Use an empty array if no exhibit establishes both.
- `pricing` is an object with `lower_band_pct` and `upper_band_pct` for the consultation rates in the lower and higher funding bands, and `within_window_usd` and `after_window_usd` for client termination within and after the agreement's initial cancellation window.
- `transaction` is an object with `claimed_base_usd` (amount the declarant says the provider used), `reported_value_usd` (declarant's precise value of cards received) and `disputed_charge_usd` (exact charge challenged in writing).
- `recordings` is an array with one object per distinct source. Give `audit_id` (audit filename), `source_sha256_prefix` (full prefix printed in the audit), `bytes` (integer source size), `seconds` (exact decimal duration) and `proves_pitch` (JSON boolean indicating whether the inspection itself establishes the alleged pitch to this applicant).
- `citations` is an array of objects with `claim_key`, `file`, `locator` and `quote`. Include `purpose` for the specific intended purchase in the declaration packet, `fee_basis` for what the standalone agreement bases the consultation fee on, and `cash_access` for a distinction or condition affecting cash access in the questionnaire. Use each key once. Any supplemental citations need distinct keys and the same support. Give a contiguous verbatim excerpt of at least five words showing the point, retaining interior text and punctuation. Use `page:N` for PDFs (physical pages including covers) or `line:N` for text audits, with N starting at 1.
