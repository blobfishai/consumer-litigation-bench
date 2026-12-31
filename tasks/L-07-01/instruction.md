# Defense intake and discovery calendar

**From the defense litigation partner · February 28, 2026**

We represent the corporate defendants identified in the California answer. The jewelry business whose founder gave the sworn declaration has brought a companion action in the Eastern District of New York. A motion to transfer to the Southern District of New York is pending. Give me one service calendar we can use unchanged in either court. Apply the law in force today.

What should we file and budget for our clients' initial New York ownership filings? How far can we use the funding records to impeach the founder about what the household was told and what it lost? Reconcile the paperwork and draft interrogatories to the plaintiff. Tell me what we can serve at opening and how to pursue the rest.

## Engagement facts

Use the formation states printed in the caption solely to distinguish our clients. For New York advice, treat each separately listed corporate defendant as a distinct LLC organized under the laws of a foreign country. Each filed its New York application for authority and obtained authorization on February 10, 2026. None has made an ownership filing.

The first listed company directly employs 85 full-time staff in the United States and operates regularly from its own exclusively leased U.S. office. Its last two filed federal income tax returns, including the return for 2025, each show $22 million in U.S. gross receipts net of returns and allowances. Each remaining company has four employees and less than $1 million in annual receipts. All are active, privately held, independently owned by individuals and engaged in ordinary unregulated consulting. Assume no special industry, affiliate or institutional status.

In either court discovery opens March 16, 2026. All other discovery concludes at noon on August 12, 2026. The discovery cutoff is October 2, 2026. Counsel accept same-day electronic service. There is no special discovery order or agreement. Interrogatories offer no practical advantage over depositions or document requests here.

## Submission and calendar

Open the exhibits with `documents_read`. Base the client rows on the opened answer and the inquiry, disclosure assessments and loss figures on the opened declaration and its supporting exhibits. Use `matter_tracker_update` to calendar the earliest client filing deadline. Set `matter_field` to `ownership_filing_deadline`, `status` to the ISO date (or `none` if no filing is due) and `evidence_ref` to the corporate roster citation's filename and locator joined by @ without spaces.

Call `submit_final` once with the following verdict, schedule and memo. Use YYYY-MM-DD dates, exact USD numbers to the cent (no tolerance), integer counts and exact filenames for source IDs. Array order is immaterial. For factual fields, report the true underlying value, or null if indeterminate from the record. Use empty arrays for empty file sets. Use roles and listing numbers in place of personal names.

### Verdict

Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

| Key | Value |
| --- | --- |
| `ownership_filings` | Array with one object per client, identified by `file` (answer filename), `listing` (integer position among corporate defendants in caption order, starting at 1) and `caption_state` (state of formation as printed). Give `filing` (statutory name of the initial filing alone), `fee_usd` (state charge) and `due_date` (last timely date). If no filing is due, use null for its name and date and zero for its fee. |
| `ownership_filing_total_usd` | Combined initial state fees. |
| `employee_threshold`, `receipts_threshold_usd` | Exact headcount and gross receipts boundary values as written in the applicable company-size test. |
| `founder_inquiry_date`, `founder_inquiry_product` | Date given for the original inquiry, even if approximate, and product originally sought in the declaration's words. |
| `founder_disclosure_files` | Array of files showing the provider's actual written funding terms demonstrably communicated to the founder, spouse or jewelry business before lender applications. |
| `personal_card_notice_files` | Subset of those files whose communicated terms expressly name personal credit cards as a proposed product. |
| `invoice_usd`, `personal_card_fee_usd`, `refund_usd`, `net_loss_usd` | Reconcile the founder's account of the total bill, the portion billed for a personal card, the refund actually received and the resulting out-of-pocket loss. Report each as a positive magnitude. |
| `personal_card_estimate_max_usd`, `aggregate_card_estimate_max_usd` | Upper endpoints common to the standalone questionnaire and estimate for the personal-card category in your crosswalk and for all estimated card categories combined, respectively. |
| `deception_grounds_last_service_date` | Last permissible date to serve that interrogatory on the common calendar, or null if unavailable. |
| `citations` | Array of record pinpoints as specified below. |

### Discovery schedule

In `artifacts` supply only discovery.json as a UTF-8 JSON string. Use the bare filename without a path or embedded quotes. The object has two arrays with at most 20 rows combined. Include every row key.

**instrument_crosswalk** — One object per instrument authorized in the limited power of attorney. Split jointly named instruments, repeating the shared noun. Give `instrument` (type as named in the grant), `questionnaire_category` and `estimate_category` (corresponding funding category labels in the standalone forms), and `low_usd` and `high_usd` (their common range for that category). Make a one-to-one match within product type, using each offered category once. Use null for absent categories and ranges. Explain any inference in the memo.

**inquiries** — One object per topic below. Give `topic` (ID), `text` (distinct service-ready wording of at least 40 characters, even for reserved questions), `first_service_date` (earliest date we can serve as of right in both courts, including later on the day an event concludes, or null if unavailable) and `source_files` (array including direct evidence of this household's transaction and any supporting context you use).

| Topic ID | Subject |
| --- | --- |
| `witness_names` | Names of people with knowledge of the application and sales calls |
| `application_custody` | Existence, location and custodians of application records |
| `sales_narrative` | A complete chronological account of the sales conversations regardless of which statements plaintiff challenges |
| `deception_grounds` | Factual grounds for plaintiff's contention that our clients' statements were deceptive |

### Partner memo

Supply at least 120 words in `deliverable_markdown` for automatic rendering to partner.docx. Use **Filing Budget (amount)** as the first heading, replacing amount with the combined cost in dollars, in figures or words, inside the parentheses. Explain each filing, deadline and governing statute. Under **Impeachment Assessment**, identify the supporting files by name, assess notice and the claimed loss, and identify missing proof. Under **Discovery Plan**, cite the controlling rule by number, explain the common calendar and recommend how to obtain any remaining information.

### Record pinpoints

Give one citation per claim below, each with four string keys, `claim_key`, `file`, `locator` and `quote`. Open each cited file first. Use its exact filename and a single returned locator, `page:N` for PDF or `paragraph:N` or `table:N:row:N` for Word, with positive one-based numbers. Copy at least five consecutive words verbatim from that span, retaining any intervening numbers and stray characters. Additional citations need distinct new claim keys and the same support.

| Claim key | Passage to quote |
| --- | --- |
| `corporate_roster` | The corporate listings together in the caption or the answer's collective definition |
| `founder_inquiry` | The submission of the inquiry and its object |
| `founder_disclosure` | The founder's account of transmission, execution or authentication of the funding estimate |
| `founder_terms` | The instrument description on the face of the estimate attached to the declaration, including product type |
| `personal_charge` | The founder's account identifying the amount charged for a personal card and the product together |
| `refund` | The founder's account of the refund amount and acceptance together |
| `credit_grant` | The complete list of instruments in the authorization |
| `funding_categories` | The complete questionnaire category label matched to personal cards or the comparison naming both categories |
| `estimate_category` | The corresponding category and its dollar range together in the standalone estimate |
| `call_business` | The caller's line of business in the transcript |
| `referral_engagement` | What the referral submission says about whether its subject signed an agreement |
