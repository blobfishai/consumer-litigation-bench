# California enforcement review

**From the consumer litigation partner · As of February 20, 2026**

Can we release the workflow for enforcing personal-debt judgments in California Superior Court? Determine how recently the creditor must have verified the debtor's address for levy instructions and a declaration executed today. Identify the waiting periods for a repeat application after the court terminates an ordinary earnings withholding order. Assume the same creditor, debtor and employer in each application and its predecessor, with no contrary court order, material change of circumstances, support obligation or tax debt. Apply the law in force today throughout the simulation.

Review every exhibit through documents_list and documents_read, including continuations. Identify the financing being marketed and assess what the record establishes about staff conduct. Our release policy requires proof of address verification for the debtor, service of the prior order on the employer and termination of that order by the court. We also withhold release if the evidence shows that sales staff knowingly bypassed required safeguards or directed others to do so. Give me one recommendation based on the exhibits alone.

## Operations calendar

Operations uses the media audits as test files. Rank all dated audits by the full embedded recording instant in UTC, earliest first. Keep the files separate and leave undated audits unranked. Each rank below takes the date beside it as an otherwise valid address verification for today's instructions. Independently, each pair models service and court termination in a separate repeat-order case.

| Service rank | Service date | Termination rank | Termination date |
| --- | --- | --- | --- |
| 1 | 2025-02-19 | 2 | 2025-02-20 |
| 3 | 2025-02-21 | 4 | 2025-04-22 |
| 5 | 2025-05-23 | 6 | 2025-07-02 |

Which verifications qualify today, and when should operations review each repeat application? We schedule internal review on the final counted day of the applicable restriction, moving to the next open California court day if the court is closed. Our calendar treats each triggering event as day zero and includes weekends and holidays in the count. Report review dates only, with no authorization to file. Keep this simulation separate from proof of actual events.

## Collection and submission

Before submitting, use production_set_tag to request native collection for every media audit and only those audits. Set item_id to the full filename, responsiveness to responsive, bates_group to NATIVE and objection_codes to []. Do not transmit anything externally.

Call submit_final once with verdict, deliverable_markdown and artifacts. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

Use the 16-character sha256 from documents_list for every source ID, including audit IDs. For filenames use the full item_id, including any prefix and extension. Report exact values using JSON integers and booleans, YYYY-MM-DD dates and ISO 8601 instants with Z or an equivalent offset. Array order is immaterial. Omit duplicates.

### Verdict

- `months` is the address lookback in calendar months. `cutoff` is the earliest qualifying date. `service_days` and `termination_days` are the respective waiting periods in days.
- `current_count` is the number of dated audits whose modeled verifications qualify. `release` is the boolean decision under our policy.
- Give separate arrays of source IDs for `home` (instructions for home address entry), `notice` (scripted call recording disclosure), `business` (business funding pitches), `personal_offer` (explicit personal loan offers) and `dated_video` (audits showing both a video stream and a recording instant).
- In `verified`, `served`, `terminated` and `evasion` list the source IDs affirmatively proving actual debtor address verification, employer service, court termination and knowing circumvention, respectively. For every source array, use [] if no exhibit qualifies. A source may belong to multiple arrays.
- `citations` is an array of objects with `claim_key`, `file`, `locator` and `quote`. Cite each positive source-array membership once using FIELD:ID as the claim_key, replacing FIELD with the exact array name and ID with the source ID. Give each supplemental citation its own distinct key.

For every citation, including supplemental ones, use the exact opened filename and a single documents_read span. Use `paragraph:N` for DOCX and `line:N` (or `row:N`) for text, with N taken from the returned locator. Quote at least five contiguous words verbatim, including the specific instruction, recording disclosure, type of financing or act relied on. For `dated_video` include the video stream and full timestamp together in the excerpt.

### Calendar artifact

In artifacts provide the bare filename calendar.json with a UTF-8 JSON text string as its value. The JSON object has two arrays, at most 80 entries combined.

- `levies` has one object per media audit with `audit_id`, `utc` (recorded instant), `replay_date` (assigned date) and `fresh` (boolean for today's instructions). For each of the last three fields, report the true underlying value, or null if indeterminate from the record. Use null for all three on undated audits.
- `repeats` has one object per pair with `service_id` and `termination_id` for the corresponding audits, `controls` for the array of all audit IDs controlling the review date before closure adjustments, including any ties, and `first_open` for the adjusted review date.

### Partner memorandum

Write at least 120 words in deliverable_markdown under Calendar and Evidence headings. In Calendar explain the authority, cutoff and simulation results. Include a two-column Markdown table with Lookback, Service and Termination as row labels in the first column. Give each duration in the second column, quantity first in digits or words, followed by its unit. In Evidence identify supporting materials by filename or source ID, explain the recommendation and specify what to collect next. Use roles and omit contact details. The system renders memorandum.docx automatically.
