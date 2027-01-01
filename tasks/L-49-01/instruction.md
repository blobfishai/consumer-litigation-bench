# Commercial litigation | Settlement and hotel payroll

As of February 28, 2026, what claims can we safely release in settling our LLC client's affirmative commercial action? Identify the client, the first named opponent and the motion counsel reports filing. Distinguish the Alameda County Superior Court defense matter. For drafting purposes use the email case caption for the affirmative parties and the Propounding Party designation on the discovery covers for the defense ID. Flag anything we should verify before circulating a release.

The proposed deal pays one installment per dated SAMPLE period, in order, beginning in March 2026 and continuing monthly. Each installment is the period's Total Commission net of recorded Seek Commission. Only recorded dollar amounts count under the offer. A blank or a formula without a recorded dollar value contributes zero. Each payment is available only for its own month.

Can the client rely on that stream to cover nine paid hours of bell-desk work every calendar day of the payment months at a non-resort hotel in Albany, New York? Budget minimum lawful direct cash wages only. Assume straight time, qualifying tipped bell attendants handling luggage, sufficient tips and compliance with all tip-credit prerequisites. Tell me how much additional funding to secure. Any supplement must be available on the first calendar day of its payment month.

## Filing instructions

Open the records you rely on. Keep the review internal. If supplemental funding is required, docket its first due date using `matter_tracker_update` before submitting. Set `matter_field` to `first_funding_date`, `status` to the ISO date and `evidence_ref` to `filename#locator` using the workbook and the single cell containing the corresponding source date.

Submit once through submit_final with verdict, deliverable_markdown and artifacts. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

- `llc_id`, `affirmative_opponent_id` and `defense_propounder_id` are the exact alias strings without corporate suffixes.
- `affirmative_filing_file` is the full exhibit filename. For `motion_type` use the name of the motion as given in the email, without party names.
- For `wage_class` use the occupational category in the governing wage order, without location or explanation. Give `minimum_wage`, `cash_wage` and `max_tip_credit` in USD per hour for the full minimum before credit, minimum direct wage and maximum allowable tip credit respectively.
- `fully_funded` is a JSON boolean for coverage throughout without supplements. Give the total additional USD in `supplement_total` and an unordered array of distinct payment months needing funds in `deficient_months`.
- For `first_funding_date` report the true underlying value, or null if indeterminate from the record. This first due date must match the date you docket. Use null if no supplement is due.
- `citations` is an array of objects with string fields `claim_key`, `file`, `locator` and `quote`, as specified below.

Use YYYY-MM for months and YYYY-MM-DD for dates. Give all amounts in USD as plain numbers, exact to the cent with no tolerance. Equivalent decimal scales are fine. Use whole hours.

Supply only funding.csv in artifacts, using the bare filename without embedded quotes and UTF-8 CSV text as its value. Include one row per dated period in any order, at most 80 data rows, with this header and no totals. Report zero for any month with no supplement.

```csv
source_month,payment_month,net_installment,coverage_hours,cash_payroll,supplement
```

In `deliverable_markdown` write a concise partner memo of at least 120 words for automatic rendering as partner.docx. Under the heading **Release Scope** give the opponent and propounder IDs, explain the filing evidence and recommend the release boundaries. Under **Funding Exposure** cite controlling authority, show the hourly figures as `Cash $X.XX` and `Credit $X.XX`, and explain the funding decision, amount and timing. Include record pinpoints. Use aliases and omit signatures and contact information.

## Record support

Give each citation a distinct claim_key and an exact opened filename in file. Use these keys for the following evidence.

- `affirmative_caption` quotes both entity IDs in the case caption.
- `mail_02`, `mail_03` and `mail_06` each quote the corresponding email body's language on court filing. Retain any condition or statement of intent. For the affirmative filing, include the motion type and filing statement together.
- `defense_caption` quotes the court caption naming both parties and the plaintiff's role. `defense_response` quotes the LLC's designation as responding party from the other discovery response. Use both discovery documents, in either order.
- `sample_start` quotes the SAMPLE label and the first dated header together as a two-cell range, joining the cells with whitespace.

Quote a contiguous verbatim passage of at least five words (hyphenated IDs count as two) or containing a full ISO date. Use `body` or `header:X` for email (X is the header name), `paragraph:N` for a document, and `sheet:Name!A1` for a workbook cell. For a range append a colon and the ending cell address, using at most 25 cells in reading order. Use the actual sheet name and one-based locations. Additional citations must also be grounded.
