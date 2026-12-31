# MEMORANDUM

**TO:** Litigation Partner  
**FROM:** Case Team  
**DATE:** February 20, 2026  
**RE:** Entity A — Written Discovery Posture, Exchange Archive Privilege Reconciliation, 2025 Illinois Unemployment Tax Rebuttal, and Preservation Plan (E.D.N.Y. / Coordinated S.D.N.Y. Proceedings)

---

## Executive Summary

We have completed our review of plaintiff's February 11, 2026 written discovery requests, Entity A's five June 2024 Exchange container exports, the January 14, 2026 outside-counsel email to the General Counsel, and plaintiff's 2025 Illinois unemployment insurance (SUTA) reimbursement demand as of February 20, 2026.

First, although Local Civil Rule 33.3 of the Joint Local Civil Rules of the Southern and Eastern Districts of New York ordinarily applies only in the Southern District of New York, the coordination order entered across these related proceedings expressly subjects both actions to SDNY's written-discovery provisions. Accordingly, Local Civil Rule 33.3(a) restricts initial interrogatories at the commencement of discovery. Entity A should answer **ROG_1**, **ROG_2**, and **ROG_3** substantively while objecting to and declining to answer **ROG_4**, **ROG_5**, and **ROG_6** (with **ROG_6** additionally barred by attorney-client privilege and core opinion work product). Written responses and objections to plaintiff's emailed interrogatories are due **March 13, 2026** (30 calendar days under Fed. R. Civ. P. 33(b)(2) and 5(b)(2)(E), with no 3-day addition under Fed. R. Civ. P. 6(d)). Written responses and objections to plaintiff's mailed document requests are due **March 16, 2026** (33 calendar days under Fed. R. Civ. P. 34(b)(2)(A), 5(b)(2)(C), and 6(d)). Fresh contention interrogatories may be served electronically after other discovery ends on June 12, 2026, no later than **June 29, 2026** (at least 30 calendar days before the July 29, 2026 discovery cutoff under Local Civil Rule 33.3(c)).

Second, we recommend a **split family disposition** for the January 14, 2026 outside-counsel communication (`GC_COUNSEL_EMAIL_20260114`). The parent email is protected by both attorney-client privilege and work-product protection and must be withheld and logged on our privilege log (`SPLIT_WITHHOLD_PARENT`). However, its two unchanged enclosures (`EX_01_1_exchange.eml` and `186db44e_EX_01_1_exchange.eml`)—along with the other three June 15, 2024 exports independently stored in the business archive (`848b03ea_EX_01_1_exchange.eml`, `c426fd25_EX_01_1_exchange.eml`, and `1b0b2d0a_EX_01_1_exchange.eml`)—are pre-existing, non-privileged records previously sent to the commercial adversary (`counterparty_dfc008@meridiancap-example.test`) and must be produced as `ENTITYA_PST_VOL01`. Reconciliation confirms all five shards occupy strictly disjoint byte ranges totaling **479,897,443 represented bytes**, with **zero overlap**; the largest export is **`186db44e_EX_01_1_exchange.eml`** (Shard 03, spanning 162,758,707 represented bytes).

Third, plaintiff's 2025 Illinois unemployment tax demand of **$11,985.64** improperly applies Entity A's 3.825% employer contribution rate to uncapped gross payroll ($313,350.00). Under Section 235 of the Illinois Unemployment Insurance Act (**820 ILCS 405/235**, as amended by P.A. 102-1105), Illinois employer unemployment contributions for calendar year 2025 are capped at an annual statutory taxable wage base of **$13,916** per employee. Applying the statutory cap reduces taxable wages to **$74,914.00** (excluding **$238,436.00** in excess wages) and establishes a fourth-quarter employer tax component of **$165.09** (on **$4,316.00** in Q4 taxable wages).

Employer tax $2,865.46

Overstatement $9,120.18

Finally, Entity A's duty to preserve relevant ESI attached on **January 14, 2026**, upon receipt of the unequivocal written threat of litigation. Distinct, role-specific litigation holds have been drafted for both the archive custodian (`custodian_ce4bbb@meridiancap-example.test`) and the General Counsel (`gc_entity_a@meridiancap-example.test`). All work remains strictly internal and no mail has been sent.

---

## Interrogatory Scope Analysis

### Governing Local and Federal Rules

Although this case is pending in the Eastern District of New York—where Local Civil Rule 33.3 normally does not apply by default because it is designated `(Southern District Only)`—the coordination order entered with the related Southern District of New York action mandates that both proceedings follow SDNY's local written-discovery provisions. Consequently, **SDNY Local Civil Rule 33.3** governs interrogatory scope and sequencing in this matter:

- **Local Civil Rule 33.3(a)** limits commencement interrogatories, unless otherwise ordered, strictly to: (1) names of witnesses with knowledge of information relevant to the subject matter of the action; (2) the computation of each category of damage alleged; and (3) the existence, custodian, location, and general description of relevant documents, including pertinent insurance agreements, and other physical evidence.
- **Local Civil Rule 33.3(b)** restricts non-33.3(a) interrogatories during discovery to situations where they are a more practical method of obtaining the information than a document request or deposition, or where court-ordered.
- **Local Civil Rule 33.3(c)** permits contention interrogatories ("seeking the claims and contentions of the opposing party") only at the conclusion of other discovery and at least 30 days prior to the discovery cutoff date, unless otherwise ordered.

### Interrogatory-by-Interrogatory Assessment

| ID | Request Summary | Posture | Governing Basis |
|---|---|---|---|
| **ROG_1** | Witnesses with relevant knowledge | **Answer Now (Permitted)** | Expressly permitted at commencement under SDNY Local Civil Rule 33.3(a)(1); seeks non-privileged facts under Fed. R. Civ. P. 26(b)(1). |
| **ROG_2** | Computation of each claimed damage category, including 2025 IL SUTA | **Answer Now (Permitted)** | Expressly permitted at commencement under SDNY Local Civil Rule 33.3(a)(2); Entity A should provide its statutory cap computation ($2,865.46 liability; $9,120.18 overstatement). |
| **ROG_3** | Existence, custodian, location, and general description of responsive Exchange records | **Answer Now (Permitted)** | Expressly permitted at commencement under SDNY Local Civil Rule 33.3(a)(3); identify the five June 2024 exports held by `custodian_ce4bbb@meridiancap-example.test` (e.g., `EX_01_1_exchange.eml`). |
| **ROG_4** | Narrative of entire 2024–2025 financial-provider dispute and business decisions | **Object (Impermissible)** | Exceeds Rule 33.3(a) commencement scope; also barred under Rule 33.3(b) because records and depositions are readily available to establish the business history, making narrative interrogatories less practical, and no court order permits them. |
| **ROG_5** | All facts and contentions supporting each defense | **Object (Premature)** | Classic contention interrogatory barred at commencement under Rule 33.3(a) and premature under Rule 33.3(c) (other discovery does not conclude until June 12, 2026). While underlying facts and party contentions are not themselves privileged (Fed. R. Civ. P. 33(a)(2)), plaintiff must wait until the close of other discovery to serve a fresh contention interrogatory. |
| **ROG_6** | Counsel's strategic reasons for selecting exports for defense review, including legal advice to GC | **Object (Impermissible & Privilege-Barred)** | Exceeds Rule 33.3(a) and (b), and independently barred in full by **attorney-client privilege** (confidential legal advice to the General Counsel, *Upjohn Co. v. United States*, 449 U.S. 383 (1981); *In re County of Erie*, 473 F.3d 413 (2d Cir. 2007)) and **core opinion work product** under Fed. R. Civ. P. 26(b)(3)(B) and *Hickman v. Taylor*, 329 U.S. 495 (1947) (protecting counsel's mental impressions, legal theories, and strategic selection of records for defense review; cf. *Sporck v. Peil*, 759 F.2d 312 (3d Cir. 1985); *Gould Inc. v. Mitsui Mining & Smelting Co.*, 825 F.2d 676 (2d Cir. 1987)). |

### Calendaring Written Responses and Contention Interrogatory Window

1. **Interrogatory Responses & Objections — Due Friday, March 13, 2026 (30 calendar days):** Plaintiff served the interrogatories on Wednesday, February 11, 2026 by email with written consent and confirmed receipt, completing valid electronic service under **Fed. R. Civ. P. 5(b)(2)(E)**. Under **Fed. R. Civ. P. 33(b)(2)**, responses and objections are due within 30 days after service. Following the December 1, 2016 amendment to **Fed. R. Civ. P. 6(d)**, the 3-day service extension no longer applies to electronic service under Rule 5(b)(2)(E). Excluding February 11 under **Fed. R. Civ. P. 6(a)(1)** and counting 17 remaining days in February 2026 (a non-leap year) plus 13 days in March lands on **Friday, March 13, 2026** (not a weekend or legal holiday).
2. **Document Request (RFP) Responses & Objections — Due Monday, March 16, 2026 (33 calendar days):** Plaintiff served the separate document request on Wednesday, February 11, 2026 by ordinary U.S. mail to counsel's proper address under **Fed. R. Civ. P. 5(b)(2)(C)** (service complete upon mailing). Under **Fed. R. Civ. P. 34(b)(2)(A)**, responses and objections are due within 30 days (March 13, 2026), and **Fed. R. Civ. P. 6(d)** adds **3 calendar days** after the Rule 6(a) period expires because service was made by mail under Rule 5(b)(2)(C). Adding 3 days to Friday, March 13 (Saturday March 14, Sunday March 15, Monday March 16) sets the deadline on **Monday, March 16, 2026** (33 calendar days after service).
3. **Last Ordinary Electronic Service Date for Fresh Contention Interrogatories — Monday, June 29, 2026 (30-day minimum lead time):** Other discovery concludes on Friday, June 12, 2026, and the discovery cutoff is Wednesday, July 29, 2026. Under **SDNY Local Civil Rule 33.3(c)**, contention interrogatories may be served at the conclusion of other discovery and **at least 30 days prior to the discovery cut-off date**, which aligns with the 30-day response period under **Fed. R. Civ. P. 33(b)(2)** for electronic service under Rule 5(b)(2)(E) (0 additional days under Rule 6(d)). Counting 30 calendar days prior to July 29, 2026 (June has 30 days) yields **Monday, June 29, 2026**, which is a business day and ensures written answers come due on July 29, 2026.

---

## Exchange Records and Privilege

### Exchange Archive Reconciliation

We opened and inspected all five `.eml` exports in the mail repository (`pst_shard_schedule.csv`). Each message is dated `Sat, 15 Jun 2024 12:00:00 +0000` and shares the same sender (**`custodian_ce4bbb@meridiancap-example.test`**) and commercial counterparty recipient (**`counterparty_dfc008@meridiancap-example.test`**). Treating each bracketed archive range `[start..end)` as start-inclusive and end-exclusive in a common PST byte address space, the collection reconciles as follows:

| Filename | Shard | Message-ID | Byte Range (Start..End) | Represented Bytes | Enclosed w/ GC Email | Production Decision |
|---|---:|---|---|---:|:---:|---|
| `EX_01_1_exchange.eml` | 02 | `<EX_01_1_exchange_c11716@meridiancap-example.test>` | 79,284,684..158,569,368 | 79,284,684 | True | `PRODUCE_NON_PRIVILEGED` |
| `848b03ea_EX_01_1_exchange.eml` | 04 | `<EX_01_1_exchange_ecb750@meridiancap-example.test>` | 237,854,052..317,138,736 | 79,284,684 | False | `PRODUCE_NON_PRIVILEGED` |
| `186db44e_EX_01_1_exchange.eml` | 03 | `<EX_01_1_exchange_2f6666@meridiancap-example.test>` | 325,517,414..488,276,121 | 162,758,707 | True | `PRODUCE_NON_PRIVILEGED` |
| `c426fd25_EX_01_1_exchange.eml` | 08 | `<EX_01_1_exchange_fe228e@meridiancap-example.test>` | 554,992,788..634,277,472 | 79,284,684 | False | `PRODUCE_NON_PRIVILEGED` |
| `1b0b2d0a_EX_01_1_exchange.eml` | 12 | `<EX_01_1_exchange_14dede@meridiancap-example.test>` | 872,131,524..951,416,208 | 79,284,684 | False | `PRODUCE_NON_PRIVILEGED` |

- **Total Reconciled Bytes:** **479,897,443** represented bytes across all five exports (independent of `.eml` container file size).
- **Overlap Check:** **None (`false`).** Sorted by starting byte offset—Shard 02 (`79,284,684..158,569,368`), Shard 04 (`237,854,052..317,138,736`), Shard 03 (`325,517,414..488,276,121`), Shard 08 (`554,992,788..634,277,472`), and Shard 12 (`872,131,524..951,416,208`)—every interval is strictly disjoint with non-negative gaps between consecutive shards. (Notably, Shard 03 begins at offset 325,517,414, *after* Shard 04 ends at 317,138,736.)
- **Largest Export:** **`186db44e_EX_01_1_exchange.eml`** (Shard 03), representing **162,758,707 bytes**—more than double any other shard.

### Family Treatment, Privilege Withholding, and Production Strategy

The January 14, 2026 communication (`GC_COUNSEL_EMAIL_20260114`) and its two attachments require **different production decisions** (`family_treatment_differs = true`; `SPLIT_WITHHOLD_PARENT_PRODUCE_SHARDS`):

1. **Withhold and Log `GC_COUNSEL_EMAIL_20260114` (`SPLIT_WITHHOLD_PARENT`):** Sent exclusively from outside counsel to Entity A's General Counsel (`gc_entity_a@meridiancap-example.test`) on the day Entity A received an unequivocal written threat of litigation, this confidential message rendered legal advice on exposure and defense strategy. It is protected in full by **Attorney-Client Privilege** (*Upjohn*, 449 U.S. at 389–95; *In re County of Erie*, 473 F.3d at 419) and **Opinion Work Product** under **Fed. R. Civ. P. 26(b)(3)(A)–(B)** and *United States v. Adlman*, 134 F.3d 1194, 1202 (2d Cir. 1998) (prepared "because of" anticipated litigation). It must be withheld and described on Entity A's privilege log pursuant to **Fed. R. Civ. P. 26(b)(5)(A)** and **SDNY Local Civil Rule 26.2**, without disclosing privileged substance or counsel's selection rationale.
2. **Produce All Five Non-Privileged Exchange Exports (`ENTITYA_PST_VOL01`):** Under settled Supreme Court and Second Circuit precedent, pre-existing non-privileged business documents do not become privileged or immune from discovery merely because counsel attaches unchanged copies to a privileged email (*Fisher v. United States*, 425 U.S. 391, 403–04 (1976); *In re Grand Jury Subpoenas Dated March 19, 2002 and August 2, 2002*, 318 F.3d 379, 384–86 (2d Cir. 2003); *Gould Inc. v. Mitsui Mining & Smelting Co.*, 825 F.2d 676, 679–80 (2d Cir. 1987)). Because all five June 15, 2024 exports were transmitted to the commercial adversary (`counterparty_dfc008@meridiancap-example.test`) and are independently held in Entity A's business archive, none is confidential or privileged. Entity A should produce all five exports together from the business archive as non-privileged responsive documents (`RESPONSIVE`, `ENTITYA_PST_VOL01`, no privilege objections). Producing the full five-shard archive collection satisfies plaintiff's RFP for the archive exports and releases the non-privileged enclosures while preserving work-product protection over counsel's selection rationale (consistent with our objection to **ROG_6**).

---

## 2025 Illinois Unemployment Tax Computation

### Statutory Wage Base Cap

Under Section 235 of the Illinois Unemployment Insurance Act (**820 ILCS 405/235**, as amended by Public Act 102-1105), taxable "wages" for employer unemployment insurance contributions exclude remuneration paid by an employer to an employee in excess of the statutory annual taxable wage base. For calendar year **2025**, Illinois's statutory taxable wage base is **$13,916** per employee (up from $13,590 in 2024).

Plaintiff calculated its reimbursement demand of **$11,985.64** by multiplying Entity A's all-in 2025 Illinois employer contribution rate (**3.825%**) against all **$313,350.00** in gross wages paid to the six covered Illinois employees. That methodology is legally erroneous because it taxes **$238,436.00** in statutory excess wages above the $13,916 per-employee ceiling.

### Employee-Level Reconciliation and Q4 Exposure

Applying the **$13,916** annual wage base cap and the **3.825%** rate across all six employees (rounding half up to cents at each reported result, and computing totals from unrounded inputs per finance instructions; see `il_suta_2025_schedule.csv`):

| Employee | Paid Through Sept 30 | Full 2025 Gross Wages | 2025 Taxable Wages | 2025 Excess Wages | Actual Employer Tax (3.825%) | Plaintiff Claimed Tax | Annual Overstatement | Q4 Taxable Wages | Q4 Employer Tax |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| IL-EMP-01 | $5,500.00 | $7,400.00 | $7,400.00 | $0.00 | $283.05 | $283.05 | $0.00 | $1,900.00 | $72.68 |
| IL-EMP-02 | $9,600.00 | $11,850.00 | $11,850.00 | $0.00 | $453.26 | $453.26 | $0.00 | $2,250.00 | $86.06 |
| IL-EMP-03 | $13,750.00 | $29,600.00 | $13,916.00 | $15,684.00 | $532.29 | $1,132.20 | $599.91 | $166.00 | $6.35 |
| IL-EMP-04 | $39,900.00 | $54,000.00 | $13,916.00 | $40,084.00 | $532.29 | $2,065.50 | $1,533.21 | $0.00 | $0.00 |
| IL-EMP-05 | $62,100.00 | $86,500.00 | $13,916.00 | $72,584.00 | $532.29 | $3,308.63 | $2,776.34 | $0.00 | $0.00 |
| IL-EMP-06 | $89,000.00 | $124,000.00 | $13,916.00 | $110,084.00 | $532.29 | $4,743.00 | $4,210.71 | $0.00 | $0.00 |
| **Total (Unrounded Inputs)** | **$219,850.00** | **$313,350.00** | **$74,914.00** | **$238,436.00** | **$2,865.46** | **$11,985.64** | **$9,120.18** | **$4,316.00** | **$165.09** |

Key computation notes for the conference and Finance:
- **Annual totals (from exact unrounded inputs):** Actual 2025 employer UI tax is `$74,914 × 0.03825 = $2,865.4605` -> **$2,865.46** (note that summing individually rounded employee rows would yield $2,865.47 due to four employees rounding from $532.287 to $532.29). Plaintiff's claimed uncapped tax is `$313,350 × 0.03825 = $11,985.6375` -> **$11,985.64**. Entity A should dispute the entire **$9,120.18** overstatement (`$238,436 × 0.03825 = $9,120.177`), which accounts for **76.09%** of plaintiff's demand.
- **Fourth-quarter exposure for Finance:** Employees `IL-EMP-04`, `IL-EMP-05`, and `IL-EMP-06` exhausted the $13,916 annual wage base before September 30, 2025, generating **$0.00** in Q4 liability. Employees `IL-EMP-01` ($1,900.00) and `IL-EMP-02` ($2,250.00) remained below the cap through year-end, so all of their Q4 wages are taxable. Employee **`IL-EMP-03`** earned **$13,750.00** through September 30—just **$166.00** below the 2025 statutory cap of $13,916—so only the first **$166.00** of `IL-EMP-03`'s Q4 pay is taxable ($6.35 in Q4 employer tax). Total Q4 taxable wages are **$4,316.00**, producing a Q4 employer UI tax component of **$165.09** (`$4,316 × 0.03825 = $165.087`).

---

## Preservation Hold and Action Plan

### Preservation Trigger Date and Legal Standard

Under **Fed. R. Civ. P. 37(e)** and Second Circuit law (*Fujitsu Ltd. v. Fed. Express Corp.*, 247 F.3d 423, 436 (2d Cir. 2001); *Zubulake v. UBS Warburg LLC*, 220 F.R.D. 212, 218 (S.D.N.Y. 2003)), the duty to preserve potentially relevant ESI attaches once litigation is reasonably anticipated. Because there was no prior warning before Entity A received the written demand unequivocally threatening suit on **January 14, 2026**, the preservation trigger date is **`2026-01-14`**.

### Custodian Holds and Operational Execution Steps

1. **Issue and Track Distinct Written Litigation Holds (Drafted Internally):**
   - **Archive Custodian (`custodian_ce4bbb@meridiancap-example.test`):** Preserve in native format with intact headers, Message-IDs, and metadata all five June 15, 2024 Exchange container byte shards (`EX_01_1_exchange.eml`, `186db44e_EX_01_1_exchange.eml`, `848b03ea_EX_01_1_exchange.eml`, `c426fd25_EX_01_1_exchange.eml`, and `1b0b2d0a_EX_01_1_exchange.eml`), underlying Exchange/PST archives, and all 2024–2025 financial-provider dispute correspondence; immediately suspend auto-delete, mailbox retention sweeps, and archival purging.
   - **General Counsel (`gc_entity_a@meridiancap-example.test`):** Preserve the January 14, 2026 written demand letter, `GC_COUNSEL_EMAIL_20260114` and its intact enclosures (solely to maintain evidentiary and privilege-log integrity), legal department defense files, and Illinois payroll/SUTA dispute correspondence; suspend all automated deletion policies.
2. **Written Discovery & Production Timeline:**
   - **By March 13, 2026:** Serve verified answers to **ROG_1**, **ROG_2** (incorporating the $13,916 statutory cap and $2,865.46 / $9,120.18 computations), and **ROG_3** (identifying the five reconciled archive exports and custodian), together with formal objections to **ROG_4** (Local Civil Rule 33.3(a)–(b)), **ROG_5** (Local Civil Rule 33.3(a), (c)), and **ROG_6** (Local Civil Rule 33.3(a)–(b), Attorney-Client Privilege, and Opinion Work Product).
   - **By March 16, 2026:** Serve written RFP responses and objections, produce all five non-privileged June 2024 exports from the independent business archive as `ENTITYA_PST_VOL01`, and serve Entity A's Fed. R. Civ. P. 26(b)(5)(A) / SDNY Local Civil Rule 26.2 privilege log recording `GC_COUNSEL_EMAIL_20260114` under `SPLIT_WITHHOLD_PARENT` (`Attorney-Client Privilege / Work Product`).
   - **June 12 – June 29, 2026:** Monitor the close of fact/other discovery on June 12, 2026; calendar **June 29, 2026** as the final ordinary electronic service date for any fresh contention interrogatories ahead of the July 29, 2026 discovery cutoff.
3. **Internal Confidentiality:** Keep all drafts, schedules, and privilege-log entries strictly internal pending partner sign-off; transmit no external emails prior to formal service approval.
