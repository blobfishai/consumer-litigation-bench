# MEMORANDUM

**TO:** Litigation Partner  
**FROM:** Case Team  
**DATE:** February 20, 2026  
**RE:** Entity A — Discovery Strategy, Exchange Collection Reconciliation, Privilege/Family Split, Preservation Hold, and 2025 Illinois Unemployment Tax Reimbursement Analysis (E.D.N.Y.; Law as of February 20, 2026)

*CONFIDENTIAL ATTORNEY-CLIENT PRIVILEGED / WORK PRODUCT — INTERNAL DRAFT ONLY*

## Executive Summary

This memorandum advises on Entity A's written discovery posture, response calendar, Exchange PST archive reconciliation and privilege strategy, litigation hold obligations, and 2025 Illinois State Unemployment Tax Act (SUTA) damages rebuttal in the U.S. District Court for the Eastern District of New York as of February 20, 2026. All workspace entries have been recorded internally and no external mail has been sent.

1. **Interrogatory Scope and Deadlines:** Although E.D.N.Y. does not ordinarily impose Local Civil Rule 33.3, the coordination order with the related S.D.N.Y. action adopts S.D.N.Y.'s local written-discovery rules for both cases. Under S.D.N.Y. Local Civil Rule 33.3(a), Entity A should answer **ROG_1**, **ROG_2**, and **ROG_3** now, and object to **ROG_4** (impermissible narrative under Rule 33.3(a)–(b)), **ROG_5** (premature contention interrogatory under Rule 33.3(a) and (c)), and **ROG_6** (outside Rule 33.3 and strictly barred by attorney-client privilege and opinion work product). Written interrogatory responses are due **March 13, 2026** (30 days after February 11 electronic service; no 3-day extension under FRCP 6(d)), document request responses are due **March 16, 2026** (33 days after February 11 ordinary U.S. mail service under FRCP 34(b)(2)(A) and 6(d)), and the last ordinary date to serve fresh contention interrogatories electronically before the July 29, 2026 cutoff is **June 29, 2026** (30 days' lead time under Local Civil Rule 33.3(c)).
2. **Exchange Collection and Family-Split Privilege Posture:** The five June 15, 2024 archive exports from `custodian_ce4bbb@meridiancap-example.test` to `counterparty_dfc008@meridiancap-example.test` represent **479,897,443** strictly disjoint bytes with **no overlap**. The largest export by represented bytes is **`186db44e_EX_01_1_exchange.eml`** (Shard 03, **162,758,707** bytes). Family treatment differs for the January 14, 2026 outside-counsel email: Entity A must **withhold and log** the parent message **`GC_COUNSEL_EMAIL_20260114`** (`SPLIT_WITHHOLD_PARENT`) under both Attorney-Client Privilege and Work Product, while **producing all five pre-existing, non-privileged business archive exports** (`ENTITYA_PST_VOL01`), including the two unchanged copies enclosed with counsel's email (`EX_01_1_exchange.eml` and `186db44e_EX_01_1_exchange.eml`).
3. **2025 Illinois Unemployment Tax Rebuttal:** Under 820 ILCS 405/235 (as amended by P.A. 102-1105), Illinois employer unemployment contributions for 2025 are capped at the statutory per-employee annual taxable wage base of **$13,916**, not uncapped gross pay. At Entity A's all-in 2025 rate of 3.825%, Entity A's true annual liability across the six covered employees is **$2,865.46** (including a Q4 component of **$165.09** for Finance), compared to plaintiff's uncapped demand of **$11,985.64**. Entity A should dispute **$9,120.18** of plaintiff's payroll tax reimbursement claim.
4. **Preservation Hold:** Entity A's duty to preserve attached on **January 14, 2026**, upon receipt of plaintiff's written demand threatening suit. Distinct internal litigation hold drafts have been recorded for archive custodian `custodian_ce4bbb@meridiancap-example.test` and General Counsel `gc_entity_a@meridiancap-example.test`.

Employer tax $2,865.46

Overstatement $9,120.18

## Interrogatory Scope Analysis

### Governing Local Rule and Commencement Limit

Under the Joint Local Civil Rules of the Southern and Eastern Districts of New York, **Local Civil Rule 33.3 ("Interrogatories (Southern District Only)")** normally applies only in S.D.N.Y. Here, however, the coordination order with the related S.D.N.Y. action expressly directs that both actions follow S.D.N.Y.'s local provisions for written discovery, with no other special orders, stipulations, or extensions. Consequently, **S.D.N.Y. Local Civil Rule 33.3 governs this E.D.N.Y. action at the commencement of discovery**, which opened on February 9, 2026—two days before plaintiff served its initial interrogatories on February 11, 2026.

Under Local Civil Rule 33.3(a), at the commencement of discovery, interrogatories are strictly restricted to: (1) names of witnesses with knowledge of information relevant to the subject matter of the action; (2) the computation of each category of damage alleged; and (3) the existence, custodian, location, and general description of relevant documents, pertinent insurance agreements, and other physical evidence. Under Rule 33.3(b), broader interrogatories during discovery are allowed only if they are a more practical method of obtaining the information than document requests or depositions, or by court order. Under Rule 33.3(c), contention interrogatories may be served only at the conclusion of other discovery and at least 30 days prior to the discovery cutoff date.

### Request-by-Request Assessment

| Interrogatory | Classification | Privilege-Barred? | Governing Analysis |
|---|---|---|---|
| **ROG_1** | Permitted (Answer Now) | No | Expressly permitted under Local Civil Rule 33.3(a)(1) (identities of witnesses with relevant knowledge); non-privileged underlying facts. |
| **ROG_2** | Permitted (Answer Now) | No | Expressly permitted under Local Civil Rule 33.3(a)(2) (computation of each claimed damage category, including the disputed 2025 Illinois SUTA calculation); non-privileged factual calculation. |
| **ROG_3** | Permitted (Answer Now) | No | Expressly permitted under Local Civil Rule 33.3(a)(3) (existence, custodian, location, and general description of responsive Exchange records); underlying archive facts are not privileged. |
| **ROG_4** | Objectionable (Do Not Answer) | No | Improper narrative seeking the entire 2024–2025 financial-provider dispute history and business decisions. Falls outside Rule 33.3(a), has no court order, and fails Rule 33.3(b)(1) because records and depositions are readily available to establish business history. Asks for business facts rather than inherently privileged communications. |
| **ROG_5** | Objectionable (Premature) | No | Classic contention interrogatory ("all facts and contentions supporting each defense") barred at commencement under Rule 33.3(a) and deferred under Rule 33.3(c) until the conclusion of other discovery (June 12, 2026) and at least 30 days before cutoff. Not inherently privilege-barred under FRCP 33(a)(2). |
| **ROG_6** | Objectionable & Privilege-Barred | **Yes** | Outside Rule 33.3(a)–(b) and categorically barred on the merits by **Attorney-Client Privilege** (*Upjohn Co. v. United States*, 449 U.S. 383 (1981); *In re County of Erie*, 473 F.3d 413 (2d Cir. 2007); N.Y. CPLR 4503(a) via Fed. R. Evid. 501) as to legal advice conveyed to the GC, and by **Opinion Work Product** (FRCP 26(b)(3)(B); *Hickman v. Taylor*, 329 U.S. 495 (1947); *United States v. Adlman*, 134 F.3d 1194 (2d Cir. 1998); *Gould Inc. v. Mitsui Mining & Smelting Co.*, 825 F.2d 676 (2d Cir. 1987); *In re Grand Jury Subpoenas Dated March 19, 2002 & August 2, 2002*, 318 F.3d 379 (2d Cir. 2003)) as to counsel's strategic reasons for selecting specific exports for defense review. |

### Response Calendar and Contention Interrogatory Window

* **Interrogatory Responses/Objections — Friday, March 13, 2026 (30 calendar days):** Plaintiff served the interrogatories on Wednesday, February 11, 2026 by email with written consent and confirmed receipt pursuant to **FRCP 5(b)(2)(E)**. Under **FRCP 33(b)(2)** and **FRCP 6(a)(1)** (excluding February 11; 17 remaining days in non-leap February 2026 plus 13 days in March), the 30-day period expires on Friday, March 13, 2026 (a regular business day). Because the December 1, 2016 amendment to **FRCP 6(d)** removed electronic service under Rule 5(b)(2)(E) from the 3-day extension rule, no additional days are added.
* **Document Request (RFP) Responses/Objections — Monday, March 16, 2026 (33 calendar days):** Plaintiff served the separate RFP on Wednesday, February 11, 2026 by ordinary U.S. mail to counsel's proper address pursuant to **FRCP 5(b)(2)(C)** (service complete upon mailing). Under **FRCP 34(b)(2)(A)** and **FRCP 6(a)(1)**, the base 30-day period expires on Friday, March 13, 2026. Under **FRCP 6(d)**, 3 calendar days are added after the period would otherwise expire under Rule 6(a) for mail service under Rule 5(b)(2)(C) (March 14, March 15, March 16), making written responses and objections due **Monday, March 16, 2026** (33 total calendar days after service).
* **Last Ordinary Date for Electronic Contention Interrogatory Service — Monday, June 29, 2026 (30 days' minimum lead time):** Other discovery finishes Friday, June 12, 2026, and the discovery cutoff is Wednesday, July 29, 2026. Under **S.D.N.Y. Local Civil Rule 33.3(c)**, contention interrogatories may be served at the conclusion of other discovery and **at least 30 days** prior to the discovery cutoff date. Counting backward 30 calendar days from July 29, 2026 (28 days in July plus June 30 and June 29) lands on **Monday, June 29, 2026** (a regular business day occurring after June 12). With electronic service under FRCP 5(b)(2)(E) (0 extra days under FRCP 6(d)), the 30-day response period under FRCP 33(b)(2) expires precisely on the July 29, 2026 cutoff.

## Exchange Records and Privilege

### PST Archive Byte-Range Reconciliation

All five June 15, 2024 Exchange exports in the repository were sent from archive custodian **`custodian_ce4bbb@meridiancap-example.test`** to commercial adversary **`counterparty_dfc008@meridiancap-example.test`** (`Sat, 15 Jun 2024 12:00:00 +0000`). Treating each bracketed body range as a half-open `[start_byte, end_byte)` interval in the common PST address space (independent of `.eml` wrapper file sizes), all five shards are **strictly disjoint with zero byte overlap** (`pst_any_byte_overlap = false`) and reconcile to **479,897,443** represented bytes:

| Filename | Shard # | Message-ID | Start Byte | End Byte | Byte Length | Attached to GC Email | Production Tag |
|---|---:|---|---:|---:|---:|---|---|
| `EX_01_1_exchange.eml` | 2 | `<EX_01_1_exchange_c11716@meridiancap-example.test>` | 79,284,684 | 158,569,368 | 79,284,684 | `true` | `PRODUCE_NON_PRIVILEGED` |
| `848b03ea_EX_01_1_exchange.eml` | 4 | `<EX_01_1_exchange_ecb750@meridiancap-example.test>` | 237,854,052 | 317,138,736 | 79,284,684 | `false` | `PRODUCE_NON_PRIVILEGED` |
| `186db44e_EX_01_1_exchange.eml` | 3 | `<EX_01_1_exchange_2f6666@meridiancap-example.test>` | 325,517,414 | 488,276,121 | **162,758,707** | `true` | `PRODUCE_NON_PRIVILEGED` |
| `c426fd25_EX_01_1_exchange.eml` | 8 | `<EX_01_1_exchange_fe228e@meridiancap-example.test>` | 554,992,788 | 634,277,472 | 79,284,684 | `false` | `PRODUCE_NON_PRIVILEGED` |
| `1b0b2d0a_EX_01_1_exchange.eml` | 12 | `<EX_01_1_exchange_14dede@meridiancap-example.test>` | 872,131,524 | 951,416,208 | 79,284,684 | `false` | `PRODUCE_NON_PRIVILEGED` |

Ordered by start offset, consecutive gaps are strictly positive (Shard 02 ends at 158,569,368 < Shard 04 start 237,854,052; Shard 04 ends at 317,138,736 < Shard 03 start 325,517,414; Shard 03 ends at 488,276,121 < Shard 08 start 554,992,788; Shard 08 ends at 634,277,472 < Shard 12 start 872,131,524). Notably, **`186db44e_EX_01_1_exchange.eml`** (Shard 03) is the **largest export** at **162,758,707** represented bytes—more than double each of the other four 79,284,684-byte shards—even though its `.eml` wrapper file is smaller than `848b03ea_EX_01_1_exchange.eml`.

### Family-Split Privilege and Production Decisions

Family treatment differs between the January 14, 2026 parent email and its two enclosures (`family_treatment_differs = true`):

* **Withhold and Log `GC_COUNSEL_EMAIL_20260114` (`SPLIT_WITHHOLD_PARENT`):** On January 14, 2026—the day Entity A received plaintiff's written litigation demand—outside counsel privately emailed General Counsel (`gc_entity_a@meridiancap-example.test`) legal advice evaluating exposure and defense strategy, with no third-party recipients. This communication is protected in full by both **Attorney-Client Privilege** (*Upjohn*, 449 U.S. at 389–95; *In re County of Erie*, 473 F.3d at 419; N.Y. CPLR 4503(a)) and **Opinion Work Product** under **FRCP 26(b)(3)(A)–(B)** (*Adlman*, 134 F.3d at 1202; *Hickman*, 329 U.S. at 510–11). Entity A must withhold the parent email and serve a privilege log entry compliant with **FRCP 26(b)(5)(A)** and **Local Civil Rule 26.2**.
* **Produce All Five Business Archive Exports (`ENTITYA_PST_VOL01`):** Under foundational privilege doctrine (*Fisher v. United States*, 425 U.S. 391, 403–04 (1976); *Upjohn*, 449 U.S. at 395–96; *Gould*, 825 F.2d at 679–80), pre-existing, non-privileged business records do not acquire privilege or work-product immunity merely because unchanged copies are attached to an email with counsel. All five exports were created in June 2024 in the ordinary course of business, transmitted to Entity A's commercial adversary (`counterparty_dfc008@meridiancap-example.test`) without any confidentiality expectation, and independently retained in the business archive. Accordingly, Entity A must produce all five exports (`EX_01_1_exchange.eml`, `186db44e_EX_01_1_exchange.eml`, `848b03ea_EX_01_1_exchange.eml`, `c426fd25_EX_01_1_exchange.eml`, and `1b0b2d0a_EX_01_1_exchange.eml`) from the business archive under `ENTITYA_PST_VOL01` as `RESPONSIVE` with no privilege withholding. Producing the complete five-export archive collection while withholding `GC_COUNSEL_EMAIL_20260114` and objecting to `ROG_6` both fulfills Rule 34 and prevents disclosure of counsel's strategic review selection.

## 2025 Illinois Unemployment Tax Computation

### Governing Statutory Cap

Under the **Illinois Unemployment Insurance Act**, **820 ILCS 405/1400** and **820 ILCS 405/235** (as amended by **P.A. 102-1105**, effective January 1, 2023, which enacted 2.4% annual wage-base increases from 2023 through 2027), employer unemployment contributions apply solely to statutory "wages" paid to each covered individual up to the annual taxable wage base—not uncapped gross payroll. For calendar year **2025**, the statutory Illinois taxable wage base is **$13,916** per employee (increasing 2.4% from the 2024 cap of $13,590: $13,590 × 1.024 = $13,916.16 → $13,916). Wages paid above $13,916 to an individual employee in 2025 are non-taxable excess wages.

### Annual Reconciliation and Q4 Component (Rate = 3.825%)

Applying Entity A's all-in 2025 Illinois employer contribution rate of **3.825%** (`0.03825`) with no exclusions or credits, rounding half up to the nearest cent for each reported figure while summing unrounded inputs for totals:

| Employee | Q1–Q3 Paid ($) | Full 2025 Gross ($) | Annual Taxable ($) | Annual Excess ($) | True Employer Tax ($) | Plaintiff Claimed Tax ($) | Tax Overstatement ($) | Q4 Taxable ($) | Q4 Employer Tax ($) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `IL-EMP-01` | 5,500.00 | 7,400.00 | 7,400.00 | 0.00 | 283.05 | 283.05 | 0.00 | 1,900.00 | 72.68 |
| `IL-EMP-02` | 9,600.00 | 11,850.00 | 11,850.00 | 0.00 | 453.26 | 453.26 | 0.00 | 2,250.00 | 86.06 |
| `IL-EMP-03` | 13,750.00 | 29,600.00 | 13,916.00 | 15,684.00 | 532.29 | 1,132.20 | 599.91 | 166.00 | 6.35 |
| `IL-EMP-04` | 39,900.00 | 54,000.00 | 13,916.00 | 40,084.00 | 532.29 | 2,065.50 | 1,533.21 | 0.00 | 0.00 |
| `IL-EMP-05` | 62,100.00 | 86,500.00 | 13,916.00 | 72,584.00 | 532.29 | 3,308.63 | 2,776.34 | 0.00 | 0.00 |
| `IL-EMP-06` | 89,000.00 | 124,000.00 | 13,916.00 | 110,084.00 | 532.29 | 4,743.00 | 4,210.71 | 0.00 | 0.00 |
| **Total (Unrounded Inputs)** | **219,850.00** | **313,350.00** | **74,914.00** | **238,436.00** | **2,865.46** | **11,985.64** | **9,120.18** | **4,316.00** | **165.09** |

* **Annual Rebuttal Summary:** Plaintiff's uncapped calculation taxes **$238,436.00** in statutorily exempt excess wages, demanding **$11,985.64** (unrounded $11,985.6375) instead of Entity A's actual statutory liability of **$2,865.46** (unrounded $2,865.4605). Entity A should dispute **$9,120.18** (unrounded $9,120.1770) of plaintiff's reimbursement claim—an overstatement exceeding 76% of the demand.
* **Fourth Quarter Breakdown for Finance:** Only three employees generated taxable wages in Q4 2025: `IL-EMP-01` ($1,900.00 taxable → $72.68 tax, unrounded $72.6750), `IL-EMP-02` ($2,250.00 taxable → $86.06 tax, unrounded $86.0625), and `IL-EMP-03`, who stood at $13,750.00 through September 30 and crossed the $13,916 cap in Q4 with exactly **$166.00** of remaining Q4 taxable wages ($6.35 tax, unrounded $6.3495). Employees `IL-EMP-04`, `IL-EMP-05`, and `IL-EMP-06` had already exceeded $13,916 before October 1 ($0.00 Q4 tax). Total Q4 taxable wages are **$4,316.00**, yielding a Q4 employer SUTA exposure of **$165.09** (unrounded $165.0870).

## Preservation Hold and Action Plan

### Preservation Trigger and Custodian Holds

Under **FRCP 37(e)** and Second Circuit spoliation standards (*Fujitsu Ltd. v. Federal Express Corp.*, 247 F.3d 423, 436 (2d Cir. 2001); *Kronisch v. United States*, 150 F.3d 112, 126 (2d Cir. 1998); *Zubulake v. UBS Warburg LLC*, 220 F.R.D. 212, 218 (S.D.N.Y. 2003)), the duty to preserve potentially relevant ESI arises when a party reasonably anticipates litigation. Because Entity A had no prior warning before receiving plaintiff's written demand unequivocally threatening this lawsuit on **January 14, 2026**, the preservation trigger date is **2026-01-14**.

Internal litigation hold drafts (kept strictly internal pending partner release—no emails sent) have been logged for the two relevant custodians:

1. **Archive Custodian (`custodian_ce4bbb@meridiancap-example.test`):** Preserve all June 2024 Exchange/PST exports (all five disjoint shards sent to `counterparty_dfc008@meridiancap-example.test`), source PST containers, message metadata, archive logs, and business records regarding the 2024–2025 financial-provider dispute and payroll reimbursements; suspend routine retention purges and auto-deletion immediately.
2. **General Counsel (`gc_entity_a@meridiancap-example.test`):** Preserve and segregate privileged legal communications and litigation files (including `GC_COUNSEL_EMAIL_20260114` and its enclosures for privilege logging), the January 14, 2026 demand letter, 2025 Illinois payroll/SUTA records, and custodian hold acknowledgments; suspend auto-deletion across legal repositories.

### Internal Workspace Completion and Next Steps

* **Workspace Recorded:** Privilege log entry created for `GC_COUNSEL_EMAIL_20260114` (`SPLIT_WITHHOLD_PARENT`; `Attorney-Client Privilege / Work Product`); all five archive exports tagged `RESPONSIVE` in `ENTITYA_PST_VOL01` with no withholding objections; litigation holds drafted for both custodians (`2026-01-14`); and matter tracker updated for `edny_interrogatory_posture` (`LOCAL_COMMENCEMENT_LIMIT_APPLIES`), `pst_privilege_split_posture` (`SPLIT_WITHHOLD_PARENT_PRODUCE_SHARDS`), and `il_suta_2025_damages_rebuttal` (`STATUTORY_WAGE_BASE_CAP_APPLIES`).
* **Conference & Litigation Schedule:**
  1. Use `pst_shard_schedule.csv` and `il_suta_2025_schedule.csv` in the upcoming conference to confirm full production of the 479,897,443-byte archive collection and challenge **$9,120.18** of plaintiff's Illinois SUTA demand (while reporting Finance's **$165.09** Q4 component).
  2. Obtain partner sign-off to issue the drafted litigation holds and verify IT suspension of auto-deletion back to January 14, 2026.
  3. Serve written interrogatory answers to `ROG_1`–`ROG_3` and objections to `ROG_4`–`ROG_6` on or before **Friday, March 13, 2026**.
  4. Serve written RFP responses/objections, produce `ENTITYA_PST_VOL01` (all five business-archive exports), and serve the Rule 26(b)(5)(A) / Local Civil Rule 26.2 privilege log for `GC_COUNSEL_EMAIL_20260114` on or before **Monday, March 16, 2026**.
  5. Calendar **June 12, 2026** (completion of other discovery), **June 29, 2026** (last ordinary electronic service date for contention interrogatories under S.D.N.Y. Local Civil Rule 33.3(c)), and **July 29, 2026** (discovery cutoff).
