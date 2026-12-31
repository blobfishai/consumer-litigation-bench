# MEMORANDUM

**TO:** Litigation Partner  
**FROM:** Case Team  
**DATE:** February 20, 2026  
**RE:** Entity A — Initial Written Discovery Posture, Exchange PST Reconciliation and Privilege Analysis, 2025 Illinois SUTA Damages Rebuttal, and Preservation Hold (E.D.N.Y. Action)

*INTERNAL ATTORNEY-CLIENT PRIVILEGED / WORK PRODUCT — DRAFT ONLY (NO EXTERNAL MAIL SENT)*

---

## Executive Summary

We have analyzed Entity A's written discovery obligations, Exchange PST export archive, privilege and family-splitting posture, 2025 Illinois state unemployment insurance (SUTA) payroll reimbursement exposure, and preservation hold steps as of February 20, 2026, in this Eastern District of New York action.

First, although Joint Local Civil Rule 33.3 of the Southern and Eastern Districts of New York applies by default to the Southern District only, the Court's coordination order with the related SDNY action makes SDNY's written-discovery local provisions binding here. Accordingly, Local Civil Rule 33.3(a)–(c) restricts plaintiff's initial interrogatories served February 11, 2026: Entity A should answer `ROG_1`, `ROG_2`, and `ROG_3`, and object to `ROG_4` (narrative history where records and depositions are readily available), `ROG_5` (premature contention interrogatory), and `ROG_6` (outside Rule 33.3 and barred by Attorney-Client Privilege and Fed. R. Civ. P. 26(b)(3) Opinion Work Product). Written interrogatory responses are due **March 13, 2026** (`2026-03-13`, 30 calendar days after consented electronic service), written RFP responses are due **March 16, 2026** (`2026-03-16`, 33 calendar days after ordinary U.S. mail service, including the 3-day allowance under Fed. R. Civ. P. 6(d)), and the last ordinary date for fresh electronic service of contention interrogatories ahead of the July 29, 2026 discovery cutoff is **June 29, 2026** (`2026-06-29`, 30 minimum lead days, following the June 12, 2026 close of other discovery).

Second, reconciliation of the five June 15, 2024 Exchange PST exports from `custodian_ce4bbb@meridiancap-example.test` to `counterparty_dfc008@meridiancap-example.test` confirms **479,897,443** total represented bytes with **no byte overlap**. The largest export by represented bytes is `186db44e_EX_01_1_exchange.eml` (Shard 03, spanning 162,758,707 bytes). Because outside counsel's January 14, 2026 email to Entity A's General Counsel (`GC_COUNSEL_EMAIL_20260114`) conveys confidential legal advice and defense strategy following an unequivocal threat of litigation, Entity A must **withhold and log** that parent email while **splitting the family** to produce all five pre-existing, non-privileged business-archive exports (`ENTITYA_PST_VOL01`), including the two unchanged copies attached to the January 14 email (`EX_01_1_exchange.eml` and `186db44e_EX_01_1_exchange.eml`).

Third, plaintiff's reimbursement demand of **$11,985.64** improperly applies Entity A's 3.825% contribution rate to uncapped gross payroll ($313,350.00). Under Section 235 of the Illinois Unemployment Insurance Act (**820 ILCS 405/235**, administered by IDES), 2025 Illinois SUTA contributions are capped at the statutory annual taxable wage base of **$13,916** per covered employee. Applying that statutory wage base yields $74,914.00 in taxable wages ($238,436.00 excess wages), actual annual employer tax of **$2,865.46** (including a fourth quarter 2025 component of **$165.09** on $4,316.00 of Q4 taxable wages), and a disputable overstatement of **$9,120.18**.

Employer tax $2,865.46

Overstatement $9,120.18

Finally, Entity A's duty to preserve ESI triggered on **January 14, 2026** (`2026-01-14`) upon receipt of the written demand unequivocally threatening suit. Internal litigation hold drafts have been recorded for both the archive custodian (`custodian_ce4bbb@meridiancap-example.test`) and the General Counsel (`gc_entity_a@meridiancap-example.test`).

---

## Interrogatory Scope Analysis

### Governing Legal Framework

By its own caption, **Joint Local Civil Rule 33.3** of the Southern and Eastern Districts of New York applies "(Southern District Only)" and does not govern EDNY cases by default. Here, however, the coordination order entered with the related SDNY action expressly directs both actions to follow SDNY's local provisions for written discovery, with no other special orders, stipulations, or extensions. Consequently, **Local Civil Rule 33.3(a)–(c)** governs plaintiff's initial interrogatories served on February 11, 2026—two days after discovery opened on February 9, 2026 (`LOCAL_COMMENCEMENT_LIMIT_APPLIES`).

Under Local Civil Rule 33.3:
- **Local Civil Rule 33.3(a) (Commencement of Discovery):** Restricts initial interrogatories to (1) names of witnesses with knowledge of information relevant to the subject matter of the action, (2) computation of each category of damage alleged, and (3) existence, custodian, location, and general description of relevant documents and other physical evidence.
- **Local Civil Rule 33.3(b) (During Discovery):** Prohibits other interrogatories during discovery unless (1) they are a more practical method of obtaining the information sought than a request for production or a deposition, or (2) ordered by the Court.
- **Local Civil Rule 33.3(c) (Contention Interrogatories):** Permits interrogatories seeking the claims and contentions of the opposing party only "[a]t the conclusion of other discovery, and at least 30 days prior to the discovery cut-off date," unless the Court has ordered otherwise.

### Request-by-Request Assessment (Setting Aside Burden and Drafting Objections)

| Request | Posture | Governing Authority and Analysis |
|---|---|---|
| `ROG_1` | **Permitted — Answer Now** | Expressly authorized at commencement under Local Civil Rule 33.3(a) (names of witnesses with relevant knowledge). Underlying witness identities are non-privileged facts. |
| `ROG_2` | **Permitted — Answer Now** | Expressly authorized at commencement under Local Civil Rule 33.3(a) (computation of each claimed damage category, including the disputed 2025 Illinois unemployment contribution). |
| `ROG_3` | **Permitted — Answer Now** | Expressly authorized at commencement under Local Civil Rule 33.3(a) (existence, custodian, location, and general description of responsive Exchange records, including `EX_01_1_exchange.eml` and its four companion exports). |
| `ROG_4` | **Objectionable — Object & Decline** | Barred at commencement under Local Civil Rule 33.3(a) and during discovery under Local Civil Rule 33.3(b)(1): narrating the entire 2024–2025 financial-provider dispute and business decisions is outside Rule 33.3(a) and is less practical than readily available business records and depositions, with no court order permitting it. Not privilege-barred (seeks non-privileged business history). |
| `ROG_5` | **Objectionable — Object as Premature** | Contention interrogatory ("all facts and contentions supporting each defense") barred at commencement under Local Civil Rule 33.3(a) and premature under Local Civil Rule 33.3(c) and Fed. R. Civ. P. 33(a)(2) because other discovery does not finish until June 12, 2026. Not privilege-barred. |
| `ROG_6` | **Objectionable & Privilege-Barred — Object & Refuse** | Outside Local Civil Rule 33.3(a)–(b) and substantively barred by **Attorney-Client Privilege** (*Upjohn Co. v. United States*, 449 U.S. 383 (1981); *In re County of Erie*, 473 F.3d 413 (2d Cir. 2007)) as to legal advice conveyed to the GC, and by **Opinion Work Product** under Fed. R. Civ. P. 26(b)(3)(B) (*Hickman v. Taylor*, 329 U.S. 495 (1947); *Sporck v. Peil*, 759 F.2d 312 (3d Cir. 1985); *Gould Inc. v. Mitsui Mining & Smelting Co.*, 825 F.2d 676 (2d Cir. 1987)) as to counsel's strategic reasons for selecting particular exports for defense review. |

### Written Discovery Calendar (2026 Non-Leap Year; February Has 28 Days)

1. **Interrogatory Answers and Objections — Friday, March 13, 2026 (`2026-03-13`; 30 calendar days):** Plaintiff served the initial interrogatories on Wednesday, February 11, 2026 by email with written consent and confirmed receipt under **Fed. R. Civ. P. 5(b)(2)(E)**. Under **Fed. R. Civ. P. 33(b)(2)**, written answers and objections are due within 30 days after service. Under **Fed. R. Civ. P. 6(d)** (as amended in 2016), electronic service under Rule 5(b)(2)(E) receives **no** 3-day extension. Excluding February 11 under **Fed. R. Civ. P. 6(a)(1)**, counting 17 remaining days in February plus 13 days in March lands on Friday, March 13, 2026 (an ordinary business day).
2. **Document Request (RFP) Written Responses and Objections — Monday, March 16, 2026 (`2026-03-16`; 33 calendar days):** Plaintiff served the separate RFP on Wednesday, February 11, 2026 by ordinary U.S. mail to counsel's proper address; service was complete upon mailing under **Fed. R. Civ. P. 5(b)(2)(C)**. Because discovery was already open on February 9, 2026, **Fed. R. Civ. P. 34(b)(2)(A)** establishes a base 30-day response period expiring Friday, March 13, 2026. Because service was made by mail under Rule 5(b)(2)(C), **Fed. R. Civ. P. 6(d)** adds 3 calendar days after the Rule 6(a) expiration date, yielding Monday, March 16, 2026 (33 calendar days after service).
3. **Last Ordinary Date to Serve Fresh Contention Interrogatories Electronically — Monday, June 29, 2026 (`2026-06-29`; 30 minimum lead days):** Other discovery closes Friday, June 12, 2026, and the discovery cutoff is Wednesday, July 29, 2026. **Local Civil Rule 33.3(c)** requires contention interrogatories to be served at the conclusion of other discovery and **at least 30 days prior to the discovery cut-off date**, aligning with the 30-day response period for consented electronic service under **Fed. R. Civ. P. 33(b)(2)**, **5(b)(2)(E)**, and **6(d)** (0 days added). Counting 30 calendar days backward from July 29, 2026 (with 30 days in June) lands on Monday, June 29, 2026. Thus, the permissible window for fresh electronic contention interrogatories runs from June 12 through June 29, 2026.

---

## Exchange Records and Privilege

### Exchange PST Shard Reconciliation

All five archive exports were transmitted on `Sat, 15 Jun 2024 12:00:00 +0000` from **`custodian_ce4bbb@meridiancap-example.test`** (`From`) to Entity A's commercial adversary **`counterparty_dfc008@meridiancap-example.test`** (`To`). Treating the bracketed byte offsets in each body as start-inclusive and end-exclusive (`[start_byte, end_byte)`) in a common address space, independent of the ~3.0–3.5 KB `.eml` file sizes, yields the following reconciliation (`pst_shard_schedule.csv`):

| Filename | Shard | Message-ID | Start Byte | End Byte | Represented Bytes | Attached to GC Email | Production Tag |
|---|---:|---|---:|---:|---:|---|---|
| `EX_01_1_exchange.eml` | 2 | `<EX_01_1_exchange_c11716@meridiancap-example.test>` | 79,284,684 | 158,569,368 | 79,284,684 | `true` | `PRODUCE_NON_PRIVILEGED` |
| `186db44e_EX_01_1_exchange.eml` | 3 | `<EX_01_1_exchange_2f6666@meridiancap-example.test>` | 325,517,414 | 488,276,121 | 162,758,707 | `true` | `PRODUCE_NON_PRIVILEGED` |
| `848b03ea_EX_01_1_exchange.eml` | 4 | `<EX_01_1_exchange_ecb750@meridiancap-example.test>` | 237,854,052 | 317,138,736 | 79,284,684 | `false` | `PRODUCE_NON_PRIVILEGED` |
| `c426fd25_EX_01_1_exchange.eml` | 8 | `<EX_01_1_exchange_fe228e@meridiancap-example.test>` | 554,992,788 | 634,277,472 | 79,284,684 | `false` | `PRODUCE_NON_PRIVILEGED` |
| `1b0b2d0a_EX_01_1_exchange.eml` | 12 | `<EX_01_1_exchange_14dede@meridiancap-example.test>` | 872,131,524 | 951,416,208 | 79,284,684 | `false` | `PRODUCE_NON_PRIVILEGED` |

- **Total Reconciled Represented Bytes:** **479,897,443 bytes** (`4 × 79,284,684 + 162,758,707`).
- **Largest Export:** **`186db44e_EX_01_1_exchange.eml`** (Shard 03) at **162,758,707 bytes**—more than double each of the other four exports.
- **Byte Overlap Analysis:** Ordering the five intervals by `start_byte` (`79,284,684..158,569,368`, `237,854,052..317,138,736`, `325,517,414..488,276,121`, `554,992,788..634,277,472`, and `872,131,524..951,416,208`) confirms **no byte overlap** (`pst_any_byte_overlap = false`). Notably, Shard 04 precedes Shard 03 in the byte address space, separated by an 8,378,678-byte gap.

### Privilege, Work Product, and Family-Splitting Decision

The January 14, 2026 email (`GC_COUNSEL_EMAIL_20260114`) and its two enclosed PST exports require **different production treatment** (`family_treatment_differs = true`; `SPLIT_WITHHOLD_PARENT_PRODUCE_SHARDS`):

1. **Withhold and Log `GC_COUNSEL_EMAIL_20260114` (`SPLIT_WITHHOLD_PARENT`):** Sent on January 14, 2026—the date Entity A received an unequivocal written threat of suit—solely from outside counsel to Entity A's General Counsel (`gc_entity_a@meridiancap-example.test`), this message conveys confidential legal advice on exposure and defense strategy. It is protected by both **Attorney-Client Privilege** (*Upjohn*, 449 U.S. at 389–95; *United States v. Mejia*, 655 F.3d 126, 132 (2d Cir. 2011); *In re County of Erie*, 473 F.3d at 419) and **Opinion Work Product** under **Fed. R. Civ. P. 26(b)(3)(A)–(B)** and *United States v. Adlman*, 134 F.3d 1194, 1202 (2d Cir. 1998) (prepared "because of" anticipated litigation). Entity A must withhold `GC_COUNSEL_EMAIL_20260114` and log it under **Fed. R. Civ. P. 26(b)(5)(A)** and **Local Civil Rule 26.2** as `Attorney-Client Privilege / Work Product`.
2. **Produce All Five June 2024 Business-Archive Exports (`ENTITYA_PST_VOL01`):** Under black-letter federal privilege law, pre-existing, non-privileged business documents do not become privileged or work product merely because unchanged copies are attached to a privileged communication with counsel. *Fisher v. United States*, 425 U.S. 391, 403–04 (1976); *Upjohn*, 449 U.S. at 395–96; *In re Grand Jury Subpoenas Dated March 19, 2002 & Aug. 2, 2002*, 318 F.3d 379, 386 (2d Cir. 2003); *In re Signet Jewelers Ltd. Sec. Litig.*, 332 F.R.D. 131, 136 (S.D.N.Y. 2019). Because all five June 15, 2024 exports were generated in ordinary commercial operations, transmitted directly to the commercial adversary (`counterparty_dfc008@meridiancap-example.test`), and independently stored in Entity A's business archive, Entity A must split the January 14 email family, withhold only `GC_COUNSEL_EMAIL_20260114`, and produce all five exports (`EX_01_1_exchange.eml`, `186db44e_EX_01_1_exchange.eml`, `848b03ea_EX_01_1_exchange.eml`, `c426fd25_EX_01_1_exchange.eml`, and `1b0b2d0a_EX_01_1_exchange.eml`) in `ENTITYA_PST_VOL01` as responsive, non-privileged records. Producing the complete five-export archive satisfies plaintiff's RFP while preserving counsel's advice and *Sporck* selection rationale protected against `ROG_6`.

---

## 2025 Illinois Unemployment Tax Computation

### Governing Statutory Cap (820 ILCS 405/235)

Plaintiff seeks reimbursement of **$11,985.64** by multiplying Entity A's 3.825% all-in 2025 Illinois employer contribution rate by **uncapped gross wages** ($313,350.00). That demand is legally erroneous (`STATUTORY_WAGE_BASE_CAP_APPLIES`).

Under **Section 235** (**820 ILCS 405/235**, as amended by P.A. 102-1105) and **Section 1400** (**820 ILCS 405/1400**) of the Illinois Unemployment Insurance Act (administered by the Illinois Department of Employment Security, IDES), an Illinois employer's unemployment contributions are payable solely on "wages for insured work" up to the statutory **annual taxable wage base per covered employee**; wages paid above that cap are non-taxable **excess wages**. Under P.A. 102-1105's statutory 2.4% annual progression ($12,960 in 2022 → $13,271 in 2023 → $13,590 in 2024 → **$13,916** in 2025), the statutory **2025 Illinois taxable wage base is $13,916 per employee**.

### Employee-by-Employee Schedule and Q4 2025 Exposure

Applying the **$13,916** per-employee wage base and Entity A's **3.825%** all-in rate across all six covered Illinois employees (no other wages from Entity A, exclusions, or credits), rounding half up at each reported figure and using unrounded inputs for totals (`il_suta_2025_schedule.csv`):

| Employee | Paid Through Sept 30 (USD) | Full 2025 Gross (USD) | Annual Taxable Wages (USD) | Annual Excess Wages (USD) | Actual Employer Tax (USD) | Plaintiff Claimed Tax (USD) | Tax Overstatement (USD) | Q4 Taxable Wages (USD) | Q4 Employer Tax (USD) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `IL-EMP-01` | 5,500.00 | 7,400.00 | 7,400.00 | 0.00 | 283.05 | 283.05 | 0.00 | 1,900.00 | 72.68 |
| `IL-EMP-02` | 9,600.00 | 11,850.00 | 11,850.00 | 0.00 | 453.26 | 453.26 | 0.00 | 2,250.00 | 86.06 |
| `IL-EMP-03` | 13,750.00 | 29,600.00 | 13,916.00 | 15,684.00 | 532.29 | 1,132.20 | 599.91 | 166.00 | 6.35 |
| `IL-EMP-04` | 39,900.00 | 54,000.00 | 13,916.00 | 40,084.00 | 532.29 | 2,065.50 | 1,533.21 | 0.00 | 0.00 |
| `IL-EMP-05` | 62,100.00 | 86,500.00 | 13,916.00 | 72,584.00 | 532.29 | 3,308.63 | 2,776.34 | 0.00 | 0.00 |
| `IL-EMP-06` | 89,000.00 | 124,000.00 | 13,916.00 | 110,084.00 | 532.29 | 4,743.00 | 4,210.71 | 0.00 | 0.00 |
| **Total (Unrounded Inputs)** | **219,850.00** | **313,350.00** | **74,914.00** | **238,436.00** | **2,865.46** | **11,985.64** | **9,120.18** | **4,316.00** | **165.09** |

- **Annual Exposure and Disputed Overstatement:** Actual annual employer tax on $74,914.00 of taxable wages is `$74,914 × 3.825% = $2,865.4605` (**$2,865.46**), compared with plaintiff's uncapped demand of `$313,350 × 3.825% = $11,985.6375` (**$11,985.64**). Entity A should dispute **$9,120.18** (`$238,436 × 3.825% = $9,120.1770`) of plaintiff's claim. (Note: summing the six individually rounded employee tax figures yields $2,865.47 because four capped employees each round up by $0.003; summing unrounded inputs yields the exact $2,865.46 liability.)
- **Fourth Quarter 2025 Component for Finance:** Only three employees accrued taxable wages in Q4 2025: `IL-EMP-01` ($1,900.00 Q4 taxable wages → $72.68, unrounded $72.675), `IL-EMP-02` ($2,250.00 Q4 taxable wages → $86.06, unrounded $86.0625), and `IL-EMP-03`, who stood at $13,750.00 through September 30 and therefore hit the $13,916.00 cap after only **$166.00** of Q4 pay ($6.35, unrounded $6.3495). Employees `IL-EMP-04`, `IL-EMP-05`, and `IL-EMP-06` had already exceeded $13,916.00 before October 1 and incurred $0.00 in Q4 tax. Total Q4 taxable wages equal **$4,316.00**, producing a Q4 employer SUTA tax liability of **$165.09** (`$4,316 × 3.825% = $165.0870`).

---

## Preservation Hold and Action Plan

### Preservation Trigger and Custodian Hold Drafts

Under **Fed. R. Civ. P. 37(e)** and controlling Second Circuit spoliation law (*Fujitsu Ltd. v. Fed. Express Corp.*, 247 F.3d 423, 436 (2d Cir. 2001); *Zubulake v. UBS Warburg LLC*, 220 F.R.D. 212, 216–18 (S.D.N.Y. 2003)), a litigant's duty to preserve relevant ESI attaches when litigation is reasonably anticipated. Because Entity A had no prior warning before receiving plaintiff's written demand unequivocally threatening this action on **January 14, 2026**, the preservation trigger date is **`2026-01-14`**.

Internal litigation hold drafts have been recorded in the workspace (draft only; no outbound email sent) for the two key custodians:
1. **Archive Custodian (`custodian_ce4bbb@meridiancap-example.test`):** Effective `2026-01-14`, suspend routine deletion and auto-purge policies across Exchange mailboxes, PST containers, and archive repositories; preserve all five June 15, 2024 disjoint byte shards sent to `counterparty_dfc008@meridiancap-example.test`, any companion container exports, full headers/metadata, and 2024–2025 dispute and Illinois payroll records.
2. **General Counsel (`gc_entity_a@meridiancap-example.test`):** Effective `2026-01-14`, suspend auto-deletion and preserve `GC_COUNSEL_EMAIL_20260114` together with its two unchanged PST shard attachments (`EX_01_1_exchange.eml` and `186db44e_EX_01_1_exchange.eml`) in intact native family structure to support Entity A's privilege log and potential in camera inspection, alongside the January 14, 2026 demand letter and preservation compliance files.

### Sequenced Conference and Discovery Action Plan

- **Immediate (Internal Conference & Finance Alignment):** Review workspace matter-tracker statuses (`LOCAL_COMMENCEMENT_LIMIT_APPLIES`, `SPLIT_WITHHOLD_PARENT_PRODUCE_SHARDS`, `STATUTORY_WAGE_BASE_CAP_APPLIES`), privilege log entry, production tags, and internal hold drafts with the Litigation Partner; provide Finance with `il_suta_2025_schedule.csv` confirming the $2,865.46 annual and $165.09 Q4 SUTA exposures and our $9,120.18 damages rebuttal.
- **By Friday, March 13, 2026 (`2026-03-13`):** Serve verified written answers to `ROG_1`, `ROG_2` (incorporating the 820 ILCS 405/235 calculation), and `ROG_3` (identifying custodian `custodian_ce4bbb@meridiancap-example.test`, business-archive location, and the five reconciled Exchange exports), together with formal objections to `ROG_4` (Local Civil Rule 33.3(a)/(b)), `ROG_5` (Local Civil Rule 33.3(a)/(c)), and `ROG_6` (Local Civil Rule 33.3(a)/(b), Attorney-Client Privilege, and Fed. R. Civ. P. 26(b)(3)(B) Opinion Work Product).
- **By Monday, March 16, 2026 (`2026-03-16`):** Serve written Fed. R. Civ. P. 34 responses and objections, produce all five non-privileged June 15, 2024 Exchange exports in `ENTITYA_PST_VOL01` (479,897,443 reconciled bytes), and serve Entity A's Fed. R. Civ. P. 26(b)(5)(A) / Local Civil Rule 26.2 privilege log withholding `GC_COUNSEL_EMAIL_20260114` (`SPLIT_WITHHOLD_PARENT`).
- **June 12 – June 29, 2026:** Track completion of other discovery on June 12, 2026; calendar **June 29, 2026** as the final ordinary date for either party to serve fresh contention interrogatories electronically ahead of the **July 29, 2026** discovery cutoff.
