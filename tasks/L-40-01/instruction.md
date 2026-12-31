# Affiliate expansion decision | Entity-03A3

From the General Counsel and VP of Partner Operations to counsel | February 20, 2026

Can we approve Finance's referral fee reserve, staff the Colorado desk and authorize electronic signing in the New York hub? Price the proposed lead guarantee and tell us how much cash we would need if the launch coincides with a systems migration. Apply the law as of February 20, 2026. We reasonably anticipate a referral fee dispute as of today. This is an internal review. Draft the holds and send nothing.

## Submission

Use submit_final once with verdict, deliverable_markdown and artifacts. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

Return each requested finding in verdict unless specified as a schedule column or world action. Use JSON numbers and plain numeric CSV entries, USD within 0.01, fractional ratios within 0.0001, exact integer counts, YYYY-MM-DD dates and unordered arrays of unique strings for sets. Keep full precision until reporting. Use the three bare filenames below as artifact keys without paths or embedded quotes. Supply UTF-8 CSV text, one header, any row order, no totals. The system creates verdict.json and the Word memo.

## Reconciliation and reserve

Reconcile the lender book separately from the monthly model. Explain discrepancies, including the implications of the two CRM guides, the product descriptions and the referral script for crediting collections. Compare both Marketing Services Agreement (MSA) forms.

* Give portfolio volume_usd, units, compensation_usd, comp_per_unit_usd and comp_volume_ratio (compensation relative to funded volume).
* Give full-period prime_leads, subprime_leads, collected_usd, commission_20_usd and commission_27_usd under the modeled collection tiers. Give circular_cells, the number of formulas directly referencing themselves in the dated monthly columns across the worksheet.
* Give history_collection_word (literal filter word in the history guide's Collected step), history_step_label (client group quoted in that step's selection sentence) and cohort_collected (array of exact Collected dispositions).
* Give msa_fee_ratio for qualifying referrals relative to loan service fees. Give msa_report_due and msa_payment_due for fees assumed accrued in the last ledger month under the forms' monthly deadlines. For msa_payable_usd, the amount actually owed for the ledger period, report the true underlying value, or null if indeterminate from the record. Keep the following simulations separate from that finding.

### Settlement sensitivity

Finance proposes reserving the entire lower commission scenario. Test that position assuming the MSA form defining Dead Lead was signed and in force before the ledger opened. A valid no-cause termination notice was deposited with a commercial overnight carrier on Friday, January 28, 2022, for the earliest permissible exit. The discloser elects return of its confidential material. Give exit_due (effective termination) and return_due (outer contractual deadline for ordinary material outside retention exceptions). For all contract dates exclude the triggering day, use Monday through Friday for business days, ignore holidays and make no weekend adjustments to calendar deadlines.

For this sensitivity only, each month's gross collections represent a distinct pool of linked customers first forwarded by the MSA marketer. A rival is a different marketing channel forwarding the same customers. Unless specified otherwise, each customer has one funded transaction, any rival submission precedes funding and the pool consists of loan service fees received in full at month-end. All marketing services and fundings occurred by March 28, 2022. Assume no other referrals, status changes, offers, permissions or exceptions. A rival takes over the application whenever entitled under the applicable attribution provision. Apply the specific status provisions to customers in those statuses. Dates without years are in the cash month's year.

| Cash month | History NewValue | Cohort disposition | Verified transaction facts |
|---|---|---|---|
| 2021-10 | PAID-DEAD/NURTURE | PAID NURTURE | Forwarded Oct 1, soft pull authorized Oct 4, rival Oct 21. Gross includes $3,831 bona fide interest. |
| 2021-11 | AWAITING PAYMENT | PAID | Forwarded Nov 2, rival Nov 19. No soft pull authorized. |
| 2021-12 | PAID | PAID-DEAD/NURTURE | Forwarded Dec 1, soft pull authorized Dec 2, marked Not Qualified Dec 3, rival Dec 6, then funded. |
| 2022-01 | PAID NURTURE | AWAITING PAYMENT | Forwarded and soft pull authorized Dec 28, 2021. Proposal sent Dec 29, 2021, still unsigned when rival submitted Jan 17. |
| 2022-02 | PAID | PAID | $42,000 was final payment on original referrals Feb 1. No re-engagement until rival applications Feb 21 for new financing generating the rest of this pool. |
| 2022-03 | PAID-DEAD/NURTURE | PAID-DEAD/NURTURE | Forwarded Mar 2, rival Mar 8, funded Mar 9. No soft pull authorized. |
| 2022-04 | AD-ADDITIONAL DOCS | PAID NURTURE | Original referrals funded Mar 22. Gross includes $12,062 bona fide interest. |
| 2022-05 | PAID | OF-FUNDING COMPLETE | Original referrals funded Mar 28. No rival. |

Give stress_total_usd, the fee owed to the MSA marketer across these pools. Separately give history_only_usd and cohort_only_usd, gross receipts captured exclusively by each guide's Collected screen. Run the screens on the two raw fields as printed, treating punctuation as word boundaries. For fee entitlement use verified transaction facts independently of these unverified CRM tags.

### Pricing decision

Procurement offers a monthly guarantee. For each month the partner gets the better of the modeled 27% commission and a flat bid for all leads. Use the higher-priced of the two paired bids in the proposal area of the monthly book, with the prime quote on the higher-tier revenue-per-lead line and the subprime quote on the subprime lead line. No cross-month credits. The 27% scenario is already funded. Only incremental cost draws on the staffing allowance.

partner_reconciliation_schedule.csv

`key,volume_usd,units,compensation_usd,comp_per_unit_usd,comp_volume_ratio,unit_check,volume_check,prime_leads,subprime_leads,collected_usd,commission_20_usd,commission_27_usd,stress_fee_usd,bid_premium_usd`

Use one row per lender (exact name) and one per dated month (YYYY-MM), at most 20 rows. Leave inapplicable fields blank. For lenders give corrected metrics and classify each original formula for compensation per unit (unit_check) and compensation relative to volume (volume_check). Use MATCH for intended inputs, MISMATCH for a numeric result from wrong inputs and ERROR for any Excel error, which takes priority. For months include the settlement sensitivity fee and incremental guarantee cost, including zeros.

## Colorado desk

Five adult employees start today in Colorado on fixed, guaranteed salaries. Each satisfies executive or administrative duties and all conditions other than pay level. No local wage ordinance, credits, other compensation or alternative exemption applies. The regular plan calls for 40 hours of work per person each week. Determine state overtime exemption at proposed pay and the minimum annual raises for all to qualify.

| role | Position | Annual base USD | Migration week hours |
|---|---|---:|---:|
| JC | Junior Affiliate Coordinator | 44200 | 48 |
| RS | Partner Reporting Specialist | 55600 | 80 |
| AM | Affiliate Account Manager | 57100 | 62 |
| SL | Senior Partner Operations Lead | 64000 | 84 |
| DP | Director of Affiliate Partnerships | 86500 | 56 |

For the regular plan give co_weekly_usd and co_annual_usd for the governing minimum, weekly to cents and annual to the nearest dollar. Use that whole-dollar annual standard for co_raise_usd (total annual increase without cuts or proration) and co_budget_ratio (increase as a share of total lender compensation).

The alternative plan includes one migration week at the hours shown, with all other weeks unchanged. Those are total compensable hours for that workweek. Finance will approve only a single fixed whole-dollar annual base for each role, paid evenly over 52 weeks, with no temporary supplements. What minimum increases from the original offers would preserve exemption throughout this plan? Hold today's law constant for both projections.

Treat lender compensation as a one-time allowance. Give budget_balance_usd after one year of regular-plan raises alone and co_bid_balance_usd after those raises and the incremental guarantee cost for the full ledger period. Give co_migration_balance_usd after the alternative raises and the same guarantee cost. Show shortfalls as negative. Keep settlement funds separate.

co_exempt_classification_schedule.csv

`role,exempt,raise_usd,migration_raise_usd`

Use five rows. Give role code, true or false at proposed pay on the regular plan, and annual increases from proposed pay under the regular and migration plans respectively. Include zeros.

## New York hub

For each New York-governed item, determine whether the state electronic signature statute supplies signature equivalence. Assume consent, intent, authentication and satisfaction of independent formalities. The new MSA is a prospective New York form. The commission addendum includes the payee's contractual designation of a beneficiary to receive any unpaid balance at death. It appoints no agent or trustee. Possession confers title for both negotiable items.

Portal emails identical signed PDFs with equal standing to every party. Vault registers the signed record under one holder, prevents alteration, ends the former holder's control as the new holder takes over and marks every download as a copy. Only the registered holder can exercise control. In a proposed outage mode, two disconnected Vault sites could each independently complete an equally operative transfer of the same instrument to a different holder. Download markings stay the same. Portal is unaffected.

| instrument | Document | Assigned system |
|---|---|---|
| agreements | Marketing Services Agreement | Portal |
| authorizations | ULOC Borrower Intake Authorization | Portal |
| addenda | Non-Negotiable Commission Addendum | Portal |
| portal_notes | Negotiable Promissory Note | Portal |
| vault_titles | Negotiable Instrument of Title | Vault |
| wills | Principal's Will | Portal |
| codicils | Principal's Codicil | Portal |
| testamentary_trusts | Founder's Testamentary Trust | Portal |
| health_care_proxies | Principal's Health Care Proxy including express consent to a DNR order, submitted as one indivisible item | Portal |

Give ny_eligible_count, ny_excluded_count and ny_excluded_classes (array of all excluded instrument codes in this inventory) for normal operations as assigned. Explain the statutory categories and operational limits in the memo.

Treasury wants a dry run using the settlement sensitivity fees, with one new instrument issued today for each positive monthly fee. If both CRM screens capture the pool, Treasury uses the commission addendum. For history alone it uses the promissory note, for cohort alone the instrument of title. It holds the entire monthly fee if neither screen captures it or the assigned instrument lacks signature equivalence. No rerouting. Give the total fees held in normal processing (ny_withheld_usd) and in a separate run with every issuance during the outage (ny_outage_withheld_usd). These are alternative runs on the same fees.

ny_esign_instrument_schedule.csv

`instrument,eligible,basis,outage_eligible`

Use nine rows, one per code. Give true or false for the assigned system in normal and outage operation respectively. For basis use WORKFLOW if issuing on the other system in normal operation would change eligibility. Otherwise use GENERAL for coverage or CATEGORY for exclusion.

## Audit trail

Open each source. Give citations in verdict as an array of objects with claim_key, file (exact opened filename), locator and quote. Use distinct claim keys even for supplements. Supply contiguous verbatim quotes of at least five space-separated words or values with punctuation intact. Use paragraph:N for DOCX. Use sheet:Name!A1 or sheet:Name!A1:B2 for a cell or rectangular range up to 25 cells, joining nonempty texts in reading order with spaces. Use actual sheet names and addresses. The forms page:N, row:N, body and header:X do not apply here.

* lender_inputs covers the first lender from name through compensation. monthly_inputs covers the full dated collected revenue series.
* history_filter covers the full collection word instruction. cohort_filter covers the Collected heading through its field name.
* msa_basis covers the percentage and fee base in the form defining Dead Lead. In that form use msa_priority for the complete sentence governing new submissions and msa_survival for the complete sentence listing surviving provisions. For msa_comparison quote the other form's payment sentence containing the receipt language.
* partner_range and general_range cover the funding ranges including both endpoints in the Lendio integration and general partner overviews respectively. transfer_source covers the complete warm transfer lead source logging instruction.

Use production_set_tag on each exhibit with exact filename as item_id, RESPONSIVE for audit materials or NON_RESPONSIVE for unrelated files and empty objection_codes. Assign bates_group by function. Use LENDERS and MONTHLY for the books, HISTORY and COHORT for the guides, MSA_BASE for the form defining Dead Lead and MSA_COMPARE for its counterpart, PARTNER and GENERAL for the respective product overviews and SCRIPT for the referral script.

Use matter_tracker_update with these matter_field values and the indicated citation's exact filename as evidence_ref.

* lender_review and monthly_review take REPAIR for formula errors or misreferences, CLEAR otherwise. Reference lender_inputs and monthly_inputs respectively.
* settlement_review takes ACCEPT if Finance's proposed reserve matches the sensitivity, DISPUTE otherwise. Reference msa_basis.
* bid_review takes APPROVE if the allowance covers the regular raises and incremental guarantee, ESCALATE otherwise. Reference monthly_inputs.

Use litigation_hold_draft for FINANCE and PARTNER_OPS separately with today's preservation trigger. Provide distinct custodian-specific scope_summary entries of at least 15 characters each covering relevant records and systems.

## Partner memo

Write at least 120 words in deliverable_markdown for partner_memo.docx. Use headings Budget balance, Compensation, Colorado, New York and Controls. Immediately follow each of the first three labels with a space and its USD amount in figures or words. Use budget_balance_usd, compensation_usd and co_raise_usd respectively. Explain the legal authorities, exceptions, recommended decisions and preservation steps. Distinguish modeled amounts from supported obligations.
