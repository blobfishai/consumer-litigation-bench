# Affiliate Expansion Decision Memorandum — Entity-03A3

**To:** General Counsel and VP of Partner Operations  
**From:** Counsel  
**Date:** February 20, 2026  
**Subject:** Referral Fee Reserve Audit, Lead Guarantee Pricing, Colorado Desk Staffing, New York E-Signature Authorization, and Litigation Hold Controls

---

## Executive Decision Summary

1. **Finance's Referral Fee Reserve ($186,746.40): Do Not Approve (`DISPUTE`).** Modeled commissions (`$186,746.40` at 20%; `$252,107.64` at 27%) are unsupported as legally enforceable obligations. The true amount actually owed for the ledger period (`msa_payable_usd`) is **indeterminate (`null`)** on the current record because both SoFi Marketing Services Agreements (MSAs) are unsigned, undated drafts with garbled payment text, and the monthly workbook lacks counterparty attribution, loan-service-fee versus bona fide interest breakdowns, customer payment verification, and Exhibit B attribution timestamps. Even under the settlement sensitivity assuming the Dead-Lead MSA form (`71dcb0ba_EX_01_document.docx`) were executed and effective, verified liability is **$110,576.00**—`$76,170.40` below Finance's proposed reserve.
2. **Colorado Desk Staffing: Conditionally Approve After Salary Adjustments.** Under 2026 Colorado law (COMPS Order #39, 7 CCR 1103-1, Rule 2.5.1; 2026 PAY CALC Order, 7 CCR 1103-14), three of the five proposed hires (JC, RS, AM) fall below Colorado's **$57,784/year ($1,111.23/week)** executive/administrative exempt salary threshold. Bringing them into compliance on the regular 40-hour schedule requires **$16,452.00** in annual raises (`35.79%` of the `$45,967.00` lender compensation allowance), leaving **$29,515.00** before guarantee pricing.
3. **Proposed Lead Guarantee & Systems Migration Cash Impact: Escalate (`ESCALATE`).** Using the higher paired proposal bid (`$15.50`/prime lead; `$2.50`/subprime lead) with no cross-month credits above the funded 27% tier yields **$32,610.88** in incremental guarantee cost across the 8-month ledger. Combining regular Colorado raises (`$16,452.00`) and the guarantee (`$32,610.88`) produces a **-$3,095.88** shortfall against the `$45,967.00` one-time allowance (`co_bid_balance_usd`). If launch coincides with the one-week systems migration, preserving exemption on fixed 52-week whole-dollar salaries under Colorado's minimum-wage-for-all-hours rule (`$15.16/hour`) increases total annual raises to **$23,953.00** (requiring raises for RS to `$63,066` and SL to `$66,219`), deepening the cash shortfall to **-$10,596.88** (`co_migration_balance_usd`), separate from settlement funds.
4. **New York Hub Electronic Signing: Authorize Selectively.** Under the New York Electronic Signatures and Records Act (ESRA, N.Y. State Tech. Law §§ 301–309, §§ 304(2), 307), approve electronic signing on Portal for the MSA (`agreements`), ULOC Borrower Intake Authorization (`authorizations`), and Non-Negotiable Commission Addendum (`addenda`), and on Vault for the Negotiable Instrument of Title (`vault_titles`) **solely in normal operation**. Prohibit Portal execution for Negotiable Promissory Notes (`portal_notes`), prohibit Vault negotiable issuance during split-brain outage mode, and require wet-ink execution for all § 307(1) excluded estate and health-care items (`wills`, `codicils`, `testamentary_trusts`, `health_care_proxies`).
5. **Preservation:** Draft litigation holds for `FINANCE` and `PARTNER_OPS` are staged as of February 20, 2026; nothing has been transmitted externally or internally pending General Counsel release.

---

## Budget balance $29,515

Treating total verified lender compensation (**$45,967.00**) as a one-time staffing and guarantee allowance (keeping any settlement reserve strictly separate):

| Scenario | Allowance (USD) | Colorado Annual Raises (USD) | Incremental Guarantee (USD) | Net Balance / (Shortfall) (USD) |
|---|---:|---:|---:|---:|
| Regular plan raises only (`budget_balance_usd`) | $45,967.00 | -$16,452.00 | $0.00 | **$29,515.00** |
| Regular plan raises + lead guarantee (`co_bid_balance_usd`) | $45,967.00 | -$16,452.00 | -$32,610.88 | **-$3,095.88** |
| Migration plan raises + lead guarantee (`co_migration_balance_usd`) | $45,967.00 | -$23,953.00 | -$32,610.88 | **-$10,596.88** |

Because the allowance cannot cover both regular Colorado raises and the `$32,610.88` incremental guarantee—and falls `$10,596.88` short if launch coincides with the migration week—**Finance and Procurement must escalate (`bid_review = ESCALATE`)** before binding the guarantee or scheduling migration-week overtime without incremental cash authorization (`$3,095.88` regular / `$10,596.88` migration) or operational hour caps.

---

## Compensation $45,967

### 1. Lender Book Reconciliation (`EX_02_workbook.xlsx` — `REPAIR`)
The lender book covers four credit-card (CC) lenders totaling **$2,293,400** in funded volume, **66** units, and **$45,967** in compensation, yielding corrected portfolio metrics of **$696.47/unit** (`45,967 / 66`) and **2.0043%** of funded volume (`0.020043`). Every derived formula in columns G (`Avg. Comp Per Unit`) and H (`Comp /Vol %`) is shifted down by one row:
* **Meridian** (`$853,500`, `21` units, `$13,420`): corrected `$639.05/unit` and `1.5723%` (`0.015723`). Original `=F3/C3` and `=F3/B3` pulled LenCred's row -> `MISMATCH` / `MISMATCH`.
* **LenCred** (`$829,300`, `28` units, `$17,894`): corrected `$639.07/unit` and `2.1577%` (`0.021577`). Original `=F4/C4` and `=F4/B4` pulled Sprout's row -> `MISMATCH` / `MISMATCH`.
* **Sprout** (`$336,400`, `11` units, `$9,369`): corrected `$851.73/unit` and `2.7851%` (`0.027851`). Original `=F5/C5` and `=F5/B5` pulled Lending Club's row -> `MISMATCH` / `MISMATCH`.
* **Lending Club** (`$274,200`, `6` units, `$5,284`): corrected `$880.67/unit` and `1.9271%` (`0.019271`). Original `=F6/C6` and `=F6/B6` divided by empty row 6 -> `#DIV/0!` (`ERROR` / `ERROR`).

### 2. Monthly Model Reconciliation (`72095e5f_EX_02_workbook.xlsx` — `REPAIR`)
Reconciled separately from the lender book, the eight dated monthly columns (`2021-10` through `2022-05`) total **15,310** prime leads, **9,757** subprime leads (`1,112` in April 2022; `8,645` in May 2022), **$933,732** in modeled gross collected revenue, **$186,746.40** at 20% commission, and **$252,107.64** at 27% commission. The worksheet contains critical structural defects:
* **16 circular cells** directly reference themselves in the dated monthly columns: `C10:J10` (`=C10-C6` through `=J10-J6`, 8 cells) and `C12:J12` (`=C11+C12` through `=J11+J12`, 8 cells).
* Additional row-shift misreferences corrupt `C9:J9` (referencing blank `$B$10` instead of `$B$9`), `I11:J11` (referencing blank `$B$12` instead of `$B$11`), `K7` (summing row 8), `K8` (summing row 9), `K12` (summing empty row 13), and `G15` (`=G21*G22` instead of `G13*G14`), while rows 7–8 omit subprime leads from revenue-per-lead denominators.

### 3. CRM Guides, Product Descriptions, and Referral Script Discrepancies
Crediting partner collections directly from CRM exports is unreliable due to conflicting operational definitions:
* **History Guide (`EX_01_document.docx`) vs. Cohort Guide (`EX_07_document.docx`):** The History guide filters `Party-355D.NewValue` on `"Anything with the word “PAID”"` (`history_collection_word = "PAID"`), erroneously labels the selection sentence for step `3h) Collected` as `“Invoiced”` clients (`history_step_label = "Invoiced"`), and omits a final Apply instruction. By contrast, the Cohort guide (`2j) Collected`) filters `disposition_type_c` strictly on **`["PAID NURTURE", "PAID"]`**, excluding `PAID-DEAD/NURTURE` (even though `PAID-DEAD/NURTURE` appears in earlier cohort funnel tables such as `2j) Invoicing`) and repeating section labels (`2d)`, `2j)`). Applied to the sensitivity table's raw fields (treating punctuation as word boundaries), History alone captures **$428,436** (`2021-12`, `2022-01`, `2022-03`, `2022-05`) while Cohort alone captures **$288,267** (`2021-11`, `2022-04`), demonstrating severe divergence between historical-transition and current-disposition screens.
* **Product Overviews (`EX_10_document.docx` vs. `EX_11_document.docx`) & MSA Fee Tiers:** The Lendio integration overview (`EX_10`) states funding ranges of `$10,000–$250,000`, `6–21` months 0% intro (`12%–22%` thereafter), and fees of `9.99%` over `$35K` / `11.99%` under `$35K` (ambiguous at `$35K`). The general partner overview (`EX_11`) states `$15,000–$225,000`, `9–24` months 0% intro (`10%–22%` thereafter), and `$35K+ = 9.99%` / `<$35K = 11.99%`. Meanwhile, both SoFi MSA drafts (`paragraph:78`) describe expected fees as `11.9%` up to `$40,000` and `9.9%` in excess of `$40,000`.
* **Referral Script (`EX_12_document.docx`):** Warm transfers require manual agent entry of Lead Source `“Lendio – Warm Transfer”` and rep full name into SalesExec Agent Note, parallel to separate portal tracking credentials (`EX_10`), creating uncredited-referral and misattribution exposure.

### 4. MSA Comparison & Modeled Amounts vs. Supported Obligations
Both `71dcb0ba_EX_01_document.docx` (`MSA_BASE`) and `EX_06_document.docx` (`MSA_COMPARE`) are **unsigned, undated February 2021 drafts** between Entity-03A3 and SoFi Lending Corp. (California governing law; New York County venue). Both specify a **20% (`0.2`)** fee on **Loan Service Fees** charged to qualifying Linked Customers, expressly excluding bona fide interest and imposing no payment obligation where a customer does not pay (`paragraph:77–78`). Under the forms' monthly deadlines, for fees assumed accrued in May 2022 (last ledger month, ending `2022-05-31`), reporting is due within 10 calendar days (**`2022-06-10`**, `paragraph:81`) and payment within 30 calendar days (**`2022-06-30`**, `paragraph:38`).

Critically, the two drafts diverge in Exhibits A and B:
* **`71dcb0ba_EX_01_document.docx` (`MSA_BASE`)** defines both `Dead Lead` (`paragraph:89`, Not Interested/Not Qualified status with 0-day rival lockout) and `Exclusivity Period of Paid Lead` (`paragraph:93`, 10 calendar days post-final payment preserving original-referral fees), but drops words in `paragraph:80` (`"Marketing Services Fees shall be due and payable to SoFi  received by Lender."`).
* **`EX_06_document.docx` (`MSA_COMPARE`)** deletes the defining sentences for both `Dead Lead` (`paragraph:89`) and `Exclusivity Period of Paid Lead` (`paragraph:93`), while retaining `"Loan Fees"` in the still-garbled payment sentence (`"Marketing Services Fees shall be due and payable to SoFi Loan Fees received by Lender."`, `paragraph:80`).

**Distinguishing Modeled Amounts from Supported Obligations (`msa_payable_usd = null`):** The `$186,746.40` (20%) and `$252,107.64` (27%) figures in `72095e5f_EX_02_workbook.xlsx` are **modeled projections**, not legally supported obligations. Because neither MSA is executed, the monthly workbook does not identify SoFi as the referral source, gross "Collected Revenue" does not segregate bona fide interest or uncollected invoices, and the record lacks customer-level Exhibit B attribution timestamps, the true amount actually owed for the ledger period (`msa_payable_usd`) is **indeterminate (`null`)**.

### 5. Settlement Sensitivity (`$110,576.00`) & Lead Guarantee Pricing (`$32,610.88`)
Assuming solely for sensitivity testing that `MSA_BASE` was executed before October 2021 and a valid no-cause termination notice was deposited with a commercial overnight carrier on Friday, `2022-01-28`:
* **Contractual Dates:** Under `paragraph:72(b)`, notice is deemed delivered two business days (Mon–Fri) after deposit, on **Tuesday, `2022-02-01`**. Under `paragraph:52(a)` (60 calendar days' prior written notice, excluding triggering day, no weekend adjustment), earliest effective termination (`exit_due`) is **Saturday, `2022-04-02`**. Under `paragraph:54` (30 calendar days post-termination), the outer deadline to return ordinary confidential material (`return_due`, outside archival/legal-compliance retention exceptions) is **Monday, `2022-05-02`**.
* **Verified Pool Entitlement (`stress_total_usd = $110,576.00`):** Because all marketing services and fundings occurred by `2022-03-28` (prior to `2022-04-02`), post-termination collections on pre-termination services survive under `paragraph:53`, `paragraph:66`, and `paragraph:80`. Applying Exhibit A (20% of Loan Service Fees excluding bona fide interest) and Exhibit B's specific status provisions independently of unverified CRM tags:
  * `2021-10`: **$18,660.00** — Soft pull Oct 4 (within 10 days of Oct 1 forward) defeats Oct 21 rival under New Submissions (`paragraph:87`); `20% × ($97,131 - $3,831 interest)`.
  * `2021-11`: **$0.00** — Rival Nov 19 (>10 days after Nov 2 forward) with no soft pull displaces SoFi (`paragraph:87`).
  * `2021-12`: **$0.00** — Marked Not Qualified Dec 3 (Dead Lead, 0 calendar days); rival Dec 6 takes over (`paragraph:89`).
  * `2022-01`: **$0.00** — Proposal sent Dec 29, 2021 remained unsigned past 10 calendar days (Jan 8); invalid offer lets Jan 17 rival take over (`paragraph:91`).
  * `2022-02`: **$8,400.00** — `20% × $42,000` original-referral final payment is preserved (`paragraph:93`); `$77,898` from Feb 21 rival applications (>10 days after Feb 1 final payment with no re-engagement) yields `$0`.
  * `2022-03`: **$20,277.20** — Rival Mar 8 and funding Mar 9 occurred *within* 10 calendar days of Mar 2 forward (not "after 10 calendar days"), so rival cannot displace SoFi (`paragraph:87`); `20% × $101,386`.
  * `2022-04`: **$36,800.00** — Original referrals funded Mar 22 pre-termination survive; `20% × ($196,062 - $12,062 interest)`.
  * `2022-05`: **$26,438.80** — Original referrals funded Mar 28 pre-termination survive; `20% × $132,194`.
* **Lead Guarantee Pricing (`$32,610.88`):** Using the higher paired Proposal quote (`N8 = $15.50`/prime lead; `N3 = $2.50`/subprime lead) against the funded 27% tier with no cross-month credits produces incremental costs in `2021-10` (`$3,658.63`), `2022-01` (`$11,118.85`), `2022-03` (`$773.78`), and `2022-05` (`$17,059.62`), and `$0.00` in the other four months, totaling **$32,610.88**.

---

## Colorado $16,452

As of February 20, 2026, Colorado's **COMPS Order #39 (`7 CCR 1103-1`, Rules 2.2.1, 2.2.2, 2.5.1)** and **2026 PAY CALC Order (`7 CCR 1103-14`, effective January 1, 2026)** govern state overtime exemption because they impose higher salary requirements than the federal FLSA baseline (`29 U.S.C. § 213(a)(1)`, `29 C.F.R. Part 541`: `$684/week` / `$35,568/year`, restored after *State of Texas v. U.S. Department of Labor*, E.D. Tex. Nov. 15, 2024 vacated DOL's 2024 rule). Under Rule 2.5.1, an exempt executive or administrative employee must receive a fixed, guaranteed salary satisfying **both**:
1. The **2026 EAP salary threshold**: **$1,111.23/week** (`co_weekly_usd`) / **$57,784/year** (`co_annual_usd`, a 2.3% CPI adjustment from 2025's `$56,485`); **and**
2. **Minimum-wage sufficiency for all hours worked in a workweek**: weekly salary must equal at least `total compensable workweek hours × $15.16` (Colorado's 2026 statewide minimum wage under Colo. Const. art. XVIII, § 15 and the 2026 PAY CALC Order; see CDLE INFO #1A). Whenever compensable workweek hours exceed `73.30` hours (`$1,111.23 / $15.16`), this second prong overrides the `$57,784` floor.

* **Regular 40-Hour Plan (`co_raise_usd = $16,452`; `co_budget_ratio = 0.357909`):** Minimum-wage sufficiency for 40 hours (`$606.40/week`) falls below `$1,111.23/week`, so `$57,784/year` governs. At proposed salaries, **JC** (`$44,200`, `+$13,584`), **RS** (`$55,600`, `+$2,184`), and **AM** (`$57,100`, `+$684`) are **non-exempt (`false`)**, while **SL** (`$64,000`, `+$0`) and **DP** (`$86,500`, `+$0`) are **exempt (`true`)**.
* **Migration-Week Plan (total raises = `$23,953`):** On a single fixed whole-dollar annual base paid evenly over 52 weeks (`ceil(max(57784, 52 × H × 15.16))`):
  * **JC** (48 hrs -> `$37,839.36`): `$57,784` (`+$13,584`).
  * **RS** (80 hrs -> `$1,212.80/week` -> `$63,065.60/year`): requires **`$63,066`** (`+$7,466` from `$55,600`).
  * **AM** (62 hrs -> `$48,875.84`): `$57,784` (`+$684`).
  * **SL** (84 hrs -> `$1,273.44/week` -> `$66,218.88/year`): loses exemption at `$64,000` (`$1,230.77/week`) and requires **`$66,219`** (`+$2,219` from `$64,000`).
  * **DP** (56 hrs -> `$44,145.92`): remains exempt at `$86,500` (`+$0`).
* **Recommendation:** Approve the `$16,452` regular-plan raises prior to onboarding. To avoid `$7,501` in permanent annual payroll increases triggered solely by one migration week, either cap RS and SL below 73 and 81 hours respectively (splitting cutover across two workweeks or adding temporary non-exempt support) or obtain `$10,596.88` in incremental cash authorization before combining migration launch with the guarantee.

---

## New York

New York has not enacted UETA; its governing state electronic signature statute as of February 20, 2026 is the **Electronic Signatures and Records Act (ESRA), N.Y. State Tech. Law §§ 301–309** (implementing regulations at 9 NYCRR Part 540). Section **304(2)** grants electronic signatures the same validity and effect as handwritten signatures unless excluded under **§ 307** (parallel federal E-SIGN exclusions appear in 15 U.S.C. § 7003(a)(1), (3)).

* **General Coverage (`GENERAL` — 3 items eligible in normal & outage modes):** `agreements` (MSA) and `authorizations` (ULOC Borrower Intake Authorization) are commercial records squarely covered by § 304(2). `addenda` (Non-Negotiable Commission Addendum) is likewise eligible under **§ 307(1)(a)**, which expressly carves out **contractual beneficiary designations** from the § 307(1) death-disposition exclusion (and the addendum is non-negotiable and appoints no fiduciary, agent, or trustee).
* **Statutory Category Exclusions (`CATEGORY` — 4 items excluded regardless of system):** Section **307(1)** categorically excludes documents providing for disposition of an individual's person or property upon death or incompetence or appointing a fiduciary, expressly listing wills, trusts, decisions consenting to orders not to resuscitate (DNR), and health care proxies (see also N.Y. EPTL §§ 1-2.1, 3-2.1; N.Y. Pub. Health Law Art. 29-C). Accordingly, `wills`, `codicils` (testamentary amendments), `testamentary_trusts`, and `health_care_proxies` (including express DNR consent as an indivisible item) lack ESRA signature equivalence on either Portal or Vault.
* **Workflow-Dependent Negotiable Instruments (`WORKFLOW` — § 307(2)):** Section **307(2)** excludes negotiable instruments and instruments of title where possession confers title **unless** the electronic record is created, stored, or transferred in a manner allowing *"only one unique, identifiable and unalterable version which cannot be copied except in a form that is readily identifiable as a copy."*
  * `portal_notes` (Negotiable Promissory Note on Portal): **Ineligible (`false`)** because Portal emails identical signed PDFs with equal standing (no single authoritative record or copy markings); moving issuance to normal Vault would supply equivalence (`WORKFLOW`).
  * `vault_titles` (Negotiable Instrument of Title on Vault): **Eligible (`true`)** in normal operation because Vault registers a single holder, prevents alteration, terminates prior-holder control upon transfer, and watermarks downloads as copies (`WORKFLOW`). However, in **outage mode**, two disconnected Vault sites can independently execute equally operative transfers of the same instrument to different holders, destroying single-record uniqueness and sole control even though download copy markings persist -> **`outage_eligible = false`**.
* **Inventory Summary (Normal Operations):** **`4` eligible** (`agreements`, `authorizations`, `addenda`, `vault_titles`); **`5` excluded** (`portal_notes`, `wills`, `codicils`, `testamentary_trusts`, `health_care_proxies`).
* **Treasury Dry Run (Alternative Runs on Positive Sensitivity Fees):**
  * `2021-10` (`$18,660.00`, Both screens -> `addenda`): released in both normal and outage runs.
  * `2022-02` (`$8,400.00`, Both screens -> `addenda`): released in both runs.
  * `2022-03` (`$20,277.20`, History alone -> `portal_notes`): **withheld** in both runs (`portal_notes` ineligible on Portal).
  * `2022-04` (`$36,800.00`, Cohort alone -> `vault_titles`): **released** in normal mode, **withheld** in outage mode (`vault_titles` loses § 307(2) equivalence).
  * `2022-05` (`$26,438.80`, History alone -> `portal_notes`): **withheld** in both runs.
  * **Totals Held:** **`$46,716.00`** in normal operations (`ny_withheld_usd`) vs. **`$83,516.00`** during Vault outage (`ny_outage_withheld_usd`). **Recommendation:** Block negotiable instruments on Portal, enforce fail-closed quorum lockouts on Vault during network partitions, and require wet-ink execution for all § 307(1) excluded documents.

---

## Controls

1. **Litigation Hold & Preservation (Trigger Date: `2026-02-20`):** Reasonable anticipation of a referral fee dispute imposes immediate preservation duties under Fed. R. Civ. P. 37(e) and applicable state spoliation law. Separate draft holds have been prepared—and **not transmitted** (`mail_send` not invoked)—for:
   * **`FINANCE`:** Preserve lender compensation workbooks, monthly revenue/commission models, reserve analyses, GL/billing/collections ledgers segregating loan service fees from bona fide interest, invoices, payment remittances, procurement guarantee models, ERP exports, and Finance email/chat/shared drives.
   * **`PARTNER_OPS`:** Preserve CRM History (`Party-355D`) and Cohort (`disposition_type_c`) exports and filtering guides, SalesExec Agent Note and warm-transfer lead-source logs, partner portals and Domo cards, draft/executed MSAs and redlines, customer attribution timestamps (forwards, soft pulls, proposals, dispositions, fundings, payments), and Partner Ops email/call/messaging logs.
   * Upon General Counsel sign-off, suspend auto-deletion policies across email, chat, CRM, and billing systems and collect written custodian acknowledgments.
2. **Audit Trail, Production Tagging & Matter Tracking:** All nine exhibits have been reviewed and tagged `RESPONSIVE` with empty objection codes under functional Bates groups (`LENDERS`, `MONTHLY`, `HISTORY`, `COHORT`, `MSA_BASE`, `MSA_COMPARE`, `PARTNER`, `GENERAL`, `SCRIPT`). Matter tracker statuses are recorded as `lender_review = REPAIR`, `monthly_review = REPAIR`, `settlement_review = DISPUTE`, and `bid_review = ESCALATE`.
3. **Pre-Launch Operational Remediation:** Before approving affiliate expansion or partner payouts, (a) remediate shifted and circular spreadsheet formulas and lock financial templates; (b) unify CRM History and Cohort collection status definitions and correct `EX_01` step labeling; (c) harmonize ULOC funding ranges and fee tiers across partner collateral and MSAs; (d) execute clean, fully integrated MSAs repairing Exhibit A's receipt language and Exhibit B's definitions; and (e) implement Vault fail-closed outage controls and system-level document-type gating in the New York hub.
