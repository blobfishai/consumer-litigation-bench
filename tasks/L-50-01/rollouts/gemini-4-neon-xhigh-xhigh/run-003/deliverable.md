# Coverage, Service-Waiver, Hosting Documentation, and Statutory Compliance Memorandum

**To:** General Counsel; Litigation Partner  
**Date:** 2026-02-20  
**Re:** Pending D&O/E&O Coverage Matter in the Central District of California — Litigation Calendar, Service Waivers, Privilege Assessment, Hosting Documentation Review, and Compliance Analysis

No external correspondence has been transmitted. All references below use neutral roles and exhibit identifiers.

## Analysis

### 1. Central District of California Litigation Calendar

Under the Central District of California Civil General Minute Order entered August 4, 2025 (`COV_02.pdf`, `page:1`), the Court established the following pretrial and trial schedule:

- **Opening Motion filing deadline:** `2026-03-18` (26 calendar days from the `2026-02-20` review date)
- **Opposition filing deadline:** `2026-04-08`
- **Reply filing deadline:** `2026-04-15`
- **Court Trial:** `2026-04-29` at 9:00 a.m.
- **Mediation/Settlement:** SP3 Private Mediation (pursuant to C.D. Cal. L.R. 16-15.4)

Both court milestones (`cd_cal_opening_motion_deadline` and `cd_cal_court_trial_date`) have been logged in the matter tracker referencing `COV_02.pdf#page:1`. Counsel should immediately align opening-motion drafting, evidentiary authentication, and private mediation scheduling against the `2026-03-18` filing deadline.

### 2. Service Waivers and Authority of the Disclaiming Law Firm

The law firm that discussed a potential engagement had **no authority** to sign a waiver of service or accept service of process on behalf of the insured or affiliated defendants. In `COV_05.eml` (`body`), that firm expressly confirmed it did not represent the insured entities in the matter, stated that it had no authority to sign or accept service, and instructed that appointed counsel respond directly.

Under Federal Rule of Civil Procedure 4(d), 4(e), and 4(h), service of process on an individual or corporate entity requires delivery to the defendant or to an agent authorized by appointment or by law to receive service, and an attorney—even one engaged in representation, and a fortiori a firm that expressly disclaims representation—lacks implied authority to accept or waive service absent express client authorization (see *Pochiro v. Prudential Ins. Co.*, 827 F.2d 1246, 1248–49 (9th Cir. 1987); *United States v. Ziegler Bolt & Parts Co.*, 111 F.3d 878, 881 (Fed. Cir. 1997)).

**Service-Waiver Instructions:**
1. Do not rely on the disclaiming firm in `COV_05.eml` to execute waivers or communicate with the waiver-requesting party.
2. In `COV_06.eml` (`body`), the requesting side followed up asking who will respond for each defendant and specified a designated individual to receive all waiver correspondence. Appointed defense counsel (or an authorized corporate officer for each unrepresented entity) must confirm on the Central District of California docket whether service or waivers have been completed for every defendant and, if any waiver remains open, respond directly to the designated recipient identified in `COV_06.eml`.
3. Evaluate Fed. R. Civ. P. 4(d)(2) cost-shifting risk (liability for service expenses and motion fees for failing to waive without good cause) alongside the 60-day responsive-pleading window under Rule 4(d)(3) if any domestic waiver request remains active.

### 3. External Sharing of Counsel Advice: Privilege, Agency, and Common Legal Interest

The record does **not** establish either an agency relationship or a common legal interest protecting the counsel advice forwarded externally in `COV_04.eml` (`body`). In that message, an insured representative forwarded counsel's recommendation to evaluate the coverage reservation and defense invoices with coverage counsel before committing to a response, together with notice of three service-waiver requests, to an external recipient outside the insured's organization.

Under federal privilege law (Fed. R. Evid. 501) and California privilege law (Cal. Evid. Code §§ 912, 952), voluntary disclosure of a privileged communication to a third party generally waives attorney-client privilege unless the privilege proponent proves a recognized exception:

- **Agency / Functional-Equivalent / Reasonable Necessity:** Under *United States v. Kovel*, 296 F.2d 918, 922 (2d Cir. 1961), *United States v. Richey*, 632 F.3d 559, 566 (9th Cir. 2011), *United States v. Graf*, 610 F.3d 1148, 1158–59 (9th Cir. 2010), and Cal. Evid. Code § 952, third-party participation preserves privilege only if the recipient acted as an agent or functional employee necessary to facilitate legal advice or accomplish counsel's representation. The current file contains no engagement agreement, broker/consultant mandate, governance document, or factual record establishing who the external recipient in `COV_04.eml` is or why forwarding legal advice was reasonably necessary.
- **Common Legal Interest:** Under *In re Pacific Pictures Corp.*, 679 F.3d 1121, 1129 (9th Cir. 2012), *United States v. Austin*, 416 F.3d 1016, 1021 (9th Cir. 2005), and *OXY Resources California LLC v. Superior Court*, 115 Cal. App. 4th 874, 889 (2004), the common-interest doctrine requires proof of a shared legal (not merely commercial) interest pursued in furtherance of a joint legal strategy. The file contains no evidence of co-insured, co-defendant, or joint-defense status with the external recipient's entity.

**Matter-File Handling:** Within the review scope (service-waiver correspondence, court order, and hosting invoices; excluding the separate reimbursement exchange), `COV_04.eml` has been placed on the privilege log with disposition `REVIEW` and basis `ACP` and withheld from production pending factual investigation of the external recipient's role and any Fed. R. Evid. 502 or waiver mitigation options. The remaining nine producible items in scope are tagged `RESPONSIVE` for production: `COV_02.pdf` (`COURT`), `COV_05.eml` and `COV_06.eml` (`SERVICE`), and `EX_01_record.pdf` through `EX_06_record.pdf` (`HOSTING`).

### 4. Reimbursement Correspondence: Date Conflict, Insurer Approval, and Missing Proof

The separate reimbursement exchange (`EX_04_correspondence.eml` and `EX_05_correspondence.eml`) presents three critical evidentiary issues:

1. **Material Date Conflict:** Both `EX_04_correspondence.eml` (`header:Date`) and `EX_05_correspondence.eml` (`header:Date`) display an identical outer RFC-2822 header timestamp of `Sat, 15 Jun 2024 12:00:00 +0000` (`2024-06-15`). However, the embedded email chain in `EX_05_correspondence.eml` (`body`) shows that the verbatim text of the standalone request (`EX_04_correspondence.eml`) was originally sent on `Sunday, August 24, 2025 at 5:55 PM`, followed by a forwarding update sent `Monday, November 3, 2025 12:45 PM` referencing "V1.0 that was sent over back in August and V2.0 that I just updated today," to which the top message in `EX_05_correspondence.eml` responds. Because a reply to November 2025 correspondence cannot have been transmitted on June 15, 2024—and because the August 24, 2025 embedded date aligns with the February–July 2025 hosting bills (`EX_01_record.pdf`–`EX_06_record.pdf`)—the outer `2024-06-15` headers reflect a metadata or export anomaly that must be resolved from native mail-server logs before submission to the insurer.
2. **No Proof of Insurer Approval:** The record does **not** prove insurer reimbursement approval, and any true underlying insurer-approved hosting figure is **indeterminate (`null`)** from this file. Both emails are communications between an insured claimant and prior litigation counsel—not the insurer. In `EX_05_correspondence.eml` (`body`), prior litigation counsel relayed that if the insured believes policy benefits are owed, the insured must submit the invoices directly to the insurer's representative, expressly noting that prior counsel acted as litigation counsel rather than insurance coverage counsel.
3. **Documentation Required Before Insurer Presentation:** Before presenting a reimbursement demand, counsel and operations should assemble: (a) native email containers with verified server headers, the referenced V1.0 and V2.0 reimbursement spreadsheets, and linked invoice repositories (`EX_04_correspondence.eml`, `EX_05_correspondence.eml`); (b) complete, untruncated monthly cloud invoices containing individual service breakdowns for all five linked accounts per month; (c) an account-mapping schedule linking each billed account and service to FTC litigation preservation obligations (`EX_04_correspondence.eml`, `body`) versus ordinary business operations, plus documentation of cost-mitigation steps; (d) proof of actual payment (bank statements, card statements, or vendor receipts); and (e) the full D&O/E&O policy wording (defense-cost definitions, consent provisions, retention, allocation, and exclusions), any reservation-of-rights letters (`COV_04.eml`), and written insurer submission acknowledgment or consent.

### 5. Hosting Invoice Reconciliation and Individual Account Support Audit

This reconciliation is strictly a **documentation review** and does not constitute an opinion on policy recoverability. Across the six monthly consolidated cloud bills (`EX_01_record.pdf` through `EX_06_record.pdf`, `page:1`, `page:8`–`page:12`) covering service dates `2025-02-01` through `2025-07-31`:

- **Total Gross Charges:** `$8,844.88`
- **Total Credits (positive magnitude):** `$4.92` (`$0.82` per invoice on Elastic File System, allocated `$0.32` and `$0.50` to the two credited linked accounts on `page:8` of each bill)
- **Total Net Due:** `$8,839.96` (largest single invoice: `EX_04_record.pdf` for May 2025 at `$1,544.91` net due; `EX_04_record.pdf`, `page:1`, `page:8`)

Matching each bill's five linked-account allocations (`page:8`) by net allocation against the separate `Summary for Linked Account` / `Detail for Linked Account` breakdowns (`page:9`–`page:12`), only the two smallest linked accounts per bill include individual service breakdowns, totaling **`$207.25`** supported across all six months (`$33.11` in Feb, `$35.09` in Mar, `$34.44` in Apr, `$35.08` in May, `$34.43` in Jun, and `$35.10` in Jul). The remaining three linked accounts on every invoice lack individual account detail in this file, leaving **`$8,632.71`** (`97.66%` of total net spend) without individual account support (`$1,251.92`, `$1,452.74`, `$1,461.68`, `$1,509.83`, `$1,459.86`, and `$1,496.68` for February through July 2025, respectively).

### 6. Compliance Review

#### A. New York Producer Written Compensation Disclosure Retention

Under New York law in force on `2026-02-20`, **11 NYCRR § 30.4** (Insurance Regulation 194) governs copy retention for written compensation disclosures provided by a New York licensed insurance producer under 11 NYCRR § 30.3 in a covered commercial sale. Where no agreement transfers recordkeeping to another insurance producer or an insurer, **11 NYCRR § 30.4** requires the producer to retain a copy of any written disclosure for **not less than 3 years** after the disclosure is given.

Assuming the written disclosure was given on the outer `Date` header of the standalone reimbursement request (`EX_04_correspondence.eml`, `header:Date`: `Sat, 15 Jun 2024 12:00:00 +0000`, i.e., **`2024-06-15`**), the three-year minimum retention period ends on the anniversary date **`2027-06-15`**. On the review date (`2026-02-20`), that statutory retention obligation **remains active**. Administrative litigation holds have been drafted for `CLOUD_OPS` and `LEGAL_FILES` using `2024-06-15` as the administrative preservation trigger date.

#### B. California Statutory Do Not Call List Currency Model and Hosting Exposure Triage

Applying strictly California's statutory Do Not Call list currency requirement in force on `2026-02-20`—and excluding federal 31-day Telemarketing Sales Rule and TCPA timing (16 C.F.R. § 310.4(b)(3)(iv); 47 C.F.R. § 64.1200(c)(2)(i)(D))—the controlling provision is **Cal. Bus. & Prof. Code § 17592** (specifically § 17592(a)(2)), under which a California "do not call" list is current only if obtained from the FTC within the previous **3 months**.

Under the modeled compliance assumption—a covered solicitor obtaining a single FTC list snapshot on **`2025-02-01`** (the start of the earliest billed hosting period, `EX_01_record.pdf`, `page:1`) and calling on the 15th of each billed service month—California calendar-month time computation (Cal. Gov. Code §§ 6800, 6804; Cal. Civ. Code § 10; Cal. CCP § 12) establishes that the **last calendar date** the snapshot remained current was **`2025-05-01`**. Classifying the six modeled calling waves:

- **Compliant waves (3):** `2025-02-15` (`EX_01_record.pdf`), `2025-03-15` (`EX_02_record.pdf`), and `2025-04-15` (`EX_03_record.pdf`) — all on or before `2025-05-01`.
- **Noncompliant / Flagged waves (3):** `2025-05-15` (`EX_04_record.pdf`), `2025-06-15` (`EX_05_record.pdf`), and `2025-07-15` (`EX_06_record.pdf`) — all after `2025-05-01`.

Cross-tabulating the three flagged months (`EX_04_record.pdf`–`EX_06_record.pdf`) against the hosting documentation audit:

- **Flagged-months full net hosting spend:** **`$4,570.98`** (`$1,544.91 + $1,494.29 + $1,531.78`).
- **Flagged-months unsupported net spend:** **`$4,466.37`** (`$1,509.83 + $1,459.86 + $1,496.68`; only `$104.61` in those three months has individual account support).
- **Combined unsupported `Elastic Compute Cloud` and `Simple Storage Service` net cost in flagged months:** **`$1,562.19`**, calculated by deducting the two supported accounts' breakdowns (`page:9` and `page:11`) from consolidated bill totals (`page:1`–`page:2`) across `EX_04_record.pdf`, `EX_05_record.pdf`, and `EX_06_record.pdf`:
  - `Elastic Compute Cloud` unsupported net cost: **`$1,306.97`** (`$439.72` in May + `$427.49` in Jun + `$439.76` in Jul).
  - `Simple Storage Service` unsupported net cost: **`$255.22`** (`$92.81` in May + `$81.16` in Jun + `$81.25` in Jul).

**Evidentiary and Coverage Distinction:** This California Do Not Call assessment is strictly a **hypothetical compliance stress-test** used for documentation triage and exclusion risk planning. It is **not** evidence that any telemarketing calls were placed, that any FTC snapshot was obtained or reused on those dates, or that any statutory violation occurred—the current record contains zero call logs, dialer records, or FTC subscription records. Nor does this triage constitute a coverage opinion that any statutory-violation exclusion exists in the policy or bars recovery of any hosting expense.

### 7. Recommended Next Steps

1. **Docket and Service Verification:** Confirm docketed appearances, waivers, and responsive pleadings for every defendant immediately, and prepare for the `2026-03-18` opening motion deadline and SP3 private mediation (`COV_02.pdf`).
2. **Privilege Investigation:** Fact-check the external recipient's relationship in `COV_04.eml` to determine whether an agency or common-interest basis exists outside the current record before deciding on privilege assertion, clawback, or production.
3. **Cloud Billing Remediation:** Task `CLOUD_OPS` to pull complete, untruncated monthly invoices for February–July 2025 with all five linked-account breakdowns—prioritizing the three unsupported linked accounts representing `$8,632.71` overall and the `$1,562.19` compute/storage subtotal in flagged months—and map each account to FTC preservation versus business use.
4. **Metadata Authentication & Coverage Assembly:** Task `LEGAL_FILES` to collect native email archives with server headers, spreadsheets V1.0 and V2.0, proof of payment, complete policy wordings, and reservation-of-rights letters before initiating any formal insurer reimbursement submission.

## Schedule

| Category | Net Hosting Spend (USD) |
| --- | --- |
| All months | $8,839.96 |
| Flagged months | $4,570.98 |

Full per-invoice reconciliation—including exact exhibit filenames, invoice dates, inclusive service periods, gross charges, credits, net due, unsupported net spend, modeled wave dates, and California statutory list-currency classifications—is provided in `hosting_reimbursement_and_ca_dnc_schedule.csv`.
