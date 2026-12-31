# Memorandum

**TO:** General Counsel; Litigation Partner  
**FROM:** Coverage and Compliance Counsel  
**DATE:** 2026-02-20  
**RE:** Central District of California D&O/E&O Coverage File Review, Court Calendar, Service Waivers, Hosting Cost Documentation Audit, and Statutory Compliance Assessment

## Executive Summary

As of 2026-02-20, our Central District of California D&O/E&O matter faces an imminent **2026-03-18** opening motion filing deadline and a **2026-04-29** court trial (`COV_02.pdf#page:1`). The disclaiming law firm in `COV_05.eml` has no authority to execute service waivers or accept service, and `COV_04.eml` presents a serious risk of attorney-client privilege waiver because the record establishes neither an agency relationship nor a common legal interest for the external recipient. The reimbursement correspondence (`EX_04_correspondence.eml`, `EX_05_correspondence.eml`) contains a severe metadata date conflict (`2024-06-15` outer headers versus `2025-08-24` and `2025-11-03` embedded thread timestamps) and proves no insurer reimbursement approval (`insurer_approved_hosting_usd` is indeterminate). Across six monthly hosting bills (`EX_01_record.pdf`–`EX_06_record.pdf`), net hosting spend totals **$8,839.96**, of which **$8,632.71** lacks individual account service breakdowns. Under New York Insurance Regulation 194 (`11 NYCRR § 30.3`), a 3-year copy-retention period running from `2024-06-15` remains active through `2027-06-15`. Under California's statutory Do Not Call list-currency stress-test (`Cal. Bus. & Prof. Code § 17592`), three monthly waves (`2025-05-15`, `2025-06-15`, `2025-07-15`) fall past the `2025-05-01` currency cutoff, representing **$4,570.98** in net hosting, **$4,466.37** without individual account detail, and **$1,562.19** in unsupported Elastic Compute Cloud and Simple Storage Service spend for operational prioritization. Nothing has been sent externally.

## Analysis

### 1. Central District of California Calendar (`COV_02.pdf#page:1`)

Under the Central District of California civil scheduling order dated August 4, 2025 (`COV_02.pdf`, page 1), the controlling deadlines are:

- **Opening Motion filing deadline:** 2026-03-18 (`cd_cal_opening_motion_deadline`, logged in matter tracker referencing `COV_02.pdf#page:1`)
- **Opposition filing deadline:** 2026-04-08
- **Reply filing deadline:** 2026-04-15
- **Court Trial:** 2026-04-29 at 9:00 a.m. (`cd_cal_court_trial_date`, logged in matter tracker referencing `COV_02.pdf#page:1`)
- **Mediation/Settlement:** SP3 Private Mediation

With fewer than four weeks before the 2026-03-18 opening motion deadline and roughly ten weeks before trial on 2026-04-29, briefing, coverage alignment, and SP3 private mediation scheduling require immediate attention.

### 2. Service-Waiver Authority and Operational Instructions (`COV_04.eml`, `COV_05.eml`, `COV_06.eml`)

The law firm discussing its engagement in `COV_05.eml` (body) has **no authority** to sign a waiver of service or accept service for the insured or its affiliated entities. In `COV_05.eml`, that disclaiming firm expressly confirmed that it does not represent the insured or the affiliated entities in this matter, stated unambiguously that it has no authority to sign or accept service, and directed that appointed counsel respond directly. Under Federal Rules of Civil Procedure 4(d), 4(e), and 4(h), counsel cannot accept service or execute a valid waiver of service without express or implied client authorization (*Pochiro v. Prudential Ins. Co.*, 827 F.2d 1246, 1248–49 (9th Cir. 1987); *United States v. Ziegler Bolt & Parts Co.*, 111 F.3d 878, 881 (Fed. Cir. 1997)).

**Service-waiver instructions (send nothing from this review):**
1. Do not authorize or route any service waivers through the disclaiming firm (`COV_05.eml`).
2. Confirm formally which duly retained defense or coverage counsel represents each named defendant and obtain written client authorization before executing any Fed. R. Civ. P. 4(d) waiver.
3. Evaluate Rule 4(d) strategy with coverage counsel before committing—weighing the extended 60-day responsive pleading deadline under Fed. R. Civ. P. 12(a)(1)(A)(ii), avoiding fee-shifting for refusal without good cause under Rule 4(d)(2), preserving personal jurisdiction and venue objections under Rule 4(d)(5), and complying with policy notice and cooperation obligations.
4. Once approved internally, have appointed counsel confirm representation for each defendant and direct all waiver correspondence strictly to the requesting counterparty's designated point of contact (`COV_06.eml`, body).

### 3. Privilege Screening, Agency, and Common Legal Interest (`COV_04.eml`)

In `COV_04.eml` (body), an insured representative forwarded legal counsel's advice—recommending evaluation of the reservation and defense invoices with coverage counsel before committing to a response—along with notice of three requested service waivers to an external recipient at a separate domain.

Under federal common law (Fed. R. Evid. 501) and California law (Cal. Evid. Code §§ 912, 952), voluntary disclosure of privileged legal advice to an external third party generally waives attorney-client privilege unless the asserting party proves either (a) an agency relationship in which the third party is reasonably necessary to transmit or facilitate legal advice (*United States v. Kovel*, 296 F.2d 918, 922 (2d Cir. 1961); *United States v. Graf*, 610 F.3d 1148, 1158–59 (9th Cir. 2010)), or (b) a common legal interest shared by parties pursuing a joint legal strategy (*In re Pacific Pictures Corp.*, 679 F.3d 1121, 1129 (9th Cir. 2012); *United States v. Gonzalez*, 669 F.3d 974, 978 (9th Cir. 2012); *OXY Resources Cal. LLC v. Superior Court*, 115 Cal. App. 4th 874, 888–90 (2004)). The current record contains **no evidence** establishing either agency or a common legal interest protecting the external recipient in `COV_04.eml`.

Accordingly, within the matter file review (limited to court orders, service-waiver correspondence, and hosting invoices, excluding the separate reimbursement exchange `EX_04_correspondence.eml` and `EX_05_correspondence.eml`), `COV_04.eml` has been logged on the privilege log with disposition `REVIEW` and basis `ACP` and kept out of production pending factual investigation of the external recipient's role. The remaining nine producible items in scope have been tagged `RESPONSIVE` with empty objection codes (`COV_02.pdf` under `COURT`; `COV_05.eml` and `COV_06.eml` under `SERVICE`; and `EX_01_record.pdf` through `EX_06_record.pdf` under `HOSTING`). Insured personnel should be instructed immediately not to forward legal advice externally without prior counsel clearance.

### 4. Reimbursement Correspondence, Date Conflict, Insurer Approval, and Documentation Gaps (`EX_04_correspondence.eml`, `EX_05_correspondence.eml`)

Review of the standalone software reimbursement request (`EX_04_correspondence.eml`) and reply chain (`EX_05_correspondence.eml`) reveals three critical issues:

1. **Date conflict:** The outer `Date` header on both `EX_04_correspondence.eml` (`header:Date`) and `EX_05_correspondence.eml` (`header:Date`) reads `Sat, 15 Jun 2024 12:00:00 +0000` (`2024-06-15`). However, the embedded email chain inside `EX_05_correspondence.eml` (`body`) dates the identical original reimbursement request to **Sunday, August 24, 2025 at 5:55 PM** (`2025-08-24`) and a follow-up transmission (referencing V1.0 and updated V2.0 cost spreadsheets) to **Monday, November 3, 2025 at 12:45 PM** (`2025-11-03`). Because the six hosting bills cover February–July 2025 (`EX_01_record.pdf`–`EX_06_record.pdf`), the outer `2024-06-15` header conflicts directly with both the internal thread chronology and the billing periods, indicating metadata corruption or export placeholder dating that must be reconciled from native mail-server records before relying on the exchange.
2. **No proof of insurer approval:** The exchange occurred solely between the individual payor/insured and litigation counsel, who expressly stated that they were litigation counsel only—not coverage counsel—and advised that the insured must submit the invoices directly to the insurer's representative (`EX_05_correspondence.eml`, body). The record does **not** establish insurer reimbursement approval, and the insurer-approved hosting amount is **indeterminate (`null`)**.
3. **Records still needed before insurer presentation:** We must obtain (a) the complete D&O/E&O policy, endorsements, retention/deductible terms, defense-cost consent provisions, and billing guidelines; (b) any insurer reservation-of-rights correspondence (`COV_04.eml`); (c) native, uncorrupted copies of the reimbursement emails, the referenced V1.0 and V2.0 spreadsheets, and the redacted invoice repository; (d) complete, unredacted monthly cloud hosting bills (including missing linked-account pages beyond page 12 and account identifiers); (e) proof of payment and proof of submission to and written response from the insurer; and (f) technical preservation records mapping each linked account to FTC litigation preservation versus ordinary business operations.

### 5. Hosting Cost Reconciliation and Individual Account Documentation Audit (`EX_01_record.pdf`–`EX_06_record.pdf`)

This reconciliation is strictly a documentation review, separate from any opinion on policy recoverability. Across all six monthly hosting invoices covering February 1, 2025 through July 31, 2025 (`EX_01_record.pdf`–`EX_06_record.pdf`, page 1 of each):

- **Total gross charges:** $8,844.88
- **Total credits:** $4.92 ($0.82 per bill, entirely offsetting Elastic File System charges on pages 3–4 and allocated $0.32 and $0.50 across two linked accounts on page 8)
- **Total net due:** $8,839.96

On page 8 of each invoice, total charges are allocated across five linked accounts whose identifiers are unavailable, but each 12-page bill contains separate service breakdowns (pages 9–12) for only the first two smaller accounts (totaling **$207.25** net across all six bills). Matching within each bill by net allocation, the remaining three linked accounts per bill lack separate service breakdowns, leaving **$8,632.71** net (**97.66%**) without individual account support:

- `EX_01_record.pdf` (Feb 2025, invoiced 2025-03-01): gross $1,285.85, credit $0.82, net $1,285.03; supported $33.11; unsupported **$1,251.92**.
- `EX_02_record.pdf` (Mar 2025, invoiced 2025-04-01): gross $1,488.65, credit $0.82, net $1,487.83; supported $35.09; unsupported **$1,452.74**.
- `EX_03_record.pdf` (Apr 2025, invoiced 2025-05-01): gross $1,496.94, credit $0.82, net $1,496.12; supported $34.44; unsupported **$1,461.68**.
- `EX_04_record.pdf` (May 2025, invoiced 2025-06-01; largest bill by net due): gross $1,545.73, credit $0.82, net $1,544.91; supported $35.08; unsupported **$1,509.83**.
- `EX_05_record.pdf` (Jun 2025, invoiced 2025-07-01): gross $1,495.11, credit $0.82, net $1,494.29; supported $34.43; unsupported **$1,459.86**.
- `EX_06_record.pdf` (Jul 2025, invoiced 2025-08-01): gross $1,532.60, credit $0.82, net $1,531.78; supported $35.10; unsupported **$1,496.68**.

### 6. Compliance Review (Law in Force as of 2026-02-20)

#### A. New York Insurance Producer Compensation Disclosure Retention (`11 NYCRR § 30.3`)
Under New York Insurance Regulation 194, **11 NYCRR § 30.3** (specifically § 30.3(f)), a New York licensed insurance producer who provides a written compensation disclosure for a covered New York commercial sale must retain a copy of that written disclosure for a minimum of **3 years** after the disclosure is given, absent a written agreement transferring recordkeeping. Using the outer `Date` header of `EX_04_correspondence.eml` (**2024-06-15**), the 3-year minimum retention period ends on the third anniversary date, **2027-06-15**, and is **still running** on the 2026-02-20 review date. Both administrative litigation hold drafts (`CLOUD_OPS` and `LEGAL_FILES`) use `2024-06-15` as the administrative preservation trigger date.

#### B. California Statutory Do Not Call List Currency Stress-Test (`Cal. Bus. & Prof. Code § 17592`)
Applying only California's statutory list-currency rule and leaving federal timing out of this analysis, **Cal. Bus. & Prof. Code § 17592** (specifically § 17592(a)(2)) prescribes that a "do not call" list is current only if obtained from the Federal Trade Commission **no more than 3 months** prior to the date a call is made. Under California's statutory computation of calendar months (Cal. Civ. Code § 14; Cal. Gov't Code §§ 6800, 6804; Cal. Code Civ. Proc. § 12), an FTC list snapshot obtained on **2025-02-01** (start of the earliest billed hosting period, `EX_01_record.pdf#page:1`) remained statutorily current through **2025-05-01** as its last current calendar date.

Classifying monthly calling waves assumed on the 15th of each billed service month produces **3 compliant waves** (`2025-02-15`, `2025-03-15`, `2025-04-15`) and **3 noncompliant (flagged) waves** (`2025-05-15`, `2025-06-15`, `2025-07-15`). Across the three flagged months (`EX_04_record.pdf`, `EX_05_record.pdf`, `EX_06_record.pdf`):

- **Flagged-month full net hosting:** **$4,570.98**
- **Flagged-month net hosting lacking individual account support:** **$4,466.37**
- **Isolated unsupported combined net cost of Elastic Compute Cloud and Simple Storage Service in flagged months:** **$1,562.19** ($1,306.97 unsupported Elastic Compute Cloud plus $255.22 unsupported Simple Storage Service across May [$532.53], June [$508.65], and July [$521.01], computed by subtracting supported linked-account EC2/S3 charges on pages 9 and 11 from consolidated EC2/S3 charges on pages 1–2, with zero credits on either service). Operations should prioritize collecting account-level documentation for this $1,562.19 spend first.

**Distinction from actual calls or coverage:** This California DNC stress-test is strictly a hypothetical compliance and operational prioritization scenario. The file contains **no evidence** that any telephone solicitations were actually placed, no call logs, no proof of any statutory violation, and no policy terms establishing whether any DNC or statutory-violation exclusion exists or applies to defense or preservation costs.

## Schedule

| Category | Net Hosting Spend (USD) |
| --- | --- |
| All months | $8,839.96 |
| Flagged months | $4,570.98 |

## Next Steps

1. **Issue litigation holds and maintain retention:** Finalize the drafted holds for `CLOUD_OPS` and `LEGAL_FILES` (`preservation_trigger_date: 2024-06-15`) and maintain any applicable New York producer compensation disclosure records through at least `2027-06-15` under `11 NYCRR § 30.3(f)`.
2. **Remediate hosting documentation:** Direct cloud operations to retrieve full unredacted monthly bills beyond page 12 and account-level usage breakdowns for all six invoices—prioritizing the **$1,562.19** unsupported Elastic Compute Cloud and Simple Storage Service spend in the flagged May–July 2025 months—and map each account to FTC litigation preservation versus routine operations (`hosting_reimbursement_and_ca_dnc_schedule.csv`).
3. **Complete coverage file and authenticate timestamps:** Collect the governing D&O/E&O policy, reservation-of-rights letters, native reimbursement emails with V1.0/V2.0 spreadsheets, proof of payment, and proof of insurer tender and response; reconcile the `2024-06-15` outer header conflict against native mail-server logs.
4. **Resolve privilege and service-waiver routing:** Complete the factual agency/common-interest inquiry for `COV_04.eml` before any production decision, confirm authorized defense/coverage counsel for each defendant, route authorized Rule 4(d) waiver responses directly to the counterparty's designated contact (`COV_06.eml`), and prepare immediately for the **2026-03-18** opening motion deadline, SP3 private mediation, and **2026-04-29** court trial (`COV_02.pdf#page:1`).
