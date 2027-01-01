# Nebraska settlement filings

**From the consumer disputes partner · February 23, 2026**

We're advising clients on separate Nebraska county court filings today. Which clients can pursue their entire unpaid balance in small claims? Recommend a forum for each and quantify any shortfall in small claims. Please total the original proposals at the high end and tell me how much principal remains unpaid. Identify any bank reversals we should investigate and give me their combined value. Assume proper venue and direct ownership. Each client seeks full payment and no other relief.

In January 2026 the provider signed an independent written settlement with each client for whom the file documents a funding proposal. Each settlement promises a refund of 12.5% of the upper end of the original proposed funding range, subject to that client's prior bank reversals. All balances matured February 2, 2026. The bank confirms one $1,500 reversal for each distinct opportunity represented in the CRM exports. There have been no other payments. For each settlement, the parties used the complete Party ID from the client history heading as the client identifier. Full Party IDs are stable across systems.

## Submission

Review the exhibits in the matter workspace. Use only record IDs for people and businesses and omit contact details. Submit once through `submit_final`. The schema below controls even if the generic tool descriptions or `check_submission` suggest a different format.

Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

| Verdict key | Value |
| --- | --- |
| `jurisdictional_maximum` | Applicable small claims maximum per action, as a number |
| `aggregate_proposal_high` | Combined upper ends of the original proposed funding ranges for all documented claimants, as a number |
| `total_net_principal` | Total unpaid principal across all claimants before any forum restriction, as a number |
| `aggregate_unmatched_reversals` | Total value of the reversals for the unmatched opportunities, as a positive number or zero |
| `eligible_party_ids` | Array of Party IDs whose entire demands fit in small claims |
| `unmatched_opportunity_ids` | Array of Opportunity IDs whose reversals cannot be attributed to a documented claimant |
| `citations` | Array of record pinpoints as described below |

Use exact IDs once per array, in any order. Report all money in USD, accurate to the cent with no tolerance for a one-cent difference. Equivalent decimal precision is fine.

In `artifacts`, use the bare filename `filings.csv` as the key and UTF-8 CSV text as the value with one row per documented claimant, no totals and at most 80 data rows. Use the following columns.

```csv
party_id,agreement_date,proposal_high,gross_refund,reversal_credit,net_demand,full_recovery_eligible,jurisdictional_shortfall
```

Use the original service agreement signing date in YYYY-MM-DD format. Report the high end of the original proposal, the refund before credits, the credit as a positive amount, the full unpaid demand, `true` or `false` for full-demand eligibility, and the dollars of that demand beyond the court's authority. Use plain numbers and enter zero for an absent credit or shortfall.

In `deliverable_markdown`, write a partner memo of at least 120 words. Under **Filing Recommendations**, give the governing authority and advice by client. Under **Reconciliation Exceptions**, explain the credit reconciliation and follow-up. Start the first section with `Small claims maximum — <amount>` and the second with `Net principal — <amount>` for all claimants combined. Replace each placeholder with the USD amount in digits or words. The system renders the memo to DOCX.

## Record pinpoints

Open each exhibit before citing it. Each citation is an object with four string fields, `claim_key`, `file` (exact filename), `locator` and `quote` (a contiguous verbatim excerpt). Use distinct claim keys. Substitute the actual identifiers or filename, including prefixes and extension, for the placeholders.

- Use `proposal_<party_id>` for each claimant. Quote the passage containing the word proposal and both endpoints of the original range.
- Use `opportunity_<opportunity_id>` once per distinct opportunity. Quote the fields from Party ID through Opportunity ID, including the intervening Lead ID. Use each CRM export for at least one of these citations.
- For each spreadsheet without opportunity IDs, use `columns_<filename>` and quote the full set of column headings in order.

Use `paragraph:N` for DOCX and `row:N` for CSV, with the one-based numbers shown by the tools. Keep the displayed CSV field separators (` | `). For Excel use `sheet:Name!A1` for a cell or `sheet:Name!<start>:<end>` for a range, substituting the actual sheet and addresses. Join adjacent cell texts in reading order with spaces or newlines, without added punctuation. Keep ranges within the data and at most 25 cells. Any additional citation must also be grounded and contain at least five words or an exact date or dollar figure.
