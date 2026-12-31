# Restitution fund | Supplemental briefing

We represent the restitution fund in a federal-question appeal before the U.S. Court of Appeals for the Eighth Circuit. As of February 28, 2026, please recommend a position for supplemental briefing on the motion for appellate attorney fees against the fund.

When were our objections due? Movant filed the motion and successfully served our registered counsel through CM/ECF on the print date shown on the 2022 year-end balance sheet. No extension, special scheduling order or court closure intervened.

The fee order awards 8% of aggregate cash collected on receivables both issued and fully settled in calendar 2022. Each ledger entry is a separate claim. The recorded issue and final-payment dates control as printed, regardless of their sequence. Movant alternatively seeks the same percentage of 2022 net income or 2022 operating cash flow. Reconcile the ledger, quantify all three positions and tell me how much to contest under each proposal.

The fund sent these preexisting business records with a confidential request for legal advice solely to its trial and appellate co-counsel. The demand covers the entire receivables ledger and the annual financial statements for 2022. Assess attorney-client privilege for the covering request and each attachment. The covering request itself is described here only.

Open all six exhibits and use `production_set_tag` to stage only responsive, producible files. For each file released in full, set `item_id` to the exact filename, `responsiveness` to `RESPONSIVE`, `bates_group` to `FUND` and `objection_codes` to `[]`. Leave all other files untagged. Do not send anything.

## Submission

Use submit_final once, after tagging. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

- `service_date` and `deadline` are YYYY-MM-DD. Give `objection_days` (the governing period) and `service_days_added` (any additional days attributable to the service method) as integers.
- Give `eligible_count` as an integer, plus `cash_recovery` and `allowed_fee`. Each of `proposed_base`, `proposed_fee` and `disputed_excess` is an object with the two keys `net_income` and `operating_cash_flow`. Report signed excesses, positive for amounts above the allowed award. Use exact USD amounts throughout, as numbers or decimal strings. Round each aggregate award half up to cents before comparing awards. No variance in dates, counts or cents.
- `advice_request_privileged` is a JSON boolean for the covering communication. `privileged_files` is an array of all privileged attachment filenames, including any outside the demand, empty if none.
- `citations` is an array of objects with string fields `claim_key`, `file`, `locator` and `quote`. Use distinct claim keys, exact opened filenames and contiguous verbatim excerpts from the reader, preserving punctuation and ledger pipes. Use `page:N` for PDFs and `row:N` for the CSV, with the positive one-based number returned by the reader (header counts). Keep identifiers out of excerpts. Ground any extra citations the same way, using at least five words or a complete printed date or comma-grouped dollar figure.

| Required claim key | Evidence to quote |
| --- | --- |
| `print_stamp` | Balance sheet title, print date and reporting year together |
| `net_income` | Annual profit and loss line label with the figure |
| `operating_cash_flow` | Annual cash flow line label with the figure |
| `credit_example` | Any qualifying entry with a nonzero credit, from the final-payment timestamp through the credited amount inclusive |

In `artifacts`, supply only collections.csv as UTF-8 text. Use the bare filename with no embedded quotes and the header `month,count,face,paid,credited`. Give one row per invoice **issue month** (YYYY-MM) with qualifying entries, in any order, without a totals row. Report the number of entries and the aggregate face value, cash paid and credits in exact USD for each month.

In `deliverable_markdown`, write a partner memo of at least 120 words with headings Timing, Fee analysis and Production. Cite governing authority, explain the dates and figures with record pinpoints, and explain the privilege and scope decisions. Include a two-column fee table under Fee analysis with row labels `Allowed fee`, `Net income fee` and `Operating cash flow fee`, each immediately paired with its award in USD. The system renders memorandum.docx.
