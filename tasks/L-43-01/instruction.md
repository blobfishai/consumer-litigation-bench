# Lending projections | Defense partner assignment

As of February 27, 2026, we represent the officers in a Delaware Court of Chancery fiduciary action over lending projections. Plaintiff seeks to compel every copy of the narrative assumptions stating the historical conversion rate from leads to funded clients for the line of credit. The Court authorized us to answer this routine discovery motion by letter. We also need a separate written opposition to plaintiff’s motion to expedite, which will proceed without an opening brief. Ordinary length limits apply to each filing.

Finance attached its existing plans to a confidential request for legal advice from company counsel. The covering request itself is outside the exhibit set. Decide what to produce and tell me what we can fairly say about officer knowledge. Assess how the reported results and forecast compare with the budget and what the scheduled budget discussion establishes.

Reserve space in the body of each filing for the same quotation block. It includes each distinct historical clause and each distinct calculation sentence from the schedule once, ignoring whitespace differences. Count whitespace-separated words, including standalone symbols. Nothing else has been drafted.

## Production review

Open each exhibit with the appropriate read tool. Use `production_set_tag` on every responsive copy and only those copies. Use its full filename as `item_id`, `LOC01` as `bates_group`, and set `responsiveness` to `RESPONSIVE` for release or `RESPONSIVE_PRIVILEGED` for withholding. Put applicable objections in `objection_codes` (`ACP` for attorney-client privilege, `WP` for work product, empty array if none). For each exhibit withheld, and only those exhibits, use `privilege_log_upsert` with that `item_id`, `disposition` of `WITHHOLD`, `privilege_basis` and a short `rationale`. Make the production decisions consistent with your privilege findings. Do not send anything.

## Return package

Call `submit_final` once. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

Use exact JSON numbers for percentages in percentage points (without a percent sign) and whole numbers for counts, minutes and words. No rounding tolerance. For any nullable field, report the true underlying value, or null if indeterminate from the record.

| Verdict keys | Meaning |
| --- | --- |
| `clause_count` | Number of distinct historical clauses across the responsive copies, excluding calculation sentences |
| `historical_pct`, `terminal_pct` | Reported overall historical rate and endpoint of the staged monthly forecast for that product |
| `budget_pct`, `same_measure_supported` | Original base case qualified-lead to invoiced-lead conversion rate and a boolean indicating whether the record supports treating it as the same measure as the narrative rate |
| `review_lead`, `review_minutes`, `lead_attended` | Budget Review lead’s exact party token, minutes allocated to that topic, and whether the lead actually attended (boolean or null) |
| `officer_review_proven` | Boolean indicating whether the exhibits prove any defendant personally reviewed the projections |
| `request_privileged`, `attachments_privileged` | Booleans indicating whether attorney-client privilege protects the covering request and whether it protects any responsive attachment, respectively |
| `discovery_limit`, `discovery_remaining`, `expedition_limit`, `expedition_remaining` | Each filing's word ceiling and allowance left after the quotation block |
| `citations` | Record support as specified below |

In `artifacts`, use the bare filename assumptions.json without a path or embedded quotes. Its value must be UTF-8 text encoding a JSON array of up to 80 objects, one per responsive copy in any order. Preserve wording, case, punctuation and symbols. Whitespace may vary.

| Schedule key | Value |
| --- | --- |
| `doc_id` | Full filename |
| `historical_clause` | Verbatim opening historical conversion statement from its first word through the percentage sign, including any introductory article or modifier |
| `calculation_sentence` | Full verbatim sentence expressly defining how that rate is calculated, or null if absent |
| `january_pct` | January rate in that copy alone, in percentage points or null if the copy gives no figure |

For `citations` use an array of objects with four strings, `claim_key`, `file` (exact opened filename), `locator` and `quote`. Include `history` for a historical clause with its rate, `method` for the calculation wording including both quantities, `forecast` for the final increment and endpoint, `budget` for the comparator label and stored decimal together, and `agenda` for the Budget Review minutes, topic and lead together. Ground the comparison in the method and budget, attendance in the agenda, and the officer review assessment in the agenda and forecast. All citations, including supplemental ones, need distinct claim keys and the same grounding.

Use `paragraph:N` for a document or `sheet:Name!A1` for a workbook cell. A same-row range may use `sheet:Name!A1:C1` (up to 25 cells). Quote one contiguous verbatim excerpt of at least five alphanumeric tokens per citation (hyphens separate tokens). Join successive cells with whitespace, skipping blanks. Keep punctuation intact.

In `deliverable_markdown`, give me a partner memo of at least 120 words for automatic rendering to **partner.docx**. Use the headings **Discovery** and **Expedition**. Put each filing's word ceiling immediately after its heading, on the same line or first on the next line. Digits and spelled-out numbers are fine. Give the remaining allowances, explain your production and privilege decisions, and address the limits of the evidence and the argument for each filing. Cite the governing authority and use the verdict pinpoints to support the analysis. Do not attach a separate Word file.
