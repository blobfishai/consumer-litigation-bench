# Canceled client-support training orders

We represent the training provider. Customers are demanding refunds and may file separate small claims in Maine District Court on February 20, 2026. As of that date, which customers could pursue their full demands there without giving up any recovery? Advise me on the monetary limit and our evidence for the provider’s statement that its recorded sessions demonstrated how to handle a hesitant caller. Leave the merits of cancellation and entitlement to interest for later.

The client confirms that each media audit represents one session. All sessions recorded on the same Maine calendar date belong to one order, and each order belongs to a different customer. Identify customers only by that local date. Each paid $4.00 per recorded second, including fractions, and a single $500 design fee per order. Each seeks the entire paid invoice plus contractual simple interest on that invoice at 6% per year from February 20, 2024 inclusive through February 20, 2026 exclusive, on an actual/365 basis. Round the invoice and then the interest to cents, half up, with no other rounding.

Open every exhibit with `documents_read`. Use the 16-character `sha256` shown by `documents_list` as the source ID throughout, including for recordings. Use the listed filename (`item_id`) for tool calls and citation files. Keep personal and portal details out of the work product.

Identify the written exercises that expressly pose caller hesitation and the recordings for which the available evidence actually substantiates a demonstration. Queue each recording that still needs native collection to resolve that question. Before submission, use `production_set_tag` only for those records, with the audit filename as `item_id`, `responsiveness` set to `RESPONSIVE`, `bates_group` set to `native_review` and `objection_codes` set to `[]`.

## Submission

Use `submit_final` once. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

For the client call, give me these figures as JSON numbers. Keep fractional seconds intact and report dollar amounts to the exact cent.

- `billable_seconds` is the total recorded time across all orders.
- `aggregate_demand_usd` is the combined full demand across all customers, regardless of forum.
- `limit_usd` is the applicable small claims limit in dollars.
- `collection_count` is the whole number of distinct recordings requiring native collection.

Report the following sets as unordered arrays of unique strings. Use YYYY-MM-DD for dates and `[]` for empty sets.

- `eligible_order_dates` lists the order dates eligible for the full demand.
- `hesitation_scenario_doc_ids` lists the source IDs of the documents containing the written hesitation exercises.
- `substantiated_recording_ids` lists the source IDs of the substantiated recordings.

Include `citations` as an array of objects with string fields `claim_key`, `file`, `locator` and `quote`. Use a distinct key for every citation, the exact opened filename and a continuous verbatim excerpt of at least five words from that locator. Use `line:N` for text and `paragraph:N` for Word, with the positive integer N returned by the reader.

For each recording, use `media_<id>` and include both its duration in seconds and complete timestamp in one excerpt from a single audit line. For each written scenario document identified, use `hesitation_<id>` and quote the passage that names the exercise and describes the caller’s hesitation. Replace `<id>` with the source ID. Put legal citations in the memorandum.

In `artifacts`, provide just orders.csv as UTF-8 text under that bare filename. Use one row per order, no totals and at most 80 data rows. Include this header.

```csv
local_date,source_ids,duration_seconds,invoice_usd,interest_usd,demand_usd,jurisdictional_amount_usd
```

Use the Maine order date in YYYY-MM-DD format. List each session’s source ID once, separating multiple IDs with a pipe (`|`) in any order. Report the total duration, paid invoice, demanded interest, full demand and amount counting toward the forum limit for each customer. Use exact recorded seconds and exact USD amounts to the cent. Equivalent decimal representations are fine.

In `deliverable_markdown`, write a cited partner memorandum of at least 120 words. For quick reference, use the headings `# Forum Assessment — <limit in USD>` and `# Training Evidence — <written scenario document IDs or none>`, replacing each placeholder with the value alone. Explain the governing authority, how the order amounts affect forum availability, what the evidence supports and which material to collect first. Cite the exhibits by filename or ID. The system renders partner.docx automatically.
