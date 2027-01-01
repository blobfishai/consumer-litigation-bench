# Defense team | Merchant discovery

As of February 28, 2026, we are considering a motion in California Superior Court to compel further responses to document demands covering the merchant accounts in the FTC file. The responding party served verified substantive responses by personal service on February 4, 2026. We dispute their adequacy. There has been no supplement, agreed extension or special procedural order. Assume no earlier discovery cutoff. Apply statewide law.

Which impeachment points can we use, and what underlying proof should we pursue? Tell me whether we have enough to give notice of a compliant motion now. Calendar the outside notice date, address the separate statement and identify everything a meet-and-confer declaration must cover. Distinguish what the file supports from what we still need to confirm.

Open every exhibit. Use `production_set_tag` to flag only the merchant impeachment working papers for internal counsel review. Set `item_id` to the exact filename, `responsiveness` to REVIEW, `bates_group` to INTERNAL and `objection_codes` to ["COUNSEL_REVIEW"]. Make no other changes. Do not contact anyone, file or release anything.

## Return package

Call `submit_final` once. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

Use exact filenames, YYYY-MM-DD dates, JSON booleans for decisions and integers for counts. Lists are unordered, duplicate-free arrays. Use `[]` for an empty list. Omit contact details.

### Verdict

- Give `ready_to_file` and `separate_statement_required` for our posture. Give `motion_section` and `statement_rule` as strings containing the controlling California procedural code section and court rule numbers respectively, without subdivisions. For `discovery_showing`, give the short statutory name of the showing justifying discovery in lowercase with underscores for spaces.
- Give `notice_days` as the statutory period in days from service of the responses before calendar adjustments and `notice_deadline` as the last date to give notice without waiver.
- Return `declaration` as an array with one object per mandatory subject. Give `authority` (section number with subdivision in parentheses), `subject` (the statute's noun phrase for the topic, including its scope and full designation), `disclosure` (`facts` for a factual showing or `status` for reporting whether something occurred), `effort_standard` (array of express statutory qualifiers for the attempt on that topic, one label per qualifier), `channels` (array of all permitted methods for this topic among the firm's `in_person`, `telephone`, `video` and `email`), `agreement_required` (whether agreement must be reached) and `support_files` (array of filenames evidencing actual efforts on this subject for this motion). Use lowercase underscore-separated labels for legal terms. Articles and purpose clauses are optional.
- Give `applications_admitted` for whether the corporate defendants admit in their pleading to submitting card applications on behalf of clients or business owners. In `citations`, include a citation with `claim_key` set to `applications` for that position. Put any supplemental citations in this array.
- Give `brief_counts` as an object with the Evidence section's integer file totals `referrals` and `notices`. Give `counsel_review_files` as an array of the filenames you actually tagged.

### Exception schedule

Use the bare filename exceptions.json in `artifacts`. Its value must be UTF-8 JSON text encoding an object with two arrays and no more than 20 rows combined.

In `referrals`, include one object per referral.

- Give `file`, `merchant` (exact Party- or Entity- token in the title), `declarant` (token used for the declarant in the substantive call discussion), `call_count` (distinct numbered merchant calls covered) and `agent_mentions` (the author's exact aggregate count of agent-only card mentions, without extrapolating from excerpts).
- In `figures_usd`, list all distinct dollar figures anywhere in the referral, including tables, quoted balances, credit limits and both ends of illustrative ranges, with or without a currency sign. Give `funded_usd` for the actual amount received by the merchant. Use JSON numbers in full USD, exact to the cent. For `agent_mentions` and `funded_usd`, report the true underlying value, or null if indeterminate from the record.
- In `evidence_types`, code all counterevidence referenced anywhere in the referral, including attachment lists. Use our file codes calls (merchant audio or transcripts), FEA (funding estimate), VCQ (verification questionnaire), LPOA (limited power), release (separate information release), timing (send/sign times or elapsed interval), investigator (undercover investigator evidence), CRM (account notes) and credit_note (funding confirmation). In `independent_files`, list the filenames of those underlying records supplied independently for this referral.
- Include two citation objects from the referral. For `allegation`, quote a complete comparison-table claim about the merchant's knowledge of or interest in card funding versus a loan. For `rebuttal`, quote a direct agent explanation to that merchant identifying cards as the proposed funding vehicle.

In `notices`, give one object per notice email even for repeated language. Include `file`, `header_date` from the Date header and `order_date` from the message body.

Every citation object needs `claim_key` (globally unique, descriptive unless prescribed), `file` (exact opened filename), `locator` and `quote` (at least five contiguous verbatim words from that location). Use `paragraph:N` for DOCX including table cells, and `body` or `header:X` for mail. N is the positive paragraph number and X the header name returned by the reader.

### Partner memorandum

Put at least 120 words in `deliverable_markdown` under Evidence, Motion readiness and Next steps. In Evidence, identify the FTC matter, use the merchant tokens and state the file totals as N referrals and N notices in digits or words. Explain the evidentiary limits, address source and timing discrepancies and give a practical recommendation with controlling authority. The system renders memorandum.docx.
