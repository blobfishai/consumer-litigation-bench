# General Counsel request | Entity-03A3 | February 20, 2026

Discovery is opening in Party-19D6 v. Entity-03A3, a retaliation case in the Eastern District of New York. The parties dispute the Funding Advisor performance expectations, PIP and termination, and our reliance on the 2017 funding and clawback review, employee-dishonesty claim and related fraud litigation. Before the conference, tell me what we can support, prepare the discovery file and advise on a related D.C. hiring decision. Work as of 2026-02-20.

## Questions for counsel

Reconcile the 2017 **4003 Credits** in the months provided. Count every underlying entry, including any zero amounts. Report gross credits and the State Farm and Cathay allocations as positive magnitudes. Count a bank allocation only where its own amount is nonzero. For the funding comparison, use the entire register, all vintages, with Status exactly Approved. Compare distinct Client Name values with credit Name values by exact text, without inferring identities. Report State Farm allocated credits as a percentage of that bank's approved dollars. Explain any limits on treating these amounts as losses. What position did the carrier take, and what was the fraud case status on the supplied docket?

HR is considering new post-employment non-competes today for employees working entirely in the District of Columbia. Assess compensation eligibility alone and the smallest annual pay increase needed for each person, zero if already eligible. These are their full qualifying annual amounts in USD, constant for all relevant periods. The Funding Advisors are DC-01 (138,000), DC-02 (153,500), DC-03 (160,500) and DC-04 (178,000). DC-05 (267,500) and DC-06 (292,000) are licensed physicians who qualify as medical specialists. No other exemption applies.

Which of these interrogatories may a party serve as of right at the commencement of discovery in this case? There is no modifying order, stipulation or special showing. Assume the demands are directed to a party and address timing only.

| ID | Proposed demand |
|---|---|
| ROG-1 | Name witnesses with relevant knowledge. |
| ROG-2 | Provide the computation of each category of damages. |
| ROG-3 | Identify the custodians and locations of relevant records. |
| ROG-4 | State all facts supporting each affirmative defense. |
| ROG-5 | Give a detailed account of the PIP and termination decisions. |
| ROG-6 | Explain the factual and legal grounds for the insurer's coverage position. |

## Discovery workspace

Open and review every exhibit. Party-A321 is our in-house lawyer. Internal advice on this dispute stayed within the client group. No waiver or discovery misconduct is alleged. Use exact filenames as item IDs and make the following entries before submission. Send nothing.

- Use privilege_log_upsert only for material to withhold. Use disposition WITHHOLD, privilege_basis ATTORNEY_CLIENT, WORK_PRODUCT or BOTH, and a concise record-specific rationale.
- Use production_set_tag only for responsive material we can produce. Use responsiveness RESPONSIVE, bates_group HR, FINANCE, COVERAGE or DOCKET by subject, and objection_codes [] for this clean production. Public court records may be included or left untagged.
- Use litigation_hold_draft to maintain an active hold on Party-19D6 records under custodian_id Party-19D6. For this matter use the date on the company's written preservation directive as preservation_trigger_date (YYYY-MM-DD). Describe repositories, topics and time scope in scope_summary. Additional custodians may be included with the same trigger. Give each hold a distinct, tailored summary of at least 15 characters.
- Link the matters via matter_tracker_update. Use status LINKED and either three matter_field values retaliation, fraud and coverage or one related_matters entry. Each evidence_ref must use the corresponding citation's file@locator. For a single entry join the three references with | in any order. Use the citation keys below to match each reference to its matter.

## Return package

Call submit_final once. Supply the partner memo in deliverable_markdown for automatic rendering to partner_memo.docx. Use at least 120 words and the headings Reconciliation, Hiring and Discovery. Open Reconciliation with two plain lines, `4003 <gross credit dollars>` and `EX_02 <approved funding dollars>`. Put each amount immediately after its label. Identify EX_03 and EX_12 by exhibit number and give funding pinpoints. Explain the governing authorities, limits of the record and recommended next steps.

Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

| Required keys | Meaning and JSON type |
|---|---|
| credits_usd, allocated_usd | Gross credits and combined allocations to the two named banks, numbers |
| approved_count, approved_usd, state_farm_approved_usd | Approved row count (integer), all approved dollars and State Farm approved dollars (numbers) |
| overlap_clients, state_farm_pct | Array of distinct matching client IDs and the State Farm percentage as a number on a 0–100 scale |
| coverage_afforded, fraud_status | Boolean for whether the carrier afforded coverage and the docket's case-level Status text |
| advisor_threshold_usd, specialist_threshold_usd | Minimum annual compensation for an advisor and a medical specialist, respectively, as numbers |
| allowed_rog_ids | Array of demand IDs permitted at commencement |
| asserted_privilege_files | Array of exact exhibit filenames withheld on the privilege log |
| citations | Array of evidence objects as described below |

Use exact counts and unique IDs. Report dollar amounts to cents and percentages to at least two decimal places. The absolute tolerances are 0.01 USD and 0.01 percentage point. Supply three UTF-8 CSV strings in artifacts with these bare filenames, no paths or embedded quotation marks in filenames. Use only the headers below, plain numbers and true/false for booleans. Row and column order are immaterial.

- clawback_recon.csv — `period,credit_count,credits_usd,state_farm_count,state_farm_usd,cathay_count,cathay_usd,overlap_count`. One row per reported month (YYYY-MM) plus TOTAL, at most ten rows. Use zero for a bank with no allocation. Count distinct matching clients within each period.
- dc_noncompete.csv — `employee_id,eligible,top_up_usd`. Six rows, one per employee. Give eligibility at current pay and the minimum annual increase in USD.
- edny_rogs.csv — `rog_id,permitted_now`. Six rows, one per demand. These rulings must agree with allowed_rog_ids.

Each citation needs string fields claim_key, file, locator and quote. Use each claim key once, the exact opened filename and a contiguous verbatim passage of at least five words or an exact numeric date (MM/DD/YYYY or YYYY-MM-DD) or dollar amount printed with a dollar sign. Use page:N for PDFs, paragraph:N for Word, and sheet:Name!A1 for spreadsheets. A single-row span such as sheet:Name!A1:C1 may cover up to 25 cells. Quote consecutive cells in order as displayed by sheets_read, retaining signs and number formatting, separating values with spaces and skipping blanks. Use one-based locators and the actual sheet name. Any additional citation must have a fresh key and meet the same grounding requirements.

| claim_key | Passage to quote |
|---|---|
| funding | Approved funding entry including client, status and amount |
| credit | Corresponding credit entry including name, account and amount |
| retaliation | Statement of the employment claim including Party-19D6's ID |
| coverage | Carrier's express conclusion on whether it affords coverage |
| fraud | Case type through overall status on the docket |

Use a shared client for the two workbook citations if available, otherwise use representative entries. Keep legal authorities in the memo.
