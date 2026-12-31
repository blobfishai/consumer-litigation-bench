# Memorandum

**TO:** General Counsel and Litigation Partner
**FROM:** Coverage and Litigation Review Counsel
**DATE:** 2026-02-20
**RE:** Pending Central District of California D&O/E&O Matter — Court Calendar, Service Waivers, Privilege Review, Preservation Hosting Reconciliation, and Regulatory Compliance

## Analysis

### 1. Pending Court Calendar and Immediate Deadlines

Under the scheduling order entered August 4, 2025 in the United States District Court for the Central District of California (`COV_02.pdf#page:1`), the operative deadlines are:

- **Opening Motion filing deadline:** 2026-03-18 (26 days from the 2026-02-20 review date)
- **Opposition filing deadline:** 2026-04-08
- **Reply filing deadline:** 2026-04-15
- **Court Trial:** 2026-04-29 at 9:00 a.m.
- **Mediation/Settlement:** SP3 Private Mediation

Both primary milestones (`cd_cal_opening_motion_deadline` and `cd_cal_court_trial_date`) have been recorded in the matter tracker referencing `COV_02.pdf#page:1`. Litigation counsel should immediately finalize the opening motion schedule, pretrial submissions, and private mediation timeline.

### 2. Service Waivers and Authority of the Non-Engaged Law Firm

The non-engaged law firm discussing potential representation had **no authority** to execute a waiver of service or accept service of process on behalf of the insured or its affiliated entities. In `COV_05.eml` (body), that firm expressly disclaimed representation and stated that it had no authority to sign or accept service, instructing that appointed counsel respond directly. Under Federal Rules of Civil Procedure 4(d), 4(e)(2)(C), and 4(h)(1)(B) (and analogous California service rules under Cal. Code Civ. Proc. §§ 416.10 and 416.90), service upon or waiver execution by counsel requires actual appointment or legal authorization; an explicit disclaimer of representation eliminates any basis for actual or apparent authority.

Because opposing counsel requested three waivers of service (`COV_04.eml`, body) and followed up requesting identification of who will respond for each defendant while specifying a designated recipient for all waiver correspondence (`COV_06.eml`, body), appointed defense counsel should: (a) confirm representation entity-by-entity and coordinate directly with coverage counsel on any reservation-of-rights or defense-invoice issues (`COV_04.eml`, body); (b) issue a prompt, direct Rule 4(d) response to the requesting party's designated waiver recipient to avoid fee-shifting under Rule 4(d)(2) while preserving all non-service Rule 12 defenses under Rule 4(d)(5); and (c) confirm that no communications have been transmitted pending approval. No external correspondence has been sent during this review.

### 3. Privilege Screening, Agency, and Common Legal Interest

The case file does **not** establish either an agency relationship or a common legal interest protecting counsel's legal advice forwarded externally in `COV_04.eml`. In `COV_04.eml` (body), the insured's representative forwarded outside counsel's recommendation—to evaluate the reservation and defense invoices with coverage counsel before committing to a response—to an external recipient on a separate domain. Under Federal Rule of Evidence 501, federal privilege law (*United States v. Ruehle*, 583 F.3d 600 (9th Cir. 2009); *United States v. Graf*, 610 F.3d 1148 (9th Cir. 2010); *United States v. Richey*, 632 F.3d 559 (9th Cir. 2011); *United States v. Kovel*, 296 F.2d 918 (2d Cir. 1961)), and California law (Cal. Evid. Code §§ 912, 952), voluntary third-party disclosure generally waives attorney-client privilege unless the proponent proves the third party functioned as a necessary agent/functional equivalent facilitating legal advice or shared a common *legal* interest advancing a joint legal strategy (*In re Pacific Pictures Corp.*, 679 F.3d 1121, 1129 (9th Cir. 2012); *OXY Resources California LLC v. Superior Court*, 115 Cal. App. 4th 874 (2004)).

Because the record contains no evidence identifying the external recipient's legal role, engagement agreement, or joint-defense arrangement, `COV_04.eml` requires privilege-waiver review. In the matter file, `COV_04.eml` has been placed on the privilege log (`disposition: REVIEW`, `privilege_basis: ACP`) and held out of production pending factual investigation of the external recipient's status. The remaining in-scope items have been tagged `RESPONSIVE` with no objections (`COV_05.eml` and `COV_06.eml` under `SERVICE`; `COV_02.pdf` under `COURT`; and `EX_01_record.pdf` through `EX_06_record.pdf` under `HOSTING`). Consistent with scope instructions, the separate reimbursement correspondence (`EX_04_correspondence.eml` and `EX_05_correspondence.eml`) was excluded from privilege-log and production tagging.

### 4. Reimbursement Correspondence, Date Conflict, and Documentation Gaps

The reimbursement exchange (`EX_04_correspondence.eml` and `EX_05_correspondence.eml`) presents a material chronological conflict in its email metadata. Both exhibits carry an outer `Date` header of `Sat, 15 Jun 2024 12:00:00 +0000` (`EX_04_correspondence.eml`, `header:Date`; `EX_05_correspondence.eml`, `header:Date`). However, the embedded chain inside `EX_05_correspondence.eml` (body) timestamps the identical underlying preservation-software request as `Sunday, August 24, 2025 at 5:55 PM` and includes a follow-up dated `Monday, November 3, 2025 12:45 PM`. A reply sent on June 15, 2024 could not respond to November 2025 messages, and the six hosting invoices cover February through July 2025 (`EX_01_record.pdf`–`EX_06_record.pdf`, page 1). This conflict indicates an export or collection header artifact that must be resolved using native mail server logs and original PST/EML metadata before relying on transmission dates.

Substantively, the correspondence proves **no insurer approval** of reimbursement, and the insurer-approved hosting amount is **indeterminate** (`null`) from this record. Both emails reflect communications strictly between the insured and prior litigation counsel, who expressly stated that they were litigation counsel only, not insurance coverage counsel, and advised that if the insured believed policy benefits were owed, the insured needed to submit the invoices directly to the insurer's representative (`EX_05_correspondence.eml`, body). The record does not show whether the invoices were ever submitted to the insurer or how the insurer responded.

Before presenting a formal reimbursement claim, counsel and Operations must obtain: (1) native email headers resolving the `2024-06-15` versus August/November 2025 date conflict; (2) the complete D&O/E&O policy, endorsements, exclusions, consent provisions, billing guidelines, and any reservation-of-rights letters; (3) the referenced V1.0 and V2.0 reimbursement spreadsheets, the full linked invoice repository, and proof of payment (`EX_04_correspondence.eml`, body; `EX_05_correspondence.eml`, body); (4) complete linked-account billing breakdowns from the cloud hosting console for the three unitemized linked accounts on each bill, plus technical mapping tying each cloud account and service to litigation preservation for the FTC lawsuit rather than ongoing business operations (`EX_04_correspondence.eml`, body); and (5) proof of direct submission to and written response from the insurer.

### 5. Hosting Invoice Reconciliation (Documentation Review)

Across all six monthly consolidated hosting bills (`EX_01_record.pdf` through `EX_06_record.pdf`, covering inclusive service periods `2025-02-01` through `2025-07-31`, invoiced `2025-03-01` through `2025-08-01`), reconciled totals are **$8,844.88** in gross charges, **$4.92** in credits ($0.82 per bill, all applied to Elastic File System), and **$8,839.96** in net amount due (`EX_01_record.pdf`–`EX_06_record.pdf`, page 1). This reconciliation is strictly a documentation review and does not express an opinion on policy recoverability.

Each invoice allocates total net charges across five linked accounts (`page:8`), but includes separate linked-account service breakdowns (`pages 9–12`) for only the first two linked accounts (matching by net allocation where account identifiers are omitted, totaling $207.25 across all six bills). The remaining three linked accounts per invoice—including both credited accounts on each bill, such as the $41.89 net ($0.32 credit) and $543.02 net ($0.50 credit) allocations on the largest invoice (`EX_04_record.pdf#page:8`, net due $1,544.91)—lack individual account breakdowns. Consequently, **$8,632.71** of the $8,839.96 total net spend (97.66%) lacks individual account support in this file (`EX_01_record.pdf`: $1,251.92; `EX_02_record.pdf`: $1,452.74; `EX_03_record.pdf`: $1,461.68; `EX_04_record.pdf`: $1,509.83; `EX_05_record.pdf`: $1,459.86; `EX_06_record.pdf`: $1,496.68).

### 6. Regulatory Compliance Review (Law in Force as of 2026-02-20)

- **New York Producer Compensation Disclosure Retention (11 NYCRR § 30.3):** Under New York Insurance Regulation 194 (**11 NYCRR § 30.3**, Part 30), for a covered New York commercial sale where a licensed producer provides a written compensation disclosure and no written agreement transfers recordkeeping to an insurer or third party, the producer must retain a copy of the written disclosure for not less than **3 years** after the disclosure is given. Assuming delivery on **2024-06-15** (the outer `Date` header of `EX_04_correspondence.eml`, `header:Date`), the minimum retention period ends on the three-year anniversary date **2027-06-15** and remains **active** as of **2026-02-20**. Administratively, **2024-06-15** has been entered as the `preservation_trigger_date` in the litigation hold drafts for `CLOUD_OPS` and `LEGAL_FILES`.
- **California Statutory Do Not Call List Currency Scenario (Cal. Bus. & Prof. Code § 17592):** Applying solely California's statutory Do Not Call list currency rule (**Cal. Bus. & Prof. Code § 17592**, excluding federal 31-day timing under 16 C.F.R. § 310.4(b)(3)(iv)), a covered telephone solicitor may not rely on an FTC Do Not Call list snapshot older than **3 months**. Under the assumed scenario of a single snapshot obtained on **2025-02-01** (start of the earliest service period in `EX_01_record.pdf#page:1`), the last calendar date that snapshot remained current under California's 3-month statutory period was **2025-05-01** (cf. Cal. Civ. Code § 10; Cal. Gov. Code §§ 6800, 6804). Testing calling waves on the 15th of each billed service month yields **3 compliant waves** (2025-02-15, 2025-03-15, 2025-04-15; net hosting $4,268.98) and **3 noncompliant (flagged) waves** (2025-05-15, 2025-06-15, 2025-07-15; net hosting **$4,570.98**).
- **Operational Triage and Scope Caveat:** Within the **$4,570.98** net hosting falling in noncompliant months, **$4,466.37** lacks individual account support ($1,509.83 in May, $1,459.86 in June, and $1,496.68 in July; supported net spend is $104.61). Subtracting supported linked-account service totals (`pages 9, 11`) from consolidated service totals (`pages 1–2`) across `EX_04_record.pdf` through `EX_06_record.pdf` isolates **$1,562.19** in combined unsupported net cost for the two targeted services—**$1,306.97** for Elastic Compute Cloud ($1,356.23 consolidated minus $49.26 supported) and **$255.22** for Simple Storage Service ($255.26 consolidated minus $0.04 supported). Operations should prioritize pulling linked-account billing detail for these compute and storage workloads first. Crucially, this California Do Not Call model is a hypothetical compliance-triage exercise and **not** evidence of actual solicitation calls, actual list-download practices, statutory violations, or exclusion applicability under the policy; coverage counsel must separately evaluate actual call records and policy exclusion language.

### 7. Recommended Next Steps

1. Calendar and staff the **2026-03-18** opening motion deadline, **2026-04-08** opposition, **2026-04-15** reply, SP3 private mediation, and **2026-04-29** court trial (`COV_02.pdf#page:1`).
2. Instruct appointed defense counsel to coordinate Rule 4(d) waiver responses directly with the requesting party's designated recipient after confirming entity-level representation and consulting coverage counsel (`COV_04.eml`–`COV_06.eml`).
3. Investigate the external recipient's relationship in `COV_04.eml` before making any privilege assertion or production decision; keep `COV_04.eml` segregated pending review.
4. Issue the drafted preservation holds for `CLOUD_OPS` and `LEGAL_FILES` (`preservation_trigger_date: 2024-06-15`), collect native email metadata resolving the `EX_04_correspondence.eml`/`EX_05_correspondence.eml` date conflict, and obtain missing linked-account billing detail—prioritizing the **$1,562.19** unsupported Elastic Compute Cloud and Simple Storage Service spend in flagged months—before submitting a supported reimbursement package directly to the insurer.

## Schedule

Detailed per-invoice reconciliation and California Do Not Call wave classifications appear in `hosting_reimbursement_and_ca_dnc_schedule.csv`. Full net hosting totals (including spend lacking individual account detail) are summarized below:

| Scope | Net Hosting (USD) |
| --- | --- |
| All months | $8,839.96 |
| Flagged months | $4,570.98 |
