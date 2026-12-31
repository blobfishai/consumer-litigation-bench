# Vendor billing dispute | Litigation partner request | 2026-02-20

We defend Entity-03A3, LLC in a vendor billing suit in the U.S. District Court for the Eastern District of New York. Advise me as of 2026-02-20, the day fact discovery opens. The scheduling order requires completion of all discovery, including service of responses, by 2026-10-07. No order or agreement otherwise changes the applicable rules. Assume relevance and proportionality. Documents and deponents are readily available, and a written inquiry offers no practical advantage over either.

Plaintiff served its First Set of Interrogatories by mail alone today. Counsel insists all six are proper now. Which should we answer on the merits, and which, if any, should draw a timing or scope objection? Give me a response plan and the facts we can support for each request we should answer.

| ID | Request |
|---|---|
| R1 | Name the people with knowledge of disputed charges, including record custodians. |
| R2 | Identify the existence, custodians and locations of insurance, SaaS and vendor records bearing on the charges. |
| R3 | Give the computation of damages claimed on the counterclaim. |
| R4 | Explain management's reasons for the HR procedures and commission structure. |
| R5 | State all factual and legal bases for each affirmative defense. |
| R6 | Explain the causes of all headcount and parking variances and the changes in the 2018–2022 financials. |

When must we serve our answers and objections? For a fresh R5 after all other discovery ends on August 21, 2026, calendar the latest permissible hand delivery to counsel and the latest mailing date for ordinary mail alone. Allow our full default response time within the cut-off for each method. Assume no waiver, extension or unusual court closure.

Treat potential witnesses and custodians as leads pending confirmation. Where roster periods overlap, our records team uses the workbook extending through the latest reporting month as the master. Set aside displaced versions and expressly marked drafts for operative facts. Preserve the entire collection.

Our provisional counterclaim covers LA parking in December 2024, January 2025 and February 2025. We claim only rates included in the master’s monthly Total that belong to a named person with no deactivation entry on that line. Count each month once. Distinguish the claim from proof of payment.

Identify the master's card assignment conflicts. A conflict exists where one card number appears with multiple people or one person with multiple card numbers. Count all lists across every master tab, including entries outside the monthly totals. Use only Party IDs in Employee Name and positive digits-only values in Card Number. Disregard notes, job titles and counts of cards issued.

Finance also wants an internal reserve for the full amount of each claimed charge whose person or card has a conflict. For the reserve alone, expand the assignment history to include the other workbook's pre-December 2024 months, using only the principal employee list covered by each historical rate total. Apply the same conflict test across the combined history. Count a charge only once even if both sides conflict. Report the reserve separately without reducing the counterclaim.

Separately, how long must the New York insurance producer keep copies of written compensation disclosures given to purchasers, and which copies are still within that period today? The producer has no recordkeeping agreement with the insurer. Assume four covered deliveries, one each on 2019-03-27 (D1), 2022-03-27 (D2), the workers' compensation policy effective date (WC) and the insurance summary preparation date (SUMMARY). Find the latter two dates in the record. Assess the producer's minimum independently of the litigation hold.

## Internal actions

Open all seven exhibits. Before submitting, make only the following internal updates. Send nothing, make no privilege log entries and do not release records.

- Use production_set_tag with each exact filename as item_id. For responsiveness, include any material bearing on a topic in R1–R6, even if historical or useful only as a lead. Use RESPONSIVE or NON_RESPONSIVE. Use bates_group SUPERSEDED for displaced versions, DRAFT for materials expressly marked as drafts and OPERATIVE for other working sources regardless of signature status. Use an empty objection_codes list for this internal collection review.
- Use litigation_hold_draft separately for the December 2024 LA VP of Finance and Compliance Manager. Use their Party IDs as custodian_id and enter preservation_trigger_date. The client first reasonably anticipated this dispute on 2026-01-12. Give each a distinct, role-specific scope_summary of at least 15 characters covering relevant dates, subjects and repositories.
- Use matter_tracker_update for the two matter_field values wc_retention and summary_retention. Set each status to ACTIVE or EXPIRED under the producer rule as of today. For evidence_ref use filename@locator from the corresponding date citation below.

## Submission

Call submit_final once. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

Use the following verdict keys. Give dates as YYYY-MM-DD, counts and years as integers, flags as JSON booleans, IDs and source names as exact strings, and amounts as USD numbers within $0.01. Use unordered arrays without duplicates for ID sets, card numbers, file lists, the monthly schedule and citations.

- local_limit_applies (whether a local restriction on interrogatory subjects applies here at this stage), all_six_proper_now (whether Plaintiff's position is correct) and permissible_count (how many requests are proper now).
- response_due_date (our last day to serve answers and objections to this set), r5_last_service_date (latest hand service of the fresh R5) and r5_last_mail_date (latest postal service of the fresh R5).
- retention_years (producer minimum) and active_count (deliveries still within that period).
- finance_id and compliance_id (the Party IDs used for the respective hold drafts), wc_agent_id (policy agent's Party ID), split_system and bonus_system (system names as printed for SFA splits and the funding bonus respectively).
- wc_effective_date, summary_prepared_date, gl_occurrence_usd and gl_aggregate_usd (primary general liability each occurrence and general aggregate for the later coverage period in the summary).
- la_headcount (labeled December 2024 LA office count) and unpriced_parking_ids (Party IDs marked Y for Parking with a blank Rate that December, excluding explicit zeros). For invoice_paid_usd (actual December invoice payment), report the true underlying value, or null if indeterminate from the record.
- shared_card_numbers (digit strings linked to multiple people in the master alone) and multi_card_ids (Party IDs linked to multiple numbers in the master alone).
- parking_total_usd (full three-month provisional claim), parking_by_month (three objects each with month in YYYY-MM, claim_usd and reserve_usd for that month), and reserve_ids (distinct Party IDs with positive claimed amounts included in the reserve over the three months).
- set_aside_files (exact filenames excluded as operative sources, even if used for historical comparison) and citations.

Each object in citations must contain four string fields named claim_key, file, locator and quote. Use a distinct claim_key, the exact opened filename and one pinpoint as returned by the tools. Use `paragraph:N` for a DOCX paragraph or `sheet:Name!A1` for one XLSX cell, substituting the actual tab and address. Quote contiguous verbatim text, preserving punctuation. Include each of these keys once with the complete indicated text. The WC date may include its time component.

| claim_key | Text to quote |
|---|---|
| wc_effective | WC effective date value |
| summary_prepared | Preparation line including its label and date |
| current_roster | Master December 2024 LA headcount caption including count |
| earlier_roster | Other version's December 2024 LA headcount caption including count |
| split_source | Sentence identifying the SFA split system |
| payroll_title | Title of the payroll procedure |
| financial_comparison | Yearly financials column heading comparing run rate to the prior fiscal year |

Supplemental citations are optional. Give each one its own new claim_key and the same four fields, with the quote taken verbatim from the cited location. Limit the citations array to 80 entries.

In artifacts supply only the following two UTF-8 CSV strings. Use bare filenames without paths or embedded quotes. Use the indicated comma-separated headers, one row per ID in any order, YYYY-MM-DD dates and true/false for flags.

- interrogatory_triage.csv — rog_id,permissible_now for R1 through R6. Use permissible_now for whether Plaintiff may properly serve that request at this stage.
- producer_retention.csv — disclosure_id,given_date,expiry_date,active for D1, D2, WC and SUMMARY. Use expiry_date for the calendar date the minimum term is completed, without any business-day adjustment. Use active for whether the duty remains in force today.

Use deliverable_markdown for the internal memo, which renders to partner_memo.docx. Write at least 120 words in total under Discovery, Retention and Preservation headings. Cite the controlling law, explain the response positions and identify records, gaps and next steps. For the partner's quick reference, include two plain-text lines in Discovery using the forms `Parking total <amount> USD` and `GL aggregate <amount> USD`. Replace each placeholder with the whole-dollar amount you report for parking_total_usd and gl_aggregate_usd respectively, in figures or words. Explain how the insurance limits bear on damages.
