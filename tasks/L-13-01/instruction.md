# Funding fee litigation | Plaintiffs’ certification motion

We represent the plaintiffs in California Superior Court. Today is February 20, 2026. I need a proposed class definition, a candid assessment of our proof and one hearing date I can authorize.

Which clients belong in the higher consultation rate group under the Funding Estimate Agreement? Explain how we could determine membership from client records and distinguish the adjacent fee band. Can we show that the clients heard a uniform oral sales pitch? Tell me what we could prove at certification and what evidence we should obtain.

## Hearing request

Docketing and trial counsel disagree about the briefing calendar. One worked from a saved practice guide. Please resolve the discrepancy using the California Rules of Court in force today for motions to certify a class. I need the controlling provision and the time it allows for each side’s papers so the team can check its calendar.

Nobody has filed or served papers for this motion. We can file and personally serve all parties starting today. Assume personal service throughout. We will file and serve the notice and supporting papers together. There is no special order, stipulation, local variation or separate case management deadline.

The clerk offers one continuous two-hour block every Monday in March and April 2026. On the second and fourth Mondays of each month the block lasts three hours instead. For scheduling, assume the court permits us to play every recording from vault batches L-13-02 through L-13-04 inclusive once in full at normal speed. Allow 30 minutes for argument and no other time. Which is the earliest timely setting that fits the entire presentation?

The transfer index below uses the first eight characters of the audit file’s `sha256` in `documents_list`. Each audit also gives the recording’s own identifier.

| Vault batch | Audit file hash prefixes |
| --- | --- |
| L-13-02 | 2f18f578, 18dbe10e |
| L-13-03 | 4182b65f, f62a9cde |
| L-13-04 | 17bb348b, dc9dd0dd |
| L-13-05 | 666af08e |
| L-13-06 | 7cfbea5c |

## Return to me

Use `submit_final` once with the three inputs below. Use exhibit identifiers and professional roles. Omit contact details and signatures.

### deliverable_markdown

Write at least 120 words of advice under these three Markdown headings. The system renders the memo as partner.docx.

- **Class Scope** — Define the proposed class and explain how to identify members. Include a Markdown table with the header `| Band | Approval boundary (USD) | Rate (%) |`. Give each band its own row. Describe the direction of its boundary in the first column and put just the amount and corresponding rate in the two adjacent cells, using the units in the header.
- **Proof** — Assess common proof of the written terms and the alleged oral representations. Recommend the next evidentiary steps.
- **Calendar** — Recommend the reservation, give the time needed and explain why earlier settings will not work. Cite the controlling authority, explain how it measures time, and give the minimum lead and last filing and personal service date for each set of papers.

Put legal authorities in the memo. Supply its record references in the verdict.

### verdict

Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object). The system saves it as verdict.json.

- `class_max_usd` and `class_pct` give the proposed class’s upper approval boundary and rate. `next_min_usd` and `next_pct` give the adjacent band’s lower boundary and rate. Use JSON numbers in US dollars and percentage points.
- `uniform_pitch_proven` is a JSON boolean indicating whether this record establishes a uniform oral sales pitch.
- `block_seconds` is the full presentation time including argument, as a JSON number in seconds.
- `hearing` is the earliest timely date that accommodates the presentation. For that hearing give the last dates to file and personally serve the notice and moving papers (`moving_due`), opposition (`opposition_due`) and reply (`reply_due`). Use YYYY-MM-DD strings for all four dates.
- `notice_days`, `opposition_days` and `reply_days` are the corresponding minimum lead times in days under the controlling rule. Use whole JSON numbers.
- `citations` is a list of objects with string fields `claim_key`, `file`, `locator` and `quote`. Use `class_band` and `next_band` for the agreement passages giving each boundary, direction and rate. For each playback row use its exact `doc_id` as the claim key and quote the labeled duration and recorded timestamp entry together.

Open every cited exhibit with `documents_read`. Use distinct claim keys, exact filenames and the tool’s one-based locators, `page:N` for a PDF page and `line:N` for a text audit line. N is a positive integer. Use the tool locator even if the text itself mentions a page. Quote one continuous verbatim passage there, at least five words of prose or a complete supporting entry. These requirements also apply to supplemental record citations.

### artifacts

Submit playback.csv as UTF-8 CSV text under that bare filename, without a path or embedded quotes. Use the header `doc_id,sha256_prefix,seconds,timestamp_embedded` and one row per designated recording in any order, at most 80 data rows.

Use the audit’s exact `item_id` from `documents_list` as `doc_id`. Copy the full recording SHA-256 prefix printed in the audit into `sha256_prefix`. Give the duration in seconds and use `true` or `false` for whether the recording has an embedded recorded timestamp. All numbers in the verdict and CSV must be exact, with zero tolerance for rounding. Equivalent decimal scales are fine.
