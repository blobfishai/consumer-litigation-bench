# MEMORANDUM

**TO:** General Counsel and VP of Partner Operations, Entity-03A3  
**FROM:** Counsel  
**DATE:** February 20, 2026  
**RE:** Affiliate Expansion Decision — Referral Fee Reserve, Lead Guarantee Pricing, Colorado Desk Staffing, New York E-Signature Authorization, and Litigation Hold Controls  

## Executive Summary

Applying governing federal, California, Colorado, and New York law in effect as of **February 20, 2026**, counsel advises as follows:

1. **Referral Fee Reserve — Do Not Approve (Dispute):** Reject Finance's proposal to reserve the full modeled 20% commission scenario ($186,746.40). On the evidentiary record, actual contractual liability under the SoFi Marketing Services Agreement (MSA) is **indeterminate (`null`)**: both MSA forms (`71dcb0ba_EX_01_document.docx` and `EX_06_document.docx`) are unsigned drafts, the monthly revenue workbook (`72095e5f_EX_02_workbook.xlsx`) is unattributed to any partner and contains 16 circular references plus pervasive misreferences, and no customer-level cash-receipt, interest-exclusion, or attribution ledger exists. Even under the settlement sensitivity assuming `71dcb0ba_EX_01_document.docx` was executed and terminated via overnight notice deposited Friday, January 28, 2022 (deemed delivered February 1, 2022; effective termination April 2, 2022; confidential return due May 2, 2022), verified fee liability is **$110,576.00**—$76,170.40 below Finance's reserve.
2. **Lead Guarantee Pricing & Cash Funding — Escalate:** Applying Procurement's higher paired bid ($15.50 per prime lead; $2.50 per subprime lead) with no cross-month credits adds **$32,610.88** in incremental cost above the already-funded 27% baseline ($252,107.64). Combined with regular-plan Colorado raises ($16,452.00), total incremental draws reach **$49,062.88**, exceeding the $45,967.00 lender compensation allowance by **$3,095.88** (`-$3,095.88`). If launch coincides with the systems migration week, Colorado raises increase to **$23,953.00**, total incremental draws rise to **$56,563.88**, and the cash shortfall widens to **$10,596.88** (`-$10,596.88`), separate from any settlement reserve.
3. **Colorado Desk — Conditional Approval:** Under Colorado COMPS Order #39 (7 CCR 1103-1, Rules 2.2.1, 2.2.2, 2.5.1) and the 2026 PAY CALC Order (7 CCR 1103-14), three of five proposed hires (JC, RS, AM) fail the 2026 exempt salary minimum ($57,784/year; $1,111.23/week). Approve staffing only with $16,452.00 in regular-plan annual base raises, and either cap migration-week hours below the $15.16/hour minimum-wage floor or fund $23,953.00 in annual base raises.
4. **New York Hub — Partial Authorization with Outage Lock:** Under New York ESRA (N.Y. State Tech. Law §§ 304(2), 307(1)–(2)), authorize **Portal** only for `agreements`, `authorizations`, and `addenda` (contractual beneficiary designation carve-in under § 307(1)(a)). Authorize **Vault** for negotiable instruments (`vault_titles`, and `portal_notes` only if migrated off Portal) exclusively during normal single-control operation with a mandatory fail-closed lock during any site disconnect. Maintain wet-ink execution for all § 307(1) excluded estate and health care documents (`wills`, `codicils`, `testamentary_trusts`, `health_care_proxies` with DNR consent).
5. **Preservation & Controls:** Drafted—without transmitting—separate custodian-specific litigation holds for `FINANCE` and `PARTNER_OPS` triggered February 20, 2026 under Fed. R. Civ. P. 37(e) and N.Y. CPLR 3126, recorded all four matter tracker dispositions, and tagged all nine responsive exhibits by functional Bates group.

---

## Budget balance $29,515.00

Treating reconciled lender compensation (**$45,967.00**) as a one-time staffing and pricing allowance—and segregating settlement reserves—produces the following cash requirements:

| Scenario | Allowance (USD) | CO Raises (USD) | Lead Guarantee Incremental Cost (USD) | Net Balance / (Shortfall) (USD) | Incremental Cash Needed Above Allowance |
|---|---:|---:|---:|---:|---:|
| Regular CO Plan Only | $45,967.00 | $16,452.00 | $0.00 | $29,515.00 | $0.00 |
| Regular CO Plan + Lead Guarantee | $45,967.00 | $16,452.00 | $32,610.88 | -$3,095.88 | $3,095.88 |
| Migration CO Plan + Lead Guarantee | $45,967.00 | $23,953.00 | $32,610.88 | -$10,596.88 | $10,596.88 |

**Lead Guarantee Pricing (`72095e5f_EX_02_workbook.xlsx`):** In `Sheet1` Columns M–N (`Proposal`), the two paired bids are Column M ($14.00/prime in `M8`, $2.00/subprime in `M3`) and Column N ($15.50/prime in `N8`, $2.50/subprime in `N3`). Using the higher-priced Column N pair monthly against the funded 27% baseline with no cross-month credits produces incremental premiums in October 2021 ($3,658.63), January 2022 ($11,118.85), March 2022 ($773.78), and May 2022 ($17,059.62), and $0.00 in the other four months, totaling **$32,610.88**. Because the $45,967.00 allowance does not cover regular raises plus the guarantee (`-$3,095.88`), `bid_review` is set to **ESCALATE**. Launching concurrently with the migration requires **$10,596.88** in additional cash above the $45,967.00 allowance ($56,563.88 combined raises and guarantee outlay), separate from any settlement reserve.

---

## Compensation $45,967.00

### 1. Lender Book Reconciliation (`EX_02_workbook.xlsx`)

Reconciled portfolio metrics across all four credit-card (`CC`) lenders are **$2,293,400.00** volume, **66** units, **$45,967.00** total compensation, **$696.47** compensation per unit (`$45,967 / 66 = $696.4697`), and **0.020043** (2.0043%) compensation-to-volume ratio. Every original formula in Columns G and H is shifted down one row (`=F{r+1}/C{r+1}`, `=F{r+1}/B{r+1}`), triggering **REPAIR** (`lender_review = REPAIR`):

| Lender | Volume (USD) | Units | Comp (USD) | Corrected Comp/Unit | Corrected Comp/Vol | Original Formula Check (Unit / Vol) |
|---|---:|---:|---:|---:|---:|---|
| Meridian | 853,500 | 21 | 13,420 | $639.05 | 0.015723 | MISMATCH (`=F3/C3`) / MISMATCH (`=F3/B3`) |
| LenCred | 829,300 | 28 | 17,894 | $639.07 | 0.021577 | MISMATCH (`=F4/C4`) / MISMATCH (`=F4/B4`) |
| Sprout | 336,400 | 11 | 9,369 | $851.73 | 0.027851 | MISMATCH (`=F5/C5`) / MISMATCH (`=F5/B5`) |
| Lending Club | 274,200 | 6 | 5,284 | $880.67 | 0.019271 | ERROR (`=F6/C6`, `#DIV/0!`) / ERROR (`=F6/B6`, `#DIV/0!`) |

### 2. Monthly Model Reconciliation (`72095e5f_EX_02_workbook.xlsx`)

Across October 2021 through May 2022 (`Sheet1!C1:J1`), the monthly book models **15,310** prime leads, **9,757** subprime leads, **$933,732.00** collected revenue, **$186,746.40** (20% commission), and **$252,107.64** (27% commission). Audit reveals **16** direct circular references in the dated monthly columns (`C10:J10` `=C10-C6`..`=J10-J6` and `C12:J12` `=C11+C12`..`=J11+J12`) plus widespread row-shift misreferences (`C9:J9` multiplying by blank `$B$10`, `I11:J11` multiplying by blank `$B$12`, `K7`, `K8`, `K12`, `G15`), requiring **REPAIR** (`monthly_review = REPAIR`).

| Month | Prime Leads | Subprime Leads | Collected (USD) | 20% Comm (USD) | 27% Comm (USD) | Stress Fee (USD) | Bid Premium (USD) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2021-10 | 1,928 | 0 | 97,131 | 19,426.20 | 26,225.37 | 18,660.00 | 3,658.63 |
| 2021-11 | 1,595 | 0 | 92,205 | 18,441.00 | 24,895.35 | 0.00 | 0.00 |
| 2021-12 | 1,577 | 0 | 98,661 | 19,732.20 | 26,638.47 | 0.00 | 0.00 |
| 2022-01 | 2,393 | 0 | 96,195 | 19,239.00 | 25,972.65 | 0.00 | 11,118.85 |
| 2022-02 | 2,015 | 0 | 119,898 | 23,979.60 | 32,372.46 | 8,400.00 | 0.00 |
| 2022-03 | 1,816 | 0 | 101,386 | 20,277.20 | 27,374.22 | 20,277.20 | 773.78 |
| 2022-04 | 1,977 | 1,112 | 196,062 | 39,212.40 | 52,936.74 | 36,800.00 | 0.00 |
| 2022-05 | 2,009 | 8,645 | 132,194 | 26,438.80 | 35,692.38 | 26,438.80 | 17,059.62 |

### 3. CRM Guides, Product Descriptions, and Referral Script Discrepancies

- **History Guide (`EX_01_document.docx`) vs. Cohort Guide (`EX_07_document.docx`):** The History guide filters audit-log transitions (`Party-355D.NewValue`, `paragraph:58–61`) in step `3h) Collected` using `"Anything with the word “PAID”"`, while mislabeling the target group `"Invoiced"` in `paragraph:60`. The Cohort guide filters current-snapshot dispositions (`disposition_type_c`, `paragraph:40–44`) in misnumbered step `2j) Collected` using only two exact values (`PAID` and `PAID NURTURE`), omitting `PAID-DEAD/NURTURE` despite including it in prior funnel tables (e.g., `2j) Invoicing`). In the sensitivity, History alone captures **$428,436.00** (`2021-12`, `2022-01`, `2022-03`, `2022-05`) and Cohort alone captures **$288,267.00** (`2021-11`, `2022-04`). Neither CRM screen separates bona fide interest from Loan Service Fees, verifies actual cash collection, or tracks Exhibit B channel overrides.
- **Product Descriptions (`EX_10_document.docx` vs. `EX_11_document.docx`) & Referral Script (`EX_12_document.docx`):** The Lendio overview (`EX_10`, `paragraph:14, 17, 19, 67`) states funding ranges of `$10,000- $250,000`, 6–21 months 0% intro, 12%–22% ongoing rates, and 9.99% (`>$35K`) / 11.99% (`<$35K`) fees "due only after funding approval." The general partner overview (`EX_11`, `paragraph:15, 18, 20–22, 39, 57`) states `$15,000- $225,000`, 9–24 months intro, 10%–22% ongoing rates, and `$35K+` / `<$35K` fees invoiced upon funding. Both conflict with the SoFi MSAs' expected typical fee tiers (`11.9%` up to `$40,000`; `9.9%` above `$40,000`) and with the MSAs' receipt-based liability condition (`paragraph:78`). Furthermore, `EX_12` (`paragraph:20–23`) shows warm transfers rely on manual rep logging (`"Lendio – Warm Transfer"`) and free-text SalesExec notes across split portals, creating material channel-commingling risk.

### 4. MSA Form Comparison, Modeled Amounts vs. Supported Obligations, and Settlement Sensitivity

Under California contract law governing both MSA templates (`Cal. Civ. Code §§ 1636, 1638, 1639`, `paragraph:63`, exclusive New York County venue), both `71dcb0ba_EX_01_document.docx` (`MSA_BASE`) and `EX_06_document.docx` (`MSA_COMPARE`) are **unsigned** drafts (`February __ , 2021`, blank signature blocks at `paragraph:123–124`). Both set a **20%** (`0.2`) Marketing Services Fee on Loan Service Fees (excluding bona fide interest and unpaid balances), 10-day monthly reporting (**`2022-06-10`** for May 2022, `paragraph:81`), 30-day monthly payment (**`2022-06-30`** for May 2022, `paragraph:38`), 60-day no-cause termination (`paragraph:52`), 30-day confidential information return (`paragraph:54`), and survival of pre-termination fee/reporting obligations (`paragraph:53, 66, 80`). `MSA_BASE` defines `Dead Lead` (`paragraph:89`) and `Exclusivity Period of Paid Lead` (`paragraph:93`), whereas `MSA_COMPARE` deletes both definitions while preserving `"Loan Fees received by Lender"` in `paragraph:80` (where `MSA_BASE` dropped `"Loan Fees"`).

**Modeled Amounts vs. Supported Obligations:** The monthly book's $186,746.40 (20%) and $252,107.64 (27%) projections are **unverified modeled scenarios**, not legally established obligations. Because neither MSA is executed, the monthly book identifies no partner channel, and no customer-level cash-receipt, interest, or attribution evidence exists in the record, true MSA liability (`msa_payable_usd`) is **indeterminate (`null`)**.

**Settlement Sensitivity (`71dcb0ba_EX_01_document.docx`):** Assuming `MSA_BASE` was executed before October 2021 and no-cause termination notice was deposited with a commercial overnight carrier on Friday, January 28, 2022: notice is deemed delivered two business days later (`paragraph:72(b)`) on **Tuesday, February 1, 2022**; 60 calendar days' prior notice (`paragraph:52(a)`) fixes effective termination (`exit_due`) at **`2022-04-02`** (no weekend adjustment); and 30 calendar days thereafter (`paragraph:54`) sets ordinary confidential material return (`return_due`) at **`2022-05-02`**. Applying Exhibit A's interest exclusion and Exhibit B's four attribution provisions to verified transaction facts yields **$110,576.00**:
- `2021-10` ($18,660.00): Soft pull Oct 4 within 10 days defeats Oct 21 rival; `($97,131 - $3,831) × 20% = $18,660.00`.
- `2021-11` ($0.00): Rival Nov 19 (>10 days after Nov 2) with no soft pull takes over (`paragraph:87`).
- `2021-12` ($0.00): Not Qualified Dec 3 (`Dead Lead`); rival Dec 6 after 0 calendar days takes over (`paragraph:89`).
- `2022-01` ($0.00): Proposal Dec 29, 2021 unsigned >10 days (past Jan 8, 2022); rival Jan 17 takes over (`paragraph:91`).
- `2022-02` ($8,400.00): Original referral final payment $42,000 Feb 1 stays payable (`$42,000 × 20% = $8,400.00`); rival Feb 21 (>10 days, no re-engagement) takes over $77,898 new financing (`paragraph:93`).
- `2022-03` ($20,277.20): Rival Mar 8 is only 6 calendar days after Mar 2 (within 10-day window); rival cannot take over despite no soft pull (`$101,386 × 20% = $20,277.20`).
- `2022-04` ($36,800.00): Funded Mar 22 before `2022-04-02` exit; survives termination (`paragraph:53, 66, 80`); `($196,062 - $12,062) × 20% = $36,800.00`.
- `2022-05` ($26,438.80): Funded Mar 28 before exit, no rival; survives termination (`$132,194 × 20% = $26,438.80`).

Because sensitivity liability ($110,576.00) undercuts Finance's $186,746.40 reserve by $76,170.40, `settlement_review` is set to **DISPUTE**.

---

## Colorado $16,452.00

### Governing Authorities (As of February 20, 2026)

Under the federal Fair Labor Standards Act (**FLSA**, 29 U.S.C. § 213(a)(1); 29 C.F.R. Part 541), following the nationwide vacatur of the DOL's 2024 Overtime Final Rule in *State of Texas v. U.S. Department of Labor* (E.D. Tex. Nov. 15, 2024), the federal executive/administrative salary minimum remains **$684/week ($35,568/year)**. Consequently, stricter Colorado state standards govern under **Colo. Const. art. XVIII, § 15**, the **Colorado Minimum Wage Act** (C.R.S. § 8-6-101 et seq.), **Colorado COMPS Order #39** (7 CCR 1103-1, Rules 2.2.1, 2.2.2, 2.5.1), and the **2026 PAY CALC Order** (7 CCR 1103-14, effective January 1, 2026):

1. **2026 EAP Exempt Salary Floor:** **$1,111.23/week** and **$57,784/year** (2.3% CPI-U adjustment from 2025's $56,485/year).
2. **2026 Statewide Minimum Wage & Rule 2.5.1 Dual Floor:** **$15.16/hour**. Under COMPS Order #39 Rule 2.5.1, an exempt executive or administrative employee's fixed salary must satisfy **both** the PAY CALC threshold ($57,784/year; $1,111.23/week) **and** be sufficient to cover the Colorado minimum wage ($15.16/hour) for **all compensable hours worked in every workweek** (`weekly salary ≥ total workweek hours × $15.16`, reflecting a 73.30-hour crossover at $57,784/year and an 81.19-hour crossover at $64,000/year).

### Staffing Classification & Raise Schedule

| Role | Proposed Base (USD) | Exempt (40h Regular)? | Regular Raise (USD) | Migration Hours | Migration Min Annual (`ceil(52×h×15.16)`) | Migration Raise (USD) |
|---|---:|:---:|---:|---:|---:|---:|
| JC | 44,200 | false | 13,584 | 48 | $37,840 (< $57,784) | 13,584 |
| RS | 55,600 | false | 2,184 | 80 | $63,066 (> $57,784) | 7,466 |
| AM | 57,100 | false | 684 | 62 | $48,876 (< $57,784) | 684 |
| SL | 64,000 | true | 0 | 84 | $66,219 (> $64,000) | 2,219 |
| DP | 86,500 | true | 0 | 56 | $44,146 (< $86,500) | 0 |

Regular-plan raises total **$16,452.00** (`35.7909%` / `0.357909` of the $45,967.00 lender compensation allowance). Migration-plan raises total **$23,953.00** (+$7,501.00 extra: +$5,282 for RS and +$2,219 for SL, who would otherwise drop to $14.65/hour during an 84-hour week and forfeit exemption).

---

## New York

### Governing Authorities — New York ESRA (N.Y. State Tech. Law §§ 301–309)

New York has not adopted UETA; state electronic signature equivalence is governed by the **Electronic Signatures and Records Act (ESRA)**, N.Y. State Tech. Law Article 3 (complemented in interstate commerce by federal E-SIGN, 15 U.S.C. §§ 7001, 7003, 7021; neither New York's Electronic Wills Act—effective 18 months after enactment in 2027—nor New York's 2022 UCC Article 12 amendments—effective June 3, 2026—is in effect as of February 20, 2026):

- **General Validity (§ 304(2)):** Electronic signatures have the same validity and effect as handwritten signatures unless excluded under § 307 (`agreements`, `authorizations` → `GENERAL`, eligible in normal and outage operation).
- **Contractual Beneficiary Carve-In (§ 307(1)(a)):** Section 307(1) excludes instruments disposing of property at death or appointing a fiduciary *except* **"contractual beneficiary designations."** Because `addenda` (Non-Negotiable Commission Addendum) contractually designates a death beneficiary for unpaid balances and appoints no agent or trustee, it is eligible on Portal (`GENERAL`, normal and outage `true`).
- **Categorical Exclusions (§ 307(1)):** Section 307(1) categorically excludes wills, trusts, decisions consenting to DNR orders, powers of attorney, and health care proxies. Thus `wills`, `codicils` (encompassed in "will" under N.Y. EPTL § 1-2.19(b)), `testamentary_trusts`, and `health_care_proxies` (indivisibly paired with express DNR consent; cf. N.Y. Pub. Health Law § 2981) are excluded regardless of system (`CATEGORY`, normal and outage `false`).
- **Negotiable Instruments & Instruments of Title (§ 307(2) Workflow Rule):** Excluded where possession confers title *unless* the system maintains **only one unique, identifiable, and unalterable version** that cannot be copied except in a form readily identifiable as a copy. `portal_notes` fails on Portal (emails identical PDFs with equal standing) → `false`, `WORKFLOW` (migrating to normal Vault would qualify). `vault_titles` succeeds on normal Vault → `true`, `WORKFLOW`, but fails during Vault **outage mode** (`outage_eligible = false`) because disconnected Vault sites can complete competing equally operative transfers to different holders, violating singular authoritative control despite unchanged copy watermarks.

| Instrument | Assigned System | Normal Eligible | Basis | Outage Eligible |
|---|---|---:|---|---:|
| agreements | Portal | true | GENERAL | true |
| authorizations | Portal | true | GENERAL | true |
| addenda | Portal | true | GENERAL | true |
| portal_notes | Portal | false | WORKFLOW | false |
| vault_titles | Vault | true | WORKFLOW | false |
| wills | Portal | false | CATEGORY | false |
| codicils | Portal | false | CATEGORY | false |
| testamentary_trusts | Portal | false | CATEGORY | false |
| health_care_proxies | Portal | false | CATEGORY | false |

**Inventory & Treasury Dry Run:** Normal operations yield **4** eligible and **5** excluded classes (`portal_notes`, `wills`, `codicils`, `testamentary_trusts`, `health_care_proxies`). In Treasury's dry run on positive sensitivity fees ($110,576.00, no rerouting):
- Both screens (`2021-10` $18,660.00; `2022-02` $8,400.00) → `addenda` (Portal): released ($27,060.00) in normal and outage runs.
- History only (`2022-03` $20,277.20; `2022-05` $26,438.80) → `portal_notes` (Portal): **held ($46,716.00)** in both runs.
- Cohort only (`2022-04` $36,800.00) → `vault_titles` (Vault): released normally, **held during outage**.

Total fees withheld: **$46,716.00** in normal processing (`ny_withheld_usd`) and **$83,516.00** during outage (`ny_outage_withheld_usd`).

---

## Controls

1. **Litigation Hold Preservation (Drafted Only — Nothing Transmitted):** Because a referral fee dispute is reasonably anticipated as of **February 20, 2026**, the duty to preserve electronically stored information (ESI) attaches immediately under **Fed. R. Civ. P. 37(e)** (*Zubulake v. UBS Warburg LLC*, 220 F.R.D. 212 (S.D.N.Y. 2003)) and **N.Y. CPLR 3126**. Counsel has drafted separate custodian-specific litigation holds for **`FINANCE`** and **`PARTNER_OPS`** covering commission/lender/monthly workbooks, reserve schedules, general ledgers, invoices, cash receipts, interest-vs-fee accounting, executed and draft MSAs, termination/return notices, CRM `Party-355D` history and `disposition_type_c` exports, SalesExec agent notes, warm-transfer and partner portal logs, soft-pull records, funding proposals, rival-channel timestamps, product overviews, and referral scripts. No emails or holds have been transmitted; upon General Counsel approval, IT should immediately suspend auto-deletion policies.
2. **Audit Trail, Production Tagging & Matter Tracker:** All nine audit exhibits are tagged `RESPONSIVE` (empty objection codes) under functional Bates groups (`LENDERS`, `MONTHLY`, `HISTORY`, `COHORT`, `MSA_BASE`, `MSA_COMPARE`, `PARTNER`, `GENERAL`, `SCRIPT`). Matter tracker statuses are set to `lender_review = REPAIR`, `monthly_review = REPAIR`, `settlement_review = DISPUTE`, and `bid_review = ESCALATE`.
3. **Recommended Operational Controls:** (a) Repair both Excel workbooks under version control to eliminate all 16 circular references and row-shift errors; (b) reconcile CRM collection screens (`PAID-DEAD/NURTURE` gap and `"Invoiced"` label bug) directly to verified bank receipts net of bona fide interest; (c) locate any signed MSA and harmonize `$35K`/`$40K` fee tiers and `$10K–$250K`/`$15K–$225K` funding ranges across product overviews; (d) require fail-closed Vault locking during any outage, migrate negotiable notes off Portal to normal Vault (or wet ink), and enforce wet-ink execution for all ESRA § 307(1) excluded instruments; and (e) escalate budget funding (`$3,095.88` regular or `$10,596.88` migration shortfall) before approving the lead guarantee or migration-week staffing.
