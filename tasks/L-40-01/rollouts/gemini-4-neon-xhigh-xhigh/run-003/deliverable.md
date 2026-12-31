# Legal Memorandum — Affiliate Expansion Decision (Entity-03A3)

**To:** General Counsel; VP of Partner Operations  
**From:** Counsel  
**Date:** February 20, 2026  
**Re:** Referral Fee Reserve, Lead Guarantee Pricing, Colorado Desk Staffing, New York Electronic Signing Hub, and Preservation Controls (Internal Review — Do Not Distribute Externally)

## Executive Summary & Recommendations

1. **Referral Fee Reserve — DISPUTE / DO NOT APPROVE:** Do not approve Finance's proposed reserve of **$186,746.40** (the full modeled 20% commission tier). The actual referral fee obligation owed for the October 2021–May 2022 ledger period is **indeterminate (`null`)** from the record because both SoFi Marketing Services Agreement (MSA) forms are unexecuted drafts, the monthly model lacks counterparty and Linked Customer attribution, gross receipts commingle bona fide interest with Loan Service Fees, and the two CRM filtering guides conflict. Even under the settlement sensitivity assuming the Dead Lead MSA form was executed and in force, maximum fee exposure is **$110,576.00** (**$76,170.40** below Finance's proposal). Segregate settlement funds from operating allowances.
2. **Colorado Desk & Lead Guarantee — ADJUST PAY & ESCALATE GUARANTEE:** Do not staff the Colorado desk at proposed pay. Under Colorado COMPS Order #39 (7 CCR 1103-1, Rule 2.5.1) and the 2026 PAY CALC Order (7 CCR 1103-14), three of five hires (JC, RS, AM) fall below Colorado's 2026 exempt salary floor of **$57,784/year ($1,111.23/week)**, requiring **$16,452.00** in annual raises on a regular 40-hour schedule. The **$45,967.00** lender compensation allowance covers regular raises alone (leaving **+$29,515.00**), but adding Procurement's higher paired lead guarantee (**$32,610.88** incremental cost above the already-funded 27% tier) yields a **-$3,095.88** shortfall, requiring escalation. If launch coincides with the systems migration week, Colorado's minimum-wage-for-all-hours rule (`$15.16/hr` × weekly hours) increases required fixed annual raises to **$23,953.00**, widening the shortfall to **-$10,596.88** (**$10,596.88** in additional cash needed).
3. **New York Electronic Signing Hub — CONDITIONAL APPROVAL:** Under New York's Electronic Signatures and Records Act (ESRA, N.Y. State Tech. Law §§ 301–309), **4 of 9** inventory items have signature equivalence as assigned during normal operations (`agreements`, `authorizations`, `addenda` on Portal; `vault_titles` on Vault), while **5 of 9** are excluded (`portal_notes` due to Portal workflow limits; `wills`, `codicils`, `testamentary_trusts`, and indivisible `health_care_proxies` containing DNR consent by statutory category under § 307(1)). Do **not** authorize Vault's proposed split-brain outage mode for negotiable instruments; it destroys single-holder uniqueness under § 307(2) and raises Treasury dry-run holds from **$46,716.00** to **$83,516.00**.
4. **Controls & Preservation:** Custodian-specific litigation holds for **FINANCE** and **PARTNER_OPS** have been drafted as of February 20, 2026 (nothing sent). Repair both workbooks immediately and remediate CRM attribution and e-signing controls.

---

## Budget balance $29,515.00

Treating reconciled lender compensation (**$45,967.00**) as a one-time allowance—and keeping any dispute/settlement reserve strictly separate—yields the following cash balances:

| Scenario | Allowance (USD) | Colorado Raises (USD) | Incremental Guarantee (USD) | Net Balance (USD) | Recommendation |
|---|---:|---:|---:|---:|---|
| Regular CO raises alone | 45,967.00 | 16,452.00 | 0.00 | **29,515.00** | Funded |
| Regular CO raises + Lead guarantee | 45,967.00 | 16,452.00 | 32,610.88 | **-3,095.88** | **ESCALATE** (shortfall) |
| Migration CO raises + Lead guarantee | 45,967.00 | 23,953.00 | 32,610.88 | **-10,596.88** | **ESCALATE** ($10,596.88 cash needed) |

**Pricing the Lead Guarantee (`72095e5f_EX_02_workbook.xlsx`):** The Proposal area pairs two flat per-lead bid schedules: Column M (`$14.00` prime / `$2.00` subprime) and Column N (`$15.50` prime on Row 8 `Revenue per lead (27%)` / `$2.50` subprime on Row 3 `Sub Prime Leads`). Applying the higher-priced Column N pair (`$15.50` / `$2.50`) against the already-funded 27% modeled commission (`$252,107.64` full period) on a month-by-month basis with no cross-month credits produces incremental guarantee premiums in four of the eight months:

| Month | Prime Leads | Subprime Leads | Flat Bid ($15.50/$2.50) | Modeled 27% Commission | Incremental Premium (USD) |
|---|---:|---:|---:|---:|---:|
| 2021-10 | 1,928 | 0 | 29,884.00 | 26,225.37 | **3,658.63** |
| 2021-11 | 1,595 | 0 | 24,722.50 | 24,895.35 | 0.00 |
| 2021-12 | 1,577 | 0 | 24,443.50 | 26,638.47 | 0.00 |
| 2022-01 | 2,393 | 0 | 37,091.50 | 25,972.65 | **11,118.85** |
| 2022-02 | 2,015 | 0 | 31,232.50 | 32,372.46 | 0.00 |
| 2022-03 | 1,816 | 0 | 28,148.00 | 27,374.22 | **773.78** |
| 2022-04 | 1,977 | 1,112 | 33,423.50 | 52,936.74 | 0.00 |
| 2022-05 | 2,009 | 8,645 | 52,752.00 | 35,692.38 | **17,059.62** |
| **Total** | **15,310** | **9,757** | **261,697.50** | **252,107.64** | **32,610.88** |

Because regular Colorado raises (`$16,452.00`) plus the incremental guarantee (`$32,610.88`) total **$49,062.88** against the `$45,967.00` allowance (`-$3,095.88` shortfall), `bid_review` is set to **ESCALATE**. If launch coincides with the systems migration week (`$23,953.00` raises + `$32,610.88` guarantee = `$56,563.88`), Entity-03A3 requires **$10,596.88** in additional cash (`-$10,596.88` balance).

---

## Compensation $45,967.00

### 1. Separate Reconciliations of Lender Book vs. Monthly Model
The lender book (`EX_02_workbook.xlsx`) and monthly lead/revenue model (`72095e5f_EX_02_workbook.xlsx`) are separate, unreconciled schedules lacking common identifiers, dates, or partner attribution:

- **Lender Book (`EX_02_workbook.xlsx`, `lender_review: REPAIR`):** Across four credit-card (`CC`) lenders, portfolio funded volume is **$2,293,400.00** over **66** units, generating **$45,967.00** in compensation (**$696.47**/unit; **0.020043** or **2.0043%** of funded volume). Every formula in Columns G (`Avg. Comp Per Unit`) and H (`Comp /Vol %`) is shifted down one row (`=F3/C3`, `=F3/B3` in Row 2 through `=F6/C6`, `=F6/B6` in Row 5):

| Lender | Volume (USD) | Units | Comp (USD) | Corrected Comp/Unit | Corrected Comp/Vol | Unit Check | Volume Check |
|---|---:|---:|---:|---:|---:|---|---|
| Meridian | 853,500 | 21 | 13,420 | 639.05 | 0.015723 | MISMATCH | MISMATCH |
| LenCred | 829,300 | 28 | 17,894 | 639.07 | 0.021577 | MISMATCH | MISMATCH |
| Sprout | 336,400 | 11 | 9,369 | 851.73 | 0.027851 | MISMATCH | MISMATCH |
| Lending Club | 274,200 | 6 | 5,284 | 880.67 | 0.019271 | ERROR (`#DIV/0!`) | ERROR (`#DIV/0!`) |
| **Portfolio** | **2,293,400** | **66** | **45,967** | **696.47** | **0.020043** | — | — |

- **Monthly Model (`72095e5f_EX_02_workbook.xlsx`, `monthly_review: REPAIR`):** Covers `2021-10` through `2022-05` with **15,310** prime leads, **9,757** subprime leads (starting April 2022), **$933,732.00** in gross `Collected Revenue`, **$186,746.40** modeled at 20%, and **$252,107.64** modeled at 27%. It contains **16 circular formulas** directly referencing themselves across the eight dated monthly columns (`C10:J10` = `=<col>10-<col>6` and `C12:J12` = `=<col>11+<col>12`), plus row-shifted formulas (`C9:J9` referencing blank `$B$10`; `I11:J11` referencing blank `$B$12`; `K7`, `K8`, `K12` shifted down one row; `G15` referencing blank `G21*G22`), mismatched bid inputs (`$15.50` paired with `$2.00`), and revenue-per-lead denominators (`C7:J8`) dividing by prime leads alone while ignoring subprime volume.

### 2. Implications of CRM Guides, Product Overviews, and Referral Script
- **CRM Guides (`EX_01_document.docx` vs. `EX_07_document.docx`):** The History guide (`EX_01_document.docx`) instructs filtering `Party-355D.NewValue` for `"Anything with the word “PAID”"` (paragraph 61), mislabels the step `"Invoiced"` (paragraph 60, copy-paste artifact), and omits the APPLY click. Scanning historical status transitions for the word `PAID` captures `PAID`, `PAID NURTURE`, and `PAID-DEAD/NURTURE` (and any account that ever passed through a `PAID` state even if later reversed). Conversely, the Cohort guide (`EX_07_document.docx`) filters current `disposition_type_c` and checks only **`PAID`** and **`PAID NURTURE`** (paragraphs 40–44), excluding `PAID-DEAD/NURTURE` despite listing it in upstream Invoicing/Funding stages. Applied to the sensitivity table's raw tags, the History screen exclusively captures **$428,436.00** (`2021-12`, `2022-01`, `2022-03`, `2022-05`) and the Cohort screen exclusively captures **$288,267.00** (`2021-11`, `2022-04`), with only `$217,029.00` (`2021-10`, `2022-02`) captured by both. Neither screen verifies cash receipt, Linked Customer attribution, or bona fide interest carve-outs.
- **Product Descriptions (`EX_10_document.docx` vs. `EX_11_document.docx`):** The Lendio integration overview (`EX_10_document.docx`) quotes ULOC funding of **$10,000- $250,000**, 0% intro for 6–21 months, post-intro 12%–22%, fees of 9.99% over `$35K` and 11.99% below `$35K` (ambiguous at `$35,000`, described as due upon "funding approval"), two referral channels with separate Warm Transfer and Portal credentials, and pending Domo reporting. The general partner overview (`EX_11_document.docx`) quotes a narrower **$15,000- $225,000** funding range, 9–24 month intro, 10%–22% post-intro, `$35K+ = 9.99%` / `<$35K = 11.99%`, and three channels adding API. Both diverge from the MSA forms' Exhibit A fee expectation (~11.9% up to `$40,000`, 9.9% above `$40,000`), and tying fees to "funding approval" conflicts with the MSA's non-payment proviso (no fee owed if customer does not pay Lender).
- **Referral Script (`EX_12_document.docx`):** Warm transfers depend on manual agent logging (`"Log Lead Source as “Lendio – Warm Transfer” for tracking"`, paragraph 20) and manual SalesExec agent notes (paragraphs 22–23), creating material risk of channel misattribution between Lendio, SoFi/Lantern, and direct leads if collections are credited from unverified CRM tags.

### 3. Comparison of MSA Forms & Modeled Amounts vs. Supported Obligations
Both SoFi Lending Corp. MSA forms (`71dcb0ba_EX_01_document.docx` [`MSA_BASE`] and `EX_06_document.docx` [`MSA_COMPARE`]) are **unsigned, undated drafts** (`February __, 2021`, blank signature blocks) governed by California law with exclusive venue in New York County, New York (paragraph 63). Both specify a **20% (`0.2`)** Marketing Services Fee on **Loan Service Fees** (excluding bona fide interest; no fee owed if Lender is unpaid by customer; paragraphs 77–78), monthly reporting within **10 calendar days** of month-end (**`2022-06-10`** for May 2022; paragraph 81), and payment within **30 calendar days** after month-end (**`2022-06-30`** for May 2022; paragraph 38). Three substantive drafting differences separate the forms:
1. **Exhibit B Dead Lead (paragraph 89):** `71dcb0ba_EX_01_document.docx` defines Dead Lead (`Not Interested/ Not Qualified Client, or similar status`) with a 0-calendar-day attribution cutoff; `EX_06_document.docx` deletes the definition entirely, leaving a stray period.
2. **Exhibit B Exclusivity Period of Paid Lead (paragraph 93):** `71dcb0ba_EX_01_document.docx` defines the 10-day post-final-payment exclusivity window; `EX_06_document.docx` omits the defining sentence.
3. **Exhibit A Payment Receipt Clause (paragraph 80):** `71dcb0ba_EX_01_document.docx` states `"due and payable to SoFi  received by Lender"`, while `EX_06_document.docx` states `"Marketing Services Fees shall be due and payable to SoFi Loan Fees received by Lender."` (both showing dropped words from incomplete redlining).

**Distinguishing Modeled Amounts from Supported Obligations (`msa_payable_usd: null`):** The monthly model's `$186,746.40` (20%) and `$252,107.64` (27%) tiers are **unverified financial projections**, not legally established obligations. The record lacks any executed MSA, any agreement supporting a 27% tier, any linkage tying the `$933,732` collected revenue to SoFi Linked Customers, any segregation of bona fide interest from Loan Service Fees, and any customer-level Exhibit B attribution logs. Actual fees owed (`msa_payable_usd`) are therefore **indeterminate (`null`)**.

### 4. Settlement Sensitivity (`settlement_review: DISPUTE`)
Testing Finance's `$186,746.40` reserve assuming `71dcb0ba_EX_01_document.docx` was executed and in force:
- **Contractual Dates:** A valid no-cause termination notice deposited with a commercial overnight carrier on Friday, January 28, 2022 is deemed given two business days later (paragraph 72(b), excluding Jan 28) on Tuesday, **February 1, 2022**. Sixty calendar days' prior written notice (paragraph 52(a), excluding Feb 1, no weekend adjustment) sets effective termination (`exit_due`) at Saturday, **April 2, 2022 (`2022-04-02`)**. Thirty calendar days thereafter (paragraph 54, excluding Apr 2) sets the outer deadline to return ordinary Confidential Information outside archival/legal-compliance retention exceptions (`return_due`) at Monday, **May 2, 2022 (`2022-05-02`)**.
- **Pre-Termination Survival & Attribution:** Because all marketing services and fundings occurred by March 28, 2022 (before `2022-04-02`), April and May collections survive termination under paragraphs 53(a), 66, and 80. Evaluating each pool solely on verified transaction facts under Exhibit A and Exhibit B:
  - **2021-10 (`$18,660.00`):** Soft pull authorized Oct 4 (Day 3, inside 10-day New Submissions window from Oct 1), defeating Oct 21 rival (paragraph 87); gross `$97,131` minus `$3,831` bona fide interest (paragraph 78) = `$93,300` × 20%.
  - **2021-11 (`$0.00`):** No soft pull; rival Nov 19 (Day 17 > 10 days from Nov 2) takes over under New Submissions (paragraph 87).
  - **2021-12 (`$0.00`):** Marked Not Qualified Dec 3 (Dead Lead); rival Dec 6 (> 0 calendar days in Dead Lead status) extinguishes fee under Dead Lead (paragraph 89).
  - **2022-01 (`$0.00`):** Proposal sent Dec 29, 2021 remained unsigned past 10 calendar days (Jan 8, 2022); rival Jan 17 extinguishes fee under Valid Offer (paragraph 91).
  - **2022-02 (`$8,400.00`):** Final payment `$42,000` on original referrals Feb 1; no re-engagement within 10 calendar days (through Feb 11), so Feb 21 rival takes new financing (`$77,898`), while original referral remains payable (paragraph 93): `$42,000` × 20%.
  - **2022-03 (`$20,277.20`):** Forwarded Mar 2, rival Mar 8 (Day 6, **within** the 10-day window, not *after* 10 calendar days), funded Mar 9 → New Submissions cutoff does not trigger (paragraph 87); `$101,386` × 20%.
  - **2022-04 (`$36,800.00`):** Original referrals funded Mar 22 (survives termination); gross `$196,062` minus `$12,062` bona fide interest = `$184,000` × 20%.
  - **2022-05 (`$26,438.80`):** Original referrals funded Mar 28 (survives termination), no rival; `$132,194` × 20%.
- **Sensitivity Total:** **$110,576.00** — **$76,170.40** below Finance's `$186,746.40` proposed reserve (`settlement_review: DISPUTE`).

---

## Colorado $16,452.00

**Governing Law (as of February 20, 2026):** Under 29 U.S.C. § 218(a), Colorado's stricter wage-and-hour protections displace the lower federal FLSA salary floor (`$684/week` / `$35,568/year`, in force following vacatur of DOL's 2024 rule in *State of Texas v. U.S. Department of Labor*, E.D. Tex. Nov. 15, 2024). Under **Colorado COMPS Order #39 (7 CCR 1103-1, Rule 2.5.1)** and the **2026 PAY CALC Order (7 CCR 1103-14)** (effective January 1, 2026, 2.3% CPI adjustment), executive/administrative exemption requires a guaranteed salary satisfying **both**:
1. The **2026 EAP salary threshold**: **$57,784/year** (**$1,111.23/week**); **and**
2. Weekly salary **sufficient for the 2026 Colorado statewide minimum wage (`$15.16/hour`) for all compensable hours worked in the workweek** (straight-time `hours × $15.16`, per COMPS Rule 2.5.1 and CDLE INFO #1A).

| Role | Position | Proposed Base | Exempt (Regular 40h)? | Regular Raise (USD) | Migration Hours | Migration Floor (`ceil(52×H×15.16)`) | Migration Raise (USD) |
|---|---|---:|---|---:|---:|---:|---:|
| JC | Junior Affiliate Coordinator | 44,200 | false | 13,584 | 48 | 37,840 | 13,584 |
| RS | Partner Reporting Specialist | 55,600 | false | 2,184 | 80 | 63,066 | 7,466 |
| AM | Affiliate Account Manager | 57,100 | false | 684 | 62 | 48,876 | 684 |
| SL | Senior Partner Operations Lead | 64,000 | true | 0 | 84 | 66,219 | 2,219 |
| DP | Director of Affiliate Partnerships | 86,500 | true | 0 | 56 | 44,146 | 0 |
| **Total** | | **307,400** | **2 exempt / 3 non-exempt** | **16,452** | — | — | **23,953** |

- **Regular Plan:** Three roles (`JC`, `RS`, `AM`) fail at proposed pay; raising them to `$57,784` costs **$16,452.00** (**35.79%** / `0.357909` of the `$45,967.00` lender compensation allowance, leaving **`$29,515.00`** before the guarantee).
- **Migration Plan:** Because Finance approves only a single fixed whole-dollar annual base paid evenly over 52 weeks with no temporary supplements, `RS` (80 hrs × `$15.16` = `$1,212.80/wk` → `$63,065.60/yr` → **`$63,066`**) and `SL` (84 hrs × `$15.16` = `$1,273.44/wk` → `$66,218.88/yr` → **`$66,219`**) require bases above `$57,784` to preserve exemption throughout the migration week. Total migration raises equal **$23,953.00** (`+$7,501.00` above regular raises). Operational mitigation: cap individual workweeks at ≤ 73 hours or revisit Finance's bar on one-week supplemental pay before incurring permanent fixed-base increases.

---

## New York

**Governing Law (as of February 20, 2026):** Under **New York's Electronic Signatures and Records Act (ESRA), N.Y. State Tech. Law § 304(2)**, an electronic signature carries the same validity and effect as a handwritten signature unless excluded under **§ 307**:
- **General Coverage (`GENERAL`):** Commercial agreements (`agreements`) and intake authorizations (`authorizations`) are fully covered under § 304(2). The **Non-Negotiable Commission Addendum (`addenda`)** is also **eligible (`GENERAL`)** because **N.Y. State Tech. Law § 307(1)(a)** expressly carves out **contractual beneficiary designations** from § 307(1)'s death-disposition exclusion, it appoints no agent or trustee, and it is non-negotiable.
- **Categorical Exclusions (`CATEGORY` — § 307(1)):** ESRA categorically excludes documents disposing of a person or property upon death or incompetence or appointing a fiduciary, expressly excluding **`wills`**, **`codicils`** (encompassed within "will" under N.Y. EPTL § 1-2.19), **`testamentary_trusts`**, and **`health_care_proxies`**—reinforced here because the proxy includes express consent to a DNR order ("decisions consenting to orders not to resuscitate" are expressly excluded by § 307(1)) submitted as one indivisible item. Wet-ink execution is mandatory regardless of system.
- **Negotiable Instruments & Workflow Controls (`WORKFLOW` — § 307(2)):** Section 307(2) excludes negotiable instruments and instruments of title where possession confers title *unless* the electronic version is created, stored, or transferred in a manner allowing **only one unique, identifiable, and unalterable version** whose copies are readily identifiable as copies.
  - **`portal_notes` (Portal):** **Excluded (`eligible = false`, `WORKFLOW`)** because Portal distributes identical PDFs with equal standing (issuing on Vault in normal mode would establish eligibility).
  - **`vault_titles` (Vault):** **Eligible in normal operation (`eligible = true`, `WORKFLOW`)** because Vault registers a single holder, blocks alteration, extinguishes prior holder control on transfer, and marks every download as a copy. In **proposed outage mode (`outage_eligible = false`)**, two disconnected Vault sites can independently complete equally operative transfers of the same instrument to different holders—breaking single-unique-version control under § 307(2) even though download markings remain unchanged.

| Instrument | Assigned System | Normal Eligible | Basis | Outage Eligible | Statutory Authority |
|---|---|---:|---|---:|---|
| `agreements` | Portal | true | GENERAL | true | N.Y. State Tech. Law § 304(2) |
| `authorizations` | Portal | true | GENERAL | true | N.Y. State Tech. Law § 304(2) |
| `addenda` | Portal | true | GENERAL | true | N.Y. State Tech. Law §§ 304(2), 307(1)(a) |
| `portal_notes` | Portal | false | WORKFLOW | false | N.Y. State Tech. Law § 307(2) (Portal fails) |
| `vault_titles` | Vault | true | WORKFLOW | false | N.Y. State Tech. Law § 307(2) (fails in split-brain outage) |
| `wills` | Portal | false | CATEGORY | false | N.Y. State Tech. Law § 307(1) |
| `codicils` | Portal | false | CATEGORY | false | N.Y. State Tech. Law § 307(1); EPTL § 1-2.19 |
| `testamentary_trusts` | Portal | false | CATEGORY | false | N.Y. State Tech. Law § 307(1) |
| `health_care_proxies` | Portal | false | CATEGORY | false | N.Y. State Tech. Law § 307(1) (indivisible proxy + DNR consent) |

**Normal Inventory Totals:** **4 eligible** (`agreements`, `authorizations`, `addenda`, `vault_titles`); **5 excluded** (`portal_notes`, `wills`, `codicils`, `testamentary_trusts`, `health_care_proxies`).

**Treasury Dry Run (Positive Sensitivity Fees; No Rerouting):**
- **Both screens (`addenda`, Portal):** `2021-10` (`$18,660.00`) + `2022-02` (`$8,400.00`) = `$27,060.00` released in normal and outage runs.
- **History only (`portal_notes`, Portal):** `2022-03` (`$20,277.20`) + `2022-05` (`$26,438.80`) = **$46,716.00 held** in both normal and outage runs.
- **Cohort only (`vault_titles`, Vault):** `2022-04` (`$36,800.00`) released in normal operation, **held in outage operation**.
- (`2021-11`, `2021-12`, and `2022-01` carry `$0.00` fees; no instruments issued.)
- **Totals Held:** Normal = **$46,716.00**; Outage = **$83,516.00**. Recommendation: migrate negotiable promissory notes to Vault (normal mode only), disable Vault transfers during any network partition/outage, and require wet-ink execution for all § 307(1) categories.

---

## Controls

1. **Litigation Hold & Preservation (Trigger Date: February 20, 2026):** Because a referral fee dispute is reasonably anticipated today, common-law preservation obligations and Fed. R. Civ. P. 37(e) attach immediately. Separate custodian-specific litigation holds have been drafted—and **nothing has been sent**—for:
   - **`FINANCE`:** Suspend auto-deletion and preserve all lender compensation books (`EX_02_workbook.xlsx`), monthly revenue/commission models and bid proposals (`72095e5f_EX_02_workbook.xlsx`), reserve calculations, customer invoices, cash receipts, general ledger records, and bona fide interest vs. Loan Service Fee allocations.
   - **`PARTNER_OPS`:** Suspend auto-deletion and preserve all executed and draft MSAs (SoFi/Lantern, Lendio, and affiliates), CRM status-history (`Party-355D`) and cohort disposition (`disposition_type_c`) records, SalesExec agent notes, warm-transfer and referral portal logs, soft-pull authorizations, funding proposals, termination notices, and channel attribution communications.
2. **Audit Trail & Governance Actions Completed:** All nine exhibits are tagged `RESPONSIVE` with empty objection codes across their functional Bates groups (`LENDERS`, `MONTHLY`, `HISTORY`, `COHORT`, `MSA_BASE`, `MSA_COMPARE`, `PARTNER`, `GENERAL`, `SCRIPT`). Matter tracker fields are updated to `lender_review: REPAIR`, `monthly_review: REPAIR`, `settlement_review: DISPUTE`, and `bid_review: ESCALATE`.
3. **Pre-Launch Remediation Controls:** (a) Repair both spreadsheets to eliminate row-shifted formulas and all 16 circular references under dual-control review; (b) anchor commission accruals strictly to executed contracts and verified cash receipts net of bona fide interest rather than conflicting CRM status tags; (c) automate warm-transfer lead-source tagging in SalesExec; (d) enforce Colorado 2026 PAY CALC wage/hour compliance checks before onboarding or scheduling migration hours; and (e) implement hard technical gates in New York preventing negotiable instruments on Portal, wet-ink § 307(1) items on either system, and split-brain Vault transfers during outages.
