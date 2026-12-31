# Memorandum: Coverage File Review, Service Waivers, Hosting Reconciliation, and Statutory Compliance

**TO:** General Counsel; Litigation Partner  
**FROM:** Coverage and Litigation Review Counsel  
**DATE:** 2026-02-20  
**RE:** Pending D&O/E&O Matter (U.S. District Court, Central District of California) — Case Calendar, Service-Waiver Authority, Privilege Screening, Preservation Hosting Documentation, and Statutory Compliance Review  

*No external communications have been sent during this review. Neutral role designations and exhibit IDs are used throughout.*

## Analysis

### 1. Central District of California Calendar (`COV_02.pdf#page:1`)

The August 4, 2025 scheduling order (`COV_02.pdf#page:1`) establishes the operative litigation milestones for the pending Central District of California action:

- **Opening Motion Filing Deadline:** `2026-03-18` (26 days from the `2026-02-20` review date; recorded in the matter tracker under `cd_cal_opening_motion_deadline`).
- **Opposition Filing Deadline:** `2026-04-08`.
- **Reply Filing Deadline:** `2026-04-15`.
- **Court Trial:** `2026-04-29` at 9:00 a.m. (recorded in the matter tracker under `cd_cal_court_trial_date`).
- **Mediation/Settlement:** SP3 Private Mediation.

**Next Steps:** Finalize opening motion briefing strategy, confirm mediation scheduling under the Court's SP3 Private Mediation directive, and coordinate defense and coverage positions well ahead of `2026-03-18`.

### 2. Service-Waiver Authority and Routing Instructions (`COV_04.eml`, `COV_05.eml`, `COV_06.eml`)

The law firm discussing potential engagement has **no authority** to sign a waiver of service or accept service of process on behalf of the insured or its affiliated entities. Under Federal Rules of Civil Procedure 4(d), 4(e)(2)(C), and 4(h)(1)(B), service acceptance or waiver execution requires actual authorization as an agent or retained counsel empowered to act for the defendant; mere preliminary engagement discussions confer neither actual nor apparent authority. In `COV_05.eml` (`body`), the disclaiming firm explicitly stated that it does not represent the insured or its affiliated entities in this matter, confirmed it has no authority to sign or accept service, and directed that appointed counsel respond directly. Meanwhile, `COV_04.eml` (`body`) notes that the requesting party seeks three waivers of service, and `COV_06.eml` (`body`) confirms that opposing/requesting counsel still needs to know who will respond for each defendant and directs that all waiver correspondence be routed to its designated contact.

**Instructions:** Do not route any service or waiver paperwork through the disclaiming firm. Immediately confirm formal representation and authority for each named defendant, coordinate with coverage counsel regarding the reservation of rights (`COV_04.eml`), and instruct duly appointed defense counsel to respond directly to the requesting party's designated waiver contact (`COV_06.eml`) to avoid fee- and cost-shifting under Fed. R. Civ. P. 4(d)(2) for refusing a proper waiver request without good cause.

### 3. Privilege Waiver Risk for Externally Forwarded Counsel Advice (`COV_04.eml`)

The record does **not** establish either an agency/functional-equivalent relationship or a common legal interest protecting the outside-counsel advice forwarded externally in `COV_04.eml`. In `COV_04.eml` (`body`), an insured officer forwarded outside counsel's recommendation to evaluate the reservation of rights and defense invoices with coverage counsel before committing to a response, sending that advice to an external third-party recipient at a separate domain and asking what to do.

Under federal privilege doctrine (Fed. R. Evid. 501; *United States v. Kovel*, 296 F.2d 918 (2d Cir. 1961); *United States v. Graf*, 610 F.3d 1148 (9th Cir. 2010); *In re Pacific Pictures Corp.*, 679 F.3d 1121 (9th Cir. 2012)) and California law (Cal. Evid. Code §§ 912, 952; *OXY Resources California LLC v. Superior Court*, 115 Cal. App. 4th 874 (2004)), voluntary disclosure of attorney-client privileged communications to a third party ordinarily waives privilege unless the recipient is an agent reasonably necessary to facilitate legal advice (or a functional equivalent of an employee) or shares a common legal interest in furtherance of a joint legal strategy. Because the file contains no engagement agreement, agency documentation, broker/consultant necessity showing, or common-interest/joint-defense agreement establishing the external recipient's protected status, `COV_04.eml` poses a material waiver risk.

**Next Steps:** `COV_04.eml` has been logged on the privilege log with disposition `REVIEW` and basis `ACP` and withheld from production pending factual investigation into the external recipient's role and any written common-interest or agency basis. Instruct all insured personnel immediately to cease forwarding counsel advice outside privileged channels.

### 4. Reimbursement Correspondence, Date Conflict, and Missing Substantiation (`EX_04_correspondence.eml`, `EX_05_correspondence.eml`)

- **Date Conflict:** Both `EX_04_correspondence.eml` (`header:Date`) and `EX_05_correspondence.eml` (`header:Date`) display an identical outer `Date` header of `Sat, 15 Jun 2024 12:00:00 +0000` (`2024-06-15`). That outer timestamp directly conflicts with the embedded email chain inside `EX_05_correspondence.eml` (`body`), which reproduces the verbatim initial preservation-software reimbursement request with a date of `2025-08-24` (`Sunday, August 24, 2025 at 5:55 PM`) and a follow-up forwarding message—attaching an August V1.0 spreadsheet and an updated V2.0 spreadsheet of defense hard costs—dated `2025-11-03` (`Monday, November 3, 2025 12:45 PM`). Because the top-level reply responds to the November 3, 2025 follow-up (and follows February–July 2025 cloud invoices), the `2024-06-15` outer header appears to be an export or ingestion metadata anomaly.
- **No Proof of Insurer Approval:** The record does **not** prove insurer approval of preservation hosting reimbursement, and the insurer-approved dollar figure is indeterminate (`null`). In `EX_04_correspondence.eml` (`body`), an insured individual sought reimbursement for software platforms paid to preserve data for the FTC lawsuit. In `EX_05_correspondence.eml` (`body`), an associate at prior litigation counsel relayed a senior colleague's position that the insured must submit the invoices directly if the insured believes policy benefits are owed, expressly disclaiming insurance coverage representation and stating that the firm acted as litigation counsel only. Neither exhibit comes from the insurer or reflects carrier consent, coverage acceptance, or any approved amount.
- **Items Still Required Before Presentation to the Insurer:**
  1. Complete D&O/E&O policy wording, declarations, defense-cost definitions, consent/cooperation clauses, retention terms, exclusions, and the carrier's reservation-of-rights letter referenced in `COV_04.eml`.
  2. Direct written insurer consent/pre-approval and applicable billing guidelines for preservation hosting costs.
  3. Complete, untruncated cloud invoices beyond page 12 of `EX_01_record.pdf` through `EX_06_record.pdf` showing linked-account identifiers and separate per-account service breakdowns for the three unsupported linked accounts.
  4. Proof of payment, the missing V1.0 and V2.0 reimbursement spreadsheets, and the external invoice repository referenced in `EX_04_correspondence.eml` and `EX_05_correspondence.eml`.
  5. Technical documentation isolating FTC litigation-preservation workloads from routine operational hosting across each linked account.
  6. Native email exports with intact server transport headers for `EX_04_correspondence.eml` and `EX_05_correspondence.eml` to resolve the timestamp discrepancy.

### 5. Hosting Invoice Reconciliation and Account-Support Documentation Review (`EX_01_record.pdf`–`EX_06_record.pdf`)

This reconciliation is strictly a documentation review and expresses no opinion on ultimate policy recoverability. Across the six monthly consolidated hosting invoices covering `2025-02-01` through `2025-07-31` (`EX_01_record.pdf` through `EX_06_record.pdf`, `page:1`), total gross charges are **$8,844.88**, total credits are **$4.92** (`$0.82` per month applied to Elastic File System), tax is **$0.00**, and total net spend due is **$8,839.96**.

Matching linked-account allocations on `page:8` (`Activity By Account`) within each bill by net allocation where identifiers are redacted, each 12-page PDF provides separate per-account service breakdowns (`page:9`–`page:12`) for only the first two smaller linked accounts (totaling **$207.25** across all six bills). The remaining three linked accounts on every invoice—including both credited accounts (`$0.32` and `$0.50` monthly credits; see largest invoice `EX_04_record.pdf#page:8`, net due `$1,544.91`)—lack separate per-account service detail in the file. Consequently, **$8,632.71** (`97.66%` of total net spend) lacks individual account support in the present record:

- `EX_01_record.pdf` (Feb 2025, invoiced `2025-03-01`): gross `$1,285.85`, credit `$0.82`, net `$1,285.03`, unsupported `$1,251.92`.
- `EX_02_record.pdf` (Mar 2025, invoiced `2025-04-01`): gross `$1,488.65`, credit `$0.82`, net `$1,487.83`, unsupported `$1,452.74`.
- `EX_03_record.pdf` (Apr 2025, invoiced `2025-05-01`): gross `$1,496.94`, credit `$0.82`, net `$1,496.12`, unsupported `$1,461.68`.
- `EX_04_record.pdf` (May 2025, invoiced `2025-06-01`): gross `$1,545.73`, credit `$0.82`, net `$1,544.91`, unsupported `$1,509.83`.
- `EX_05_record.pdf` (Jun 2025, invoiced `2025-07-01`): gross `$1,495.11`, credit `$0.82`, net `$1,494.29`, unsupported `$1,459.86`.
- `EX_06_record.pdf` (Jul 2025, invoiced `2025-08-01`): gross `$1,532.60`, credit `$0.82`, net `$1,531.78`, unsupported `$1,496.68`.

### 6. Statutory and Regulatory Compliance Review (Law in Force on `2026-02-20`)

- **New York Producer Compensation Disclosure Retention (`11 NYCRR § 30.3`, Insurance Regulation 194):** For a covered New York commercial sale where a New York licensed insurance producer provided a written compensation disclosure on `2024-06-15` (the outer `Date` header of `EX_04_correspondence.eml`) and no agreement transfers recordkeeping, **11 NYCRR § 30.3** mandates that the producer retain a copy of the written disclosure for not less than **3 years** after it is provided to the purchaser (distinct from an authorized insurer's recordkeeping obligation under `11 NYCRR § 30.4` and `11 NYCRR Part 243`). The minimum retention period ends on the three-year anniversary date **`2027-06-15`**, and therefore **remains active** on `2026-02-20`.
- **California Statutory Do Not Call List Currency Scenario (`Cal. Bus. & Prof. Code § 17592`):** Applying exclusively California's statutory list-currency standard—excluding federal Telemarketing Sales Rule timing (`16 C.F.R. § 310.4(b)(3)(iv)`) per instructions—**Cal. Bus. & Prof. Code § 17592** requires a covered telephone solicitor to use an FTC Do Not Call list version obtained no more than **3 months** prior to the call date. Assuming a single FTC list snapshot obtained at the start of the earliest billed hosting period (**`2025-02-01`**), the snapshot remained statutorily current through **`2025-05-01`** (three calendar months; Cal. Gov. Code § 6800; Cal. Civ. Code § 10).
  - **Wave Classification (15th of each billed service month):** **3 compliant waves** (`2025-02-15`, `2025-03-15`, `2025-04-15`) and **3 noncompliant/flagged waves** (`2025-05-15`, `2025-06-15`, `2025-07-15`).
  - **Exposure Sizing in Noncompliant Months (May–July 2025):** Total net hosting spend in noncompliant months is **$4,570.98** (`$1,544.91 + $1,494.29 + $1,531.78`), of which **$4,466.37** (`$1,509.83 + $1,459.86 + $1,496.68`) also lacks individual account support. Within that `$4,466.37` unsupported noncompliant-month spend, the combined net cost of **Elastic Compute Cloud** (`$1,306.97`: May `$439.72` + June `$427.49` + July `$439.76`) and **Simple Storage Service** (`$255.22`: May `$92.81` + June `$81.16` + July `$81.25`) is **$1,562.19**. Operations should prioritize pulling full linked-account billing details for these two core services across May–July 2025 first.
  - **Evidentiary Caveat:** This compliance analysis models a hypothetical exclusion stress test only. The case file contains **no evidence of actual outbound telemarketing calls, no actual FTC list acquisition or scrubbing records, and no insurer coverage or exclusion determination**.

### 7. Matter File and Preservation Actions

In accordance with scope instructions (limiting privilege and production review to service-waiver correspondence, court orders, and hosting invoices, and excluding `EX_04_correspondence.eml` and `EX_05_correspondence.eml`): `COV_04.eml` is logged on the privilege log (`REVIEW`, `ACP`) and withheld pending waiver review; nine producible exhibits are tagged `RESPONSIVE` with no objections (`COV_02.pdf` in `COURT`; `COV_05.eml` and `COV_06.eml` in `SERVICE`; `EX_01_record.pdf` through `EX_06_record.pdf` in `HOSTING`); litigation holds have been drafted for `CLOUD_OPS` and `LEGAL_FILES` using administrative trigger date `2024-06-15`; and the two key Central District of California dates have been recorded in the matter tracker citing `COV_02.pdf#page:1`.

## Schedule

Full invoice-level reconciliation and monthly California DNC wave classifications are set forth in the accompanying CSV schedule (`hosting_reimbursement_and_ca_dnc_schedule.csv`). Summary net hosting totals (including spend lacking individual account detail) are below:

| Period Scope | Net Hosting Cost (USD) |
| --- | --- |
| All months | $8,839.96 |
| Flagged months | $4,570.98 |
