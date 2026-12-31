# General Counsel | Bank Negotiation review

As of 2026-02-20, advise me on our bank partner’s cease-and-desist inquiry into Bank Negotiation’s October and November 2022 operations. How much should we reserve, which weekly figures need follow-up, and which call practices can we defend? Keep this internal. The bank’s request covers BN performance, bank calls and reconsideration procedures, including training and tracking. Review all eleven exhibits for scope. The two filenames ending in EX_01_document.docx are separate records.

## Engagement facts

Assess billing consent under the federal Telemarketing Sales Rule (TSR). For this review assume coverage of all enrollments. The outbound calls were to consumers buying personally, outside any business-to-business exception. An affiliate supplied chargeable personal card data before each call. After disclosure of the terms and card access, the customer expressly agreed to the service and to billing that card unless they cancelled before the free trial ended. Each call involved just that transaction. Evaluate enrollment separately from later reconsideration practices.

QA verified the following for every enrollment in each period. Digits are the actual trailing account digits supplied independently by the customer at purchase. Audio describes everything recorded and retained.

| 2022 period | Digits supplied | Audio |
|---|---:|---|
| Oct 3–7 | 0 | full call |
| Oct 10–14 | 2 | full call |
| Oct 17–21 | 3 | full call |
| Oct 31–Nov 4 | 4 | full call |
| Nov 7–11 | 4 | closing clip only |
| Nov 14–18 | 6 | full call |
| Nov 21–23 | 4 | full call |

For our stress case, every reported new client was distinct, converted and paid $495 once. Reserve the full charge for each noncompliant enrollment and nothing for compliant enrollments. Exclude penalties and interest. We are also covering one initial New York LLC transparency filing now for each client’s separate LLC, formed outside the US and authorized in New York. Our filing instructions are beneficial ownership disclosures for the Oct 3–21 cohorts and exemption attestations for the Oct 31–Nov 23 cohorts. Determine the current state filing charge for each type and include those costs in the combined reserve.

## Work product

Submit once via `submit_final`. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object). Use exact whole counts and USD amounts within $0.01. Use numbers for all financial and count fields.

* Give seven-period totals in `new_clients`, `recons_approved`, `recons_declined`, `bank_card_approvals`, `approved_usd` and `secondary_usd` (subtotal of expressly reported BN secondary amounts only).
* Give `tsr_min_digits` (minimum trailing digits required from this customer), `noncompliant_clients`, `tsr_refund_usd`, `ny_disclosure_fee_usd` and `ny_attestation_fee_usd` (unit charges), `ny_fees_usd` (all filings) and `combined_reserve_usd`.
* Give Finance an `approval_exception_weeks` array of week-end dates (YYYY-MM-DD) where the Bank Review team’s approved dollars differ from the sum of its negotiator lines. Give Legal a `bn_exclusions` array of exact filenames outside the bank’s request. List each date or file once, in any order, using an empty array if none.
* Provide `script_tracker_audit` and `citations` as specified below.

In `artifacts` supply only the UTF-8 text of cohort_schedule.csv under that bare filename. Use one row per period with dates in YYYY-MM-DD format and the header below.

```
week_end,new_clients,detail_new_clients,recons_approved,recons_declined,bank_card_approvals,approved_usd,detail_approved_usd,secondary_usd,tsr_status,tsr_refund_usd,ny_attestation,ny_fees_usd
```

Use Finance’s reporting basis across the verdict and schedule. New clients and approved dollars come from the current week’s Bank Review team Total, including for reserve purposes. The two detail columns and the approved and declined recon counts reflect the individual negotiator lines in that review, aggregated separately. Bank card approvals are the current period’s reported count in the per-bank breakdown. Reconcile comparative blocks and conflicting figures without counting prior weeks again.

For weekly `secondary_usd`, use only a distinct BN secondary amount in a Funding Summary and report the true underlying value, or null if indeterminate from the record (write literal `null` in the CSV). Use `compliant` or `noncompliant` for TSR status and `true` for an exemption attestation or `false` for a disclosure. Both CSV cost columns for refunds and filings are cohort totals.

## Record support

Return `script_tracker_audit` as an array of four objects with keys `claim_key`, `classification`, `file`, `locator`. Classify each as `control_present` if the material itself provides the specified safeguard or `deficiency` otherwise. Assess each safeguard independently.

* `disclosures` — whether the reconsideration script gives the client notice of recording or identifies the agent’s representative capacity to the bank. Cite the relevant opening language.
* `coaching` — whether the client is directed to describe the actual application process accurately. Cite what the script tells the client to say about the channel or who applied.
* `rebuttal` — whether the response to a concern about truthfulness requires accurate disclosure of agency to the bank. Cite the response on authority or applicant identity.
* `tracker` — whether the workbook documents completed, client-specific decisions for each bank attempt. Cite the disposition fields or attempt outcomes.

Give a `citations` array of objects with distinct `claim_key`, exact opened `file` name, `locator` and contiguous verbatim `quote`. Match each audit entry by claim key, file and locator. Also include `publication` for affiliate release sign-off, `week_YYYY_MM_DD` for each week’s full Bank Review Total line, and `secondary_YYYY_MM_DD` for each separately reported secondary amount with its BN label. Use the period end for each suffix.

Quote the operative language, with at least five words or an exact labeled dollar amount. Quote a workbook cell in full. Use one-based `page:N` for PDF, `paragraph:N` for DOCX and `sheet:Name!A1` for a single workbook cell. The same requirements apply to supplemental citations. Discuss legal authorities in the memo.

In `deliverable_markdown`, write an internal memo of at least 120 words. Use headings `TSR refunds <amount>`, `New York fees <amount>`, `Combined reserve <amount>` (replace each placeholder directly with its USD total), `Reconciliation` and `Controls`. Explain the governing rules, exceptions in the numbers, significance of the control findings and immediate response. The system renders memorandum.docx.

## Matter file

Before submitting, use `production_set_tag` for each exact filename as `item_id`. Set `responsiveness` and `bates_group` to RESPONSIVE and BN for in-scope materials, NON_RESPONSIVE and OUT for the files in `bn_exclusions`. Use empty `objection_codes` arrays for this scope review.

The inquiry first triggered preservation today. Use `litigation_hold_draft` for each `custodian_id`, BN_OPS (operating records) and CALL_QA (recordings and quality review). Supply `preservation_trigger_date` (YYYY-MM-DD) and distinct, custodian-specific `scope_summary` text of at least 15 characters each. Do not send notices.

Use `matter_tracker_update` for matter_field `tsr_refund_usd`, `ny_fees_usd` and `combined_reserve_usd`. Enter each dollar total as a numeric status string. For evidence_ref use `filename#locator` from the weekly Total citation for the latest cohort carrying that cost.
