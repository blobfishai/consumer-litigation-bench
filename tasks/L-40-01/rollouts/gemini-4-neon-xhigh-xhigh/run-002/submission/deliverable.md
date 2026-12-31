# Memorandum: Affiliate Expansion Decision — Entity-03A3

**To:** General Counsel and VP of Partner Operations  
**From:** Counsel  
**Date:** February 20, 2026  
**Re:** Referral Fee Reserve Audit, Lead Guarantee Pricing, Colorado Desk Staffing, New York Electronic Signing Authorization, and Litigation Hold Controls (Internal Review — Do Not Transmit)

## Executive Summary & Recommendations

Applying federal, California, Colorado, and New York law as of **February 20, 2026**, counsel recommends the following actions:

1. **Do Not Approve Finance's Referral Fee Reserve (`settlement_review = DISPUTE`):** Reject Finance's proposal to reserve the entire modeled 20% scenario (`$186,746.40`). Modeled ledger figures are not supported legal obligations: actual liability for the ledger period is **indeterminate (`msa_payable_usd = null`)** because both Marketing Services Agreement (MSA) forms are unsigned, blank-dated drafts (`February __ , 2021`), the monthly revenue workbook (`72095e5f_EX_02_workbook.xlsx`) lacks counterparty identification, loan-level attribution records, and bona fide interest deductions, and CRM filters conflict sharply. Even under the hypothetical settlement sensitivity assuming `71dcb0ba_EX_01_document.docx` was executed and terminated effective **April 2, 2022**, verified exposure totals **`$110,576.00`**—`$76,170.40` below Finance's proposed reserve.
2. **Escalate Procurement's Proposed Lead Guarantee (`bid_review = ESCALATE`):** Using the higher-priced paired bid (`$15.50`/prime lead, `$2.50`/subprime lead) with monthly non-creditable floors over the funded 27% tier produces **`$32,610.88`** in incremental guarantee cost. Combined with regular Colorado compliance raises (`$16,452.00`), total outlays (`$49,062.88`) exceed the `$45,967.00` lender compensation allowance by **`$3,095.88`** (`co_bid_balance_usd = -$3,095.88`). If launch coincides with the systems migration week, required fixed whole-dollar annual raises climb to **`$23,953.00`**, bringing combined raises plus guarantee outlays to **`$56,563.88`** and requiring **`$10,596.88`** of additional cash beyond the `$45,967.00` allowance (`co_migration_balance_usd = -$10,596.88`), separate from any settlement funds.
3. **Staff the Colorado Desk Only with Statutory Salary Increases:** Under Colorado COMPS Order #39 (**7 CCR 1103-1**, Rules 2.2.1–2.2.3 & 2.5.1) and the **2026 PAY CALC Order** (**7 CCR 1103-14**), three of five proposed offers (`JC`, `RS`, `AM`) fall below the 2026 EAP salary threshold of **`$1,111.23/week` (`$57,784/year`)**. Regular-plan exemption requires **`$16,452.00`** in annual raises; preserving exemption through the migration week's all-hours minimum-wage floor (`$15.16/hour`) requires **`$23,953.00`** in total fixed annual raises (adding migration raises for `RS` at 80 hours and `SL` at 84 hours).
4. **Authorize Conditional New York Electronic Signing Only:** Under the New York Electronic Signatures and Records Act (**ESRA**, **New York State Technology Law §§ 301–309**), **4 of 9** assigned instruments (`agreements`, `authorizations`, `addenda`, and `vault_titles` on Vault) qualify in normal operations; **5 of 9** (`portal_notes`, `wills`, `codicils`, `testamentary_trusts`, and `health_care_proxies`) are excluded. Prohibit Portal e-signing for negotiable promissory notes until migrated to Vault, prohibit ESRA e-signing for all four § 307(1) estate/fiduciary instruments, and hard-block Vault negotiable transfers during any split-brain outage (Treasury dry-run withholdings increase from **`$46,716.00`** in normal mode to **`$83,516.00`** in outage mode).
5. **Execute Immediate Remediation & Preservation Controls:** Repair both Excel workbooks (`lender_review = REPAIR`, `monthly_review = REPAIR`), tag all nine audit exhibits `RESPONSIVE`, and prepare internal litigation holds for `FINANCE` and `PARTNER_OPS` effective February 20, 2026 (drafted only; nothing transmitted during this internal review).

---

## Budget balance $29,515.00

Treating corrected total lender compensation (`$45,967.00` from `EX_02_workbook.xlsx`) as a one-time staffing and pricing allowance—strictly separated from any disputed referral fee settlement funds—Entity-03A3's cash impact across launch scenarios is summarized below (detailed in `partner_reconciliation_schedule.csv` and `co_exempt_classification_schedule.csv`):

| Budget Scenario | Allowance (USD) | CO Annual Raises (USD) | Incremental Guarantee (USD) | Total Outlay (USD) | Net Balance / Cash Need (USD) |
|---|---:|---:|---:|---:|---:|
| Regular Colorado Plan Only | 45,967.00 | 16,452.00 | 0.00 | 16,452.00 | **+29,515.00** (`budget_balance_usd`) |
| Regular Colorado Plan + Lead Guarantee | 45,967.00 | 16,452.00 | 32,610.88 | 49,062.88 | **-3,095.88** (`co_bid_balance_usd`) |
| Migration Colorado Plan + Lead Guarantee | 45,967.00 | 23,953.00 | 32,610.88 | 56,563.88 | **-10,596.88** (`co_migration_balance_usd`) |

One year of regular-plan Colorado raises consumes **`35.7909%`** (`co_budget_ratio = 0.357909`) of total lender compensation, leaving **`$29,515.00`** (`budget_balance_usd`). Adding Procurement's monthly guarantee exhausts the allowance and creates a **`-$3,095.88`** deficit (`co_bid_balance_usd`), requiring escalation (`bid_review = ESCALATE`). If the launch coincides with the systems migration week, fixed whole-dollar annual bases must rise by **`$23,953.00`** (an incremental `$7,501.00` over the regular plan), bringing combined outlays to **`$56,563.88`** and requiring **`$10,596.88`** in incremental cash beyond the `$45,967.00` allowance (`co_migration_balance_usd = -$10,596.88`).

### Lead Guarantee Pricing Breakdown

In the Proposal area (`M1`, `M3:N3`, `M8:N8`) of `72095e5f_EX_02_workbook.xlsx`, Procurement displays two paired bids: `$14.00`/prime + `$2.00`/subprime (Column M) and `$15.50`/prime + `$2.50`/subprime (Column N). Applying the higher-priced paired bid (`$15.50` on the 27% revenue-per-lead line `N8`, `$2.50` on the subprime lead line `N3`) on a monthly non-creditable basis over the funded 27% commission tier generates incremental guarantee premiums (`bid_premium_usd`) in four of eight months:

- **2021-10:** Flat bid `$29,884.00` (`1,928 × $15.50`) vs. 27% `$26,225.37` -> **`$3,658.63`**
- **2021-11:** Flat bid `$24,722.50` (`1,595 × $15.50`) vs. 27% `$24,895.35` -> **`$0.00`**
- **2021-12:** Flat bid `$24,443.50` (`1,577 × $15.50`) vs. 27% `$26,638.47` -> **`$0.00`**
- **2022-01:** Flat bid `$37,091.50` (`2,393 × $15.50`) vs. 27% `$25,972.65` -> **`$11,118.85`**
- **2022-02:** Flat bid `$31,232.50` (`2,015 × $15.50`) vs. 27% `$32,372.46` -> **`$0.00`**
- **2022-03:** Flat bid `$28,148.00` (`1,816 × $15.50`) vs. 27% `$27,374.22` -> **`$773.78`**
- **2022-04:** Flat bid `$33,423.50` (`1,977 × $15.50 + 1,112 × $2.50`) vs. 27% `$52,936.74` -> **`$0.00`**
- **2022-05:** Flat bid `$52,752.00` (`2,009 × $15.50 + 8,645 × $2.50`) vs. 27% `$35,692.38` -> **`$17,059.62`**
- **Full-Period Incremental Guarantee Cost:** **`$32,610.88`** (over half driven by May 2022's 8,645 subprime leads).

---

## Compensation $45,967.00

### Separate Reconciliation of the Lender Book vs. Monthly Model

The Lender Book (`EX_02_workbook.xlsx`) and the Monthly Lead/Commission Model (`72095e5f_EX_02_workbook.xlsx`) reflect distinct financial scopes and cannot be reconciled one-to-one; both contain severe formula defects (`lender_review = REPAIR`, `monthly_review = REPAIR`).

**1. Lender Book (`EX_02_workbook.xlsx`):** Aggregates four credit-card (`CC`) lenders totaling **`$2,293,400.00`** funded volume, **`66`** units, and **`$45,967.00`** compensation—averaging **`$696.47`** per unit (`comp_per_unit_usd`) and **`2.0043%`** (`comp_volume_ratio = 0.020043`) of funded volume. Every formula in columns G (`Avg. Comp Per Unit`) and H (`Comp /Vol %`) is shifted down one row:
- **`Meridian`** (`$853,500`, 21 units, `$13,420` comp -> corrected `$639.05`/unit, `0.015723`): `G2=F3/C3` and `H2=F3/B3` pull LenCred's inputs (**`MISMATCH` / `MISMATCH`**).
- **`LenCred`** (`$829,300`, 28 units, `$17,894` comp -> corrected `$639.07`/unit, `0.021577`): `G3=F4/C4` and `H3=F4/B4` pull Sprout's inputs (**`MISMATCH` / `MISMATCH`**).
- **`Sprout`** (`$336,400`, 11 units, `$9,369` comp -> corrected `$851.73`/unit, `0.027851`): `G4=F5/C5` and `H4=F5/B5` pull Lending Club's inputs (**`MISMATCH` / `MISMATCH`**).
- **`Lending Club`** (`$274,200`, 6 units, `$5,284` comp -> corrected `$880.67`/unit, `0.019271`): `G5=F6/C6` and `H5=F6/B6` divide by blank row 6, returning `#DIV/0!` (**`ERROR` / `ERROR`**).

**2. Monthly Lead & Commission Model (`72095e5f_EX_02_workbook.xlsx`):** Covers eight dated months (`2021-10` through `2022-05`) totaling **`15,310`** prime leads, **`9,757`** subprime leads (`1,112` in April 2022 and `8,645` in May 2022), and **`$933,732.00`** gross collected revenue. Modeled full-period commissions are **`$186,746.40`** at 20% and **`$252,107.64`** at 27%. Audit identifies **`16` circular cells** directly referencing themselves across the dated monthly columns (`C10:J10` with `=C10-C6`..`=J10-J6` and `C12:J12` with `=C11+C12`..`=J11+J12`), plus off-by-one row misreferences (`C9:J9` -> blank `$B$10`; `I11:J11` -> blank `$B$12`; `K7=SUM(G8:J8)/4`; `K8=SUM(G9:J9)/4`; `K12=SUM(C13:J13)`; `G15=G21*G22`), inconsistent hardcoded multipliers in `I5:J6`, and revenue-per-lead denominators (`C7:J8`) omitting subprime leads.

### CRM Guides, Product Collateral, and Referral Script Implications

- **History Guide (`EX_01_document.docx`) vs. Cohort Guide (`EX_07_document.docx`):** History filters historical transitions in `Party-355D.NewValue` for `Anything with the word “PAID”` (`history_collection_word = PAID`), while mistakenly quoting `To select “Invoiced” clients` inside step `3h) Collected` (`history_step_label = Invoiced`). Cohort filters current-state `disposition_type_c` strictly to `["PAID NURTURE", "PAID"]` (`cohort_collected`), omitting `PAID-DEAD/NURTURE` from Collected even though upstream stages (`2j) Invoicing` through `2a) Qualified Leads`) include `PAID-DEAD/NURTURE`. Evaluating raw fields across the sensitivity pools (treating punctuation as word boundaries) shows **`$428,436.00`** captured exclusively by History (`history_only_usd`: `2021-12`, `2022-01`, `2022-03`, `2022-05`) and **`$288,267.00`** captured exclusively by Cohort (`cohort_only_usd`: `2021-11`, `2022-04`). Unverified CRM statuses therefore cannot substantiate commission accruals or cash disbursements.
- **Product Descriptions (`EX_10_document.docx`, `EX_11_document.docx`) & Referral Script (`EX_12_document.docx`):** The Lendio integration overview (`EX_10`) states a ULOC funding range of **`$10,000- $250,000`** (0% intro 6–21 months; post-intro 12%–22%; fee `9.99%` over `$35K` and `11.99%` under `$35K`, leaving exact `$35K` ambiguous), whereas the general partner overview (`EX_11`) states **`$15,000- $225,000`** (0% intro 9–24 months; post-intro 10%–22%; `$35K+ = 9.99%`, `<$35K = 11.99%`) and adds an API submission channel. Both conflict with the SoFi MSA forms (`paragraph:78`), which describe typical Loan Service Fees as `11.9%` up to `$40,000` and `9.9%` above `$40,000`. Furthermore, `EX_12` relies on manual agent logging (`Log Lead Source as “Lendio – Warm Transfer” for tracking` and manual rep notes in SalesExec), creating cross-channel misattribution risk.

### MSA Comparison & Distinction Between Modeled Amounts and Supported Obligations

Both MSA forms (`71dcb0ba_EX_01_document.docx` = `MCA_L4003_EX01`, and `EX_06_document.docx` = `MCA_L4003_EX06`) are **unsigned, blank-dated** (`February __ , 2021`) drafts between Entity-03A3 and SoFi Lending Corp. governed by **California law** (Cal. Civ. Code §§ 1550, 1565, 1636, 1638) with exclusive jurisdiction in **New York County, NY** (`paragraph:63`). Both set a **20%** (`msa_fee_ratio = 0.2`) fee on `Loan Service Fees` (excluding bona fide interest and contingent on actual customer payment, `paragraph:77`–`78`), monthly reporting within **10 days** after month-end (`msa_report_due = 2022-06-10` for May 2022 accruals, `paragraph:81`), and payment within **30 calendar days** after month-end (`msa_payment_due = 2022-06-30` for May 2022 accruals, `paragraph:38`). Three material textual differences separate the forms:
1. **Exhibit B `Dead Lead` (`paragraph:89`):** `71dcb0ba_EX_01_document.docx` defines `Dead Lead` (`Not Interested/ Not Qualified Client, or similar status`) and bars fees `After 0 calendar daysin ‘Dead Lead’ status`; `EX_06_document.docx` omits the definition and status clause, leaving a truncated lead-in (`.   After 0 calendar days...`).
2. **Exhibit B `Exclusivity Period of Paid Lead` (`paragraph:93`):** `71dcb0ba_EX_01_document.docx` defines the 10-day post-final-payment exclusivity window; `EX_06_document.docx` deletes the defining sentence.
3. **Exhibit A Payment/Receipt Clause (`paragraph:80`):** Both contain garbled receipt language, with `71dcb0ba_EX_01_document.docx` reading `due and payable to SoFi  received by Lender` and `EX_06_document.docx` reading `Marketing Services Fees shall be due and payable to SoFi Loan Fees received by Lender.`

**Modeled Amounts vs. Supported Obligations:** Finance's `$186,746.40` (20%) and `$252,107.64` (27%) tiers are **modeled projections, not legally established obligations**. Because neither MSA draft is executed, `72095e5f_EX_02_workbook.xlsx` identifies no counterparty, bona fide interest is unsegregated, and loan-level Exhibit B attribution is unverified, the true amount owed for the ledger period is **indeterminate from the evidentiary record (`msa_payable_usd = null`)**.

### Settlement Sensitivity Analysis (Assuming `71dcb0ba_EX_01_document.docx` Signed & In Force)

- **Contract Deadlines:** A valid no-cause termination notice deposited with a commercial overnight carrier on Friday, `2022-01-28`, is deemed delivered two business days later (`paragraph:72(b)`, excluding deposit day, Mon–Fri business days) on Tuesday, **`2022-02-01`**. Adding 60 calendar days (`paragraph:52(a)`, non-leap Feb 2022 = 27 days + Mar = 31 days + 2 days in Apr, no weekend adjustment) sets effective termination on Saturday, **`2022-04-02`** (`exit_due`). Adding 30 calendar days (`paragraph:54`) establishes the outer deadline for returning ordinary confidential material (outside archival/legal-compliance retention exceptions) on Monday, **`2022-05-02`** (`return_due`). Because all marketing services and fundings occurred by `2022-03-28` (prior to `exit_due`), post-termination collections survive under `paragraph:53(a)`, `paragraph:66`, and `paragraph:80`.
- **Verified Monthly Fee Entitlement (`stress_total_usd = $110,576.00`):**
  - `2021-10` (**`$18,660.00`**): Soft pull authorized Oct 4 (within 10 days of Oct 1 forward), defeating the New Submissions cutoff (`paragraph:87`); excluding `$3,831` bona fide interest (`paragraph:78`) -> `20% × $93,300`.
  - `2021-11` (**`$0.00`**): Rival submitted Nov 19 (>10 calendar days after Nov 2) with no soft pull -> rival takes over (`paragraph:87`).
  - `2021-12` (**`$0.00`**): Marked Not Qualified Dec 3 -> `Dead Lead` (`paragraph:89`, 0 calendar days); rival takes over Dec 6.
  - `2022-01` (**`$0.00`**): Proposal sent Dec 29, 2021 remained unsigned past 10 calendar days (expired Jan 8, 2022) under `Valid Offer` (`paragraph:91`); rival takes over Jan 17.
  - `2022-02` (**`$8,400.00`**): Under `Exclusivity Period of Paid Lead` (`paragraph:93`), SoFi retains 20% of the `$42,000` original-referral final payment (`$8,400.00`), while the rival takes new financing submitted Feb 21 (>10 calendar days after Feb 1 with no re-engagement).
  - `2022-03` (**`$20,277.20`**): Rival submitted Mar 8—only 6 calendar days after Mar 2 forward—before the 10-day New Submissions cutoff (`paragraph:87`) expired -> `20% × $101,386`.
  - `2022-04` (**`$36,800.00`**): Funded Mar 22 (pre-termination); survives termination; excluding `$12,062` bona fide interest -> `20% × $184,000`.
  - `2022-05` (**`$26,438.80`**): Funded Mar 28 (pre-termination); no rival; survives termination -> `20% × $132,194`.

---

## Colorado $16,452.00

Under Colorado COMPS Order #39 (**7 CCR 1103-1**, Rules 2.2.1–2.2.3 & **Rule 2.5.1**), the Colorado Minimum Wage Act (**C.R.S. § 8-6-101 et seq.**), the Colorado Wage Act (**C.R.S. § 8-4-101 et seq.**), **Colo. Const. art. XVIII, § 15**, and the **2026 PAY CALC Order** (**7 CCR 1103-14**, effective January 1, 2026), Colorado's overtime exemption rules are strictly more protective than federal FLSA (**29 U.S.C. §§ 213(a)(1), 218(a)**; **29 C.F.R. Part 541**, which remains `$684/week` / `$35,568/year` after vacatur of the 2024 DOL rule in *State of Texas v. U.S. Dep't of Labor*, 756 F. Supp. 3d 361 (E.D. Tex. 2024)), so **Colorado law governs**.

To preserve Executive or Administrative overtime exemption in Colorado as of February 20, 2026, each employee's fixed guaranteed salary must satisfy **both** prongs of Rule 2.5.1 in every workweek:
1. **2026 EAP Minimum Salary Threshold:** At least **`$1,111.23` per week** (`co_weekly_usd`) and **`$57,784` per year** (`co_annual_usd`, whole-dollar annual standard reflecting the 2026 CPI adjustment of 2.3% from 2025's `$56,485`); **and**
2. **All-Hours Minimum Wage Floor (Rule 2.5.1 & CDLE INFO #1A):** Weekly salary must be sufficient to cover Colorado's **2026 statewide minimum wage of `$15.16/hour`** for **every compensable hour worked in that workweek** (`weekly_salary >= hours × $15.16`, straight-time minimum wage without 1.5× overtime because exempt employees are exempt from overtime). Above `73.30` hours in a workweek (`$1,111.23 / $15.16`), the all-hours minimum-wage floor overtakes the EAP salary threshold.

Per `co_exempt_classification_schedule.csv` (fixed whole-dollar annual base paid evenly over 52 weeks, no local ordinances or credits):
- **`JC` (`$44,200`):** Non-exempt (`false`). Regular raise to `$57,784` = **`+$13,584`**. Migration week (48 hrs -> `$727.68/wk`) remains governed by `$57,784` (**`+$13,584`**).
- **`RS` (`$55,600`):** Non-exempt (`false`). Regular raise to `$57,784` = **`+$2,184`**. Migration week (80 hrs -> `80 × $15.16 = $1,212.80/wk`, `× 52 = $63,065.60`) requires a minimum whole-dollar annual base of **`$63,066`** (`$63,066 / 52 = $1,212.81/wk`) -> migration raise **`+$7,466`**.
- **`AM` (`$57,100`):** Non-exempt (`false`—above 2025's `$56,485` but below 2026's `$57,784`). Regular raise = **`+$684`**. Migration week (62 hrs -> `$939.92/wk`) remains governed by `$57,784` (**`+$684`**).
- **`SL` (`$64,000`):** Exempt on regular plan (`true`, regular raise **`$0`**). In an 84-hour migration week (`84 × $15.16 = $1,273.44/wk`, `× 52 = $66,218.88`), `$64,000` (`$1,230.77/wk`) fails Rule 2.5.1; preserving exemption requires a fixed annual base of **`$66,219`** -> migration raise **`+$2,219`**.
- **`DP` (`$86,500`):** Exempt under both plans (`true`; `$0` regular raise; 56 hrs -> `$848.96/wk`, `$0` migration raise).

Regular-plan compliance raises total **`$16,452.00`** (`co_raise_usd`); migration-plan raises total **`$23,953.00`**. Operationally, capping `RS` and `SL` below `73` and `81` hours respectively during migration would avoid permanently embedding `$7,501.00` in annual payroll.

---

## New York

Under the **New York Electronic Signatures and Records Act (ESRA)**, **New York State Technology Law §§ 301–309** (specifically **§ 304(2)** supplying signature equivalence unless excluded by **§ 307**, viewed alongside federal E-SIGN, **15 U.S.C. §§ 7001–7006**), **4** assigned items qualify (`ny_eligible_count = 4`) and **5** are excluded (`ny_excluded_count = 5`) in normal operations (`ny_esign_instrument_schedule.csv`):

- **`GENERAL` Coverage (3 items — eligible in normal and outage modes):**
  - `agreements` (prospective NY MSA on Portal) and `authorizations` (ULOC Borrower Intake Authorization on Portal) fall within **N.Y. State Tech. Law § 304(2)** and outside all § 307 exclusions.
  - `addenda` (Non-Negotiable Commission Addendum on Portal), which designates a contractual beneficiary to receive unpaid balances at death without appointing any agent or trustee, falls squarely within the **§ 307(1)(a) statutory carve-out** ("with the exception of: (a) contractual beneficiary designations") and retains full signature equivalence.
- **`CATEGORY` Exclusions (4 items — excluded on all systems):**
  - `wills`, `codicils` (**N.Y. EPTL §§ 1-2.1, 3-2.1**), `testamentary_trusts`, and `health_care_proxies` (including express consent to a DNR order submitted indivisibly; see **N.Y. Public Health Law Arts. 29-C & 29-CC**) are categorically excluded under **N.Y. State Tech. Law § 307(1)** (disposition of person or property upon death/incompetence or appointment of a fiduciary). Reassigning them to Vault does not cure exclusion. New York's enacted Electronic Wills Act (EPTL Art. 3 Part 6) is not yet effective as of February 20, 2026 and does not amend ESRA § 307(1). (Sections 307(3)–(4) concerning recordable real property conveyances and facilitator exceptions do not apply.)
- **`WORKFLOW`-Dependent Negotiable Items (2 items under § 307(2)):**
  - **N.Y. State Tech. Law § 307(2)** excludes negotiable instruments and other instruments of title where possession confers title **unless** the electronic record is created, stored, or transferred in a manner allowing **only one unique, identifiable, and unalterable version** that cannot be copied except in a form readily identifiable as a copy.
  - `portal_notes` (Negotiable Promissory Note on **Portal**): **Excluded** (`eligible = false`, `outage_eligible = false`, `basis = WORKFLOW`) because Portal emails identical equal-standing PDFs to every party, failing § 307(2). Reassigning to Vault in normal mode would establish equivalence.
  - `vault_titles` (Negotiable Instrument of Title on **Vault**): **Eligible in normal mode** (`eligible = true`, `basis = WORKFLOW`) because Vault enforces single-holder registration, immutability, control transfer, and copy markings. **Excluded in outage mode** (`outage_eligible = false`) because two disconnected Vault sites could independently execute equally operative transfers of the same instrument to different holders, destroying § 307(2)'s uniqueness and single-control mandate despite unchanged download markings.

### Treasury Dry Run Results

Issuing one instrument per positive monthly settlement sensitivity fee (`2021-10`, `2022-02`, `2022-03`, `2022-04`, `2022-05`) with no rerouting:
- **Both screens (`addenda`, Portal):** `2021-10` (`$18,660.00`) and `2022-02` (`$8,400.00`) -> released in both runs (`$0.00` held).
- **History alone (`portal_notes`, Portal):** `2022-03` (`$20,277.20`) and `2022-05` (`$26,438.80`) -> held in both runs (**`ny_withheld_usd = $46,716.00`**).
- **Cohort alone (`vault_titles`, Vault):** `2022-04` (`$36,800.00`) -> released in normal processing, but **held in outage mode**, raising total outage withholdings to **`$83,516.00`** (`ny_outage_withheld_usd`).

---

## Controls

1. **Litigation Hold & Preservation Steps (Trigger Date: February 20, 2026):** Because Entity-03A3 reasonably anticipates a referral fee dispute as of today, preservation duties attach immediately under **Fed. R. Civ. P. 37(e)**, *Zubulake v. UBS Warburg LLC*, 220 F.R.D. 212 (S.D.N.Y. 2003), and New York spoliation precedent (*VOOM HD Holdings LLC v. EchoStar Satellite L.L.C.*, 93 A.D.3d 33 (1st Dep't 2012), pertinent given the MSA's New York County venue clause). Counsel has drafted—and **not transmitted**—two custodian-specific litigation holds:
   - **`FINANCE`:** Suspend auto-deletion and preserve referral fee reserve workpapers, monthly commission models (`72095e5f_EX_02_workbook.xlsx`), lender compensation workbooks (`EX_02_workbook.xlsx`), invoices, bank collection records, interest vs. loan service fee breakdowns, Treasury withholding logs, and Finance correspondence.
   - **`PARTNER_OPS`:** Preserve all MSA drafts and executed copies (`71dcb0ba_EX_01_document.docx`, `EX_06_document.docx`), termination notices and overnight carrier receipts, CRM history (`Party-355D`) and cohort (`disposition_type_c`) databases and guides (`EX_01_document.docx`, `EX_07_document.docx`), SalesExec agent notes, warm-transfer and portal logs, soft credit pull consents, funding proposals, and SoFi/Lendio communications.
2. **Audit Trail, Production Tagging & Matter Tracking:** All nine review exhibits have been tagged `RESPONSIVE` with empty `objection_codes` across their functional Bates groups (`LENDERS`, `MONTHLY`, `HISTORY`, `COHORT`, `MSA_BASE`, `MSA_COMPARE`, `PARTNER`, `GENERAL`, `SCRIPT`). Matter tracker statuses are recorded as `lender_review = REPAIR`, `monthly_review = REPAIR`, `settlement_review = DISPUTE`, and `bid_review = ESCALATE`.
3. **Operational & Security Remediation:** Rebuild both spreadsheets to eliminate row-shifted formulas, `#DIV/0!` errors, and 16 circular references; reconcile collections at the loan level net of bona fide interest and Exhibit B attribution before approving any reserve or guarantee; unify CRM collection screens (`PAID-DEAD/NURTURE` handling and `Invoiced` label correction); replace manual SalesExec warm-transfer tagging with unique automated tracking IDs; enforce MSA Exhibit C security requirements (GLBA 16 C.F.R. Part 313, CCPA, 90-day access logs, U.S. data localization, annual SOC 2/ISO-27001 attestation, immediate breach notice); migrate negotiable promissory notes from Portal to Vault; and implement an engineering fail-closed lock blocking Vault negotiable transfers whenever inter-site consensus is lost.
