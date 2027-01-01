# Defense appellate team | As of February 10, 2026

We’re considering an appeal from a consumer redress judgment in the U.S. District Court for the Eastern District of North Carolina. The FTC sued our client, Entity-03A3, directly on March 14, 2025 for violations of a binding FTC trade regulation rule. There was no administrative proceeding or tolling. We preserved the limitations defense. What is the earliest timely collection date? Give me the smallest and largest amounts of timely loss supported by the admitted statements. In your memo, quantify how much, if anything, turns on further proof of when payments arrived.

The FTC prevailed on a separate violation for each fee or package payment collected in the core financing business. The court found that each consumer’s unreimbursed loss equaled the amount collected. Financing included business credit work. Tax-credit services, including setup, and standalone sales, including business plans, were separate businesses. The cash summaries report collections for the periods shown. We introduced every summary issued by our client in this file. The court admitted all of them in open court and admitted no others.

Final judgment was entered January 30, 2026. The Clerk served disposal notices on all parties through CM/ECF on February 2, 2026 for exhibits covering 2022 and February 6, 2026 for those covering 2023. Registered counsel received each notice that day. Pickup is available through close of business on the last day of the applicable notice period. No special order applies. Record that last day for each exhibit in `pickup_by` in exhibits.csv. In your memo, give both pickup dates and advise how to safeguard the record.

Related discovery seeks copies of all admitted summaries. We also sent the unchanged business records to co-counsel for this client with confidential legal advice. Assess privilege and tag the copies for our response. No other objections are at issue. Send nothing.

## Production and handoff

Tag every responsive workbook with `production_set_tag`. Use the exact filename including extension as `item_id`, set `responsiveness` to RESPONSIVE and use `bates_group` to record PRODUCE or WITHHOLD. Set `objection_codes` to a list containing ACP for a privilege objection or an empty list if none. Leave other records untagged and make no other workspace changes.

Submit once via `submit_final`. Use YYYY-MM-DD for structured dates. In the verdict and schedule, report USD amounts exactly to the cent with zero tolerance, as numbers or equivalent decimal strings. Quote CSV fields that contain thousands separators. In all outputs, `doc_id` means the exact workbook filename including extension.

Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

| Key | Required value |
| --- | --- |
| admitted_core_usd | Total signed core financing receipts across the admitted statements before limitations |
| limitations_years | Governing limitations period in whole years, as an integer |
| cutoff_date | Earliest timely collection date, inclusive |
| minimum_usd | Lower bound on timely loss across the admitted statements |
| maximum_usd | Upper bound on that loss |
| amount_unresolved_usd | The memo’s Unresolved figure, covering all admitted core receipts whose timeliness cannot be determined from the record |
| retrieval_days | Length in days of the governing disposal notice period before calendar adjustments, as an integer |
| attachments_privileged | JSON boolean indicating whether attorney-client privilege supports withholding any of the requested workbook copies |
| citations | Array of workbook pinpoints, one for each admitted reporting period, plus any supplemental record cites |

Open every cited workbook. Give each citation four string fields, `claim_key`, `file`, `locator` and `quote`. Use a distinct claim key for each citation. For each admitted statement use its doc_id as both claim_key and file. Quote at least five consecutive words of its reporting-period heading verbatim, including the full month, day and year. For any supplemental citation give the exact filename and quote a complete cell value or at least five consecutive words verbatim from the cited cell. Limit the array to 80 entries.

Use a single-cell locator of the form `sheet:Name!A1`, substituting the exact tab name and cell address. The tab name may be enclosed in single quotes. Column letters may use either case and absolute references are fine. If you use Markdown emphasis or backticks, enclose the whole locator in matching marks.

In `artifacts`, provide exhibits.csv as UTF-8 CSV text under that bare filename. Use the header below in the order shown, with exactly six fields in each record. Include one row per admitted statement in any order, with no totals or extra rows (80 rows maximum).

```
doc_id,period_end,core_usd,minimum_usd,maximum_usd,pickup_by
```

Report the period’s last date, signed core financing receipts before limitations, the lower and upper bounds on that period’s timely loss and the last pickup date.

In `deliverable_markdown`, write a partner memorandum of at least 120 words under the headings Exposure and Exhibit Handling. Explain the governing authority, limits of the evidence, retrieval calendar and production advice. Under Exposure include a two-column Markdown table with a header. Label the rows Minimum, Maximum and Unresolved in the first column. In the second column give the exact USD amounts for `minimum_usd`, `maximum_usd` and `amount_unresolved_usd`, respectively. Use figures with two decimal places, optional grouping commas and an optional $ or USD prefix, or spell out both dollars and cents in full. Start and end table lines with pipes. The system renders memorandum.docx.
