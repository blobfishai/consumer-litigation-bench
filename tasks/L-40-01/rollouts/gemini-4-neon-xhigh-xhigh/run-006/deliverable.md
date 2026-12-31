# Memorandum: Affiliate Expansion Decision | Entity-03A3

**To:** General Counsel; VP of Partner Operations  
**From:** Counsel  
**Date:** February 20, 2026  
**Re:** Referral Fee Reserve, Lead Guarantee Pricing, Colorado Desk Exemption, New York E-Sign Hub Authorization, and Preservation Controls  

## Executive Summary

Applying governing law as of February 20, 2026, we recommend the following actions:

1. **Do Not Approve Finance's $186,746.40 Referral Fee Reserve (`settlement_review = DISPUTE`):** Both Marketing Services Agreement (MSA) forms (`71dcb0ba_EX_01_document.docx` and `EX_06_document.docx`) are unsigned, undated drafts, and the monthly workbook (`72095e5f_EX_02_workbook.xlsx`) is an unverified aggregate model containing 16 circular self-referencing formulas without counterparty attribution, fee-versus-interest breakdowns, or Exhibit B verification. Actual enforceable liability for the ledger period (`msa_payable_usd`) is indeterminate (`null`). Even under the settlement sensitivity assuming the Dead Lead MSA form (`71dcb0ba_EX_01_document.docx`) was signed and in force, maximum verified fee exposure is **$110,576.00**—$76,170.40 below Finance's reserve.
2. **Escalate Procurement's Lead Guarantee (`bid_review = ESCALATE`):** Pricing the higher-priced proposal pair ($15.50 per prime lead / $2.50 per subprime lead) against the already-funded 27% commission with no cross-month credits produces **$32,610.88** in incremental cost. While the $45,967.00 lender compensation allowance covers regular-plan Colorado raises alone (+$29,515.00 balance), adding the guarantee creates a **-$3,095.88** shortfall under the regular plan and a **-$10,596.88** cash shortfall if launch coincides with the systems migration week.
3. **Adjust Colorado Salaries Before Start Date:** Under 2026 Colorado law (**COMPS Order #39, 7 CCR 1103-1, Rule 2.5.1**; **2026 PAY CALC Order, 7 CCR 1103-14**), three of five proposed salaries (`JC`, `RS`, `AM`) fall below the **$57,784/year** (**$1,111.23/week**) executive/administrative exempt threshold, requiring **$16,452.00** in raises on the regular 40-hour plan. If a single fixed whole-dollar annual base must also cover Colorado's **$15.16/hour** minimum-wage-for-all-hours rule during the systems migration week (`RS` at 80 hours, `SL` at 84 hours), total raises rise to **$23,953.00**.
4. **Conditionally Authorize New York E-Signing:** Under **New York's Electronic Signatures and Records Act (ESRA), N.Y. State Technology Law §§ 301–309**, only **4 of 9** assigned instruments (`agreements`, `authorizations`, `addenda`, and `vault_titles`) have signature equivalence in normal operations. Block `portal_notes` on Portal, block all four categorically excluded § 307(1) instruments (`wills`, `codicils`, `testamentary_trusts`, and `health_care_proxies` containing DNR consent), and prohibit Vault issuance during any disconnected dual-site outage.
5. **Preserve Evidence Internally Without Sending Communications:** Custodian-specific litigation hold drafts for `FINANCE` and `PARTNER_OPS` have been prepared with today's `2026-02-20` trigger date; nothing has been sent.

## Budget balance $29,515.00

Treating reconciled lender compensation (**$45,967.00**) as a one-time staffing allowance, funding one year of regular-plan Colorado exemption raises (**$16,452.00**, or 35.79% of lender compensation) leaves a positive budget balance of **$29,515.00** (`budget_balance_usd`).

Procurement's proposed monthly lead guarantee pays the partner each month the greater of the modeled 27% commission (already funded at $252,107.64 across `2021-10` through `2022-05`) and a flat bid across all leads using the higher-priced Proposal pair in `72095e5f_EX_02_workbook.xlsx` (`Sheet1!N8` = **$15.50** per prime lead on the 27% revenue-per-lead row; `Sheet1!N3` = **$2.50** per subprime lead on the subprime lead row), with no cross-month credits:

| Month | Prime Leads | Subprime Leads | 27% Commission (USD) | Flat Bid @ $15.50 / $2.50 (USD) | Incremental Cost (`bid_premium_usd`) |
|---|---:|---:|---:|---:|---:|
| 2021-10 | 1,928 | 0 | 26,225.37 | 29,884.00 | 3,658.63 |
| 2021-11 | 1,595 | 0 | 24,895.35 | 24,722.50 | 0.00 |
| 2021-12 | 1,577 | 0 | 26,638.47 | 24,443.50 | 0.00 |
| 2022-01 | 2,393 | 0 | 25,972.65 | 37,091.50 | 11,118.85 |
| 2022-02 | 2,015 | 0 | 32,372.46 | 31,232.50 | 0.00 |
| 2022-03 | 1,816 | 0 | 27,374.22 | 28,148.00 | 773.78 |
| 2022-04 | 1,977 | 1,112 | 52,936.74 | 33,423.50 | 0.00 |
| 2022-05 | 2,009 | 8,645 | 35,692.38 | 52,752.00 | 17,059.62 |
| **Total** | **15,310** | **9,757** | **252,107.64** | — | **32,610.88** |

- **Allowance minus regular raises alone (`budget_balance_usd`):** $45,967.00 − $16,452.00 = **+$29,515.00**.
- **Allowance minus regular raises and incremental guarantee (`co_bid_balance_usd`):** $45,967.00 − $16,452.00 − $32,610.88 = **-$3,095.88** (`bid_review = ESCALATE`).
- **Allowance minus migration-plan raises and incremental guarantee (`co_migration_balance_usd`):** $45,967.00 − $23,953.00 − $32,610.88 = **-$10,596.88**. Entity-03A3 requires **$10,596.88** in additional cash above the $45,967.00 allowance if launch coincides with the systems migration week, keeping referral fee settlement funds strictly separate.

## Compensation $45,967.00

### Separate Reconciliation of the Lender Book and Monthly Model

- **Lender Book (`EX_02_workbook.xlsx`, `lender_review = REPAIR`):** Tracks four credit-card (`CC`) funding lenders separately from the monthly model, totaling **$2,293,400.00** in volume, **66** units, **$45,967.00** in compensation, **$696.47** compensation per unit, and a **0.020043** (2.0043%) compensation-to-volume ratio. Every lender row's formulas in Columns G (`Avg. Comp Per Unit`) and H (`Comp /Vol %`) reference the row immediately below (`=F3/C3`..`=F6/C6` and `=F3/B3`..`=F6/B3`), yielding numeric `MISMATCH` results for Meridian, LenCred, and Sprout, and `#DIV/0!` `ERROR` values for Lending Club:

| Lender | Volume (USD) | Units | Comp (USD) | Corrected Comp/Unit | Corrected Comp/Vol | `unit_check` | `volume_check` |
|---|---:|---:|---:|---:|---:|---|---|
| Meridian | 853,500 | 21 | 13,420 | 639.05 | 0.015723 | MISMATCH | MISMATCH |
| LenCred | 829,300 | 28 | 17,894 | 639.07 | 0.021577 | MISMATCH | MISMATCH |
| Sprout | 336,400 | 11 | 9,369 | 851.73 | 0.027851 | MISMATCH | MISMATCH |
| Lending Club | 274,200 | 6 | 5,284 | 880.67 | 0.019271 | ERROR | ERROR |
| **Portfolio** | **2,293,400** | **66** | **45,967** | **696.47** | **0.020043** | — | — |

- **Monthly Model (`72095e5f_EX_02_workbook.xlsx`, `monthly_review = REPAIR`):** Covers 8 dated months (`2021-10` through `2022-05`) with **15,310** prime leads, **9,757** subprime leads, **$933,732.00** in gross Collected Revenue, **$186,746.40** under the modeled 20% commission tier, and **$252,107.64** under the modeled 27% commission tier. The sheet contains **16 circular self-referencing cells** across the dated monthly columns (`C10:J10` = `=C10-C6`..`=J10-J6` and `C12:J12` = `=C11+C12`..`=J11+J12`), along with shifted/broken references in `K7`, `K8`, `C9:J9` (pointing to empty `B10`), `I11:J11` (pointing to empty `B12`), `K12`, and `G15`.

### Implications of CRM Guides, Product Descriptions, and Referral Script

- **Conflicting CRM Guides:** The history guide (`EX_01_document.docx`, `3h) Collected`) filters `Party-355D.NewValue` on `Anything with the word “PAID”` (while erroneously labeling the selection sentence `"Invoiced"` clients), sweeping in `PAID-DEAD/NURTURE` and capturing **$428,436.00** exclusively (`2021-12`, `2022-01`, `2022-03`, `2022-05`). The cohort guide (`EX_07_document.docx`, `2j) Collected`) filters `disposition_type_c` strictly to exact dispositions `PAID NURTURE` and `PAID` (excluding `PAID-DEAD/NURTURE`), capturing **$288,267.00** exclusively (`2021-11`, `2022-04`). Neither CRM filter segregates Loan Service Fees from bona fide interest or proves Exhibit B channel priority.
- **Product Descriptions & Referral Script:** The Lendio overview (`EX_10_document.docx`) states ULOC funding ranges of **$10,000- $250,000** (intro 6–21 months; ongoing 12%–22%; fee 9.99% >$35K / 11.99% <$35K), whereas the general partner overview (`EX_11_document.docx`) states **$15,000- $225,000** (intro 9–24 months; ongoing 10%–22%; fee 9.99% $35K+ / 11.99% <$35K). Both diverge from MSA Exhibit A's expected fee tiers (11.9% up to $40,000 / 9.9% above $40,000). Additionally, the Lendio warm-transfer script (`EX_12_document.docx`) depends on manual agent logging (`Log Lead Source as “Lendio – Warm Transfer” for tracking` plus rep names in SalesExec agent notes), creating attribution leakage across overlapping referral channels.

### Comparison of MSA Forms and Modeled vs. Supported Obligations

Both MSA forms (`71dcb0ba_EX_01_document.docx` and `EX_06_document.docx`) are **unsigned, undated drafts** (`February __ , 2021`; blank signature blocks), governed by California law with exclusive New York County venue. Both specify a **20%** (`0.2`) Marketing Services Fee on Loan Service Fees (excluding bona fide interest and unpaid customer amounts), monthly reporting within 10 calendar days of month-end (**2022-06-10** for May 2022), and payment within 30 calendar days of month-end (**2022-06-30** for May 2022). However, `71dcb0ba_EX_01_document.docx` (`MSA_BASE`) defines `Dead Lead` (para. 89) and `Exclusivity Period of Paid Lead` (para. 93), whereas `EX_06_document.docx` (`MSA_COMPARE`) omits both definitions (leaving an orphaned period in para. 89). Both contain garbled payment-receipt language in Exhibit A para. 80 (`due and payable to SoFi  received by Lender` in `MSA_BASE` vs. `due and payable to SoFi Loan Fees received by Lender` in `MSA_COMPARE`).

**Modeled amounts must be distinguished from supported obligations.** Because neither MSA is executed and the monthly model lacks counterparty identification, verified customer fee-versus-interest splits, proof of actual collection by Lender, and Exhibit B attribution facts, the true underlying obligation for the ledger period (`msa_payable_usd`) is **indeterminate (`null`)**.

### Settlement Sensitivity (Assuming `MSA_BASE` Executed and In Force)

- **Termination & Return Deadlines:** Overnight notice deposited Friday `2022-01-28` is deemed delivered two business days later on Tuesday `2022-02-01` (Section 10 Notices, para. 72(b)). Sixty calendar days' prior no-cause notice (para. 52(a)) establishes `exit_due` = **2022-04-02**. Thirty calendar days from termination for return of ordinary confidential material outside archival/backup and legal-compliance exceptions (para. 54) establishes `return_due` = **2022-05-02**.
- **Verified Fee Entitlement (`stress_total_usd` = `$110,576.00`):**

| Cash Month | Gross (USD) | CRM Screens | Verified Contractual Rule Applied (`71dcb0ba_EX_01_document.docx`) | Stress Fee (USD) |
|---|---:|---|---|---:|
| 2021-10 | 97,131 | Both | Soft pull Oct 4 (within 10 days of Oct 1) defeats New Submissions takeover (para. 87); exclude $3,831 bona fide interest (para. 78): 20% × $93,300 | 18,660.00 |
| 2021-11 | 92,205 | Cohort only | Rival Nov 19 (>10 days after Nov 2) with no soft pull -> rival takeover under New Submissions (para. 87) | 0.00 |
| 2021-12 | 98,661 | History only | Marked Not Qualified Dec 3 (`Dead Lead`); after 0 calendar days, rival takes over Dec 6 (para. 89) | 0.00 |
| 2022-01 | 96,195 | History only | Proposal sent Dec 29, 2021 expired unsigned after 10 days (Jan 8); rival takes over Jan 17 under Valid Offer (para. 91) | 0.00 |
| 2022-02 | 119,898 | Both | 20% × $42,000 original referral protected; rival takes new financing Feb 21 (>10 days after Feb 1 final payment with no re-engagement, para. 93) | 8,400.00 |
| 2022-03 | 101,386 | History only | Rival Mar 8 is only 6 calendar days after Mar 2 (within 10-day window); New Submissions carveout fails despite no soft pull (para. 87): 20% × $101,386 | 20,277.20 |
| 2022-04 | 196,062 | Cohort only | Funded Mar 22 (prior to `2022-04-02` exit); fee survives termination (paras. 53, 66, 80); exclude $12,062 interest: 20% × $184,000 | 36,800.00 |
| 2022-05 | 132,194 | History only | Funded Mar 28 (prior to exit); fee survives termination (paras. 53, 66, 80): 20% × $132,194 | 26,438.80 |
| **Total** | **933,732** | — | **Dispute Finance's $186,746.40 reserve ($76,170.40 excess)** | **110,576.00** |

## Colorado $16,452.00

As of February 20, 2026, federal FLSA EAP salary minimums remain $684/week ($35,568/year) following vacatur of the 2024 DOL rule (*State of Texas v. DOL*, E.D. Tex. Nov. 15, 2024). Stricter Colorado law therefore governs (29 U.S.C. § 218(a); **COMPS Order #39, 7 CCR 1103-1, Rule 2.5.1**; **2026 PAY CALC Order, 7 CCR 1103-14**, effective January 1, 2026).

Under the 2026 PAY CALC Order, Colorado's EAP salary threshold is **$57,784/year** (**$1,111.23/week**) and the statewide minimum wage is **$15.16/hour**. **COMPS Order Rule 2.5.1** requires an executive or administrative employee's guaranteed salary to satisfy **both** (1) the $57,784/year ($1,111.23/week) salary threshold **and** (2) at least the $15.16/hour minimum wage for **all compensable hours worked in every workweek** (`annual_base >= ceil(hours * $15.16 * 52)` when paid evenly over 52 weeks as a single whole-dollar annual base):

| Role | Position | Proposed Base (USD) | Exempt (40-hr Regular) | Regular Raise (USD) | Migration Week Hours | Min-Wage Annualized Floor (USD) | Required Migration Base (USD) | Migration Raise (USD) |
|---|---|---:|---|---:|---:|---:|---:|---:|
| JC | Junior Affiliate Coordinator | 44,200 | false | 13,584 | 48 | 37,839.36 | 57,784 | 13,584 |
| RS | Partner Reporting Specialist | 55,600 | false | 2,184 | 80 | 63,065.60 | 63,066 | 7,466 |
| AM | Affiliate Account Manager | 57,100 | false | 684 | 62 | 48,875.84 | 57,784 | 684 |
| SL | Senior Partner Operations Lead | 64,000 | true | 0 | 84 | 66,218.88 | 66,219 | 2,219 |
| DP | Director of Affiliate Partnerships | 86,500 | true | 0 | 56 | 44,145.92 | 86,500 | 0 |
| **Total** | — | **307,400** | — | **16,452** | — | — | — | **23,953** |

Regular-plan raises total **$16,452.00** (`co_raise_usd`, `0.357909` of total lender compensation). Under the migration plan, `RS` (80 hours -> $1,212.80/week -> $63,066/year) and `SL` (84 hours -> $1,273.44/week -> $66,219/year; loses exemption at $64,000) push total raises to **$23,953.00**.

## New York

New York has not enacted UETA; electronic signature equivalence is governed by **New York's Electronic Signatures and Records Act (ESRA), N.Y. State Technology Law §§ 301–309**. Section 304(2) supplies signature equivalence unless excluded by **§ 307**. Under normal operations as assigned, **4 instruments are eligible** (`ny_eligible_count = 4`) and **5 are excluded** (`ny_excluded_count = 5`; `ny_excluded_classes` = `portal_notes`, `wills`, `codicils`, `testamentary_trusts`, `health_care_proxies`):

| Instrument | Assigned System | Normal Eligible | Basis | Outage Eligible | ESRA Authority & Operational Analysis |
|---|---|---:|---|---:|---|
| `agreements` | Portal | true | GENERAL | true | Commercial contract covered under § 304(2) |
| `authorizations` | Portal | true | GENERAL | true | Commercial intake authorization covered under § 304(2) |
| `addenda` | Portal | true | GENERAL | true | Non-negotiable; contractual beneficiary designation expressly carved out of § 307(1) exclusion by § 307(1)(a); appoints no fiduciary |
| `portal_notes` | Portal | false | WORKFLOW | false | Negotiable instrument excluded under § 307(2) because Portal emails identical PDFs with equal standing; Vault would cure in normal mode |
| `vault_titles` | Vault | true | WORKFLOW | false | Negotiable instrument of title meets § 307(2) single unique unalterable authoritative-version proviso on Vault in normal mode (Portal would fail); disconnected dual-site outage destroys uniqueness |
| `wills` | Portal | false | CATEGORY | false | Categorically excluded under § 307(1) (NY Electronic Wills Act is not effective as of Feb. 20, 2026 and does not alter ESRA Portal execution) |
| `codicils` | Portal | false | CATEGORY | false | Categorically excluded under § 307(1) as testamentary disposition |
| `testamentary_trusts` | Portal | false | CATEGORY | false | Categorically excluded under § 307(1) (trusts / fiduciary appointment / disposition upon death) |
| `health_care_proxies` | Portal | false | CATEGORY | false | Categorically excluded under § 307(1); submitted indivisibly with express consent to a DNR order, which remains expressly excluded under § 307(1) |

**Treasury Dry Run (Settlement Sensitivity Fees, No Rerouting):**
- `2021-10` ($18,660.00, Both -> `addenda`) and `2022-02` ($8,400.00, Both -> `addenda`): clear in normal and outage runs.
- `2022-03` ($20,277.20, History only -> `portal_notes`) and `2022-05` ($26,438.80, History only -> `portal_notes`): **held** in both normal and outage runs ($46,716.00).
- `2022-04` ($36,800.00, Cohort only -> `vault_titles`): clears in normal mode; **held** during Vault outage.
- `2021-11`, `2021-12`, and `2022-01`: $0.00 fees (no issuance).
- **Total Fees Held:** **$46,716.00** in normal processing (`ny_withheld_usd`) and **$83,516.00** during Vault outage (`ny_outage_withheld_usd`).

## Controls

Because Entity-03A3 reasonably anticipates a referral fee dispute as of **February 20, 2026**, counsel has executed internal audit, tracking, and preservation steps while sending **zero** communications (`mail_send` not invoked):

1. **Litigation Hold Drafts (`2026-02-20` Trigger Date):** Separate custodian-specific holds have been drafted for `FINANCE` (reserve workpapers, lender and monthly workbooks, ERP/GL/payment records, fee-versus-interest allocations, accounting emails/archives) and `PARTNER_OPS` (CRM `Party-355D` history and `disposition_type_c` cohort exports, SalesExec notes, portal/API lead timestamps, Lendio warm-transfer call logs/recordings, soft credit pull authorizations, funding proposals, Dead Lead records, product overviews, draft/signed MSAs, and email/chat/ticketing records). Upon GC sign-off, IT must suspend auto-deletion policies across all covered repositories.
2. **Audit Trail & Production Tagging:** All nine exhibits have been opened, verified, and tagged `RESPONSIVE` with empty `objection_codes` across functional Bates groups (`LENDERS`, `MONTHLY`, `HISTORY`, `COHORT`, `MSA_BASE`, `MSA_COMPARE`, `PARTNER`, `GENERAL`, `SCRIPT`).
3. **Matter Tracker & Pre-Launch Remediation:** Tracker fields updated to `lender_review = REPAIR`, `monthly_review = REPAIR`, `settlement_review = DISPUTE`, and `bid_review = ESCALATE`. Before any launch or reserve booking, Finance and Partner Operations must rebuild both broken Excel workbooks, verify whether any MSA was ever executed, unify CRM collection screens and product fee sheets, prohibit disconnected dual-site Vault transfers, and secure executive sign-off on Colorado raises and guarantee funding shortfalls.
