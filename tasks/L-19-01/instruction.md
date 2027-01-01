# L-19-01 | Settlement conference and account access

**From the consumer litigation partner**  
California · As of 2026-02-15

A representative is asking to discuss our lead client's account today. Can we rely on the release in the file? Our lead matter concerns a revised estimate for unsecured cards. Assess whether the record supports timely electronic assent to the revised terms under California law. Reconcile the signing histories and tell me how far the evidence goes on personal attribution and actual funding. Identify what you would verify before we act.

We are also negotiating security for a portfolio settlement. The consultant would refund a consulting fee on total funding approved, using the rate in the business-loan-only addendum throughout the portfolio. For this proposal, treat each file offering a funding estimate as a separate claimant, including each addendum. Model the low and high endpoints of each overall offer as alternative approvals. Exclude product breakdowns, intake requests, other charges, interest and costs.

Two prospective guarantors each offer to cover the entire refund. One is a private party providing the guaranty without charge. The other is a commercial surety charging for that service. Assume a complete default. Each claimant is a natural person who owns the claim from inception, has no other filings and would sue alone for money against the chosen guarantor as the sole defendant. Only the amount demanded is at issue for jurisdiction.

For each proposal, what could we demand in California small claims court in actions filed as of the review date? Identify the controlling law for each claimant and defendant pairing. Recommend the backing that best preserves recovery in that forum and explain the consequences of seeking less than the full refund. If every approval reaches its high endpoint, quantify each portfolio shortfall. Tell me which clients' filing options turn on the choice of guarantor and where we should file to preserve full recovery.

## Confidential handling

Use roles for all people and organizations, including in tool inputs. Refer to exhibits by exact filename with any prefix and extension. Leave out names, initials, aliases, signature blocks, identifying fragments, contact and network details, transaction identifiers and redaction placeholders. Spell out terms in the memo, including code titles. Keep record quotations in the citations array and limit them to the relevant labels, terms, dates, times and figures.

## Submission

Open each cited exhibit with documents_read. Submit once with submit_final. The system saves `verdict` as verdict.json and renders `deliverable_markdown` as partner.docx. Put only exposure.csv in `artifacts`, using that bare filename without embedded quotes or a directory.

### Verdict

Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

Use JSON numbers for dollar amounts and the rate, subject to the null instruction below. Report USD to the cent and the rate as a decimal fraction of one. Equivalent decimal precision is fine. All values must be exact.

| Keys | Required values |
| --- | --- |
| `addendum_file`, `audit_file`, `release_file` | Filenames for the lead terms, best matching signing history and release |
| `issue_date`, `valid_until`, `audit_report_date`, `release_expiry_date` | Lead issue date, last valid date, matching report date and release expiration in YYYY-MM-DD |
| `signed_at` | Lead server signing event as YYYY-MM-DDTHH:MM:SS on the displayed clock, 24-hour time without a time zone |
| `timely_assent_supported`, `signer_identity_established`, `access_authorized` | JSON booleans for evidence of acceptance in time, proof of who personally signed, and permission under this release to disclose today, respectively |
| `actual_funding_usd` | For the amount disbursed on the lead file, report the true underlying value, or null if indeterminate from the record |
| `rate_file`, `refund_rate` | Filename and consulting rate used in the settlement |
| `no_fee_ceiling_usd`, `fee_charged_ceiling_usd` | Maximum legal demand per action for each proposal independent of any particular refund |
| `all_high_no_fee_excess_usd`, `all_high_fee_charged_excess_usd` | Total refunds outside the maximum small claims demands under each proposal at high endpoints only |
| `backing_sensitive_files` | Estimate files whose full high-end refund fits in small claims under exactly one proposal |
| `all_high_civil_files` | Filing list from your Recovery section. Include all estimates whose full high-end refunds exceed small claims jurisdiction under both proposals |
| `citations` | Array of record pinpoints as specified below |

Both file lists are unordered arrays of distinct, exact filenames. Use an empty array if none qualify.

### Record support

Give each required `claim_key` once. Each citation has four string fields, `claim_key`, `file`, `locator` and `quote`. Use an opened filename and one locator from documents_read, `page:N` for a PDF or `line:N` for plain text. N is a positive one-based integer. Copy a contiguous verbatim passage, preserving intervening text. Line breaks may become spaces. Include a date, a dollar figure or at least five words. Additional citations must have distinct keys and meet the same requirements.

| Required claim key | Evidence |
| --- | --- |
| `offer` | Both lead offer dates in one passage |
| `report` | Heading and date of the matching report |
| `expiry` | Release expiration label and date |
| `rate` | Consulting fee label, percentage and full approval base |
| `history:<filename>` | For every standalone signing history, the signature date, time including meridiem and time source. End at the time source before any network details |
| `range:<filename>` | Both dollar endpoints together for each modeled estimate |

Substitute the full filename without angle brackets. The rate and range citations support the portfolio figures and filing advice. Give legal authorities in the memo.

### Exposure schedule

Supply UTF-8 CSV text with this header.

```csv
scenario,approval_usd,refund_usd,no_fee_demand_usd,no_fee_excess_usd,fee_charged_demand_usd,fee_charged_excess_usd
```

Use one row per estimate per endpoint in any order, no totals and at most 80 rows. The unique scenario is the full filename immediately followed by `@low` or `@high`. For each proposal give the maximum small claims demand for that refund and the refund balance outside that demand. Use plain numeric dollars, exact to cents.

### Partner memo

Write at least 120 words total in `deliverable_markdown`. Use three headings.

- **Execution** should identify the matching audit by filename and explain your assessment.
- **Authority** should identify the release by filename and advise on disclosure.
- **Recovery** should recommend a guarantor, give the statutory basis for each limit and address full recovery at the high endpoints. Identify by filename the claims requiring a different forum under both proposals. Record that same filing list in `all_high_civil_files`.

Include this Markdown table in Recovery. Keep the two row labels and outer pipes. Replace each placeholder with the applicable per-action ceiling in digits or words.

```markdown
| Backing | Ceiling (USD) |
| --- | --- |
| No fee | <amount> |
| Fee charged | <amount> |
```
