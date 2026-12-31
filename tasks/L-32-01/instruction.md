# Paydown class certification and subpoena defense

We represent the defendant in the Southern District of New York. As of February 6, 2026, plaintiffs seek to certify a class of applicants given paydown requirements on over-limit accounts from April through September 2019 inclusive. They rely on funding dashboards. Today plaintiffs served their certification motion and the nonparty records custodian served its motion in the same court to quash our subpoena for the underlying records. Both are noticed motions served by ECF. Assume default practice, no contrary order or individual rule, and last-day ECF service throughout.

Tell me whether plaintiffs have carried their numerosity burden. Reconcile the dashboards with the condition records and assess what we can say about payments. Recommend how to respond to each motion and what discovery to pursue. Calendar the last service dates for both sides.

## The case record

Review all five exports. Use dates as recorded. For the proposed class, measure nondeleted Paydown Required conditions created during the period on over-limit accounts with positive current limits. Use the recorded current balances and limits. Keep personal details and individual identifiers out of the submission.

Call `submit_final` once with `verdict`, `deliverable_markdown` and `artifacts`. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

## Verdict

Give these figures for the full period, supported by the cited exports. Use exact whole numbers for counts and days and exact USD to the cent for amounts. Equivalent decimal scales are acceptable.

- `condition_count` counts distinct qualifying Condition IDs, `distinct_leads` counts distinct nonblank Lead keys on those conditions and `overage_usd` gives their aggregate dollar excess.
- `action_events` counts raw Condition Created events across all action exports. `payment_events_usd` gives the total Payments_Amount on all Payment events across those exports. Use Action Date for both. `daily_dates` counts distinct dates represented in the separate daily totals series, regardless of value.
- Give `burden_met` as a JSON boolean for whether plaintiffs have shown numerosity. For `applicant_count` (distinct people in the proposed class) and `paid_usd` (actual paydowns made in response to qualifying requirements), report the true underlying value, or null if indeterminate from the record.
- Give the prescribed service periods before calendar adjustments as `certification_opposition_days`, `certification_reply_days`, `quash_opposition_days` and `quash_reply_days`. Give the final service dates as `certification_opposition_date`, `certification_reply_date`, `quash_opposition_date` and `quash_reply_date` in YYYY-MM-DD.

Supply `citations` as a list of objects with string fields `claim_key`, `file`, `locator` and `quote`. Open every cited export. Use its exact full filename including .csv for `file` and `row:N` for `locator`, counting the header as the first row. Copy a contiguous verbatim excerpt from `sheets_read` with the displayed space-pipe-space separators.

- Cite one in-period record per export with its filename as `claim_key`. Include the creation timestamp and current balance of a qualifying condition, the Condition Created status and full timestamp in each action series, and the Date and Total in the daily series.
- Also cite an in-period Payment event with `payment_events_usd` as its `claim_key`, including status, full timestamp and amount. Use distinct claim keys throughout. Additional citations must likewise give a valid row locator for an opened export and an informative verbatim excerpt containing a date or at least five words.

## Case team handoff

Before submitting, call `matter_tracker_update` for each of the four dates. Set `matter_field` to the exact date key and `status` to its ISO date. For `evidence_ref`, use `filename@row:N` from your citations to link a Condition Created dashboard event for certification and a qualifying condition for quash. The service facts come from this assignment.

In `artifacts`, provide one UTF-8 CSV string under the bare filename support.csv. Use six monthly rows including zero months. Give `month` (YYYY-MM), `condition_count`, `distinct_leads`, `overage_usd`, `payment_events_usd` and `daily_dates` on the same basis for each month. The only other columns should be monthly Condition Created counts, one per action export headed by its full filename including .csv. Row and column order are immaterial.

Write a partner memo of at least 120 words in `deliverable_markdown` for automatic rendering as memo.docx. Under **Record**, include a snapshot labeled `Events <raw period count>` and `Overage <period USD>`, then assess the evidence and its limits. Under **Strategy**, recommend a litigation and discovery response. Under **Calendar**, give both schedules and explain the governing authority and computation.
