# Settlement review for plaintiffs’ counsel

We represent private plaintiffs in a parallel action in the U.S. District Court for the Central District of California. I need a settlement recommendation as of 2026-02-28. Our damages economist would count every completed Funding Estimate Agreement recipient entry in the enforcement record as a separate paying client. Can we defend that inference under federal expert evidence law? Reconcile the exports through 2025 and explain any difference between recipient and agreement counts. Compare the recorded pitch with the sales script and written service and billing policies. Tell me what proof would change your advice.

For settlement purposes, assume an enforceable ordinary private money judgment against the individual officer. What could we collect by levying today in California on the officer’s sole deposit account, a personal checking account? The judgment exceeds all modeled funds, even in the alternative below. Assume no competing liens, costs or additional exemptions. Use one average month of each reported entity-year’s net income as a separate hypothetical balance, floored at zero. Show the effect of a routine $700 debit clearing just before levy, with no overdraft. Explain what the record tells us about the officer’s own assets.

At mediation on 2025-02-28 the officer offered $3,200 cash at closing for a personal release. The officer renewed that offer today at the same price. Would execution have paid more at either mediation? Treat each mediation date as the date of an effective levy. Compare the highest recovery after the debit with cash at closing, holding all facts fixed except the enforcement date. Identify the governing authority and explain how the certainty of payment affects your recommendation.

Separately, test a potential lead from asset discovery. Assume instead that an identical judgment was entered by a California superior court. Use today’s highest modeled checking balance after the debit. The same officer also has $2,200 in ordinary personal savings at a different bank. We want to levy both accounts. Who, if anyone, must apply to court about allocation? For the dollar estimates, assume all necessary orders have been served and the court gives savings first priority for any protection. Keep this alternative out of the mediation comparison and the income schedule.

Open and review all ten exhibits through the matter tools. The review history must include each file. Use institutional roles and omit contact details. Submit once via `submit_final` with `verdict`, `deliverable_markdown` and `artifacts`. Use JSON integers for years, block numbers and counts and JSON numbers for known USD amounts. Round monthly balances half up to cents before modeling either levy. Counts and cents must be exact.

## Decision record

Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

- Identify the enforcement case in `forum` (federal district abbreviation), `plaintiff` (agency initials), `llc_states` (unique two-letter formation state codes) and `capacities` (natural person’s capacities as single words from the caption). Use unordered arrays for the last two.
- Give `pitch_matches_policy` (boolean for whether the recorded pitch and written policy agree about the cards’ line-of-credit capability), `script_standard_usd` and `script_offer_usd` (standard and discounted application fees in the script) and `policy_application_usd` (written underwriting/application fee).
- For expert admissibility give `burden_holder` (the generic role named in the federal rule or a short equivalent, independent of which side retained the witness), `proof_standard` (the rule’s operative phrase) and `reliable_application` (boolean for whether the exports alone establish reliable application to the proposed paid-client inference). Report all-years totals in `recipient_entries` (qualifying entries before pooling), `agreement_proxies` (distinct pooled agreements as defined below) and `paid_clients` (distinct paying clients in this population).
- Identify the income workbook in `income_file` by exact filename. Give `deposit_section` (California code section number for automatic account protection as a string, without subdivisions), `auto_exempt_usd` and `prior_auto_exempt_usd` (automatic deposit protection limits today and at the earlier mediation, respectively), `base_max_reachable_usd` (highest single recovery today before the debit) and `actual_balance_usd` (officer’s actual checking balance today).
- Include the memo’s settlement comparison in `cash_offer_usd` (amount offered at each mediation), `post_debit_spread_usd` (today) and `prior_post_debit_spread_usd` (earlier mediation). Each spread is the signed difference between the highest recovery after the debit and the cash offered on that date. Use a positive number if the levy pays more and a negative number if it pays less.
- For the two-bank alternative give `allocation_applicant` (party legally required to apply, by generic judgment enforcement role, or `none` if optional for everyone) and the amounts collectible from the respective banks in `checking_levy_usd` and `savings_levy_usd`.

For both `paid_clients` and `actual_balance_usd`, report the true underlying value, or null if indeterminate from the record.

Include `citations` as an array of objects with four string fields, `claim_key`, `file` (exact opened filename), `locator` and `quote`. Use each of the following keys once. Each supplemental citation must have its own distinct key.

| Claim key | Passage to support |
| --- | --- |
| caption | District and named plaintiff together |
| formation | Both LLC formation jurisdictions together |
| capacity | All capacities of the natural person together |
| pitch | Recorded card product and its stated line-of-credit capability |
| product_policy | Written position on that same card capability |
| script_price | Both scripted application prices |
| billing_time | Complete written rule on when fees may be charged |
| consent | Required consent to the billed amount and its timing relative to payment |

Copy at least five contiguous words verbatim from one tool span for every quote, including any supplemental support. Keep intervening transcript line numbers. Use one-based tool locators `page:N` for PDF and `paragraph:N` for DOCX. Follow tool pagination even if printed page numbers differ. Spreadsheet citations are optional. If used, cite one cell containing at least five words with `sheet:Name!A1` and the exact tab name. Discuss legal authorities in the memo and reserve this array for exhibit citations.

## Reconciliation

Supply review.json as UTF-8 JSON text in `artifacts`, using the bare filename. Provide one object with two arrays, at most 80 rows combined. Order is immaterial. Use unique years in `annual`, unique files within each year’s `recipients` and unique block-year pairs in `collection`.

- In `annual`, give one row per qualifying send `year`. Count every recipient type for the base Funding Estimate Agreement only, sent by year-end 2025, with Completed status and completion by December 31, 2025 inclusive. Include `recipients`, an array of objects containing `file` and `count` for every recipient export by exact filename, including zero counts. Identify a proxy by the sender name as displayed, including redaction markers, and full sent date and time as recorded. For that year report `proxies` (distinct across all exports), `shared_proxies` (distinct proxies in more than one export) and `signer_proxies` (distinct proxies with at least one Signer recipient).
- In each annual row account for all excess entries without double counting. Give `within_export_excess` (extra recipient entries beyond one per proxy in each file, summed across files) and `cross_export_excess` (additional file appearances of the same proxy beyond its first file, counted once per additional file). The breakdown must reconcile the recipient counts with the pooled count.
- In `collection`, model today’s levy only. Give one row per numeric net, including losses and zeroes. Report `block`, `year`, signed annual `net_usd`, modeled `balance_usd`, dollars actually protected from that balance in `protected_usd`, `reachable_usd` and `after_debit_reachable_usd`. Only the last field reflects the debit. Number the income blocks from 1 in source order, including blocks without numeric nets in the numbering. Treat the final unheaded year series as a separate block in year, gross, net order.

## Partner memo

Use `deliverable_markdown` for the memo rendered as memo.docx. Write at least 120 words total. Give each section its own heading as shown below. Include the headline figures in digits or words anywhere in the relevant section.

- Under **Expert Evidence**, give the all-years pooled count reported in `agreement_proxies`. Explain the admissibility standard, what the recording, script and policies establish, and how the reconciliation affects our damages demand.
- Under **Collection Exposure**, give today’s automatic protection limit in `auto_exempt_usd` and explain the governing law. Compare the peak recovery in `base_max_reachable_usd` and the best recovery after the debit with the offer. Address both mediation dates, the separate two-bank scenario and the limits of the financial evidence. Recommend a negotiating position.
