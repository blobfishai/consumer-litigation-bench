# Buyer’s fee receipts dispute

As of February 28, 2026, advise me on Buyer’s proposed action in New York Supreme Court, New York County. Buyer contends that Seller breached their business asset sale agreement by retaining a disputed stream of funding fees. Buyer seeks solely a declaration of ownership of the receipts. No customer is a party.

We are considering five alternative complaints. Each concerns just one non-ERC ULOC stream for the full statement period — consulting, application, conditions handling, early termination or same-day funding. In each case the entire economic stake is the gross revenue booked to that specific fee account. Which complaints qualify for ordinary Commercial Division assignment? How far above or below the general county threshold does each stand? Tell me how and when to request assignment. Assume personal service of the complaint on March 2, 2026, with no prior request for judicial intervention or intervening application by Seller.

Prepare me to depose Seller’s employee, who now recalls charges arising without successful completion. Assume the employee authenticates the service reply as an ordinary response written during employment within assigned duties, without independent authority to speak for Seller. Can we use it for its truth against Seller at trial over a hearsay objection? Reconcile the accounts with the forms and books. Treat the forms as exemplars. Address priority where two forms govern the same transaction, and explain whose authority the representative form documents. Tell me what we can prove about payment timing and what we should ask for next.

## Work product

Open each cited exhibit through the world tools. Before submission, use `matter_tracker_update` with `matter_field` set to `reply_survives_hearsay_objection`, `status` the string `true` or `false` reflecting your conclusion, and `evidence_ref` the service reply’s exact filename and page locator joined by `#` without spaces.

Call `submit_final` once with the following three inputs. This matter’s schema governs over any generic tool template. Use exact USD amounts to the cent throughout, with no tolerance for rounding differences. Equivalent decimal formats are fine.

**verdict** — Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

- `threshold_usd` — number, the general county assignment threshold.
- `declaratory_exempt` — boolean, whether seeking only this declaration excuses meeting that threshold.
- `assignment_account_codes` — unordered array of distinct five-digit strings identifying every alternative that qualifies for ordinary Commercial Division assignment. Use an empty array if none qualify.
- `assignment_window_days` and `assignment_deadline` — the ordinary request period in days (integer) and the last timely filing date (YYYY-MM-DD) for a qualifying complaint.
- `reply_survives_hearsay_objection` — boolean covering substantive use as posed above.
- `termination_amounts_usd` — unordered array of distinct numbers, all fixed early termination charges stated in the forms.
- `conflict_priority_doc_id` — exact filename, including extension, of the instrument that expressly controls a conflict between the funding agreement and its addendum when both apply.
- `books_prove_advance_collection` — boolean, whether the books alone establish actual collection before any work began.
- `citations` — array of objects with string fields `claim_key`, `file`, `locator`, `quote`. Give the exact opened filename and a contiguous verbatim passage of at least five words from one physical PDF page (`page:N`, counting from 1), or the complete text of one workbook cell (`sheet:Name!A1`, substituting the actual sheet and cell). Preserve interior characters. Support the witness findings with one citation for each key below.

| claim_key | Evidence |
| --- | --- |
| service_reply | The reply’s description of when the fee falls due in relation to completion |
| termination_terms | The agreement’s charges for client cancellation, including each amount and when it applies |
| questionnaire_cancellation | The questionnaire’s cancellation charge and timing condition |
| priority | The operative language resolving a conflict |
| representative_scope | Whose account the representative can speak for and the breadth of that authority |
| same_day_account | The full same-day funding account label with code |

Any supplemental citations must be grounded the same way under distinct new keys.

**artifacts** — Supply claims.csv as UTF-8 CSV text under that bare filename. Use exactly the headers `account_code,period_revenue_usd,threshold_margin_usd,ordinary_assignment_eligible`. Give five rows in any order, one per alternative. Report the five-digit account code, gross period revenue, the signed dollar margin against the general county threshold (positive above, negative below, zero at equality), and true or false for ordinary eligibility. Use decimal USD for both money columns. The system records the tracker update separately.

**deliverable_markdown** — Write a partner memo of at least 120 words with standalone headings `Assignment` and `Witness Examination`. In Assignment, state the county threshold in a paragraph, cite governing authority and recommend a filing course. In Witness Examination, give the confrontation sequence, state the termination amounts in a paragraph, explain the trial-use ruling with authority and identify what further proof to seek. The system renders partner.docx.
