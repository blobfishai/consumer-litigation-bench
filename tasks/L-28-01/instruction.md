# Schedule of Creditors and TCPA claims

Please send me a filing recommendation and a reserve analysis for my conference with defense counsel this morning, February 17, 2026. We represent the permanent receiver in a pending TCPA action in the U.S. District Court for the Central District of California.

## Filing question

The court appointed our client permanent receiver on Wednesday, February 11, 2026. Our client qualified and took possession of the defendant’s business that day. There was no temporary receiver. The appointment order says nothing about scheduling, and the court has granted no extension.

We need to settle who will file the schedule of names, addresses and amounts of claims of all known creditors of the defendant. What do the Central District’s Local Civil Rules on receivers say under “Schedule of Creditors”? Please give me the substance of the full provision, including how it applies if no temporary receiver has been appointed. I need to be able to explain the assignment of responsibility and the precise period the district prescribes for this filing.

Give me one deadline to calendar. Our docketing policy uses the federal and California judicial holiday calendars. If a broader reading of the holiday rules would allow more time, flag that argument separately and use the earlier defensible date for our calendar.

## Consumer claims

Defense counsel has asked whether the production alone requires listing any individual consumer as a known creditor. What can we substantiate about individual recovery? Tell me what to request before assigning any balances.

The timely pleaded claims concern early-morning telephone solicitations. Review the July 2019 OB_Manual campaign calls in the short dialer extracts. The switch recorded Eastern time. Reconcile the extracts against the master dialer log and CRM enrichment. I need to know how many calls we reviewed, which calls to return to each records team and what the reported talk time tells us about receipt.

For reserve planning only, assume each corroborated early call independently meets the remaining requirements for recovery and there is no actual monetary loss. Give the ordinary and enhanced statutory ceilings attributable to those calls alone. Assess proof of individual claims separately on the actual record.

## Submission

Use the record as of February 17, 2026. Submit once using `submit_final`. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

### Verdict

Use exact JSON integers for counts, intervals and seconds, JSON numbers exact to the cent for USD and JSON booleans for the two yes-or-no findings.

- `filing_party` is the singular procedural role named in the local rule for this case, lowercase without an article. Give the filing period as written in days in `creditor_schedule_days` and the calendar deadline in `filing_due` (YYYY-MM-DD).
- `consumer_listing_required` states whether these exhibits alone require any individual consumer entry. Give the count of distinct in-scope CALL IDs across the extracts, including unresolved calls, in `reviewed_call_count`.
- Give the federal morning start in `earliest_permitted_local` (24-hour HH:MM) and the count of distinct corroborated early calls in `distinct_early_calls`. For `first_early_local`, the earliest such recipient timestamp (YYYY-MM-DD HH:MM:SS), report the true underlying value, or null if indeterminate from the record.
- Use unordered arrays of CALL ID strings for `missing_master_ids` (no master confirmation), `missing_zone_ids` (master confirmation without a unique CRM zone for that ID) and `reserve_call_ids` (calls in the exposure scenario). Use empty arrays where applicable. Count each ID only once across extracts in the verdict and reserve.
- Give the alternative totals in `ordinary_max_usd` and `enhanced_max_usd`. The enhanced figure includes the base award.
- Give the minimum qualifying call count per claimant for the private action in `minimum_calls` and the applicable period in `window_months`. Use `individual_claims_proven` for whether the production proves any individual claim. For `supported_claim_usd`, the aggregate actually owed to individuals, report the true underlying value, or null if indeterminate from the record.
- Record the Consumer Claims section’s combined master TALK TIME for the distinct corroborated early calls in `early_talk_seconds`, in whole seconds.
- `citations` is an array of objects with string keys `claim_key`, `file`, `locator` and `quote` and string values. Trace one reserve call through its short extract, master and CRM under the respective claim keys `sample`, `master` and `crm`. Use the exact opened filename and `row:N` with the header counted as the first row. Copy contiguous cells verbatim from `sheets_read`, preserving pipes and empty cells. Include CALL ID through campaign for both dialer records and CALL ID through zone for CRM. Give each supplemental citation a distinct key and a verbatim excerpt from the cited row. Omit personal details.

### Review schedule

Supply review.csv as UTF-8 text in `artifacts`. Use one row per short extract containing any July 2019 records, even if no calls qualify. Use the following header and full filenames for `doc_id`. Row order is immaterial. Limit the schedule to 80 data rows.

    doc_id,sampled,master_matched,early,other,unresolved

Use exact whole-call counts including zeros. Count each CALL ID once per extract. Include all in-scope calls in `sampled` and those confirmed by the master on ID, timestamp and campaign in `master_matched`. Partition the sample into `early` (before the federal start at the recipient’s location), `other` (all remaining resolved calls) and `unresolved` (no master confirmation or no unique CRM zone for that ID, regardless of switch time).

### Partner memo

Write at least 120 words in `deliverable_markdown` for rendering as memo.docx. Cite the legal authorities in your advice and use these headings.

- **Filing** — Explain the governing language, who files, the deadline calculation and your recommendation on individual entries.
- **Consumer Claims** — Identify the cited CALL ID and report total early talk time in seconds. Explain the reconciliation, applicable law, reserve assumptions and gaps in proof. Include a two-column Markdown table with Ordinary and Enhanced as row labels and the corresponding USD amounts alone in the second column. Begin and end each table line with a pipe.
