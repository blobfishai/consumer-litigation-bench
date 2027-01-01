# Compliance Committee briefing

**From General Counsel · Internal review · 20 February 2026**

The Committee meets today to decide whether to pursue a California account, what privacy exposure to plan for and which District of Columbia offers can go forward with a non-compete. Advise us under the law in force on February 20, 2026. Keep the work internal. Send no mail, issue no notices and make no privilege log entries.

The briefing will circulate beyond the case team. In all work product and workspace entries, omit invoice numbers, account identifiers, personal names and initials, party aliases, contact details and names of lenders or credit products. Identify the account by exhibit filename, people by role and the workflow by system. Use aggregate billing figures. Keep channel names confined to the required verbatim workflow extract in the verdict.

## Decisions for the Committee

**Account and preservation.** Which record establishes the charges, how do the other pricing materials affect that conclusion and what remains payable? Reconcile the charges to payments and tell Finance whether to continue collection. Identify the workflow handoff we should preserve. Reconcile the media inventory to distinct sessions and explain the limits of the metadata. For this audit, treat exports with equal durations recorded within five seconds of each other as one session across formats. Preserve every file.

**California privacy.** Which entities qualify as businesses under California consumer privacy law? Each is an independent, unrelated for-profit company doing business in California. Each collects residents’ personal information directly and determines how and why to process it. None buys, sells or shares personal information. There are no joint ventures, voluntary certifications or exemptions. Gross revenues for the preceding calendar year were A $14,750,000, B $19,400,000, C $25,850,000 and D $31,200,000.

For a separate stress test, use the historical records to size allegations against one covered operator for conduct today. The agency alleges one unintentional violation per distinct session and one separate intentional violation per line of credit extended on the California bill. All consumers are adults. If the agency prevails, what are the maximum administrative fines per violation, by category and in total?

Also give the individual and aggregate private statutory damages ranges for one security incident today at the same operator. A failure to use reasonable security allowed unauthorized access to and theft of 45 California consumers’ unencrypted, unredacted full names and Social Security numbers. Assume all 45 succeed, satisfy all procedural prerequisites and have no greater actual damages. Keep this exposure separate from the administrative estimate.

**District hiring.** Which offers can include a prospective post-employment non-compete on compensation grounds? What minimum additional annual pay would each need for approval? Payroll needs the exact figures from the District Department of Employment Services’ public notice on non-compete clauses in force today. It cannot use projections.

The private employer expects these new salaried employees to work exclusively in the District, outside broadcasting. None is a partner or a casual babysitter. Each offer below is the entire annual compensation reasonably expected from this employer. All hires start March 23, 2026. For offers that clear review, give the hiring team the required lead time and last permissible date to provide the written covenant to the new hire. Assume compliant terms and disclosures in all other respects.

| Hiring group | Offers in USD |
| --- | --- |
| General, nonmedical | G1 $122,000 · G2 $153,000 · G3 $159,800 · G4 $188,000 |
| Licensed physicians, residency complete, primarily clinical | M1 $242,000 · M2 $266,500 · M3 $295,000 |

Our internal approval policy uses the general compensation standard for every G offer and the medical-specialist standard for every M offer. Apply these assignments in both structured outputs, including for candidates whose individual legal classification might differ. Explain any such distinction and the practical consequences in the memo.

## Matter workspace

Open all six exhibits with documents_read. Use production_set_tag for each, with its exact workspace filename as item_id, responsiveness RESPONSIVE and objection_codes an empty list. Assign bates_group by function using WORKFLOW for process guidance, PRICING for available terms, BILLING for actual charges and MEDIA for forensic logs. Keep any filename prefix shown in the workspace even if a document uses a shorter name internally.

We first reasonably anticipated a dispute today. Use litigation_hold_draft for custodian_id FULFILLMENT with that preservation_trigger_date (YYYY-MM-DD). In scope_summary describe the workflow systems, transaction and media to preserve through today in at least 15 characters.

Use matter_tracker_update for matter_field billing_balance with status PAID if fully satisfied or OPEN if still owing. Set evidence_ref to the exact billing_file followed by @ and the supporting page locator, with no spaces. Limit workspace changes to these entries.

## Submission

Call submit_final once with verdict, deliverable_markdown and artifacts. The system saves verdict.json, deliverable.md and the rendered memorandum.docx. Supply only the two text schedules below as artifacts.

Write a Committee memorandum of at least 120 words under `# Analysis` and `# Schedule`. Aim for one page. Give recommendations, governing authorities, exposure and key reasons. Include brief verbatim extracts in the analysis, identifying the billing and workflow records by exact filename and locator. Leave export details and offer calculations to the attachments.

Use descriptive, unlettered headings. Spell out jurisdictions in prose. Cite statutes by code and official publications by agency and subject. Omit case captions, locality lists and personal sign-offs.

In the schedule include a Markdown summary table with outer pipes and two separate headlines on their own lines. Use `Fine ceiling <amount>` for the combined administrative maximum and `Damages ceiling <amount>` for the aggregate private maximum. Replace each placeholder with the USD amount in digits or words immediately after its label.

### Verdict

Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

- For billing provide `billing_file` (exact filename of the record establishing the charges), `credit_lines` (count), `credit_base_usd` (total credit extended), `billing_rate` (decimal fraction), `credit_fees_usd` (total percentage charges), `application_fee_usd`, `package_fee_usd`, `invoice_total_usd` and `balance_due_usd` (after payments).
- For media provide `session_count` and `session_seconds` (combined running time of distinct sessions).
- For California coverage give `covered_entities` (array of qualifying IDs) and `revenue_threshold_usd` (statutory benchmark).
- For fines give `unintentional_cap_usd` and `intentional_cap_usd` per violation, `unintentional_max_usd` and `intentional_max_usd` as category totals and `admin_max_usd` as the combined maximum. For damages use `consumer_low_usd` and `consumer_high_usd` per consumer and `private_low_usd` and `private_high_usd` in aggregate.
- For the District give `dc_general_usd` and `dc_specialist_usd` (minimum qualifying annual compensation), `eligible_roles` (array of IDs clearing their pay screen) and `dc_gap_usd` (object mapping each of the seven IDs to its minimum annual increase, zero where none). Give the common delivery timetable in `dc_delivery_days` (minimum lead time in days) and `dc_delivery_by` (latest date, YYYY-MM-DD).
- Include `citations` as an array of objects with string fields `claim_key`, `file`, `locator` and `quote`. Each pin, including any supplemental one, needs a distinct key, the exact opened workspace filename and a contiguous verbatim extract from that locator. Use at least five words for prose. Copy each specified passage including punctuation and bullets. Line breaks may be spaces. Use the one-based locators from documents_read, `page:N` for PDF, `paragraph:N` for DOCX and `line:N` for plain text, with N a positive integer. Keep legal citations in the memo.

| Required claim_key | Passage to quote |
| --- | --- |
| workflow | The step posting the client link, including both systems |
| options | The staff success fee discount heading through the first percentage, including the bullet |
| billing | The invoice total through net payments, including both amounts |
| `recorded_<prefix>` | One entry per media log quoting its full recorded timestamp metadata line. Substitute the source SHA-256 prefix from inside that log for `<prefix>`. |

### Attachments

Attach two UTF-8 strings in artifacts using these bare filenames without embedded quotes or paths.

- media_audit_reconciliation.csv — three data rows with headers `file,sha256_prefix,size_bytes,duration_seconds,session_id`. Use the workspace filename and the underlying media’s prefix, byte count and duration from inside the log. For each export use the earliest recorded export’s source prefix in its session as session_id, including for a singleton.
- compliance_exposure_schedule.json — one array of eleven objects. Use exactly `id,threshold_usd,covered` for each entity and `id,threshold_usd,eligible,gap_usd` for each offer. Give each entity’s revenue benchmark and each offer’s applicable compensation minimum in `threshold_usd`. Use JSON booleans for business coverage and pay clearance. Report the same annual increases as in the verdict.

Use string IDs as printed, each once per applicable list or schedule, in any order. Use JSON numbers for amounts and measures, whole numbers for counts and days, and plain numeric CSV values. Report the exact published dollar benchmarks and annual pay gaps. USD tolerance is one cent. Counts, bytes, rates, dates and times are exact, with durations in seconds to hundredths.
