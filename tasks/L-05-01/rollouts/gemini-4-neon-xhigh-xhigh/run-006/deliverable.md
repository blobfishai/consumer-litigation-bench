# MEMORANDUM

**TO:** Litigation Partner
**FROM:** Case Team
**DATE:** February 20, 2026
**RE:** Entity A — Discovery Scope, Exchange Production & Privilege Split, 2025 Illinois SUTA Damages Rebuttal, and Preservation Plan (E.D.N.Y. Commercial and Payroll Reimbursement Action)
**PRIVILEGED & CONFIDENTIAL — ATTORNEY WORK PRODUCT — INTERNAL DRAFT ONLY**

## Executive Summary

We have completed our review of plaintiff's initial discovery requests served February 11, 2026, reconciled all five Exchange PST disjoint byte-shard exports in the business archive, analyzed privilege and family-splitting rules governing outside counsel's January 14, 2026 email to the General Counsel, computed Entity A's statutory 2025 Illinois unemployment contribution (SUTA) liability, and drafted internal litigation holds. All work has been kept strictly internal and no mail has been sent.

Employer tax $2,865.46

Overstatement $9,120.18

Key conclusions for the upcoming conference:

1. **Interrogatory Posture & Calendar:** Although Local Civil Rule 33.3 applies by default only in the Southern District of New York, the coordination order makes S.D.N.Y.'s local written-discovery provisions govern this E.D.N.Y. action. Accordingly, Local Civil Rule 33.3(a)'s commencement subject-matter restriction applies. Entity A should answer **ROG_1, ROG_2, and ROG_3**, and object to **ROG_4, ROG_5, and ROG_6**—with **ROG_6** additionally barred in full by the attorney-client privilege and opinion work-product doctrine. Written interrogatory responses and objections are due **March 13, 2026** (30 calendar days after February 11 electronic service; no three-day mail extension under Fed. R. Civ. P. 6(d)). Written document-request responses and objections are due **March 16, 2026** (33 calendar days after February 11 U.S. mail service under Fed. R. Civ. P. 34(b)(2)(A) and 6(d)). The last ordinary date to serve a fresh contention interrogatory electronically before the July 29, 2026 discovery cutoff is **June 29, 2026** (30 calendar days minimum lead time under Local Civil Rule 33.3(c) and Fed. R. Civ. P. 33(b)(2), following the June 12, 2026 close of other discovery).
2. **Exchange Records & Privilege Split:** The five June 15, 2024 Exchange exports from `custodian_ce4bbb@meridiancap-example.test` to `counterparty_dfc008@meridiancap-example.test` represent **479,897,443** reconciled bytes across strictly disjoint intervals with **no byte overlap**. The largest export by represented byte span is **`186db44e_EX_01_1_exchange.eml`** (Shard 03, **162,758,707** bytes). Entity A must split the January 14, 2026 family: **withhold and log** outside counsel's parent email (`GC_COUNSEL_EMAIL_20260114`) under both Attorney-Client Privilege and Work Product (`SPLIT_WITHHOLD_PARENT`), while **producing all five non-privileged archive exports** in production group `ENTITYA_PST_VOL01` (including the two unchanged business records attached to the January email).
3. **2025 Illinois SUTA Damages Rebuttal:** Under 820 ILCS 405/235 (as amended by P.A. 102-1105), Illinois employer unemployment contributions for calendar year 2025 apply only up to the statutory per-employee annual wage base cap of **$13,916**, not uncapped gross wages. Across the six covered Illinois employees ($313,350.00 gross pay; $74,914.00 taxable wages; $238,436.00 excess wages) at Entity A's 3.825% all-in rate, true annual employer SUTA tax is **$2,865.46** (exact $2,865.4605), compared to plaintiff's uncapped demand of **$11,985.64** (exact $11,985.6375)—an overstatement of **$9,120.18** (exact $9,120.177) to dispute. For Finance, the Q4 2025 employer SUTA tax component is **$165.09** (exact $165.087 on $4,316.00 in Q4 taxable wages).
4. **Preservation Hold:** Entity A's duty to preserve attached on **January 14, 2026**, upon receipt of plaintiff's unequivocal written threat of litigation. Internal hold drafts have been logged for both `custodian_ce4bbb@meridiancap-example.test` and `gc_entity_a@meridiancap-example.test`.

## Interrogatory Scope Analysis

### Governing Authority

Under the Joint Local Civil Rules of the Southern and Eastern Districts of New York, **Local Civil Rule 33.3** is captioned "(Southern District Only)" and ordinarily does not govern standalone E.D.N.Y. actions. Here, however, the coordination order with the related S.D.N.Y. litigation expressly mandates that both actions follow S.D.N.Y.'s local provisions for written discovery, with no other special orders, stipulations, or extensions modifying that regime. Consequently, **Local Civil Rule 33.3(a)–(c)** governs written interrogatories in this case as of February 20, 2026.

- **Local Civil Rule 33.3(a)** restricts interrogatories served at the commencement of discovery (here, February 11, 2026—two days after discovery opened on February 9) to three enumerated categories: (1) names of witnesses with knowledge of relevant information, (2) computation of each category of damage alleged, and (3) the existence, custodian, location, and general description of relevant documents and physical evidence.
- **Local Civil Rule 33.3(b)** permits non-33.3(a) interrogatories during discovery only if (1) they are a more practical method of obtaining the information than a document request or deposition, or (2) the Court orders otherwise. Neither exception applies here: there is no Court order, and business records and depositions are readily available for the 2024–2025 dispute history.
- **Local Civil Rule 33.3(c)** defers contention interrogatories ("seeking the claims and contentions of the opposing party") until "the conclusion of other discovery, and at least 30 days before the discovery cut-off date," unless otherwise ordered.

### Request-by-Request Assessment

| ID | Decision | Analysis & Governing Rule |
|---|---|---|
| **ROG_1** | **Answer Now** (Permitted) | Expressly permitted under Local Civil Rule 33.3(a) (names of witnesses with relevant knowledge); non-privileged. |
| **ROG_2** | **Answer Now** (Permitted) | Expressly permitted under Local Civil Rule 33.3(a) (computation of claimed damage categories, including the disputed 2025 Illinois SUTA calculation); non-privileged. |
| **ROG_3** | **Answer Now** (Permitted) | Expressly permitted under Local Civil Rule 33.3(a) (existence, custodian, location, and general description of responsive Exchange records, including `EX_01_1_exchange.eml` and the four companion exports); non-privileged. |
| **ROG_4** | **Object** (Scope) | Prohibited narrative interrogatory outside Local Civil Rule 33.3(a). Fails Local Civil Rule 33.3(b)(1) because records and depositions are readily available for the 2024–2025 financial-provider business history, and no Court order authorizes it under 33.3(b)(2). Seeks underlying business facts rather than privileged material. |
| **ROG_5** | **Object** (Premature Contention) | Premature contention interrogatory barred at commencement under Local Civil Rule 33.3(a) and deferred until the conclusion of other discovery under Local Civil Rule 33.3(c) (see also Fed. R. Civ. P. 33(a)(2)). While premature now, contention interrogatories seek party facts/contentions and do not necessarily invade privilege or work product. |
| **ROG_6** | **Object** (Scope & Privilege/Work Product) | Impermissible under Local Civil Rule 33.3(a)–(b) and **substantively barred** by **Attorney-Client Privilege** (Fed. R. Evid. 501; *Upjohn Co. v. United States*, 449 U.S. 383 (1981); N.Y. CPLR § 4503(a)) as to legal advice conveyed to the General Counsel, and by **Opinion Work Product** (Fed. R. Civ. P. 26(b)(3)(B); *Hickman v. Taylor*, 329 U.S. 495 (1947); *Sporck v. Peil*, 759 F.2d 312 (3d Cir. 1985); *Gould Inc. v. Mitsui Mining & Smelting Co.*, 825 F.2d 676 (2d Cir. 1987)) as to outside counsel's strategic reasons for selecting specific exports for defense review. |

### Response and Service Calendar

1. **Interrogatory Responses / Objections Due — Friday, March 13, 2026 (30 calendar days):** Plaintiff served the interrogatories on Wednesday, February 11, 2026 by email with written consent and confirmed receipt under Fed. R. Civ. P. 5(b)(2)(E). Under Fed. R. Civ. P. 33(b)(2), responses and objections are due within 30 days. Following the 2016 amendments to Fed. R. Civ. P. 6(d), electronic service under Rule 5(b)(2)(E) does **not** add three days. Excluding February 11 under Fed. R. Civ. P. 6(a)(1)(A) (17 remaining days in non-leap February 2026 plus 13 days in March), Day 30 falls on **Friday, March 13, 2026** (not a weekend or legal holiday).
2. **Document Request (RFP) Written Responses / Objections Due — Monday, March 16, 2026 (33 calendar days):** Plaintiff mailed the RFP on Wednesday, February 11, 2026 via ordinary U.S. mail under Fed. R. Civ. P. 5(b)(2)(C) (service complete upon mailing). Under Fed. R. Civ. P. 34(b)(2)(A), the base 30-day period expires on Friday, March 13, 2026. Because service was by mail under Rule 5(b)(2)(C), **Fed. R. Civ. P. 6(d)** adds **3 calendar days** after the Rule 6(a) expiration date (Saturday March 14, Sunday March 15, Monday March 16), making written RFP responses and objections due **Monday, March 16, 2026** (33 calendar days after service).
3. **Last Ordinary Date to Serve Fresh Contention Interrogatories Electronically — Monday, June 29, 2026 (30 days minimum lead time):** Other discovery concludes Friday, June 12, 2026, and the discovery cutoff is Wednesday, July 29, 2026. Under Local Civil Rule 33.3(c), contention interrogatories may be served at the conclusion of other discovery and **at least 30 days prior to the discovery cut-off date**; correspondingly, Fed. R. Civ. P. 33(b)(2) requires 30 days to answer, with zero additional days under Rule 6(d) for electronic service under Rule 5(b)(2)(E). Counting 30 days backward from July 29, 2026 under Rule 6(a)(5) (29 days in July + 1 day in 30-day June) lands on **Monday, June 29, 2026** (a non-holiday business day after June 12, with responses due on the July 29 cutoff).

## Exchange Records and Privilege

### PST Disjoint Byte-Shard Reconciliation

All five June 15, 2024 Exchange exports in the mail repository were opened and verified. Every message bears `Date: Sat, 15 Jun 2024 12:00:00 +0000`, common sender (archive custodian) `custodian_ce4bbb@meridiancap-example.test`, and common recipient (commercial adversary) `counterparty_dfc008@meridiancap-example.test`. Treating the bracketed PST byte spans as start-inclusive and end-exclusive (`[start, end)`), represented byte length equals `end - start`:

| Filename | Shard | Message-ID | Byte Span `[start..end)` | Represented Bytes | Attached to GC Email | Production Tag |
|---|---:|---|---:|---:|:---:|---|
| `EX_01_1_exchange.eml` | 02 | `<EX_01_1_exchange_c11716@meridiancap-example.test>` | `79,284,684..158,569,368` | 79,284,684 | `true` | `PRODUCE_NON_PRIVILEGED` |
| `186db44e_EX_01_1_exchange.eml` | 03 | `<EX_01_1_exchange_2f6666@meridiancap-example.test>` | `325,517,414..488,276,121` | **162,758,707** | `true` | `PRODUCE_NON_PRIVILEGED` |
| `848b03ea_EX_01_1_exchange.eml` | 04 | `<EX_01_1_exchange_ecb750@meridiancap-example.test>` | `237,854,052..317,138,736` | 79,284,684 | `false` | `PRODUCE_NON_PRIVILEGED` |
| `c426fd25_EX_01_1_exchange.eml` | 08 | `<EX_01_1_exchange_fe228e@meridiancap-example.test>` | `554,992,788..634,277,472` | 79,284,684 | `false` | `PRODUCE_NON_PRIVILEGED` |
| `1b0b2d0a_EX_01_1_exchange.eml` | 12 | `<EX_01_1_exchange_14dede@meridiancap-example.test>` | `872,131,524..951,416,208` | 79,284,684 | `false` | `PRODUCE_NON_PRIVILEGED` |

Sorting the five ranges by start offset (`[79,284,684..158,569,368)`, `[237,854,052..317,138,736)`, `[325,517,414..488,276,121)`, `[554,992,788..634,277,472)`, `[872,131,524..951,416,208)`) confirms that Shard 04 precedes Shard 03 in byte order and every end offset is strictly less than the next start offset—there is **zero byte overlap** (`pst_any_byte_overlap = false`). Total reconciled represented bytes equal **479,897,443**. The largest export by represented bytes is **`186db44e_EX_01_1_exchange.eml`** at **162,758,707** bytes (more than double each of the other four 79,284,684-byte shards, even though its `.eml` wrapper file size of 3,290 bytes is smaller than `848b03ea_EX_01_1_exchange.eml`).

### Family Treatment, Privilege, and Production Decisions

Family treatment **differs** between the January 14, 2026 parent email (`GC_COUNSEL_EMAIL_20260114`) and its two attached exports (`EX_01_1_exchange.eml` and `186db44e_EX_01_1_exchange.eml`), requiring a **split-family production** (`SPLIT_WITHHOLD_PARENT_PRODUCE_SHARDS`):

1. **Withhold and Log `GC_COUNSEL_EMAIL_20260114` (`SPLIT_WITHHOLD_PARENT`):** Outside counsel's January 14, 2026 email was sent privately and exclusively to Entity A's General Counsel (`gc_entity_a@meridiancap-example.test`) to provide legal advice on litigation exposure and defense strategy on the exact day plaintiff served an unequivocal written threat of suit. It is doubly protected by **Attorney-Client Privilege** (Fed. R. Evid. 501 / *Upjohn* / N.Y. CPLR § 4503(a)) and **Work Product** (Fed. R. Civ. P. 26(b)(3)(A)–(B); *United States v. Adlman*, 134 F.3d 1194 (2d Cir. 1998)). It must be withheld in full and logged under Fed. R. Civ. P. 26(b)(5) and Local Civil Rule 26.2 without revealing privileged substance or counsel's mental impressions.
2. **Produce All Five Non-Privileged Shards (`ENTITYA_PST_VOL01`):** Under settled Supreme Court and Second Circuit law, forwarding or attaching a pre-existing, non-privileged business record to a privileged attorney-client email does **not** render the underlying document privileged (*Fisher v. United States*, 425 U.S. 391, 403–04 (1976); *Gould Inc. v. Mitsui Mining & Smelting Co.*, 825 F.2d 676, 679–80 (2d Cir. 1987); *In re Grand Jury Subpoenas Dated March 19, 2002*, 318 F.3d 379, 384–85 (2d Cir. 2003)). All five exports are June 15, 2024 business records originally transmitted to the commercial adversary and independently retained in Entity A's business archive; the two copies enclosed with `GC_COUNSEL_EMAIL_20260114` are unchanged. Producing all five archive exports as standalone responsive business records (`RESPONSIVE`, `ENTITYA_PST_VOL01`, no privilege/work-product objection codes) fully satisfies plaintiff's RFP for the five exports while protecting counsel's selection strategy and legal advice (via withholding `GC_COUNSEL_EMAIL_20260114` and objecting to ROG_6).

## 2025 Illinois Unemployment Tax Computation

### Statutory Wage Base Cap

Under Section 235 of the Illinois Unemployment Insurance Act, **820 ILCS 405/235** (as amended by Public Act 102-1105), taxable "wages" for employer unemployment contributions exclude remuneration paid to an individual by an employer in excess of the statutory annual taxable wage base. For calendar year **2025**, the statutory Illinois SUTA annual per-employee taxable wage base is **$13,916** (increased from $13,271 in 2023 and $13,590 in 2024). Plaintiff's reimbursement demand improperly applies Entity A's 3.825% all-in 2025 contribution rate to **uncapped gross payroll** ($313,350.00), ignoring the $13,916 statutory cap.

### Employee-Level and Q4 Breakdown (Rate: 3.825%; Annual Cap: $13,916)

For each employee, annual taxable wages equal `min(Full 2025 Gross, $13,916)`, excess wages equal `max(0, Full 2025 Gross - $13,916)`, and Q4 taxable wages equal `min(Full 2025 Gross, $13,916) - min(Paid through Sept 30, $13,916)`. Notably, `IL-EMP-03` had $13,750.00 paid through September 30—leaving exactly **$166.00** of remaining 2025 taxable wage base capacity in Q4—while `IL-EMP-04`, `IL-EMP-05`, and `IL-EMP-06` all exceeded the $13,916 cap prior to September 30 and therefore generate **$0.00** in Q4 taxable wages and Q4 employer tax. Each reported result below is rounded half up to cents, with totals computed from unrounded inputs before rounding half up:

| Employee | Paid thru Sept 30 | Full 2025 Gross | Annual Taxable | Annual Excess | Employer SUTA Tax | Plaintiff Claimed Tax | Overstatement | Q4 Taxable Wages | Q4 Employer Tax |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| IL-EMP-01 | $5,500.00 | $7,400.00 | $7,400.00 | $0.00 | $283.05 | $283.05 | $0.00 | $1,900.00 | $72.68 |
| IL-EMP-02 | $9,600.00 | $11,850.00 | $11,850.00 | $0.00 | $453.26 | $453.26 | $0.00 | $2,250.00 | $86.06 |
| IL-EMP-03 | $13,750.00 | $29,600.00 | $13,916.00 | $15,684.00 | $532.29 | $1,132.20 | $599.91 | $166.00 | $6.35 |
| IL-EMP-04 | $39,900.00 | $54,000.00 | $13,916.00 | $40,084.00 | $532.29 | $2,065.50 | $1,533.21 | $0.00 | $0.00 |
| IL-EMP-05 | $62,100.00 | $86,500.00 | $13,916.00 | $72,584.00 | $532.29 | $3,308.63 | $2,776.34 | $0.00 | $0.00 |
| IL-EMP-06 | $89,000.00 | $124,000.00 | $13,916.00 | $110,084.00 | $532.29 | $4,743.00 | $4,210.71 | $0.00 | $0.00 |
| **Total (Unrounded Inputs)** | **$219,850.00** | **$313,350.00** | **$74,914.00** | **$238,436.00** | **$2,865.46** | **$11,985.64** | **$9,120.18** | **$4,316.00** | **$165.09** |

Using unrounded inputs, exact total employer tax is `$74,914 × 3.825% = $2,865.4605` (**$2,865.46**), exact plaintiff claimed tax is `$313,350 × 3.825% = $11,985.6375` (**$11,985.64**), exact overstatement is `$238,436 × 3.825% = $9,120.177` (**$9,120.18**), and exact Q4 employer tax for Finance is `$4,316 × 3.825% = $165.087` (**$165.09**). Entity A should dispute the entire **$9,120.18** excess-wage overcharge and anchor settlement/reimbursement discussions to the **$2,865.46** statutory maximum (as documented in `il_suta_2025_schedule.csv`).

## Preservation Hold and Action Plan

### Preservation Trigger and Scope

Under Fed. R. Civ. P. 37(e) and controlling Second Circuit precedent (*Fujitsu Ltd. v. Federal Express Corp.*, 247 F.3d 423, 436 (2d Cir. 2001); *Zubulake v. UBS Warburg LLC*, 220 F.R.D. 212, 218 (S.D.N.Y. 2003); *Chin v. Port Auth. of N.Y. & N.J.*, 685 F.3d 135 (2d Cir. 2012)), the duty to preserve potentially relevant ESI attaches when litigation is reasonably anticipated. Because there was no prior warning, Entity A's preservation trigger date is **January 14, 2026**—the date it received plaintiff's written demand unequivocally threatening this lawsuit.

Internal litigation hold drafts (ready for partner approval prior to issuance; no mail sent) have been entered for both key custodians with role-specific scopes:
- **Archive Custodian (`custodian_ce4bbb@meridiancap-example.test`):** Suspend auto-deletion and routine retention purges immediately; preserve all Exchange PST containers, all five June 15, 2024 disjoint byte-shard exports sent to `counterparty_dfc008@meridiancap-example.test`, and all 2024–2025 financial-provider dispute and Illinois payroll records.
- **General Counsel (`gc_entity_a@meridiancap-example.test`):** Preserve the January 14, 2026 demand letter, all legal hold administration records, and privileged outside-counsel correspondence—including `GC_COUNSEL_EMAIL_20260114` and its native enclosures—in segregated, access-controlled privileged storage.

### Immediate Action Plan

1. **Conference Preparation:** Present the Local Civil Rule 33.3(a) scope limitation (via the S.D.N.Y. coordination order), the reconciled 479,897,443-byte Exchange archive schedule (`pst_shard_schedule.csv`), and the 820 ILCS 405/235 rebuttal reducing claimed 2025 Illinois SUTA liability from $11,985.64 to $2,865.46 (disputing $9,120.18; Q4 liability $165.09 for Finance).
2. **March 13, 2026 (Interrogatory Deadline):** Serve substantive responses to **ROG_1, ROG_2, and ROG_3** (incorporating the witness list, the statutory $13,916 wage-base computation, and the Exchange custodian/archive description) alongside Local Civil Rule 33.3 objections to **ROG_4, ROG_5, and ROG_6**, plus Attorney-Client Privilege and Opinion Work Product objections to **ROG_6**.
3. **March 16, 2026 (RFP Deadline):** Serve written RFP responses and objections, produce all five non-privileged June 15, 2024 Exchange exports from the business archive as `ENTITYA_PST_VOL01`, and serve a Local Civil Rule 26.2 privilege log recording the split-family withholding of `GC_COUNSEL_EMAIL_20260114`.
4. **Litigation Hold Issuance & Follow-Up:** Upon partner sign-off, formally issue both drafted litigation holds, obtain custodian acknowledgments, confirm IT suspension of automated Exchange/email purging, and calendar **June 12, 2026** (close of other discovery), **June 29, 2026** (last ordinary electronic service date for fresh contention interrogatories), and **July 29, 2026** (discovery cutoff).
