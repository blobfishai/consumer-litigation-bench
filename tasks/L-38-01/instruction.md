# District credit-lead launch

**From the bank regulatory and employment partner · February 28, 2026**

Our private bank client is hiring one employee per desk for a commercial credit-lead unit in the District of Columbia. Before offers go out, management wants to know which hires meet the compensation requirement for a proposed post-employment restriction on working for competitors. Give payroll the current District schedule by occupational class and any additional annual cash needed for each hire. Reserve a final opinion on enforceability.

All work will be in the District. Each offer carries a $100,000 annual salary and a guaranteed monthly cash commission of $75 per file. For every month of the first year, the file count is fixed at Lender 1’s volume in its first active month for that desk’s stage. The three desks handle leads received, contacts made and applications received. There is no other compensation.

Management also wants to say that Experian Consumer Services (ECS) supplied the earliest exported lead’s score as a consumer report and that the reporting roster was delivered to Experian Business. Assess each assertion on this record. Explain what the correspondence adds, what evidence we still need and how to protect the data as we launch.

## Return to the team

Review all six exhibits in the matter workspace. Use institutional labels and omit customer identifiers and contact details. Before submitting, use `matter_tracker_update` with `matter_field` set to `qualifying_desks`, `status` set to the comma-separated desk IDs that qualify under the offers as made (or `none` if empty), and `evidence_ref` set to the exact filename of the volume workbook. Do not send messages.

Call `submit_final` once with the following three inputs. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

**verdict** will become verdict.json. Use exact decimal USD amounts, ISO dates (YYYY-MM-DD) and unordered arrays of distinct values.

- `general_usd`, `medical_specialist_usd`, `applicable_floor_usd` are the two annual minimums and the one governing these roles.
- `benchmark_month` is the volume month (YYYY-MM).
- `earliest_lead_date` is the calendar date of the earliest Lead Date timestamp as recorded. For that timestamp only, give `earliest_campaign_ids` as campaign ID strings and `score_bands` as complete Credit Score labels including descriptions.
- `roster_years` contains the integer years represented by valid Date Open/Funded entries across the roster. Give `contributor_form_date` and `test_effective_date` from the instruments themselves.
- `ecs_source_proven` and `roster_delivery_proven` are JSON booleans for the two management assertions respectively. Use true only for a substantiated assertion and false for insufficient proof.
- `citations` is the record support array described below.

**artifacts** must contain desks.csv as UTF-8 text under that bare filename. Use the header `desk,monthly_units,first_year_cash_usd,shortfall_usd,clears_pay_test`. Include exactly one row each for `leads`, `contacts` and `applications`, in any order. Give the whole monthly file count, total guaranteed first-year cash, minimum additional annual cash needed to qualify (zero if none), and true or false for qualification before any increase. Amounts must be exact to the cent, with no tolerance.

**deliverable_markdown** will render as memo.docx. Write at least 120 words of partner advice using the headings Compensation, Data provenance and Next steps. Identify Lender 1 in the pay analysis and address ECS and Experian Business by name in the evidence analysis. Explain the governing law, the desk decisions and your recommended controls.

## Record support

Each citation must have string fields `claim_key`, `file`, `locator` and `quote`. Use unique claim keys, exact opened filenames and contiguous verbatim excerpts. Supply these five keys with the indicated support.

| Key | Evidence to quote |
| --- | --- |
| `funnel` | The benchmark month entry with the leads and contacts counts in one range |
| `export` | The earliest timestamp through the campaign and complete score band |
| `roster` | The earliest dated Date Open/Funded entry, including its displayed time |
| `contributor` | The form date with its date label |
| `test` | At least five words from the effective-date clause, including the full date in its original wording |

Use `paragraph:N` for a document, `row:N` for a CSV record (header counts as the first row), `body` or `header:X` for email and `sheet:Name!A1` for a cell. For a rectangular range append a colon and the last cell address, up to 25 cells. Join cell values in row order with spaces or newlines. Preserve the CSV reader’s vertical bars. Additional citations must follow the same rules. Quote at least five words of prose or a complete structured date or timestamp.
