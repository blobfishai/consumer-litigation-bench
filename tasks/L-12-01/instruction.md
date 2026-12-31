# From the defense litigation partner · 2026-02-28

We’re negotiating a companion consent injunction in California Superior Court. Before I agree to the release language, I need to know when we could certify compliance, which offers need follow-up and how to preserve argument on a motion to lift the call restrictions. Use the file and statewide law as of 2026-02-28.

Use each distinct due date in the FTC implementation plan’s verification-call stage (VC) as a separate mock hearing. Keep the dates and recorded statuses fixed. Under the proposed terms, release requires completion of all VC work due on or before the hearing and a documented selection rationale for every card in the promotional inventory. A rationale qualifies if either card workbook contains a populated selection-reason field for that issuer and product. Consider both scripts and the bank document checklist when advising me on the language and any corrective work.

The civil law and motion department uses advance notice for argument. The local rule identifies that procedure, designates the court website as the sole source for tentative rulings and specifies a timely posting hour. The branch follows it uniformly. Each tentative posts on time and directs no argument. Assume the regular California court calendar, no special closure and no separately designated notice channel. Assess the publication practice, how we can secure argument and what happens if everyone stays silent.

## Submission

Open each cited exhibit with `documents_read`, `sheets_read` or `sheets_query_sql`. Submit once with `submit_final` using `verdict`, `deliverable_markdown` and `artifacts`. Refer to people by role and omit owner IDs and contact details.

### Verdict

Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

- `telephone_required` and `online_only_sufficient` are booleans. State whether the court must make the tentative available by telephone and whether its online-only practice suffices here, respectively.
- `notice_recipients`, `party_notice_methods` and `court_must_accept` are unordered arrays of distinct strings. Give every required recipient class for notice of intent to appear, each permitted method for notifying other parties and each method the court is obliged to accept, respectively. Use the rule’s terms in lowercase with underscores for spaces, omitting articles and introductory “by”. Use an empty array for none.
- `court_may_designate_other_methods` and `silence_adopts_tentative` are booleans addressing the court’s discretion over notice to it and whether the tentative becomes the ruling if nobody gives notice.
- `certifiable_hearing_count` is the integer number of mock hearings at which we could sign the release certification on this record.
- `unsupported_count` and `affected_issuer_count` are integers. Report the number of offered products without a qualifying rationale and the number of distinct issuers represented by those products, respectively.
- `citations` is an array of objects with four string fields, `claim_key`, `file`, `locator` and `quote`. Each citation, including any supplement, needs a unique claim key, the exact opened filename and a contiguous verbatim excerpt of at least five words. Use `paragraph:N` for one DOCX paragraph, `sheet:Name!A1` for one workbook cell or `sheet:Name!A1:B1` for adjacent cells within one table row. Use the actual sheet name without quotes and join cell text with whitespace, preserving punctuation. Include each claim below once.

| Claim key | Passage to quote |
| --- | --- |
| plan_note | The client’s full quoted concern about online applications in the implementation plan |
| verification | The verification script’s request to confirm applications with multiple banks |
| bank_call | The bank-call script’s statement about who applied online |
| selection | The issuer, product and first reason together in the first populated entry of the reasons workbook |
| offer | The full promotional inventory card label for the issuer in that selection entry |
| documents | The Ink product name and first listed document together in the bank checklist |

### Schedules

Use the two bare filenames below as keys in `artifacts` and UTF-8 text strings as values. Limit both schedules together to 80 data rows. Row order is immaterial. Counts, months, dates and minutes must be exact.

**hearings.csv** — Include the header `hearing_date,publication_deadline,notice_deadline,due,unfinished,can_certify` and one row per hearing. Use YYYY-MM-DD for the hearing. Give the latest statewide deadlines for making the tentative available and giving notice of intent to appear in Pacific local time, YYYY-MM-DDTHH:MM (24-hour). Report cumulative integer counts of VC tasks due through that hearing and of those still unfinished, then true or false for certification under the proposed provision.

**exceptions.json** — Supply a JSON array with one object per unsupported offer. Use `issuer` and `product` (strings split at the inventory’s spaced dash, preserving meaningful symbols), `apr_months` (integer duration in months of the introductory zero rate) and `source_files` (unordered array of both exact card workbook filenames used to check the offer). Ignore case, spacing and dash style when matching labels and counting issuers. Retain any redacted bank label as printed.

### Partner advice

Write at least 120 words in `deliverable_markdown`. The system renders partner.docx. Use these headings.

- **Release Decision** — Recommend a course, propose operative consent language and address both scripts with specific corrective steps. Include the unsupported tally as “N cards” and the last hearing’s outstanding workload as “N tasks” using digits or words.
- **Motion Protocol** — Cite the controlling rule by number and give the team practical instructions for the hearings.
