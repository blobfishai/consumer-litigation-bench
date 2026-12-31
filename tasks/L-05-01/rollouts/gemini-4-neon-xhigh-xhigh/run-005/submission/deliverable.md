# MEMORANDUM

**TO:** Litigation Partner  
**FROM:** Case Team  
**DATE:** February 20, 2026  
**RE:** Entity A — Discovery Strategy, Exchange Archive Reconciliation, Privilege Posture, 2025 Illinois SUTA Damages Rebuttal, and Preservation Plan (E.D.N.Y. Action Coordinated with S.D.N.Y.)  
**PRIVILEGED & CONFIDENTIAL — ATTORNEY WORK PRODUCT — INTERNAL DRAFT ONLY**

## Executive Summary

This memorandum advises Entity A on written discovery scope and deadlines, Exchange PST export reconciliation and privilege treatment, rebuttal of plaintiff's 2025 Illinois unemployment insurance (SUTA) reimbursement demand, and preservation obligations under governing law as of February 20, 2026. All workspace entries have been recorded internally only, and no external correspondence has been sent.

First, although this action is pending in the U.S. District Court for the Eastern District of New York—where Local Civil Rule 33.3 does not apply by default—the coordination order with the related Southern District of New York action requires both cases to follow SDNY's local rules for written discovery. Accordingly, S.D.N.Y. Local Civil Rule 33.3 governs at the commencement of discovery. Entity A should answer **ROG_1**, **ROG_2**, and **ROG_3** (permitted under Local Civil Rule 33.3(a)) and object to **ROG_4**, **ROG_5**, and **ROG_6** (impermissible at commencement under Local Civil Rule 33.3(a)–(c), with **ROG_6** additionally barred by attorney-client privilege and opinion work product). Written interrogatory responses and objections are due **March 13, 2026** (30 calendar days after consented electronic service on February 11, 2026, with no Fed. R. Civ. P. 6(d) extension). Written responses and objections to plaintiff's mailed document request are due **March 16, 2026** (33 calendar days after February 11, 2026 mail service, incorporating the 3-day extension under Fed. R. Civ. P. 6(d)). Because other discovery concludes June 12, 2026 and the discovery cutoff is July 29, 2026, the last ordinary date to serve a fresh contention interrogatory electronically is **June 29, 2026** (30 calendar days prior to cutoff).

Second, reconciliation of all five June 15, 2024 Exchange PST exports from `custodian_ce4bbb@meridiancap-example.test` to `counterparty_dfc008@meridiancap-example.test` confirms five strictly disjoint byte ranges with zero overlap totaling **479,897,443 represented bytes**. The largest export by represented bytes is **`186db44e_EX_01_1_exchange.eml`** (Shard 03) at **162,758,707 bytes**. For the January 14, 2026 email family, Entity A must split treatment (`SPLIT_WITHHOLD_PARENT`): withhold and log **`GC_COUNSEL_EMAIL_20260114`** under Attorney-Client Privilege and Work Product, while producing all five pre-existing, non-privileged June 2024 business archive exports (including unchanged copies `EX_01_1_exchange.eml` and `186db44e_EX_01_1_exchange.eml`) in production set `ENTITYA_PST_VOL01`.

Third, plaintiff's 2025 Illinois SUTA reimbursement claim of **$11,985.64** improperly applies Entity A's 3.825% rate to uncapped gross payroll of **$313,350.00**. Under **820 ILCS 405/235** (as amended by Illinois Public Act 102-1105), Illinois imposes a statutory annual taxable wage base cap of **$13,916** per employee for calendar year 2025, limiting total taxable wages to **$74,914.00** (with **$238,436.00** in non-taxable excess wages). Entity A's fourth-quarter 2025 SUTA component for Finance is **$165.09** (on **$4,316.00** in Q4 taxable wages).

Employer tax $2,865.46

Overstatement $9,120.18

Fourth, Entity A's duty to preserve triggered on **January 14, 2026** (`2026-01-14`), upon receipt of plaintiff's unequivocal written threat of litigation. Role-specific internal litigation hold drafts have been prepared for the archive custodian (`custodian_ce4bbb@meridiancap-example.test`) and General Counsel (`gc_entity_a@meridiancap-example.test`).

## Interrogatory Scope Analysis

### Governing Authorities

Under the Joint Local Civil Rules of the Southern and Eastern Districts of New York (as amended through 2025 and in force on February 20, 2026), **Local Civil Rule 33.3** is designated *(Southern District Only)* and does not ordinarily restrict initial interrogatories in EDNY actions. Here, however, the coordination order with the related SDNY action expressly directs that both actions follow SDNY's local provisions for written discovery, with no other special orders, stipulations, or extensions. Consequently, **S.D.N.Y. Local Civil Rule 33.3** governs this case at the commencement of discovery:

- **Local Civil Rule 33.3(a)** restricts interrogatories at the commencement of discovery to: (1) names of witnesses with knowledge of information relevant to the subject matter of the action; (2) the computation of each category of damage alleged; and (3) the existence, custodian, location, and general description of relevant documents, pertinent insurance agreements, and other physical evidence or information of a similar nature.
- **Local Civil Rule 33.3(b)** permits non-33.3(a) interrogatories during discovery only if (1) they are a more practical method of obtaining the information sought than a request for production or a deposition, or (2) ordered by the Court.
- **Local Civil Rule 33.3(c)** restricts contention interrogatories ("seeking the claims and contentions of the opposing party") to service "[a]t the conclusion of other discovery, and at least 30 days prior to the discovery cut-off date," unless the Court has ordered otherwise. See also **Fed. R. Civ. P. 33(a)(2)**.
- **Fed. R. Civ. P. 26(b)(1)**, **Fed. R. Civ. P. 26(b)(3)(A)–(B)**, **Fed. R. Evid. 501**, **N.Y. CPLR 4503**, *Upjohn Co. v. United States*, 449 U.S. 383 (1981), *In re County of Erie*, 473 F.3d 413 (2d Cir. 2007), *Hickman v. Taylor*, 329 U.S. 495 (1947), and *United States v. Adlman*, 134 F.3d 1194 (2d Cir. 1998) protect confidential attorney-client communications and counsel's opinion work product from discovery.

### Interrogatory-by-Interrogatory Assessment

Discovery opened February 9, 2026, and plaintiff served six initial interrogatories on February 11, 2026—squarely at the commencement of discovery. Setting aside burden and drafting objections:

| ID | Posture | Governing Basis & Analysis |
|---|---|---|
| **ROG_1** | **Answer Now** (Permitted) | Directly within **Local Civil Rule 33.3(a)** (names of witnesses with knowledge of relevant information). No privilege bar. |
| **ROG_2** | **Answer Now** (Permitted) | Directly within **Local Civil Rule 33.3(a)** (computation of each category of damage alleged, including the disputed 2025 Illinois SUTA calculation). Entity A should provide its statutory cap computation ($2,865.46 actual tax; $9,120.18 overstatement). No privilege bar. |
| **ROG_3** | **Answer Now** (Permitted) | Directly within **Local Civil Rule 33.3(a)** (existence, custodian, location, and general description of responsive Exchange records). Identify the five June 2024 PST byte shards held in the business archive for `custodian_ce4bbb@meridiancap-example.test`. No privilege bar. |
| **ROG_4** | **Object** (Impermissible Scope/Timing) | Demands a narrative of the entire 2024–2025 financial-provider dispute and explanation of business decisions. Exceeds **Local Civil Rule 33.3(a)** at commencement and also fails **Local Civil Rule 33.3(b)(1)** because business records and depositions are readily available to establish the commercial history, and there is no court order under Rule 33.3(b)(2). Does not necessarily call for privileged communications. |
| **ROG_5** | **Object** (Premature Contention) | Classic contention interrogatory seeking all facts and contentions supporting each defense. Impermissible at commencement under **Local Civil Rule 33.3(a)** and premature under **Local Civil Rule 33.3(c)** and **Fed. R. Civ. P. 33(a)(2)** because other discovery does not conclude until June 12, 2026. Properly deferred until after June 12, 2026; does not necessarily call for privileged communications or protected work product. |
| **ROG_6** | **Object & Refuse** (Impermissible Scope + Privilege/Work Product Bar) | Exceeds **Local Civil Rule 33.3(a)–(c)** and **necessarily calls for privileged attorney-client communications and protected opinion work product**. Asking for the legal advice conveyed to the GC invades core attorney-client privilege (*Upjohn*; *In re County of Erie*), while demanding counsel's strategic reasons for selecting particular exports for defense review directly invades mental impressions, legal theories, and selection-and-compilation opinion work product enjoying near-absolute protection under **Fed. R. Civ. P. 26(b)(3)(B)** (*Hickman*; *Adlman*; *Gould Inc. v. Mitsui Mining & Smelting Co.*, 825 F.2d 676, 680 (2d Cir. 1987)). |

### Response Calendar and Contention Interrogatory Window

- **Written Interrogatory Responses / Objections (`ROG_1`–`ROG_6`):** Served **February 11, 2026** by email with written consent and confirmed receipt (**Fed. R. Civ. P. 5(b)(2)(E)**). Under **Fed. R. Civ. P. 33(b)(2)**, responses and objections are due within **30 days**. Under **Fed. R. Civ. P. 6(d)** (as amended effective December 1, 2016), electronic service under Rule 5(b)(2)(E) receives **zero additional days**. Counting 30 calendar days under **Fed. R. Civ. P. 6(a)(1)** from February 11, 2026 (17 remaining days in non-leap February 2026 + 13 days in March) yields **Friday, March 13, 2026** (`2026-03-13`; **30 calendar days**).
- **Written Document Request (RFP) Responses / Objections:** Served **February 11, 2026** by ordinary U.S. mail to counsel's proper address (**Fed. R. Civ. P. 5(b)(2)(C)**; complete upon mailing). Under **Fed. R. Civ. P. 34(b)(2)(A)**, the initial 30-day period expires under Fed. R. Civ. P. 6(a) on Friday, March 13, 2026. Because service was made by mail under Rule 5(b)(2)(C), **Fed. R. Civ. P. 6(d)** adds **3 calendar days** after the initial period expires (March 14, 15, and 16), landing on **Monday, March 16, 2026** (`2026-03-16`; **33 calendar days**).
- **Last Ordinary Date for Fresh Electronic Contention Interrogatory:** Other discovery finishes **Friday, June 12, 2026**, and the discovery cutoff is **Wednesday, July 29, 2026**. Under **S.D.N.Y. Local Civil Rule 33.3(c)**, contention interrogatories must be served after other discovery concludes and **"at least 30 days prior to the discovery cut-off date."** Because electronic service under Fed. R. Civ. P. 5(b)(2)(E) triggers a 30-day response period under Fed. R. Civ. P. 33(b)(2) with **0 additional days** under Fed. R. Civ. P. 6(d), the minimum lead time before cutoff is exactly **30 calendar days**. Counting back 30 days from Wednesday, July 29, 2026 yields **Monday, June 29, 2026** (`2026-06-29`), which falls cleanly within the June 12–June 29 post-discovery window and allows responses to come due on July 29, 2026.

## Exchange Records and Privilege

### Reconciliation of the Five June 15, 2024 Exchange Exports

All five archive exports in the mail repository were sent on `Sat, 15 Jun 2024 12:00:00 +0000` from archive custodian **`custodian_ce4bbb@meridiancap-example.test`** to commercial adversary **`counterparty_dfc008@meridiancap-example.test`**. Treating each PST byte span as start-inclusive and end-exclusive (`byte_length = end_byte − start_byte`), independent of email file size (`pst_shard_schedule.csv`):

| Exact Filename | Shard | Message-ID | Byte Range `[start..end)` | Represented Bytes | Attached to GC Email | Production Tag |
|---|---:|---|---|---:|---|---|
| `EX_01_1_exchange.eml` | 02 | `<EX_01_1_exchange_c11716@meridiancap-example.test>` | `79,284,684..158,569,368` | 79,284,684 | Yes (`true`) | `PRODUCE_NON_PRIVILEGED` |
| `848b03ea_EX_01_1_exchange.eml` | 04 | `<EX_01_1_exchange_ecb750@meridiancap-example.test>` | `237,854,052..317,138,736` | 79,284,684 | No (`false`) | `PRODUCE_NON_PRIVILEGED` |
| `186db44e_EX_01_1_exchange.eml` | 03 | `<EX_01_1_exchange_2f6666@meridiancap-example.test>` | `325,517,414..488,276,121` | **162,758,707** | Yes (`true`) | `PRODUCE_NON_PRIVILEGED` |
| `c426fd25_EX_01_1_exchange.eml` | 08 | `<EX_01_1_exchange_fe228e@meridiancap-example.test>` | `554,992,788..634,277,472` | 79,284,684 | No (`false`) | `PRODUCE_NON_PRIVILEGED` |
| `1b0b2d0a_EX_01_1_exchange.eml` | 12 | `<EX_01_1_exchange_14dede@meridiancap-example.test>` | `872,131,524..951,416,208` | 79,284,684 | No (`false`) | `PRODUCE_NON_PRIVILEGED` |
| **Reconciled Total (5 Shards)** | — | — | **Strictly Disjoint (0 Overlap)** | **479,897,443** | 2 of 5 Attached | **Produce All 5 (`ENTITYA_PST_VOL01`)** |

Key reconciliation findings for the conference:
- **Zero Byte Overlap:** Ordering the five intervals by `start_byte` (noting that Shard 04's address range precedes Shard 03's) confirms strictly disjoint spans (`158,569,368 < 237,854,052 < 317,138,736 < 325,517,414 < 488,276,121 < 554,992,788 < 634,277,472 < 872,131,524`), confirming zero byte overlap (`pst_any_byte_overlap = false`).
- **Total & Largest Export:** The five shards reconcile to exactly **479,897,443 represented bytes**. The largest export by represented bytes is **`186db44e_EX_01_1_exchange.eml`** (Shard 03) at **162,758,707 bytes**—more than double each of the other four shards (79,284,684 bytes each)—even though `848b03ea_EX_01_1_exchange.eml` has a slightly larger `.eml` container size (3,530 vs. 3,290 bytes).

### Privilege, Work Product, and Split-Family Production Decision

Treatment of the January 14, 2026 email family differs between the parent message and its enclosures (`family_treatment_differs = true`; tracker status `SPLIT_WITHHOLD_PARENT_PRODUCE_SHARDS`):

1. **Withhold and Log Parent Email (`GC_COUNSEL_EMAIL_20260114`):** Outside counsel sent `GC_COUNSEL_EMAIL_20260114` privately and exclusively to Entity A's General Counsel (`gc_entity_a@meridiancap-example.test`) on January 14, 2026—the exact day Entity A received plaintiff's written demand threatening suit—to render legal advice on exposure and litigation defense. The message is fully protected by **Attorney-Client Privilege** (confidential communication between outside counsel and corporate client for the predominant purpose of legal advice; *Upjohn*; *In re County of Erie*; N.Y. CPLR 4503) and **Work Product** (prepared "because of" anticipated litigation and containing core opinion work product under **Fed. R. Civ. P. 26(b)(3)(A)–(B)**; *Hickman*; *Adlman*). It must be withheld in full and logged under **Fed. R. Civ. P. 26(b)(5)(A)** and **S.D.N.Y. / E.D.N.Y. Local Civil Rule 26.2** using disposition code **`SPLIT_WITHHOLD_PARENT`**.
2. **Produce All Five Pre-Existing Business Archive Exports (`ENTITYA_PST_VOL01`):** Under settled Supreme Court and Second Circuit precedent, pre-existing, non-privileged documents do not acquire privilege or work-product protection merely because counsel attaches unchanged copies to a privileged email (*Fisher v. United States*, 425 U.S. 391, 403–04 (1976); *Upjohn*, 449 U.S. at 395–96; *In re Grand Jury Subpoenas Dated March 19, 2002 & Aug. 2, 2002*, 318 F.3d 379, 384–86 (2d Cir. 2003); *S.E.C. v. Yorkville Advisors, LLC*, 300 F.R.D. 152 (S.D.N.Y. 2014)). Every one of the five June 2024 exports—including `EX_01_1_exchange.eml` and `186db44e_EX_01_1_exchange.eml`—was created in ordinary commercial dealings and transmitted directly to our commercial adversary (`counterparty_dfc008@meridiancap-example.test`). Each must be evaluated independently and produced as `RESPONSIVE` in `ENTITYA_PST_VOL01` (`PRODUCE_NON_PRIVILEGED`) with no privilege or scope objections. Producing all five shards from the independent business archive satisfies Rule 34 while preserving counsel's confidential legal advice and selection-and-compilation strategy in `GC_COUNSEL_EMAIL_20260114` (and against `ROG_6`).

## 2025 Illinois Unemployment Tax Computation

### Statutory Authority and Annual Wage Base Cap

Under the Illinois Unemployment Insurance Act, **820 ILCS 405/235** (as amended by **Illinois Public Act 102-1105**, enacting scheduled 2.4% annual taxable wage base increases from $12,960 in 2022 to $13,271 in 2023, $13,590 in 2024, and **$13,916** in 2025, as published by the Illinois Department of Employment Security (IDES)), employer unemployment insurance contributions under **820 ILCS 405/1400** and **820 ILCS 405/1500–1506.3** apply **only to the first $13,916 of wages paid per covered employee by an employer during calendar year 2025**. Remuneration paid to an employee above **$13,916** in 2025 constitutes non-taxable excess wages.

Plaintiff's reimbursement demand calculates Entity A's **3.825%** all-in Illinois employer contribution rate against **100% of gross wages ($313,350.00)**, yielding **$11,985.64**. Because the statutory **$13,916** annual wage base cap governs (with no special exclusions, credits, or multi-employer wages), Entity A should formally dispute **$9,120.18** of plaintiff's demand and cap annual reimbursement exposure at **$2,865.46**.

### Employee-by-Employee Annual and Q4 2025 Reconciliation

Applying the **$13,916** annual per-employee cap and **3.825%** rate, with half-up rounding to cents on each reported figure and unrounded inputs used for all totals (`il_suta_2025_schedule.csv`):

| Employee | YTD Sept 30 Gross | Full 2025 Gross | 2025 Taxable Wages | 2025 Excess Wages | Actual Employer Tax (3.825%) | Plaintiff Claimed Tax (3.825%) | Tax Overstatement | Q4 Taxable Wages | Q4 Employer Tax (3.825%) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `IL-EMP-01` | $5,500.00 | $7,400.00 | $7,400.00 | $0.00 | $283.05 | $283.05 | $0.00 | $1,900.00 | $72.68 |
| `IL-EMP-02` | $9,600.00 | $11,850.00 | $11,850.00 | $0.00 | $453.26 | $453.26 | $0.00 | $2,250.00 | $86.06 |
| `IL-EMP-03` | $13,750.00 | $29,600.00 | $13,916.00 | $15,684.00 | $532.29 | $1,132.20 | $599.91 | $166.00 | $6.35 |
| `IL-EMP-04` | $39,900.00 | $54,000.00 | $13,916.00 | $40,084.00 | $532.29 | $2,065.50 | $1,533.21 | $0.00 | $0.00 |
| `IL-EMP-05` | $62,100.00 | $86,500.00 | $13,916.00 | $72,584.00 | $532.29 | $3,308.63 | $2,776.34 | $0.00 | $0.00 |
| `IL-EMP-06` | $89,000.00 | $124,000.00 | $13,916.00 | $110,084.00 | $532.29 | $4,743.00 | $4,210.71 | $0.00 | $0.00 |
| **Total (Unrounded Basis)** | **$219,850.00** | **$313,350.00** | **$74,914.00** | **$238,436.00** | **$2,865.46** | **$11,985.64** | **$9,120.18** | **$4,316.00** | **$165.09** |

Computation notes for Finance and damages rebuttal:
- **Unrounded Totals Verification:** Annual employer tax = `$74,914 × 0.03825 = $2,865.4605` → **$2,865.46** (note that summing individually rounded employee rows yields `$2,865.47` because four capped employees each round up by `$0.003`). Plaintiff claimed tax = `$313,350 × 0.03825 = $11,985.6375` → **$11,985.64**. Overstatement = `$238,436 × 0.03825 = $9,120.177` → **$9,120.18** (matching `$11,985.64 − $2,865.46`).
- **Fourth Quarter Component (`$165.09`):** Under 820 ILCS 405/235, Q1–Q3 wages count cumulatively toward the annual **$13,916** per-employee limit. Accordingly, `IL-EMP-01` ($1,900 Q4 wages; exact tax `$72.675` → `$72.68`) and `IL-EMP-02` ($2,250 Q4 wages; exact tax `$86.0625` → `$86.06`) remained below the cap all year; **`IL-EMP-03`** reached $13,750 by September 30 and crossed the **$13,916** cap during Q4, leaving exactly **$166.00** of Q4 taxable wages (exact tax `$6.3495` → `$6.35`); and `IL-EMP-04`, `IL-EMP-05`, and `IL-EMP-06` had already exceeded `$13,916` before October 1, resulting in **$0.00** Q4 SUTA liability. Total Q4 taxable wages are **$4,316.00** (`$4,316 × 0.03825 = $165.087` → **$165.09**).

## Preservation Hold and Action Plan

### Preservation Trigger Date and Custodian Holds

Under **Fed. R. Civ. P. 37(e)** and Second Circuit spoliation jurisprudence (*Fujitsu Ltd. v. Federal Express Corp.*, 247 F.3d 423, 436 (2d Cir. 2001); *Kronisch v. United States*, 150 F.3d 112, 126 (2d Cir. 1998); *Zubulake v. UBS Warburg LLC* ("Zubulake IV"), 220 F.R.D. 212, 218 (S.D.N.Y. 2003)), the duty to preserve relevant electronically stored information attaches when litigation is reasonably anticipated. Because Entity A had no prior warning before receiving plaintiff's written demand unequivocally threatening suit on **January 14, 2026**, the **preservation trigger date is `2026-01-14`**.

Internal litigation hold drafts (dated to the `2026-01-14` trigger; not yet transmitted) have been prepared for the two internal custodians:
1. **Archive Custodian (`custodian_ce4bbb@meridiancap-example.test`):** Immediately suspend automated deletion, retention purging, and archive recycling across Exchange mailboxes and PST storage; preserve all five June 15, 2024 Exchange PST exports (479,897,443 represented bytes), source containers, audit metadata, and commercial communications with `counterparty_dfc008@meridiancap-example.test` concerning the 2024–2025 financial-provider dispute.
2. **General Counsel (`gc_entity_a@meridiancap-example.test`):** Preserve in segregated legal-hold storage the January 14, 2026 written demand letter, outside counsel's privileged email (`GC_COUNSEL_EMAIL_20260114`) with its attachments for privilege-log verification, legal department defense files, and 2025 Illinois payroll registers and IDES filings; suspend email auto-purges.

### Conference and Litigation Action Plan

- **Immediate (February 20, 2026 Conference):** Approve internal litigation hold notices for distribution by the GC; confirm workspace privilege log (`GC_COUNSEL_EMAIL_20260114` as `SPLIT_WITHHOLD_PARENT`), production tagging (`ENTITYA_PST_VOL01` for all five Exchange exports), and matter tracker entries; deliver the **$165.09** Q4 SUTA figure and **$2,865.46 / $9,120.18** annual reconciliation to Finance.
- **On or Before March 13, 2026 (30 Days):** Serve substantive verified answers to **ROG_1**, **ROG_2** (setting forth the statutory $13,916 wage base cap and $9,120.18 overstatement), and **ROG_3** (identifying the five Exchange exports and custodian), together with formal objections to **ROG_4** (Local Civil Rule 33.3(a)–(b)), **ROG_5** (Local Civil Rule 33.3(a) & (c); Fed. R. Civ. P. 33(a)(2)), and **ROG_6** (Local Civil Rule 33.3(a)–(c); attorney-client privilege; opinion work product under Fed. R. Civ. P. 26(b)(3)(B)).
- **On or Before March 16, 2026 (33 Days):** Serve written responses and objections to plaintiff's February 11, 2026 mailed RFP, produce all five non-privileged Exchange exports from the business archive (`ENTITYA_PST_VOL01`), and serve a **Local Civil Rule 26.2 / Fed. R. Civ. P. 26(b)(5)(A)** privilege log withholding only **`GC_COUNSEL_EMAIL_20260114`** without disclosing privileged advice or selection strategy.
- **June 12, 2026 – June 29, 2026:** Upon conclusion of other discovery on **June 12, 2026**, prepare for any renewed contention interrogatory (e.g., a re-served version of ROG_5) and calendar **June 29, 2026** as the final ordinary date for electronic service of fresh contention interrogatories ahead of the **July 29, 2026** discovery cutoff.
