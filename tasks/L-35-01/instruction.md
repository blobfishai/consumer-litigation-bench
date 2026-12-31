# Meridian Capital Advisory | Regulatory and financial litigation

For my conference with Meridian Capital Advisory (MCA), prepare an internal memo as of 2026-02-20. Apply the law in force on that date. I need a position on the Pennsylvania Attorney General's subpoena, a plan and calendar for opening discovery in New York and a separate review of California calls. Open every exhibit, including mail. Keep all work internal. Do not send mail, circulate notices or release documents.

## Pennsylvania subpoena

Reconcile the invoices with the funding agreement and MCA's complaint response. What did MCA bill and collect from Pennsylvania customers? I need both the net pricing variance and the gross amount to investigate for possible refunds before any offsets. Assess MCA's position on upfront fees and identify what we still need to verify.

Use the state code in each invoice filename as our customer index. Each invoice is a separate engagement. Each percentage-priced line represents one approved credit line and the invoices show all approvals for those engagements. Benchmark only the fee types actually billed, using the agreement's standard undiscounted prices without caps. Treat an application charge as the application and underwriting service. Assume client-initiated cancellations, use the timing shown on the bills and read the agreement's cancellation intervals in hours. This is a pricing comparison. Address separately whether we can establish the customer's actual contractual liability.

Update the review file with the following workspace tools. Use exact filenames as item IDs.

- Use litigation_hold_draft for the two custodians with custodian_id BILLING and IT. Use the operative company notice's date for preservation_trigger_date. Give each custodian a distinct, tailored scope_summary of at least 15 characters.
- Assess attorney-client privilege under Pennsylvania law. MCA retained outside counsel to advise it on the scope of its subpoena obligations and kept those consultations confidential. Use privilege_log_upsert only for records to withhold. Use disposition WITHHOLD, privilege_basis ACP and a short, nonrevealing rationale.
- Use matter_tracker_update for two matter_field entries. For hold_notice, enter the operative notice date as status and cite its date line. For collection_due, enter the requested internal collection date as status and cite the request. Use filename#locator for each evidence_ref, with the locator forms listed under Decision record.
- Use production_set_tag for every invoice and every logged item, and only those records. Apply our coding convention below, with withholding taking priority.

| Decision | responsiveness | bates_group | objection_codes |
|---|---|---|---|
| Releasable Pennsylvania invoice | RESPONSIVE | PA | [] |
| Other invoice | NON_RESPONSIVE | OUT | [] |
| Withhold | RESPONSIVE_PRIVILEGED | HOLD | ["ACP"] |

## Opening discovery

Discovery is beginning in MCA's civil action in the Eastern District of New York. The scheduling order coordinates written discovery with a companion action in the Southern District of New York. It requires both sides here to follow the local civil rules governing interrogatories in the companion court. No other order, stipulation or individual practice changes the defaults. The witnesses are available for deposition and the parties can exchange records promptly.

Do the rules governing this case restrict the subjects of opening interrogatories? Which requests can we serve now as drafted? Calendar the last date for electronic service of contention interrogatories. Expect all other discovery to conclude on 2026-08-07. The discovery cutoff is 2026-10-07.

| ID | Proposed interrogatory |
|---|---|
| ROG-1 | Name the witnesses with knowledge of billing or preservation. |
| ROG-2 | Give the computation of claimed fee damages. |
| ROG-3 | Identify the existence, custodians and locations of relevant records created after 2018. |
| ROG-4 | State all contentions on whether the charges matched the disclosures. |
| ROG-5 | Narrate the underwriting process and explain each pricing decision. |

We may need to compel answers to the opening requests. For planning, assume we have completed all conference requirements and the court authorizes a formal motion to compel. Assume we file and serve the moving papers by ECF on 2026-05-15 and opposing counsel serves opposition by ECF on the last permissible date. Calendar service of the opposition and our reply under the ordinary briefing rules for that motion. All parties are represented and registered for ECF.

## California calls

Assess list currency solely under California's state Do-Not-Call statute. These were covered consumer solicitations with no exemption. MCA screened each wave against the registry version obtained on the listed date, with no refresh. Which waves used a stale list? Through what date would a version obtained on 2025-11-15 count as current? Limit the opinion to list age. We have no call-by-call matches.

| Wave | List obtained | Calls made |
|---|---|---|
| WAVE-A | 2025-10-15 | 2025-11-05 |
| WAVE-B | 2025-09-10 | 2025-11-01 |
| WAVE-C | 2025-08-01 | 2025-10-20 |
| WAVE-D | 2025-07-01 | 2025-11-10 |

## Submission

Use submit_final once after updating the workspace. Use verdict for the decision record, artifacts for the invoice audit and deliverable_markdown for the memo. Give all structured dates as YYYY-MM-DD and dollar amounts in USD, exact to the cent with zero tolerance. A positive variance means MCA billed above the benchmark and a negative variance means it billed below.

### Decision record

Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object). Use JSON numbers for dollars, booleans for decisions and unordered arrays of unique strings for lists of IDs or filenames. Use [] for an empty list.

- For Pennsylvania, give pa_approved_usd, pa_billed_usd, pa_paid_usd (net payments), pa_consulting_usd (actual percentage charges), pa_application_handling_usd (combined application and conditions charges) and pa_cancellation_usd. For pa_precompletion_usd, the portion of those application and conditions charges collected before completion of services, report the true underlying value, or null if indeterminate from the record.
- Report pa_tier_delta_usd (signed consulting fee variance), pa_net_delta_usd (signed variance across all billed fees) and pa_gross_excess_usd (total above-benchmark charges before any offsets across customers or fee types).
- Give pa_tier_exceptions (list of Pennsylvania invoice filenames whose consulting rate departs from the benchmark) and cancellation_matches (whether all Pennsylvania cancellation amounts fit the agreement's price for the timing billed).
- For the memo index, give benchmark_file, the full filename of the funding agreement identified in your Pennsylvania heading.
- Give active_hold_file (operative notice filename), withheld_files (list of filenames) and collection_due (internal date).
- Give edny_restricted (whether opening subjects are restricted in this case), allowed_now and defer (disjoint lists covering all five ROG IDs as written), contention_service_deadline (last service date), opposition_due and reply_due (last service dates for the motion). Give edny_rule for interrogatories and briefing_rule for the motion schedule, each a local civil rule number as a string without subdivisions, empty string if none.
- Give ca_max_months (oldest list version the statute permits, in months, as an integer), violating_waves (list of wave IDs that used a stale list), ca_last_call (last permissible call date for the November version) and ca_section (section number of the governing statute as a string without subdivisions).
- Give citations as an array of objects with string fields claim_key, file, locator and quote. Use distinct claim keys and exact opened filenames. Use page:N for PDFs, paragraph:N for Word files and body or header:X for mail. N is one-based and X is the actual header name. Quote at least five consecutive words or tokens verbatim from one span. The eleven entries below suffice. The same rules apply to any additional exhibit citations. Put legal authorities in edny_rule, briefing_rule, ca_section and the memo.

| Required claim_key | Passage to include |
|---|---|
| scope | Operative notice's Pennsylvania customer records provision |
| collection | The collection request, including its full due date |
| position | Complaint response's statement about upfront fees |
| tiers | Agreement language showing both consulting rates |
| fixed | Agreement's standard application and handling prices, including both handling tiers |
| termination | Agreement language showing both early termination amounts and their timing |
| Each invoice filename without .pdf | Its invoice total and net payments, including both labels and amounts |

### Invoice audit

Supply pa_invoice_audit.csv as the only UTF-8 text entry in artifacts. Use the bare filename with no embedded quotes or directory. Give exactly five rows of data, one per invoice, retaining each invoice's own figures even if outside Pennsylvania. Use these headers in any order.

```
file,in_pa,approved_usd,consulting_usd,application_usd,handling_usd,cancellation_usd,billed_usd,paid_usd,tier_delta_usd,fixed_delta_usd
```

Use full filenames, true or false for in_pa and plain decimal amounts. Put conditions charges in handling_usd. Give the signed consulting variance in tier_delta_usd and the combined signed variance for application, conditions and cancellation charges in fixed_delta_usd. Use zero for absent components and their variances.

### Partner memo

Write at least 120 words for automatic rendering as partner_memo.docx. Use headings containing Pennsylvania, Discovery and California. Include the benchmark agreement filename in the Pennsylvania heading. In that section identify the operative notice by filename and give two labeled totals, `Billed $<amount>` and `Cancellation $<amount>`. Explain the pricing exceptions, privilege decision and next actions. Give the discovery calendar and calling recommendations with the governing authorities in the corresponding sections.
