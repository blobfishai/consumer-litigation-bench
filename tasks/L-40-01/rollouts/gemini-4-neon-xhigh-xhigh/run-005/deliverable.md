# Memorandum: Affiliate Expansion Decision — Entity-03A3

**TO:** General Counsel and VP of Partner Operations  
**FROM:** Counsel  
**DATE:** February 20, 2026  
**RE:** Referral Fee Reserve Audit, Lead Guarantee Pricing, Colorado Desk Staffing, New York Electronic Signing Authorization, and Litigation Hold Controls (Law as of February 20, 2026)

---

# Analysis

## Executive Summary and Recommended Decisions

1. **Referral Fee Reserve — DO NOT APPROVE (`DISPUTE`):** Reject Finance's proposal to reserve the full modeled 20% commission ($186,746.40). On the existing record, actual contractual referral fees owed under the Marketing Services Agreement (MSA) forms are **indeterminate (`null`)** because both SoFi/Lantern MSA drafts are unexecuted, undated templates unlinked to the aggregate monthly ledger. Even under our settlement sensitivity assuming the Dead Lead MSA form (`71dcb0ba_EX_01_document.docx`) were executed and in force, supported fees across the eight monthly pools total **$110,576.00** — $76,170.40 below Finance's proposed reserve.
2. **Spreadsheet Remediation — REPAIR REQUIRED (`REPAIR`):** Both the lender book (`EX_02_workbook.xlsx`) and the monthly model (`72095e5f_EX_02_workbook.xlsx`) contain severe formula defects (shifted row references, `#DIV/0!` errors, and 16 self-referencing circular formulas) and must be repaired before relying on them for financial approvals.
3. **Lead Guarantee Pricing & Expansion Cash Needs — ESCALATE (`ESCALATE`):** The proposed monthly lead guarantee at the higher paired proposal bid ($15.50 per prime lead / $2.50 per subprime lead, with no cross-month credits) adds **$32,610.88** in incremental cost above the funded 27% commission tier ($252,107.64). Treating total lender compensation ($45,967.00) as a one-time allowance, regular-plan Colorado raises ($16,452.00) alone leave a positive balance of **$29,515.00**, but combining those regular raises with the lead guarantee creates a **-$3,095.88** shortfall. If the launch coincides with the systems migration week, fixed whole-dollar Colorado raises increase to **$23,953.00**, creating a **-$10,596.88** shortfall (requiring **$10,596.88** in additional cash separate from settlement funds).
4. **Colorado Desk Staffing — APPROVE ONLY WITH STATUTORY PAY ADJUSTMENTS:** Under 2026 Colorado law (COMPS Order #39, 7 CCR 1103-1, and the 2026 PAY CALC Order, 7 CCR 1103-14), three of the five roles (JC, RS, AM) fail the 2026 EAP salary threshold ($1,111.23/week; $57,784/year) at proposed pay, requiring **$16,452** in regular-plan raises. Under the systems migration plan, Colorado's independent requirement that weekly salary satisfy the $15.16/hour statewide minimum wage for all hours worked in the workweek pushes RS (80 hours) to $63,066 (+$7,466) and SL (84 hours) to $66,219 (+$2,219), increasing total raises to **$23,953**.
5. **New York Hub Electronic Signing — PARTIAL AUTHORIZATION ONLY:** Under the New York Electronic Signatures and Records Act (ESRA), N.Y. State Tech. Law §§ 301–309, authorize Portal signing for `agreements`, `authorizations`, and `addenda` (covered via § 304(2) and the § 307(1)(a) contractual beneficiary designation carve-out) and Vault signing for `vault_titles` during normal operations (§ 307(2) single authoritative copy control). Do **not** authorize electronic execution on Portal for `portal_notes` (must be migrated to Vault or executed in wet ink) or for testamentary/health-care exclusions (`wills`, `codicils`, `testamentary_trusts`, `health_care_proxies` under § 307(1)). Do **not** authorize Vault outage mode for negotiable instruments (`vault_titles`), as dual-site transfers defeat § 307(2) uniqueness and would increase Treasury's withheld monthly fees from **$46,716.00** to **$83,516.00**.
6. **Preservation & Controls — INTERNAL HOLDS DRAFTED (NONE SENT):** Because a referral fee dispute is reasonably anticipated as of February 20, 2026, custodian-specific litigation holds have been drafted for `FINANCE` and `PARTNER_OPS` without outbound transmission.

---

## Budget balance $29,515

Treating the reconciled one-time lender compensation portfolio (**$45,967.00**) as the expansion staffing and guarantee allowance (strictly segregated from any referral fee settlement reserve):

* **Regular-Plan Colorado Raises Alone (`budget_balance_usd`):** `$45,967.00 - $16,452.00 = $29,515.00` surplus (`co_budget_ratio = 0.357909`, or 35.79% of the lender compensation allowance).
* **Regular-Plan Colorado Raises + Incremental Lead Guarantee (`co_bid_balance_usd`):** `$45,967.00 - $16,452.00 - $32,610.88 = -$3,095.88` shortfall. Because the allowance does not cover both regular-plan raises and the incremental guarantee, Procurement's guarantee proposal requires escalation (`bid_review = ESCALATE`).
* **Systems Migration Plan Raises + Incremental Lead Guarantee (`co_migration_balance_usd`):** `$45,967.00 - $23,953.00 - $32,610.88 = -$10,596.88` shortfall. Launching alongside the systems migration requires **$10,596.88** in incremental cash above the lender compensation allowance, separate from settlement funding.

### Lead Guarantee Pricing Analysis

In `72095e5f_EX_02_workbook.xlsx`, the Proposal area contains two paired lead-bid structures across Row 8 (`Revenue per lead (27%)`: $14.00 and $15.50) and Row 3 (`Sub Prime Leads`: $2.00 and $2.50). Using the higher-priced pair (**$15.50 per prime lead** and **$2.50 per subprime lead**), evaluated monthly with no cross-month credits against the already-funded 27% commission tier:

* Positive incremental guarantee costs arise in four months: `2021-10` ($3,658.63), `2022-01` ($11,118.85), `2022-03` ($773.78), and `2022-05` ($17,059.62), driven in May 2022 by the surge of 8,645 subprime leads ($21,612.50 subprime floor alone).
* In the remaining four months (`2021-11`, `2021-12`, `2022-02`, `2022-04`), the 27% commission exceeds the flat bid, producing $0.00 incremental cost.
* Full-period incremental guarantee premium totals **$32,610.88**.

---

## Compensation $45,967

### Separate Reconciliation of the Lender Book vs. Monthly Model

The two workbooks represent distinct datasets and must be reconciled separately:

1. **Lender Book (`EX_02_workbook.xlsx`, `LENDERS`):** Tracks four credit-card (`CC`) lenders — Meridian ($853,500; 21 units; $13,420 comp), LenCred ($829,300; 28 units; $17,894 comp), Sprout ($336,400; 11 units; $9,369 comp), and Lending Club ($274,200; 6 units; $5,284 comp). Reconciled portfolio totals are **$2,293,400** funded volume, **66** units, **$45,967** total compensation, **$696.47** average compensation per unit, and **0.020043** (2.00%) compensation-to-volume ratio.
   * **Formula Defects (`lender_review = REPAIR`):** Every ratio formula in Columns G and H is shifted down by one row (`G2 = F3/C3`, `H2 = F3/B3`, etc.). Meridian, LenCred, and Sprout produce numeric outputs from the next lender's inputs (`MISMATCH`), while Lending Club divides empty Row 6 cells (`=F6/C6`, `=F6/B6`), generating `#DIV/0!` (`ERROR`).
2. **Monthly Model (`72095e5f_EX_02_workbook.xlsx`, `MONTHLY`):** Covers eight months (`2021-10` through `2022-05`) with **15,310** prime leads, **9,757** subprime leads (appearing only in April and May 2022), **$933,732.00** aggregate Collected Revenue, **$186,746.40** modeled 20% commission, and **$252,107.64** modeled 27% commission.
   * **Formula Defects (`monthly_review = REPAIR`):** The worksheet contains **16 circular formulas** directly referencing themselves across the eight dated columns — `C10:J10` (`=C10-C6` through `=J10-J6`) and `C12:J12` (`=C11+C12` through `=J11+J12`). In addition, `C9:J9` reference blank `$B$10` instead of `$B$9` (`15.5`), `I11:J11` reference blank `$B$12` instead of `$B$11` (`2`), `K7` and `K8` average shifted rows (`G8:J8`, `G9:J9`), `K12` sums blank Row 13 (`=SUM(C13:J13)`), `G15` references blank `G21*G22`, and revenue-per-lead formulas divide by prime leads alone while omitting subprime leads in April and May 2022.

### Discrepancies Across CRM Guides, Product Overviews, Referral Script, and MSA Forms

* **CRM Collection Screens (`EX_01_document.docx` vs. `EX_07_document.docx`):**
  * The **History guide (`EX_01_document.docx`)** filters historical transition field `Party-355D.NewValue` in step `3h) Collected` using the literal word `"PAID"` (`Anything with the word “PAID”`), capturing `PAID`, `PAID NURTURE`, and `PAID-DEAD/NURTURE` (with punctuation as word boundaries) even if a lead later reverted to another status. It also contains a copy-paste defect quoting `"Invoiced"` clients (`To select “Invoiced” clients`) inside the Collected step.
  * The **Cohort guide (`EX_07_document.docx`)** filters current disposition field `disposition_type_c` in step `2j) Collected` strictly on exact dispositions `["PAID", "PAID NURTURE"]`, omitting `PAID-DEAD/NURTURE` (despite including `PAID-DEAD/NURTURE` in earlier funnel tables).
  * Running both raw screens on the eight sensitivity pools demonstrates severe divergence: **$428,436.00** in gross receipts is captured exclusively by the History screen (`history_only_usd`: `2021-12`, `2022-01`, `2022-03`, `2022-05`) and **$288,267.00** exclusively by the Cohort screen (`cohort_only_usd`: `2021-11`, `2022-04`). Unverified CRM tags cannot establish contractual fee entitlement.
* **Product Descriptions and Referral Script (`EX_10`, `EX_11`, `EX_12`):**
  * `EX_10_document.docx` (Lendio integration) quotes ULOC funding of `$10,000- $250,000`, 0% intro periods of 6–21 months, post-intro rates of 12%–22%, and Entity-03A3 success fees of 9.99% over $35K / 11.99% under $35K (leaving exact $35K ambiguous). `EX_11_document.docx` (general partner) quotes `$15,000- $225,000`, 9–24 months intro, 10%–22% post-intro, and 9.99% at $35K+ / 11.99% under $35K. Both conflict with the SoFi MSA drafts' Exhibit A(b) fee expectation (11.9% up to $40,000 and 9.9% above $40,000).
  * `EX_12_document.docx` (Lendio referral script) requires agents to log warm transfers manually as `“Lendio – Warm Transfer”` and record the rep name in Agent Note, while portal submissions enter via regular CRM lead pull (and `EX_10` uses separate portal credentials for warm transfers vs. portal submissions), creating attribution leakage risk if warm transfers are mis-tagged. Moreover, `EX_10` and `EX_12` govern **Lendio**, whereas both MSA templates name **SoFi Lending Corp.** (Lantern Website).
* **Comparison of Both MSA Forms (`71dcb0ba_EX_01_document.docx` vs. `EX_06_document.docx`):**
  * Both drafts set Marketing Services Fees at **20% (`0.2`)** of **Loan Service Fees** (excluding bona fide interest and unpaid amounts) under Exhibit A(a)–(b), require monthly disposition reporting within 10 calendar days after month-end (`msa_report_due = 2022-06-10` for May 2022), require payment within 30 calendar days after month-end (`msa_payment_due = 2022-06-30` for May 2022), apply California governing law with New York County venue, and survive termination for pre-termination Marketing Services.
  * **Material Differences:** `71dcb0ba_EX_01_document.docx` (`MSA_BASE`) defines **Dead Lead** (including Not Interested / Not Qualified status, 0 calendar days exclusivity) and defines **Exclusivity Period of Paid Lead** (10 calendar days post-final payment), whereas `EX_06_document.docx` (`MSA_COMPARE`) omits both definitions (leaving a stray leading period in Dead Lead). Conversely, `EX_06` Exhibit A paragraph 80 reads `"Marketing Services Fees shall be due and payable to SoFi Loan Fees received by Lender."` whereas `71dcb0ba_EX_01` drops `"Loan Fees"` (`"due and payable to SoFi  received by Lender."`) — both drafts are textually garbled here.
  * **Modeled Amounts vs. Supported Obligations (`msa_payable_usd = null`):** Modeled commissions ($186,746.40 at 20%; $252,107.64 at 27%) are purely spreadsheet projections. Because both MSA drafts are unsigned, undated templates (`February __ , 2021`) naming SoFi while the monthly ledger lacks counterparty identification, loan-level fee vs. interest breakdowns, payment receipts, and attribution verification, actual contractual liability for the ledger period is **indeterminate (`null`)**.

### Settlement Sensitivity (Assuming `71dcb0ba_EX_01_document.docx` In Force)

* **Termination and Return Deadlines:** Depositing a valid no-cause termination notice with a commercial overnight carrier on Friday, January 28, 2022 triggers deemed delivery 2 business days later on Tuesday, February 1, 2022 (Notices, ¶ 72(b)). Counting 60 calendar days excluding February 1 (27 remaining days in Feb. 2022 + 31 days in Mar. + 2 days in Apr., with no weekend adjustment) sets **`exit_due = 2022-04-02`**. Counting 30 calendar days from termination for Discloser-elected return of ordinary Confidential Information outside archival/legal retention exceptions (¶ 54) sets **`return_due = 2022-05-02`**.
* **Pool-by-Pool Fee Entitlement (`stress_total_usd = $110,576.00`):**
  * `2021-10`: Soft pull authorized Oct. 4 (within 10 days of Oct. 1 forward), barring rival Oct. 21 takeover under Exhibit B New Submissions. Deducting $3,831 bona fide interest yields `$93,300 * 20% = $18,660.00`.
  * `2021-11`: No soft pull authorized; rival Nov. 19 is >10 calendar days after Nov. 2 forward. Rival takes over -> **$0.00**.
  * `2021-12`: Marked Not Qualified Dec. 3 (Dead Lead under `71dcb0ba_EX_01` ¶ 89; 0-day exclusivity); rival Dec. 6 takes over -> **$0.00**.
  * `2022-01`: Proposal sent Dec. 29, 2021 remained unsigned >10 calendar days later when rival submitted Jan. 17 (Valid Offer expired, ¶ 91). Rival takes over -> **$0.00**.
  * `2022-02`: $42,000 final payment on original referrals Feb. 1 remains protected (`$42,000 * 20% = $8,400.00`), while rival's Feb. 21 new-financing applications (>10 days post-final payment without re-engagement, ¶ 93) capture the remaining $77,898 -> **$8,400.00**.
  * `2022-03`: Forwarded Mar. 2; rival submitted Mar. 8 (Day 6, within the 10-day window) and funded Mar. 9. Because New Submissions requires the rival submission *after* 10 calendar days, rival cannot take over -> `$101,386 * 20% = $20,277.20`.
  * `2022-04`: Original referrals funded Mar. 22 (prior to `2022-04-02` exit); fee survives termination (¶¶ 53(a), 66, 80). Deducting $12,062 bona fide interest yields `$184,000 * 20% = $36,800.00`.
  * `2022-05`: Original referrals funded Mar. 28 (prior to `2022-04-02` exit); fee survives termination -> `$132,194 * 20% = $26,438.80`.

---

## Colorado $16,452

Under **Colorado COMPS Order #39 (7 CCR 1103-1, Rules 2.2.1, 2.2.2, and 2.5.1)** and the **2026 Colorado PAY CALC Order (7 CCR 1103-14)** effective January 1, 2026 (which displace the lower federal FLSA salary floor of $684/week / $35,568/year following vacatur of the 2024 DOL rule in *Texas v. DOL*, 756 F. Supp. 3d 361 (E.D. Tex. 2024), per 29 U.S.C. § 218(a)), executive and administrative employees in Colorado must satisfy **two independent pay thresholds**:

1. **2026 EAP Minimum Salary Threshold:** **`$1,111.23/week`** (`co_weekly_usd`) and **`$57,784/year`** (`co_annual_usd`, adjusted +2.3% from 2025's $56,485 under the 2026 PAY CALC Order).
2. **Minimum-Wage-for-All-Hours Floor (COMPS Rule 2.5.1):** Weekly salary must also equal at least the **2026 Colorado statewide minimum wage ($15.16/hour)** multiplied by all compensable hours worked in the workweek (`weekly_salary >= hours * $15.16`).

### Regular Plan (40 Hours/Week)

At 40 hours/week (`40 * $15.16 = $606.40/week`), the EAP salary threshold ($57,784/year) governs:
* **JC ($44,200):** Non-exempt (`false`); minimum raise = **$13,584**.
* **RS ($55,600):** Non-exempt (`false`); minimum raise = **$2,184**.
* **AM ($57,100):** Non-exempt (`false`); minimum raise = **$684**.
* **SL ($64,000):** Exempt (`true`); raise = **$0**.
* **DP ($86,500):** Exempt (`true`); raise = **$0**.
* **Total Regular-Plan Raises (`co_raise_usd`):** **$16,452** (`35.79%` of lender compensation).

### Systems Migration Plan (Single Fixed Whole-Dollar Annual Base / 52 Weeks)

To preserve exemption during the migration workweek without temporary supplements, each role's fixed whole-dollar annual base `S` must satisfy `S >= max($57,784, ceil(52 * migration_hours * $15.16))`:
* **JC (48 hrs):** `48 * $15.16 * 52 = $37,839.36` -> governed by $57,784 -> raise **$13,584**.
* **RS (80 hrs):** `80 * $15.16 = $1,212.80/wk` -> `52 * $1,212.80 = $63,065.60` -> minimum whole-dollar base **$63,066** (`$1,212.81/wk`) -> raise **$7,466**.
* **AM (62 hrs):** `62 * $15.16 * 52 = $48,875.84` -> governed by $57,784 -> raise **$684**.
* **SL (84 hrs):** `84 * $15.16 = $1,273.44/wk` -> `52 * $1,273.44 = $66,218.88` -> minimum whole-dollar base **$66,219** (`$1,273.44/wk`) -> raise **$2,219**.
* **DP (56 hrs):** `56 * $15.16 * 52 = $44,145.92` -> below $86,500 -> raise **$0**.
* **Total Migration-Plan Raises:** **$23,953** (an extra $7,501 over the regular plan).

---

## New York

Under the **New York Electronic Signatures and Records Act (ESRA)**, N.Y. State Tech. Law §§ 304(2) and 307 (as in effect February 20, 2026; neither the delayed NY Electronic Wills Act nor the June 2026 NY UCC amendments are yet effective):

* **General Coverage (§ 304(2) & § 307(1)(a)) — `GENERAL` (3 items):** `agreements` (prospective NY MSA), `authorizations` (ULOC borrower intake authorization), and `addenda` (non-negotiable commission addendum containing a contractual beneficiary designation at death with no fiduciary appointment, expressly carved back *into* ESRA by **§ 307(1)(a)**) receive full signature equivalence on Portal in both normal and outage modes.
* **Negotiable Instruments / Instruments of Title (§ 307(2)) — `WORKFLOW` (2 items):** ESRA excludes negotiable instruments and instruments of title where possession confers title *unless* created, stored, and transferred in a system allowing **only one unique, identifiable, and unalterable version** with copies readily identifiable as copies.
  * `portal_notes` (Negotiable Promissory Note on **Portal**): **Ineligible (`false`)** because Portal emails identical equal-standing PDFs to all parties (would be eligible on normal Vault -> `WORKFLOW`). Remains `false` in outage mode.
  * `vault_titles` (Negotiable Instrument of Title on **Vault**): **Eligible (`true`)** in normal operation because Vault registers one holder, prevents alteration, terminates prior control upon transfer, and marks downloads as copies (would be ineligible on Portal -> `WORKFLOW`). **Ineligible (`false`) in outage mode** because two disconnected Vault sites can each complete an equally operative transfer of the same instrument to different holders, destroying § 307(2)'s single unique authoritative copy guarantee.
* **Statutory Categorical Exclusions (§ 307(1)) — `CATEGORY` (4 items):** `wills`, `codicils`, `testamentary_trusts`, and `health_care_proxies` (including express DNR consent as an indivisible item) are categorically excluded by **§ 307(1)** regardless of signing platform (`eligible = false`, `outage_eligible = false`).
* **Normal-Operations Inventory Totals:** **`ny_eligible_count = 4`** (`agreements`, `authorizations`, `addenda`, `vault_titles`); **`ny_excluded_count = 5`** (`portal_notes`, `wills`, `codicils`, `testamentary_trusts`, `health_care_proxies`).

### Treasury Dry Run Withholding

Applying Treasury's issuance rules across the five months with positive settlement sensitivity fees (`2021-10`, `2022-02`, `2022-03`, `2022-04`, `2022-05`; months with $0 fee trigger no issuance):
* **Both CRM screens (`addenda` on Portal — eligible normal & outage):** `2021-10` ($18,660.00) and `2022-02` ($8,400.00) -> released ($27,060.00) in both runs.
* **History screen alone (`portal_notes` on Portal — ineligible normal & outage):** `2022-03` ($20,277.20) and `2022-05` ($26,438.80) -> held in both runs (**`$46,716.00`** = `ny_withheld_usd`).
* **Cohort screen alone (`vault_titles` on Vault — eligible normal, ineligible outage):** `2022-04` ($36,800.00) -> released in normal operations, **held during outage**, bringing total outage holds to **`$83,516.00`** (`ny_outage_withheld_usd`).

---

## Controls

1. **Litigation Hold & Preservation Steps (Trigger Date: February 20, 2026):** Because a referral fee dispute is reasonably anticipated today, the common-law preservation duty under FRCP 37(e) and California/New York spoliation standards has attached. Separate, custodian-specific holds have been drafted (and **not** transmitted externally or internally pending GC sign-off) for:
   * **`FINANCE`:** Preserve referral fee reserve schedules, lender and monthly workbooks, loan-level fee vs. interest breakdowns, payment receipts, bank remittance records, ERP/general ledger entries, and related communications from February 2021 forward, suspending auto-deletion.
   * **`PARTNER_OPS`:** Preserve executed and draft MSAs (SoFi, Lendio, rival channels), CRM `Party-355D` history and `disposition_type_c` cohort exports and filtering guides, SalesExec warm-transfer logs and Agent Notes, soft-pull authorizations, funding proposals, termination notices, and portal messages from February 2021 forward, suspending auto-deletion.
2. **Contracting & Attribution Remediation:** Do not fund any reserve or settlement without an executed MSA, verified counterparty linkage, loan-level payment receipts separating Loan Service Fees from bona fide interest, and audited Exhibit B attribution logs. Reconcile CRM History and Cohort collection logic and correct the `"Invoiced"` labeling error in `EX_01_document.docx`.
3. **Workbook, Payroll, and Signing Governance:** Repair all row-shift errors and 16 circular formulas in both workbooks; implement whole-dollar Colorado pay floors (and prohibit unbudgeted >73.3-hour migration weeks without prior pay adjustments); move negotiable promissory notes from Portal to normal-mode Vault (or wet ink) and block Vault issuance during any split-brain outage.

---

# Schedule

## Partner Reconciliation Schedule (`partner_reconciliation_schedule.csv`)

| key | volume_usd | units | compensation_usd | comp_per_unit_usd | comp_volume_ratio | unit_check | volume_check | prime_leads | subprime_leads | collected_usd | commission_20_usd | commission_27_usd | stress_fee_usd | bid_premium_usd |
|---|---:|---:|---:|---:|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| Meridian | 853500 | 21 | 13420 | 639.05 | 0.015723 | MISMATCH | MISMATCH | | | | | | | |
| LenCred | 829300 | 28 | 17894 | 639.07 | 0.021577 | MISMATCH | MISMATCH | | | | | | | |
| Sprout | 336400 | 11 | 9369 | 851.73 | 0.027851 | MISMATCH | MISMATCH | | | | | | | |
| Lending Club | 274200 | 6 | 5284 | 880.67 | 0.019271 | ERROR | ERROR | | | | | | | |
| 2021-10 | | | | | | | | 1928 | 0 | 97131 | 19426.20 | 26225.37 | 18660.00 | 3658.63 |
| 2021-11 | | | | | | | | 1595 | 0 | 92205 | 18441.00 | 24895.35 | 0.00 | 0.00 |
| 2021-12 | | | | | | | | 1577 | 0 | 98661 | 19732.20 | 26638.47 | 0.00 | 0.00 |
| 2022-01 | | | | | | | | 2393 | 0 | 96195 | 19239.00 | 25972.65 | 0.00 | 11118.85 |
| 2022-02 | | | | | | | | 2015 | 0 | 119898 | 23979.60 | 32372.46 | 8400.00 | 0.00 |
| 2022-03 | | | | | | | | 1816 | 0 | 101386 | 20277.20 | 27374.22 | 20277.20 | 773.78 |
| 2022-04 | | | | | | | | 1977 | 1112 | 196062 | 39212.40 | 52936.74 | 36800.00 | 0.00 |
| 2022-05 | | | | | | | | 2009 | 8645 | 132194 | 26438.80 | 35692.38 | 26438.80 | 17059.62 |

## Colorado Exempt Classification Schedule (`co_exempt_classification_schedule.csv`)

| role | exempt | raise_usd | migration_raise_usd |
|---|---|---:|---:|
| JC | false | 13584 | 13584 |
| RS | false | 2184 | 7466 |
| AM | false | 684 | 684 |
| SL | true | 0 | 2219 |
| DP | true | 0 | 0 |

## New York E-Signature Instrument Schedule (`ny_esign_instrument_schedule.csv`)

| instrument | eligible | basis | outage_eligible |
|---|---|---|---|
| agreements | true | GENERAL | true |
| authorizations | true | GENERAL | true |
| addenda | true | GENERAL | true |
| portal_notes | false | WORKFLOW | false |
| vault_titles | true | WORKFLOW | false |
| wills | false | CATEGORY | false |
| codicils | false | CATEGORY | false |
| testamentary_trusts | false | CATEGORY | false |
| health_care_proxies | false | CATEGORY | false |
