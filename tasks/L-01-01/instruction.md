# Initial discovery and billing review

**From the litigation partner | E.D.N.Y. | February 20, 2026**

We represent Meridian Capital Advisory and Entity-03A3 LLC in a federal consumer-finance class action. We counterclaim for unpaid fees. I need a response position for our discovery conference and advice for Billing before it releases two scripts. Apply the law in force on 2026-02-20.

Plaintiff served the following interrogatories at the commencement of discovery. No stipulation, special order or individual practice changes the ordinary federal and local rules. No showing has been made that written discovery is more practical here. Address only whether each subject is proper at this stage.

| ROG | Demand |
| --- | --- |
| 1 | Name witnesses with knowledge relevant to the claims or defenses. |
| 2 | Identify custodians and locations of relevant documents. |
| 3 | Give the computation of damages sought on our fee counterclaim. |
| 4 | Narrate all facts behind each denial in the answer. |
| 5 | State all factual and legal grounds for the credit-repair defense. |
| 6 | Recite verbatim the scripts and disclosures delivered to callers. |

Review all ten exhibits for plaintiff's production requests. RFP 1 covers lead and prospect contact lists and historical funnel KPI reports. RFP 2 covers credit monitoring models, Calculator instructions and FEA or SFA operating issues. RFP 3 covers Verification Call staff duties and compensation. RFP 4 covers credit-repair offers, sales and referrals. Route by the file's principal subject. Explain what the repair materials support about the seller, the flow of funds and our remaining exposure.

For Billing, assess only the federal telemarketing rule governing consent to charge a preacquired account. Both are covered outbound consumer calls using credit card information already on file. Assume all other disclosures and obligations are satisfied.

- Workflow 1 offers a 14-day free credit-monitoring trial that automatically becomes a paid subscription unless cancelled. The agent explains the price, conversion and card to be billed. The consumer says yes and gives a ZIP code. Billing keeps only a 20-second audio clip of assent from a longer transaction.
- Workflow 2 charges an immediate, one-time fee without a trial. The agent specifies the fee and unambiguously identifies the card. The consumer expressly agrees to pay for the service using that card, supplies no account digits and is not recorded.

## Work product

Open every exhibit using documents_read or sheets_read. Before submission, use production_set_tag once per file with its full filename as item_id. Mirror responsiveness and bates_group from the schedule below. For objection_codes use both PII and CONFIDENTIAL for a consumer contact roster, even if masked. CONFIDENTIAL alone is optional on other responsive business materials. Use an empty array otherwise. Keep individual contact details out of the work product.

Call submit_final once with verdict, deliverable_markdown and artifacts. Use these two bare filenames as artifacts keys, each with UTF-8 CSV text, a header and one row per item in any order.

- interrogatory_objections.csv — six rows with header `rog,position`. Use integer demand numbers and ANSWER or OBJECT for the present scope decision.
- rfp_responsiveness_schedule.csv — ten rows with header `file,responsiveness,bates_group,contact_pii`. Use full filenames. For RESPONSIVE use RFP1 through RFP4, for NON_RESPONSIVE use NONE. Mark contact_pii Y for a roster with individual consumer contact fields and N otherwise. A business mailbox or generic instructions about data fields alone do not qualify.

Write the partner memo in deliverable_markdown (at least 120 words, rendered automatically as memorandum.docx). Use headings Discovery, Billing and Credit repair. Include the intake counts as “N responsive” and “N nonresponsive” with digits or words. Identify the Calculator and the repair payee by name. Explain the governing authorities, proposed responses, handling of sensitive material and any changes each script needs. Put the detailed figures in the verdict.

Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

| Keys | Meaning |
| --- | --- |
| local_subject_limit_applies, object_now | Boolean for a local subject restriction here and an array of the integer ROG numbers to object to on that basis |
| workflow_1_approved, workflow_2_approved | Booleans clearing the drafts as described for billing consent |
| workflow_1_min_digits, workflow_2_min_digits | Minimum account-number digits the customer must supply, integers, zero if no fixed minimum |
| workflow_1_full_audio, workflow_2_full_audio | Booleans indicating whether the rule requires making and keeping audio of the entire transaction |
| entity_sells_repair, repair_payee | Boolean for whether the written process describes Entity-03A3 as selling repair, and the direct payee's name as written |
| qualified_leads_2022, funded_2022_usd | Calendar-year totals for Qualified Leads and Funded Amount in historical actuals |
| monthly_signup_usd, package_conversion_pct | Subprime reforecast's general monthly sign-up revenue per signup and monitoring signup to package purchase assumption, using labeled inputs outside the monthly projections |
| pending_approved_usd, inquiry_entry_months | Pending Approved dollars in the applications review and the Calculator's lookback for individual inquiry entry in months |
| weekly_bonus_usd | Combined weekly quota and volume bonus for an eligible account manager with 20 scheduled clients and exactly 90% moved to paid. Use the stated quota tiers and the working example's volume grid. |
| responsive_count, contact_pii_files | Integer total responsive and array of full filenames marked Y |
| citations | Array of exhibit pinpoints as specified below |

Use JSON numbers, exact integers for counts and months, USD within $0.01, and percentages on a 0–100 scale within 0.01 percentage point. Lists are unordered and duplicate-free.

Each citation has string keys `claim_key`, `file`, `locator`, `quote`. Use the exact opened filename (the item ID). A locator is paragraph:N for Word, page:N for PDF or sheet:Name!A1 for a single workbook cell, using the exact sheet name and a positive one-based index. Quote at least five consecutive words verbatim from the identified span. Use a distinct claim_key for each citation, including any supplements.

Include these six keys. Quote the full relevant sentence or cell label for each.

- repair_sales — the statement of Entity-03A3's own credit-repair sales role
- repair_payment — the statement identifying where payment goes
- inquiry_entry — the instruction on the inquiry entry period
- vc_quota — the quota statement giving both rate and time window
- package_conversion — the label for the monitoring-to-package assumption
- volume_basis — the compensation workbook's statement of the performance measure
