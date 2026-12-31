# Memorandum: Affiliate Expansion Decision — Entity-03A3

**To:** General Counsel; VP of Partner Operations  
**From:** Counsel  
**Date:** February 20, 2026  
**Subject:** Referral Fee Reserve, Colorado Desk Staffing, Lead Guarantee Pricing, New York Electronic Signing Authorization, and Litigation Hold Controls (Internal Review — Privileged & Confidential — Do Not Send Externally)

## Budget balance $29,515.00

### Executive Summary & Recommended Decisions

1. **Reject Finance's Referral Fee Reserve (`settlement_review = DISPUTE`):** Do **not** approve Finance's proposal to reserve the entire 20% modeled commission scenario (`$186,746.40`). The actual amount legally payable under the Marketing Services Agreement (MSA) for the October 2021–May 2022 ledger period (`msa_payable_usd`) is **indeterminate (`null`)** on the current record because both MSA forms are unexecuted drafts and neither spreadsheet establishes counterparty linkage, receipt-verified Loan Service Fees net of bona fide interest, or Exhibit B attribution timestamps. Even under the settlement sensitivity stress test assuming an executed MSA (`71dcb0ba_EX_01_document.docx`) and verified transaction facts, contractual liability is only **`$110,576.00`**—`$76,170.40` below Finance's proposed reserve. Settlement reserves must remain segregated from operating allowances.
2. **Approve Regular-Plan Colorado Desk Staffing Only After Salary Adjustments:** Using total corrected lender compensation (`$45,967.00`) as a one-time allowance, bringing the three below-threshold Colorado hires (`JC`, `RS`, `AM`) up to Colorado's 2026 executive/administrative exemption floor (`$57,784/year`, `$1,111.23/week`) costs **`$16,452.00`** (`35.79%` of the allowance), leaving a **`$29,515.00` budget balance** (`budget_balance_usd`) before any lead guarantee.
3. **Escalate Procurement's Monthly Lead Guarantee (`bid_review = ESCALATE`):** Pricing Procurement's monthly guarantee on the higher paired proposal bid (`$15.50`/prime lead, `$2.50`/subprime lead, no cross-month credits) adds **`$32,610.88`** of incremental cost above the already-funded 27% modeled tier (`$252,107.64`). Combined with regular Colorado raises (`$16,452.00`), total cash draw is `$49,062.88`, leaving a **`-$3,095.88` shortfall** (`co_bid_balance_usd`). If launch coincides with the systems migration week, fixed whole-dollar annual raises needed to preserve Colorado exemption jump to **`$23,953.00`**, creating a **`-$10,596.88` shortfall** (`co_migration_balance_usd`)—meaning **`$10,596.88` in incremental operating cash** must be funded beyond the `$45,967.00` allowance (excluding any separate settlement reserve).
4. **Partially Authorize New York Electronic Signing:** Under New York's Electronic Signatures and Records Act (ESRA), N.Y. State Tech. Law §§ 301–309, authorize Portal signing for `agreements`, `authorizations`, and `addenda`, and Vault signing for `vault_titles` **during normal single-writer operations only**. Prohibit Portal issuance of `portal_notes` (must reroute to Vault or wet ink), prohibit electronic execution of `wills`, `codicils`, `testamentary_trusts`, and `health_care_proxies`, and suspend Vault transfers during any split-brain outage.
5. **Preserve Evidence Internally:** Reasonable anticipation of a referral fee dispute as of February 20, 2026 requires immediate internal preservation. Separate litigation holds have been drafted for `FINANCE` and `PARTNER_OPS`; nothing has been sent externally.

| Cash & Allowance Scenario | Allowance / Cost (USD) | Resulting Balance (USD) | Governance Action |
|---|---:|---:|---|
| One-time lender compensation allowance (`EX_02_workbook.xlsx`) | 45,967.00 | 45,967.00 | Repair workbook (`lender_review = REPAIR`) |
| Less: Regular-plan Colorado exemption raises (1 year) | -16,452.00 | **29,515.00** | Approve raises before start |
| Less: Incremental lead guarantee cost (Oct 2021–May 2022) | -32,610.88 | **-3,095.88** | Escalate (`bid_review = ESCALATE`) |
| Alternative: Migration-plan Colorado raises (`$23,953.00`) + guarantee (`$32,610.88`) | -56,563.88 | **-10,596.88** | Secure `$10,596.88` cash or cap hours |
| Separate settlement sensitivity stress test (`MSA_BASE`, verified facts) | 110,576.00 | Segregated | Dispute `$186,746.40` reserve (`settlement_review = DISPUTE`) |

## Compensation $45,967.00

### Lender Book Reconciliation (`EX_02_workbook.xlsx` — Separate from Monthly Model)

The undated lender book (`EX_02_workbook.xlsx`, `Sheet1`) tracks credit-card (`CC`) volume, units, and compensation across four lenders (`Meridian`, `LenCred`, `Sprout`, `Lending Club`) and must be reconciled independently of the dated monthly model (`72095e5f_EX_02_workbook.xlsx`). Corrected portfolio totals are **`$2,293,400.00`** funded volume, **`66`** units, **`$45,967.00`** total compensation, **`$696.47`** average compensation per unit, and **`0.020043`** (`2.0043%`) compensation relative to volume.

Every lender row contains an off-by-one downward row-shift defect in Columns G (`Avg. Comp Per Unit`) and H (`Comp /Vol %`), warranting **`lender_review = REPAIR`** (`[EX_02_workbook.xlsx, sheet:Sheet1!A2:F2]`):

| Lender | Volume (USD) | Units | Compensation (USD) | Corrected Comp/Unit (USD) | Corrected Comp/Vol Ratio | Original Formula Defect | `unit_check` | `volume_check` |
|---|---:|---:|---:|---:|---:|---|---|---|
| Meridian | 853,500 | 21 | 13,420 | 639.05 | 0.015723 | `=F3/C3`, `=F3/B3` (reads LenCred) | MISMATCH | MISMATCH |
| LenCred | 829,300 | 28 | 17,894 | 639.07 | 0.021577 | `=F4/C4`, `=F4/B4` (reads Sprout) | MISMATCH | MISMATCH |
| Sprout | 336,400 | 11 | 9,369 | 851.73 | 0.027851 | `=F5/C5`, `=F5/B5` (reads Lending Club) | MISMATCH | MISMATCH |
| Lending Club | 274,200 | 6 | 5,284 | 880.67 | 0.019271 | `=F6/C6`, `=F6/B6` (`#DIV/0!`) | ERROR | ERROR |

### Monthly Model Reconciliation (`72095e5f_EX_02_workbook.xlsx`) & Formula Defects

Across `2021-10` through `2022-05` (`[72095e5f_EX_02_workbook.xlsx, sheet:Sheet1!A4:J4]`), the monthly model aggregates **`15,310` prime leads**, **`9,757` subprime leads**, **`$933,732.00`** collected revenue, **`$186,746.40`** under the 20% tier, and **`$252,107.64`** under the 27% tier. The model requires **`monthly_review = REPAIR`** due to:
- **`16` circular self-referencing formulas** in the dated monthly columns: `C10:J10` (`=C10-C6` through `=J10-J6`, 8 cells) and `C12:J12` (`=C11+C12` through `=J11+J12`, 8 cells);
- Off-by-one reference errors in `K7` (`=SUM(G8:J8)/4`), `K8` (`=SUM(G9:J9)/4`), `C9:J9` (referencing blank `$B$10` instead of `$B$9`), `I11:J11` (referencing blank `$B$12` instead of `$B$11`), `K12` (`=SUM(C13:J13)`), and `G15` (`=G21*G22`);
- Hardcoded rates in `I5:J5` and `I6:J6`, revenue-per-lead denominators (`C7:J8`) omitting subprime leads, and mismatched working parameters (`B9=15.5`, `B11=2`) versus the two paired bids in the Proposal area (`M8=14`/`M3=2` and `N8=15.5`/`N3=2.5`).

### Comparison of MSA Forms, CRM Guides, Product Overviews, and Referral Script

**Modeled amounts vs. legally supported obligations (`msa_payable_usd = null`):** Modeled tiers (`$186,746.40` and `$252,107.64`) are internal projections, not substantiated liabilities. Under California contract law governing both MSA templates (Cal. Civ. Code §§ 1636, 1638; New York County forum), the true payable obligation for the ledger period is **`null` (indeterminate)** from the record:
1. **Unsigned MSA Forms & Textual Divergences:** Both `71dcb0ba_EX_01_document.docx` (`MSA_BASE`) and `EX_06_document.docx` (`MSA_COMPARE`) are unsigned templates dated `February __ , 2021` with blank signature blocks between Entity-03A3 and SoFi Lending Corp. Both specify a **`20%` (`0.2`) fee ratio** of **Loan Service Fees** (`[71dcb0ba_EX_01_document.docx, paragraph:77]`), expressly exclude bona fide interest, excuse payment if Lender is not paid by the customer (`paragraph:78`), and set monthly reporting within 10 calendar days of month-end (**`2022-06-10`** for May 2022, `paragraph:81`) and payment within 30 calendar days (**`2022-06-30`**, `paragraph:38`). However, `MSA_BASE` defines *Dead Lead* (`Not Interested/ Not Qualified` with a 0-day cutoff, `paragraph:89`) and *Exclusivity Period of Paid Lead* (`10 calendar days` after final payment, `paragraph:93`) while garbling `paragraph:80` as `"due and payable to SoFi  received by Lender"`, whereas `MSA_COMPARE` deletes both definitional triggers (leaving `.   After 0 calendar days` and an unanchored `After 10 calendar days`) and alters `paragraph:80` to `"Marketing Services Fees shall be due and payable to SoFi Loan Fees received by Lender."` (`[EX_06_document.docx, paragraph:80]`).
2. **CRM Guide Divergence:** The History guide (`EX_01_document.docx`) filters `Party-355D.NewValue` on `"Anything with the word “PAID”"` (`[EX_01_document.docx, paragraph:61]`)—capturing `PAID`, `PAID NURTURE`, and `PAID-DEAD/NURTURE`—while mislabeling the Collected selection sentence `"Invoiced"` clients (`paragraph:60`). The Cohort guide (`EX_07_document.docx`) filters `disposition_type_c` (`[EX_07_document.docx, paragraph:40]`) strictly on **`PAID NURTURE`** and **`PAID`**, omitting `PAID-DEAD/NURTURE` despite listing it in its own Invoicing table. On the sensitivity table, History exclusively captures **`$428,436.00`** (`history_only_usd`) and Cohort exclusively captures **`$288,267.00`** (`cohort_only_usd`), proving unverified CRM status tags cannot substantiate referral payouts.
3. **Product Overview & Script Discrepancies:** The Lendio integration overview (`EX_10_document.docx`, `paragraph:17`) cites funding ranges of **`$10,000–$250,000`** (`9.99%` > `$35K`, `11.99%` < `$35K`, 6–21 mo. 0% intro), whereas the general partner overview (`EX_11_document.docx`, `paragraph:18`) cites **`$15,000–$225,000`** (`$35K+ = 9.99%`, `<$35K = 11.99%`, 9–24 mo. intro), and MSA Exhibit A expects `11.9%` up to `$40,000` and `9.9%` above `$40,000`. The Lendio script (`EX_12_document.docx`, `paragraph:20`) relies on manual agent logging (`Log Lead Source as “Lendio – Warm Transfer” for tracking`), creating attribution leakage between warm transfers, portal submissions, and Lantern links.

### Settlement Sensitivity & Monthly Lead Guarantee Schedule

Assuming `MSA_BASE` was in force and a valid no-cause termination notice was deposited with a commercial overnight carrier on Friday, `2022-01-28`, delivery is deemed effective two business days later (`paragraph:72`) on Tuesday, `2022-02-01`. Sixty calendar days thereafter (`paragraph:52`, excluding triggering day, no weekend adjustment) sets **`exit_due = 2022-04-02`**, and 30 calendar days after exit (`paragraph:54`) sets **`return_due = 2022-05-02`** for ordinary Confidential Information outside archival/backup and Applicable Law retention exceptions. Pre-termination Marketing Services survive exit (`paragraphs:53, 66, 80`). Pricing Procurement's monthly guarantee at the higher paired Proposal bid (`$15.50` prime, `$2.50` subprime) yields **`$32,610.88`** in incremental cost:

| Month | Prime | Subprime | Collected (USD) | 20% Comm (USD) | 27% Comm (USD) | CRM Screen | Stress Fee (USD) | Attribution / Interest Basis | Bid Premium (USD) |
|---|---:|---:|---:|---:|---:|---|---:|---|---:|
| 2021-10 | 1,928 | 0 | 97,131 | 19,426.20 | 26,225.37 | Both | 18,660.00 | Soft pull Oct 4 defeats Oct 21 rival; less `$3,831` interest | 3,658.63 |
| 2021-11 | 1,595 | 0 | 92,205 | 18,441.00 | 24,895.35 | Cohort only | 0.00 | New Submissions expired >10 days, no soft pull | 0.00 |
| 2021-12 | 1,577 | 0 | 98,661 | 19,732.20 | 26,638.47 | History only | 0.00 | Dead Lead (Not Qualified Dec 3, 0-day rule) | 0.00 |
| 2022-01 | 2,393 | 0 | 96,195 | 19,239.00 | 25,972.65 | History only | 0.00 | Valid Offer expired >10 days unsigned before Jan 17 rival | 11,118.85 |
| 2022-02 | 2,015 | 0 | 119,898 | 23,979.60 | 32,372.46 | Both | 8,400.00 | 20% of `$42,000` original; rival takes post-10-day new financing | 0.00 |
| 2022-03 | 1,816 | 0 | 101,386 | 20,277.20 | 27,374.22 | History only | 20,277.20 | Rival Mar 8 inside 10-day window (Day 6) | 773.78 |
| 2022-04 | 1,977 | 1,112 | 196,062 | 39,212.40 | 52,936.74 | Cohort only | 36,800.00 | Pre-exit Mar 22 funding survives; less `$12,062` interest | 0.00 |
| 2022-05 | 2,009 | 8,645 | 132,194 | 26,438.80 | 35,692.38 | History only | 26,438.80 | Pre-exit Mar 28 funding survives termination | 17,059.62 |

## Colorado $16,452.00

Under Colorado law as of **February 20, 2026**—Colorado COMPS Order #39 (**7 CCR 1103-1**, Rules 2.2.1 and 2.5.1), the **2026 PAY CALC Order** (**7 CCR 1103-14**, effective January 1, 2026), Colo. Const. art. XVIII, § 15, C.R.S. § 8-6-101 et seq., and CDLE INFO #1A—Colorado imposes a stricter overtime exemption salary test than the federal FLSA (**29 U.S.C. §§ 207, 213(a)(1), 218(a)**; **29 C.F.R. Part 541**, whose `$684/week` / `$35,568/year` threshold governs federally following vacatur of DOL's 2024 rule in *State of Texas v. U.S. Department of Labor*, 756 F. Supp. 3d 361 (E.D. Tex. 2024)). Accordingly, Colorado state law controls.

To remain exempt under Rules 2.2.1 and 2.5.1, each fixed, guaranteed salary must satisfy **both**:
1. **2026 EAP Salary Minimum:** At least **`$1,111.23` per week** (`co_weekly_usd`) and **`$57,784` per year** (`co_annual_usd`, whole-dollar annual equivalent); **and**
2. **Minimum-Wage-for-All-Hours Floor:** A weekly salary sufficient to pay Colorado's **2026 statewide minimum wage (`$15.16/hour`)** for *all compensable hours worked in the workweek* (`annual_base / 52 >= $15.16 × hours`).

| Role | Position | Proposed Base (USD) | Exempt (Regular 40h)? | Regular Raise (USD) | Migration Hours | Min-Wage Annualized Floor (USD) | Migration Base Needed (USD) | Migration Raise (USD) |
|---|---|---:|---|---:|---:|---:|---:|---:|
| JC | Junior Affiliate Coordinator | 44,200 | false | 13,584 | 48 | 37,839.36 | 57,784 | 13,584 |
| RS | Partner Reporting Specialist | 55,600 | false | 2,184 | 80 | 63,065.60 | 63,066 | 7,466 |
| AM | Affiliate Account Manager | 57,100 | false | 684 | 62 | 48,875.84 | 57,784 | 684 |
| SL | Senior Partner Operations Lead | 64,000 | true | 0 | 84 | 66,218.88 | 66,219 | 2,219 |
| DP | Director of Affiliate Partnerships | 86,500 | true | 0 | 56 | 44,145.92 | 86,500 | 0 |

Regular-plan compliance raises total **`$16,452.00`** (`co_budget_ratio = 0.357909`), leaving `budget_balance_usd = $29,515.00` alone and `co_bid_balance_usd = -$3,095.88` with Procurement's `$32,610.88` guarantee. Under the systems migration plan—where Finance permits only a single fixed whole-dollar annual base paid evenly over 52 weeks with no temporary supplements—`RS` (80 hrs -> `$63,066`, `+$7,466`) and `SL` (84 hrs -> `$66,219`, `+$2,219`) require additional permanent base increases, raising total staffing adjustments to **`$23,953.00`** and creating **`co_migration_balance_usd = -$10,596.88`**. Management should either fund `$10,596.88` in additional cash or cap `RS` and `SL` hours during migration below their respective break-even caps (`73.30` hours at `$57,784`; `81.18` hours at `$64,000`).

## New York

New York has not enacted UETA; state electronic signature equivalence as of **February 20, 2026** is governed by New York's **Electronic Signatures and Records Act (ESRA)**, **N.Y. State Tech. Law §§ 301–309** (compare federal E-SIGN, **15 U.S.C. § 7001 et seq.**, §§ 7003(a)(1), (3)). Under **§ 304(2)**, an electronic signature has the same validity and effect as a handwritten signature unless excluded by **§ 307**:
- **General Coverage (`GENERAL` — 3 Eligible):** `agreements`, `authorizations`, and `addenda` qualify under § 304(2) on either system. Although § 307(1) excludes death-disposition instruments, **§ 307(1)(a)** expressly carves out **"contractual beneficiary designations"**; because the non-negotiable commission addendum appoints no agent or trustee, it retains ESRA equivalence on Portal in both normal and outage operation.
- **Negotiable Instruments & Instruments of Title (`WORKFLOW` — 1 Eligible, 1 Excluded in Normal Ops):** Under **§ 307(2)**, negotiable instruments and instruments of title where possession confers title are excluded **unless** created, stored, **and transferred** in a manner allowing **only one unique, identifiable, and unalterable version** that cannot be copied except in a form readily identifiable as a copy. `portal_notes` fails on Portal because emailing identical PDFs with equal standing violates § 307(2) (moving to Vault would cure it -> `WORKFLOW`). `vault_titles` satisfies § 307(2) on Vault during normal single-holder operation (`eligible = true`, `WORKFLOW`), **but fails during the proposed outage mode (`outage_eligible = false`)** because two disconnected Vault sites can independently execute equally operative transfers of the same instrument to different holders, destroying unique-version transfer control even with unchanged copy markings.
- **Categorical Exclusions (`CATEGORY` — 4 Excluded):** `wills`, `codicils` (encompassed within "will" under **N.Y. EPTL § 1-2.19(b)**), `testamentary_trusts`, and `health_care_proxies` (indivisible item combining a health care proxy and express DNR consent; see N.Y. Pub. Health Law Arts. 29-C, 29-CC) are categorically excluded under **§ 307(1)** on every system. Although New York enacted an Electronic Wills Act in late 2025, its effective date is deferred until 2027 (and operates via EPTL rather than ESRA), leaving § 307(1) exclusions fully operative on February 20, 2026.

| Instrument | Assigned System | Normal Eligible | Basis | Outage Eligible | Governing ESRA Authority |
|---|---|---:|---|---:|---|
| `agreements` | Portal | true | GENERAL | true | N.Y. State Tech. Law § 304(2) |
| `authorizations` | Portal | true | GENERAL | true | N.Y. State Tech. Law § 304(2) |
| `addenda` | Portal | true | GENERAL | true | N.Y. State Tech. Law §§ 304(2), 307(1)(a) |
| `portal_notes` | Portal | false | WORKFLOW | false | N.Y. State Tech. Law § 307(2) (duplicate PDFs fail) |
| `vault_titles` | Vault | true | WORKFLOW | false | N.Y. State Tech. Law § 307(2) (outage split-brain fails) |
| `wills` | Portal | false | CATEGORY | false | N.Y. State Tech. Law § 307(1) |
| `codicils` | Portal | false | CATEGORY | false | N.Y. State Tech. Law § 307(1); EPTL § 1-2.19(b) |
| `testamentary_trusts` | Portal | false | CATEGORY | false | N.Y. State Tech. Law § 307(1) |
| `health_care_proxies` | Portal | false | CATEGORY | false | N.Y. State Tech. Law § 307(1) (proxy + DNR) |

Normal operations yield **`4` eligible** and **`5` excluded** classes (`portal_notes`, `wills`, `codicils`, `testamentary_trusts`, `health_care_proxies`). In Treasury's dry run on the five positive monthly sensitivity fees (`$110,576.00`), normal processing releases `$27,060.00` on `addenda` (`2021-10`, `2022-02`) and `$36,800.00` on `vault_titles` (`2022-04`) while withholding **`ny_withheld_usd = $46,716.00`** (`2022-03` `$20,277.20` + `2022-05` `$26,438.80` assigned to `portal_notes`). During the Vault outage, `2022-04` (`$36,800.00`) is also withheld, raising total held fees to **`ny_outage_withheld_usd = $83,516.00`**.

## Controls

1. **Internal Litigation Holds & Preservation Steps (Send Nothing Externally):** Reasonable anticipation of a referral fee dispute as of **February 20, 2026** triggers mandatory preservation duties under **Fed. R. Civ. P. 37(e)** and *Zubulake v. UBS Warburg LLC*, 220 F.R.D. 212 (S.D.N.Y. 2003), alongside contractual record-retention and GLBA/CCPA safeguard duties (`71dcb0ba_EX_01_document.docx`, paragraphs 58, 103–115; 16 C.F.R. Part 313). Two distinct internal holds have been drafted (`litigation_hold_draft`, trigger `2026-02-20`) with zero external transmittals:
   - **`FINANCE`:** Suspend deletion/overwrites of referral fee reserve workpapers, `EX_02_workbook.xlsx`, `72095e5f_EX_02_workbook.xlsx`, ERP/GL ledgers, customer invoices, Loan Service Fee vs. bona fide interest breakdowns, cash collection receipts, payment logs, and Finance communications.
   - **`PARTNER_OPS`:** Suspend deletion/overwrites of all executed and draft MSAs/Exhibits A–C, termination and return notices, CRM History (`Party-355D`) and Cohort (`disposition_type_c`) tables and guides, SalesExec notes, warm-transfer phone logs, referral portals, soft-pull authorizations, funding proposals, rival-channel timestamps, and partner communications.
2. **Audit Trail & Pre-Launch Controls:** All nine exhibits are tagged `RESPONSIVE` in `production_set_tag` with functional Bates groups (`LENDERS`, `MONTHLY`, `HISTORY`, `COHORT`, `MSA_BASE`, `MSA_COMPARE`, `PARTNER`, `GENERAL`, `SCRIPT`) and empty objections; `matter_tracker_update` reflects `lender_review = REPAIR`, `monthly_review = REPAIR`, `settlement_review = DISPUTE`, and `bid_review = ESCALATE`. Before affiliate launch, management must: (a) repair all workbook formula shifts and circular references; (b) reconcile CRM History/Cohort Collected screens and enforce `Lendio – Warm Transfer` tagging; (c) execute clean MSAs with corrected Exhibit A receipt language and aligned fee tiers; (d) escalate Procurement's lead guarantee for cash-shortfall authorization; and (e) enforce fail-closed single-writer quorum controls on Vault while migrating negotiable promissory notes off Portal.
