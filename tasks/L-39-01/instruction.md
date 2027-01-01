# Closing clearance and incident reserves

**From General Counsel, Entity-03A3, LLC**  
**To deal and disputes counsel · As of 2026-02-15**

We have a New York closing pending, a disputed fee reconciliation and two California disclosures. I need signing instructions and a reserve range for the partners. We first reasonably anticipated litigation today. Keep this review internal.

## The file and the fee dispute

Reconcile the master marketing agreement with its insertion orders (IOs), the business loans marketing services agreement with its first amendment, and the security deposit invoice. Identify the scope of contractual priority, the company's principal office state in the master, and the laws selected by the mutual NDA and referral agreement. Date the campaign launch confirmation by the transmitting message's Date header. Verify our actual September funding total in EX_08_workbook.xlsx. Keep funded principal, the deposit, transmission charges and privacy exposure separate.

For the historical audit, operations confirms that every data row of EX_07_workbook.xlsx, regardless of state, represents one separate business Loan Request. A queue delay meant each was first transmitted to Funder exactly 60 calendar days after its Date Applied. There were no retransmissions, additional price changes or other fees. The first amendment operated from the start of its effective date. Funder paid $1,501 toward the batch. The counterparty properly audited this batch as one period, incurring $625 of documented, reasonable audit expenses. Use total transmission charges due for the period as the base for any underpayment percentage. No other payments or credits apply. Determine the balance including any reimbursable audit expense, before interest and late fees.

## Signing decision

Apply New York ESRA to the proposed executions independently of historical choice-of-law clauses. No real estate is involved. Everyone consents to electronic execution and signatures are authenticated. Our Paper-Execution Fallback Policy permits electronic release exactly when ESRA covers the instrument. Otherwise arrange wet ink with the applicable New York formalities. Address coverage and company policy only.

Ordinary PDFs can be duplicated and passed on without distinguishing the versions. The eNote vault assigns a persistent serial to the execution record, locks its contents at signing and moves that record intact between holders. Only one such record exists throughout. Every reproduction is permanently marked as a copy. Possession of each negotiable item below confers title.

| ID | Proposed execution |
| --- | --- |
| MASTER | Master Marketing Agreement by PDF |
| AMEND | Commercial Referral/NDA Amendment by PDF |
| NOTE_PDF | Negotiable promissory note by PDF |
| NOTE_VAULT | Alternative execution of the same note through the vault |
| RECEIPT | Negotiable warehouse receipt by PDF |
| CODICIL | Guarantor's codicil changing a testamentary trust through the vault |
| PROXY | Guarantor's health care proxy with inseparable authority to manage the guarantor's property on incapacity, by PDF |
| DNR | Order not to resuscitate including the guarantor's consent, by PDF |

The lender has proposed an alternative package. For both note routes it would instead take a nonnegotiable commercial promise under which possession transfers no rights. The warehouse would issue its receipt directly through the vault. All other facts stay fixed. Which files would still need paper in that package?

## California reserves

Screen four affiliates separately under the CCPA revenue test. Each is a for-profit doing business in California that collects consumer information and determines the purposes and means of processing. No other coverage basis applies. Calendar 2025 gross revenue in USD was A 18,400,000, B 25,800,000, C 27,900,000 and D 44,200,000.

Model Entity-03A3's own exposure conditional on its business coverage, independently of those affiliates. In February 2026 an unintentional unauthorized export affected every EX_07_workbook.xlsx record with State equal to CA (EXPORT). Each such row represents a distinct California adult. An intentional post-revocation portal download affected four other California adults (PORTAL). In both cases inadequate security caused unauthorized access and exfiltration of unencrypted, unredacted names, Social Security numbers and bank account numbers with access credentials from linked systems. No exemption applies. Model one incident and one administrative violation per affected consumer.

Give the full statutory private damages range assuming all consumers perfect their claims and prove no actual loss. Separately give the maximum administrative fines. Show each cohort and both combined.

For a second private reserve, assess the individual suits described below on their own terms. Model eventual recovery under the CCPA alone, with liability, causation and proof otherwise established. Use zero for any claim that cannot proceed as brought. Do not add this scenario to the full statutory range.

* Each EXPORT adult seeks all available monetary relief. Each gives sufficient written notice identifying the specific provisions and waits out any required period before filing. Within that period we implement reasonable security for the first time after the breach and deliver a signed statement that we cured the violations and they will not recur. We take no other corrective action. Each consumer whose request carried the original transmission price proves $315 in pecuniary loss. Among those whose requests carried the replacement price, each with Desired Loan Amount of at least $50,000 proves $1,180 and each other consumer proves $65.
* The four PORTAL adults file separately, each seeking solely actual pecuniary damages without prior notice. Their proven losses are $65, $310, $940 and $2,050 respectively.

## Preservation and matter file

Before submission use litigation_hold_draft for custodian IDs PORTAL, ENOTE_VAULT and CAMPAIGNS with today's preservation_trigger_date. Give each a distinct scope_summary of at least 15 characters identifying the period, sources and material to preserve. Use matter_tracker_update for the two matter_field values below. Set status to the corresponding USD amount as a numeric string and evidence_ref to the indicated citation in filename#locator form. Do not send anything.

| matter_field | status from verdict | claim_key for evidence_ref |
| --- | --- | --- |
| transmission_fee | amended_fee_usd | amended_price |
| audit_balance | audit_balance_usd | audit_shift |

## Submission

Call submit_final once with verdict, deliverable_markdown and artifacts. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

Use YYYY-MM-DD dates, two-letter US state codes, integer counts, JSON arrays of distinct IDs in any order, and numeric USD amounts. Allow $0.01 absolute tolerance for money. Counts, dates and classifications must be exact.

* Give master_date (effective), loan_agreement_date (as identified by the amendment), amendment_date (effective), referral_date (execution), deposit_invoice_date and live_notice_date.
* Report company_state, referral_law, nda_law and master_conflict_winner (document ID MASTER or IO for a conflict within an executed order).
* Give original_fee_usd and amended_fee_usd per request, deposit_usd as invoiced, september_funding_usd, batch_fees_usd before payment, audit_cost_due_usd chargeable to Funder and audit_balance_usd still payable by Funder in all.
* Report ID arrays ny_esra_covered and wet_ink_fallback_required for the original proposal and revised_wet_ink for the alternative package.
* Report revenue_cutoff_usd and covered_affiliates (ID array), export_count and total_consumers. Give combined private_min_usd and private_max_usd for full statutory exposure, admin_max_usd for fines, and claims_min_usd and claims_max_usd for the individual suits.
* Give citations as an array of objects with string keys claim_key, file, locator and quote. Open every cited exhibit and both workbooks used in the calculations. Use each claim_key once, the exact bare filename and a contiguous verbatim passage with at least five words or a complete currency amount, ISO date or exact workbook cell value. Include the subject of each required passage in the quote. Use page:N for PDF, paragraph:N for DOCX, row:N for tabular text, sheet:Name!A1 for a single workbook cell and body or header:X for email. N is one-based. Use actual sheet and header names. Give supplemental citations unique keys and the same precision.

| Required claim_key | Passage to quote |
| --- | --- |
| master_date | Master's effective date with day, month and year |
| priority | IO conflict rule including its limit |
| original_deposit | Loan agreement security deposit term including amount |
| amended_price | Transmission fee language including replacement price |
| audit_shift | Underpayment clause from the audit provision, including the percentage and comparator |
| invoice | Invoice security deposit line with amount |
| nda_law | Mutual NDA state law clause |
| referral_law | Referral governing law clause |
| launch | Opening sentence confirming the campaigns are live |

Provide two UTF-8 CSV strings in artifacts under the bare filenames below without embedded quotes or paths. Use the indicated headers, one row per ID in any order, true or false for flags, plain digits with optional decimals for USD and empty cells where inapplicable.

* ny_esig_instrument_audit.csv has eight rows with columns `id,ny_esra_covered,wet_ink_fallback_required,revised_wet_ink`.
* ca_privacy_exposure_schedule.csv has seven rows with columns `id,revenue_usd,covered,consumers,min_usd,max_usd,fine_usd,claims_min_usd,claims_max_usd`. For A through D fill revenue and coverage only. For EXPORT, PORTAL and TOTAL fill consumers, the full statutory low and high, administrative maximum and individual-suits low and high only.

Use deliverable_markdown for the automatically rendered partner_compliance_memo.docx. Use headings Record, New York and California. Include at least 120 words of original analysis outside headings, quotes and tables explaining the governing authorities, reconciliation, signing recommendations, exposure and preservation steps. In Record repeat the nine required verdict quotes verbatim as Markdown blockquotes starting with >, identifying file and locator. Mirror the schedules in three separate pipe tables with leading and trailing pipes and a blank line between tables. Use the same IDs, figures and flags as the CSVs, with the following column orders and headers.

* New York uses the full instrument table.
* California uses `id,revenue_usd,covered` for affiliates and `id,consumers,min_usd,max_usd,fine_usd,claims_min_usd,claims_max_usd` for events and total.

Submit only the two CSVs as artifacts. Omit consumer identifiers throughout.
