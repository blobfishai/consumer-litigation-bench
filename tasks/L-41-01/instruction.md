# GR0 discovery motion | February 18, 2026

We represent the lead buyer in an unlimited civil action against GR0 for breach of contract and indemnity in California Superior Court. I need your advice on filing today. Review the full email handoff, tell me what we can prove about indemnity and identify what we still need to obtain from GR0.

Demand 1 seeks executed GR0 contracts. Demand 2 seeks presentation decks for GR0’s Google Ads reviews. After the informal handoff, GR0’s lawyer timely served signed, unverified responses consisting solely of burden objections to both demands.

In December 2025, counsel spoke by telephone. They went through each objection, explored ways to obtain the missing materials and reached impasse. Those were the only subjects discussed. There has been no other conferral or production. The parties agreed in writing to extend the time to give notice of our motion through February 18, 2026. Apply statewide procedure. No special filing order applies.

## Partner memo

Submit once through `submit_final`. Use `deliverable_markdown` for a memo of at least 120 words in total, which will render as partner.docx. Use the following two headings and record each section’s principal conclusion in the indicated verdict field. Do not send any communications.

- **Evidence** — Account for the requested documents actually attached to the emails (`attached_item_count`) and explain what the record establishes about indemnity. Name GR0 and Google Ads and identify each GR0 agreement by number or full source filename.
- **Filing Strategy** — Explain whether the responses needed verification (`verification_required`) and how that affects the relief we should seek. Recommend filing papers, address the factual showing for each demand and explain what counsel can truthfully declare. Cite the governing authorities.

## Outstanding items

In `artifacts` supply one UTF-8 CSV string under the bare filename outstanding.csv. Use the header `demand_id,item_key,source_doc_id`. Include one row per distinct outstanding item identifiable from the handoff, in any order, up to 80 rows. Use exact values.

| Column | Value |
| --- | --- |
| `demand_id` | Demand number, 1 or 2 |
| `item_key` | Agreement number alone for a contract or review date in YYYY-MM-DD format for a deck |
| `source_doc_id` | Full email filename including any prefix and extension |

## Verdict

Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

| Key | Required value |
| --- | --- |
| `attached_item_count` | Evidence section’s exact integer count of distinct documents within the demands physically attached to the supplied emails |
| `indemnity_terms_proven` | Boolean indicating whether this record proves the operative contractual indemnity terms |
| `verification_required` | Filing Strategy section’s Boolean conclusion on whether GR0 had to verify the responses as served |
| `motion_ccp_section` | String containing the single California Code of Civil Procedure section number authorizing the motion against these responses. Give the section number alone. |
| `separate_statement_required` | Boolean indicating whether we must file a separate statement here |
| `reasonable_attempt_shown` | Boolean indicating whether the call shows a reasonable good-faith attempt to resolve the discovery issues |
| `additional_disclosures` | Object mapping each additional subject, if any, on which the meet-and-confer declaration must say whether counsel conferred, to a Boolean. Use the statutory subject noun phrase or its standard acronym once per subject. Use `true` if counsel actually discussed it and `false` otherwise. Exclude the underlying discovery issues and optional practices. Use `{}` if no additional disclosure is required. |
| `citations` | Array of email pinpoints described below |

Open each cited email before submission. For each CSV row provide one citation object with four string fields.

- `claim_key` exactly matches the row’s `item_key`.
- `file` exactly matches its `source_doc_id`.
- `locator` is `body` or `header:X` where X is the actual header name, as in `header:Subject`.
- `quote` is a contiguous verbatim passage of at least five words at that location. For a contract include the GR0 agreement designation and number. For a review include Google Ads and the review date or identify the deck with its format or transmittal. Avoid contact details.

Claim keys must be unique ignoring case. Optional supplemental email pinpoints follow the same format with keys of your choice. Put legal authorities in the memo.
