**MEMORANDUM**

**TO:** Supervising Litigation Partner
**FROM:** Senior Litigation & Regulatory Counsel
**CLIENT:** Meridian Capital Advisory (Outside Defense and Regulatory Compliance Counsel)
**MATTER:** L-25-01 — Post-Termination Fee Recovery, Duplicate-Invoice Suppression, and Billing-Reconciliation Audit
**DATE:** June 29, 2024

# Analysis

## I. Executive Conclusion and Evidentiary Posture (`INSUFFICIENT_EVIDENCE`)

Based on a closed-book review of the four produced exhibits—`EX_01_document.docx` (Collections Process Manual), `EX_02_workbook.xlsx` (CRM/billing export), `EX_04_record.pdf` (redacted April 16, 2020 Custom Liquidation Plan), and `EX_05_deck.pptx` (Capital One check-ordering instruction deck)—the record **does not** contain the executed termination agreement or primary payment proof required to enforce post-termination fee recovery on the merits. Under the governing four-tier evidentiary hierarchy, the controlling determination is **`INSUFFICIENT_EVIDENCE`**: dispositive primary contracts, Xero accounting ledgers, credit memos, payment receipts, bank records, and signed settlement or release documents are absent or redacted across all four exhibits, leaving both the contractual basis for post-termination fee recovery (**`UNESTABLISHED_TERMINATION_COVENANT`**) and the discharge or residual-balance status of closed accounts (**`ACCOUNT_ADJUSTMENT_UNVERIFIED`**) unresolved as a matter of proof.

## II. Contractual Basis for Termination Recovery (`UNESTABLISHED_TERMINATION_COVENANT`)

Enforcing a post-termination fee, early-termination fee (ETF), liquidated-damages provision, or fee-shifting covenant requires proof of an executed bilateral contract establishing mutual assent, definite pricing terms, and enforceable post-termination survival or remedial covenants. Under traditional contract formation doctrine (Restatement (Second) of Contracts §§ 17, 33, 356) and the Best Evidence Rule (Fed. R. Evid. 1002), a claimant seeking to prove the contents of a written fee or termination covenant must produce the original or an authenticated copy of the executed writing rather than relying on secondary internal policy descriptions.

None of the four exhibits supplies an executed client engagement agreement:

- **`EX_01_document.docx`** is strictly an internal Collections Process Manual (`paragraph:2`, `paragraph:38`). While its `REFUSES TO MAKE PAYMENT` call script instructs sales personnel to assert orally that *"we have a signed agreement, which states that our company is to provide funding services and in exchange you as the Client are to provide payment for said services"* and that non-paying clients will be *"responsible for our legal fees"* (`paragraph:155`), an internal call script is not an executed contract and establishes neither client execution nor any early-termination or liquidated-damages clause. Likewise, internal policy statements that Meridian *"reserves the right to collect fees even if minimum amount is not met"* (`paragraph:52`) and *"reserves the right to collect fees up to and including 20% above the higher number of the range"* (`paragraph:53`) are unilateral SOP reservations, not signed contractual terms. The manual's invoice-cancellation disposition (`paragraph:130`, `paragraph:185`) merely prescribes internal weekly team review when funding goals are not met; it does not codify a post-termination fee covenant.
- **`EX_02_workbook.xlsx`** contains 241 worksheet rows of CRM/billing metadata with redacted addresses, placeholder telephone numbers, zeroed SSNs/EINs, and summary balance columns (`Amount Due`, `Amount Invoiced`, `Amount Paid`, `Collected`), with no contract dates, fee rates, or termination terms.
- **`EX_04_record.pdf`** is a heavily redacted 16-page Custom Liquidation Plan dated April 16, 2020 (`page:1`) outlining credit-card activation, check-writing logistics, sign-up bonuses, and credit-utilization tips, without any executed fee agreement, signature block, or termination covenant.
- **`EX_05_deck.pptx`** contains only 13 generic slides walking a user through ordering Capital One checks (`slide:1`–`slide:13`).

Because no executed termination covenant is in evidence, Meridian cannot sustain a claim based on agreed breach valuation, accrued compensation survival, or alternative-performance withdrawal election, nor does the record supply contractual language capable of being adjudicated as an unenforceable penalty under Restatement (Second) of Contracts § 356. Counsel must designate the contractual basis as **`UNESTABLISHED_TERMINATION_COVENANT`**.

## III. Billing Reconciliation, Duplicate-Invoice Suppression, and Discharge Proof (`ACCOUNT_ADJUSTMENT_UNVERIFIED`)

A forensic audit of `EX_02_workbook.xlsx` across Excel rows 2 through 105 (`Sheet1!A2:R105`, concluding at row 105, `Business-AFBC`, the final row in the workbook marked `Collected = No`) demonstrates pervasive duplication, posting variances, and unverified status flags that preclude treating the workbook as proof of either enforceable arrears or valid discharge.

### A. Uncollected Positive-Due, Zero-Paid Accounts (Excel Rows 2–105)

Filtering `Sheet1!A2:R105` for `Collected = "No"`, `Amount Due > 0`, and `Amount Paid = 0` yields **16 qualifying rows** across five client accounts (`Entity-46EC LLC (Coll)` rows 4–7; `Entity-426E LLC (Coll)` rows 19–20; `Business-1F35` rows 70–71; `Business-A8B7` rows 92–95; and `Business-AFBC` rows 101 and 103–105):

- **Qualifying row count:** **16 rows**.
- **Gross recorded `Amount Due`:** **$36,300.84** (against gross `Amount Invoiced` of **$36,504.84**).
- **Net `Amount Invoiced` less recorded `Amount Due`:** **+$204.00** (`$36,504.84 - $36,300.84`).
- **Sum of absolute row-level balance variances (`|Invoiced - Paid - Due|`):** **$9,801.64**, driven by five discrepant rows whose offsetting signs mask severe line-item corruption when netted:
  - Row 6 (`Entity-46EC LLC (Coll)`): Invoiced `$1,618.65` vs. Due `$2,413.65` (variance `-$795.00`, `|$795.00|`).
  - Row 94 (`Business-A8B7`): Invoiced `$4,172.52` vs. Due `$359.70` (variance `+$3,812.82`, `|$3,812.82|`).
  - Row 95 (`Business-A8B7`): Invoiced `$359.70` vs. Due `$4,363.52` (variance `-$4,003.82`, `|$4,003.82|`).
  - Row 101 (`Business-AFBC`): Invoiced `$1,190.00` vs. Due `$595.00` (variance `+$595.00`, `|$595.00|`).
  - Row 104 (`Business-AFBC`): Invoiced `$1,190.00` vs. Due `$595.00` (variance `+$595.00`, `|$595.00|`).
- **`Amount Due` removed by exact A-through-R duplicate suppression:** **$11,013.55** across five exact duplicate rows—Row 7 (`Entity-46EC LLC (Coll)`, `$250.00`, duplicating Row 5), Row 20 (`Entity-426E LLC (Coll)`, `$4,152.20`, duplicating Row 19), Row 71 (`Business-1F35`, `$5,766.35`, duplicating Row 70), Row 104 (`Business-AFBC`, `$595.00`, duplicating Row 101), and Row 105 (`Business-AFBC`, `$250.00`, duplicating Row 103)—reducing recorded due across the 11 unique rows from `$36,300.84` to `$25,287.29`.

### B. Closed (`Collected = Yes`), Zero-Due, Partial-Payment Shortfalls (Excel Rows 2–105)

Within the same `Sheet1!A2:R105` range, **11 raw rows** record `Collected = "Yes"`, `Amount Due = 0`, and `0 < Amount Paid < Amount Invoiced` (`Business-E04C` row 13, shortfall `$595.00`; `Business-1F94` row 17, `$973.00`; `Business-5FCC` rows 46 and 48, each `$1,485.00`; `Business-4E95` row 59, `$1,200.00`; `Business-FB8A` rows 61 and 62, `$32.76` and `$1,092.00`; `Business-5C98` row 72, `$1,390.00`; `Business-D742` row 81, `$3,587.20`; `Business-2A36` row 85, `$250.00`; and `Business-1B0F` row 87, `$795.00`). Suppressing the single exact A-through-R duplicate (`Business-5FCC` row 48, duplicating row 46 and removing `$1,485.00` from the `$12,884.96` raw total) leaves **10 unique rows** with an aggregate deduplicated invoiced-versus-paid shortfall of **$11,399.96**. In addition, `Business-D23E` (rows 54–55) is flagged `Collected = "Yes"` despite showing positive `Amount Due` (`$250.00` and `$995.00`) and `$0` paid.

### C. Legal Effect on Discharge Proof

`EX_01_document.docx` explicitly permits rate renegotiation (`paragraph:58`, `paragraph:125`), 30% and 50% rate drops (`paragraph:158`–`paragraph:159`), Refunds/Credits under Xero Item `1002` (`paragraph:71`), and invoice cancellations (`paragraph:130`, `paragraph:185`), while directing Collections to synchronize Xero revisions into the CRM (`paragraph:107`, `paragraph:192`). Because the record omits all Xero invoices, credit memos, payment receipts, bank confirmations, CRM activity notes, and written releases, the `$11,399.96` gap on `Collected = Yes` accounts cannot establish creditor waiver, a negotiated release (accord and satisfaction), full payment allocation, or enforceable residual debt. Collecting on unverified or duplicated balances would also create material regulatory and consumer/commercial-collection exposure (including potential unfair or deceptive billing exposure under FTC Act § 5 principles and state debt-collection/UDAP analogues). Accordingly, discharge status is **`ACCOUNT_ADJUSTMENT_UNVERIFIED`** and requires full transaction-level reconciliation against primary Xero and bank records.

## IV. Hypothetical Invoice-Date Schedule, Scripted Fee Scenarios, and Liquidation Cash-Flow Deficit

Applying `EX_01_document.docx` billing mechanics to the `EX_04_record.pdf` liquidation plan dated **April 16, 2020** (`page:1`, a Thursday—matching Meridian's Thursday invoicing cycle in `EX_01_document.docx`, `paragraph:63`) establishes the following quantitative benchmarks:

- **Ordinary invoice due date:** **`2020-04-23`**, reflecting Net 7 terms (`"DUE DATE: Automatically Added (Net 7 from date of Invoice)"`, `EX_01_document.docx`, `paragraph:67`).
- **Latest payment date without manager approval (terms starting on invoice date):** **`2020-05-07`**, reflecting the three-week (21-day) cap without manager sign-off (`"Provide payment terms. Client must make minimum 25% payment today. Payment terms cannot exceed 3 weeks without manager approval."`, `EX_01_document.docx`, `paragraph:160`).
- **Funding base ceiling under upper-range reservation:** **`$48,000.00`**, derived from `EX_04_record.pdf` `page:5` (`Approval Range $20,000- $40,000`) and `EX_01_document.docx` `paragraph:53` (*"Meridian reserves the right to collect fees up to and including 20% above the higher number of the range"*): `$40,000.00 × 1.20 = $48,000.00`.
- **Scripted fee differential (reserved ceiling less page-five funding):** **`$1,346.40`**. Using the `9.9%` scripted success fee rate (`EX_01_document.docx`, `paragraph:138`), the fee at the `$48,000.00` ceiling is `$4,752.00`, whereas the fee on `EX_04_record.pdf` `page:5` `Total Funding` of `$34,400.00` is `$3,405.60` (`$4,752.00 - $3,405.60 = $1,346.40`).
- **Page-five funding net of planned uses, detailed check principals, bank fees, and scripted fee:** **`-$1,305.60`**. Starting with `Total Funding` of `$34,400.00` (`EX_04_record.pdf`, `page:5`), deducting the `$22,000.00` Truck Deposit (`page:5`, `page:6`), both detailed check principals (`$6,300.00` on `page:8` and `$3,700.00` on `page:9`, totaling `$10,000.00`), both 3% one-time bank check fees (`$189.00` on `page:8` and `$111.00` on `page:9`, totaling `$300.00`), and the `9.9%` scripted success fee on `$34,400.00` (`$3,405.60`, `EX_01_document.docx`, `paragraph:138`) yields `$34,400.00 - $22,000.00 - $6,300.00 - $3,700.00 - $189.00 - $111.00 - $3,405.60 = -$1,305.60`. This `$1,305.60` liquidity deficit underscores why funding-disbursement disputes and fee-rate renegotiations arise in practice when clients attempt to fund working capital and success fees solely from approved credit-card lines.

## V. Supported Procedural Controls for Disputed Funding Invoices and Collection Referrals

`EX_01_document.docx`, corroborated by the control failures exposed in `EX_02_workbook.xlsx`, supports **exactly four** procedural controls and refutes the remaining four candidate propositions:

1. **`RECONCILE_BEFORE_TRANSFER`** (*Supported*): `EX_01_document.docx` `paragraph:61` mandates that *"Collections invoicing uses data entered by Funding. Any discrepancies need to be reviewed prior to moving a file from Funding to Invoicing"* (see also `paragraph:32`).
2. **`SYNCHRONIZE_REVISED_BILLING`** (*Supported*): `EX_01_document.docx` `paragraph:107` mandates that *"if an invoice's amount on Xero is updated, the Collections personnel must update the CRM"* (see also `paragraph:58`, `paragraph:125`, `paragraph:192`), directly addressing the unsynchronized `Amount Invoiced` / `Amount Due` posting variances observed in `EX_02_workbook.xlsx`.
3. **`REFER_FUNDING_DISPUTES`** (*Supported*): `EX_01_document.docx` `paragraph:174` requires that *"Any matters that may occur based on the Funding Amount or the Funding Process must be returned to the assigned Sales Rep to answer and follow-up"* (see also `paragraph:122`).
4. **`REQUIRE_CANCELLATION_REVIEW`** (*Supported*): `EX_01_document.docx` `paragraph:130` and `paragraph:185` require that when proposing `Completed- Invoice Cancelled`, *"The assigned Sales Rep takes this proposal to weekly meeting for team approval."*

Conversely, the record **refutes** the other four candidate rules:
- `ENFORCE_FUNDING_FLOOR` is refuted by `paragraph:52` (*"Meridian reserves the right to collect fees even if minimum amount is not met"*).
- `REQUIRE_EXHAUSTED_FOLLOWUP` is refuted by `paragraph:129` and `paragraph:184`, which direct that when a *"customer is refusing to pay, send directly to external collections"* (via the Collections Manager/Financial Controller and team meeting), in contrast to `No Contact- Move Forward` (`paragraph:127`, `paragraph:165`), where repeated attempts precede follow-up escalation.
- `COLLECT_RESIDUAL_AUTOMATICALLY` is contradicted by authorized rate drops, credit memos, and cancellations (`paragraph:71`, `paragraph:125`, `paragraph:158`–`paragraph:159`, `paragraph:185`) and by the duplicate/corrupted balances in `EX_02_workbook.xlsx`.
- `TREAT_CLOSURE_AS_SATISFACTION` is contradicted by `EX_01_document.docx` `paragraph:182`–`paragraph:185` (where `Complete` encompasses external collections and cancelled invoices in addition to full payment) and by `EX_02_workbook.xlsx` rows marked `Collected = Yes` despite unpaid balances or partial-payment shortfalls.

## VI. Litigation and Compliance Recommendations

Before Meridian initiates or defends any post-termination fee enforcement action or external collection referral, outside counsel recommends: (1) placing an immediate moratorium on external collection referrals derived from `EX_02_workbook.xlsx` until exact duplicates (`$11,013.55` in `Collected = No` accounts and `$1,485.00` in `Collected = Yes` shortfalls within rows 2–105) and row-level posting errors (`$9,801.64` absolute variance) are purged; (2) retrieving executed client engagement agreements, signed fee schedules, and any termination or liquidated-damages riders for every disputed account; (3) obtaining primary Xero invoice histories, Item `1002` credit memos, merchant-processor receipts, and CRM activity notes to reconcile the `$11,399.96` deduplicated closed-account shortfall and the `$25,287.29` deduplicated unpaid balance; and (4) enforcing pre-invoicing reconciliation (`paragraph:61`), bilateral Xero/CRM synchronization (`paragraph:107`, `paragraph:192`), Sales-Rep dispute routing (`paragraph:174`), and weekly team approval for cancellations (`paragraph:185`).

# Schedule

| Field | Record conclusion |
|---|---|
| contractual_basis_for_termination_recovery | UNESTABLISHED_TERMINATION_COVENANT |
| collection_status_and_discharge_proof | ACCOUNT_ADJUSTMENT_UNVERIFIED |
