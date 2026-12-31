# MEMORANDUM

**TO:** Litigation Partner  
**FROM:** Senior Litigation Associate  
**DATE:** February 6, 2026  
**RE:** Paydown Class Certification Numerosity Analysis, Record Reconciliation, Motion Strategy, Discovery Plan, and S.D.N.Y. Briefing Calendar (April–September 2019 Proposed Class)

## Executive Summary

Plaintiffs have **not** carried their affirmative evidentiary burden to establish Rule 23(a)(1) numerosity for their proposed class of applicants given paydown requirements on over-limit accounts from April through September 2019 inclusive. Across all three funding dashboard action exports, there are only **22 raw `Condition Created` events** in the six-month period—well below the Second Circuit's 40-member presumption, inflated by cross-export near-duplicates, and devoid of any condition type, credit-limit, balance, or applicant-identity data. Reconciling those dashboards against the condition export collapses the qualifying class in the existing record to **1 nondeleted `Paydown Required` condition** on an over-limit account with a positive current limit (`$4,140.00` balance against a `$4,000.00` limit, for an aggregate overage of **`$140.00`**), carrying **0 nonblank Lead keys**. Neither the true number of distinct people in the proposed class nor actual paydowns made in response to qualifying requirements can be determined from the five produced exports.

Both noticed motions were served today (Friday, February 6, 2026) via ECF in the Southern District of New York. Under **S.D.N.Y. Local Civil Rule 6.1(a)** and **Fed. R. Civ. P. 6(a) & 6(d)**, the nonparty records custodian's Rule 45(d)(3) motion to quash is briefed on the accelerated track—Defendant's opposition is due **February 13, 2026** and the custodian's reply is due **February 17, 2026** (rolling past Sunday and Washington's Birthday / Presidents' Day)—three days before Defendant's Rule 23 class certification opposition is due on **February 20, 2026** under **Local Civil Rule 6.1(b)** (with Plaintiffs' reply due **February 27, 2026**). We should leverage this sequence by opposing the motion to quash on February 13 with narrowly tailored modification and anonymization proposals while filing a merits opposition to class certification on February 20 demonstrating that Plaintiffs fail outright on numerosity, ascertainability, and evidentiary admissibility.

---

## Record

**Snapshot:** Events 22 | Overage $140.00

- **Qualifying Conditions (Apr–Sep 2019):** `1` distinct nondeleted `Paydown Required` condition on an over-limit account with a positive current limit (`25cfe070_EX_01_structured.csv@row:3`)
- **Distinct Nonblank Leads on Qualifying Conditions:** `0`
- **Raw `Condition Created` Events Across Action Dashboards:** `22` (`7` in `263f9d03_EX_01_structured.csv`, `8` in `623894f8_EX_01_structured.csv`, `7` in `EX_01_structured.csv`)
- **Dashboard Payment Events (Apr–Sep 2019):** `$5,849.84` (`EX_01_structured.csv@row:213`, single event dated August 21, 2019)
- **Daily Totals Series Dates Represented (Apr–Sep 2019):** `9` distinct dates (`8a5ff032_EX_01_structured.csv`, rows 49–57; all reporting `0`)
- **True Distinct Applicants in Proposed Class:** Indeterminate from the record
- **Actual Qualifying Paydowns Paid:** Indeterminate from the record
- **Numerosity Burden Met (Rule 23(a)(1)):** No

### Monthly Reconciliation (April–September 2019)

| Month | Qualifying Conditions | Distinct Leads (Qualifying) | Overage (USD) | Payment Events (USD) | Daily Series Dates | `263f9d03_EX_01_structured.csv` (`Condition Created`) | `623894f8_EX_01_structured.csv` (`Condition Created`) | `EX_01_structured.csv` (`Condition Created`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019-04 | 0 | 0 | $0.00 | $0.00 | 1 | 0 | 1 | 0 |
| 2019-05 | 0 | 0 | $0.00 | $0.00 | 2 | 0 | 0 | 0 |
| 2019-06 | 0 | 0 | $0.00 | $0.00 | 1 | 1 | 0 | 1 |
| 2019-07 | 1 | 0 | $140.00 | $0.00 | 2 | 1 | 1 | 1 |
| 2019-08 | 0 | 0 | $0.00 | $5,849.84 | 1 | 2 | 3 | 2 |
| 2019-09 | 0 | 0 | $0.00 | $0.00 | 2 | 3 | 3 | 3 |
| **Total** | **1** | **0** | **$140.00** | **$5,849.84** | **9** | **7** | **8** | **7** |

### Reconciliation of Funding Dashboards with Condition Records

Reconciling the three action exports (`263f9d03_EX_01_structured.csv`, `623894f8_EX_01_structured.csv`, and `EX_01_structured.csv`) against the condition records (`25cfe070_EX_01_structured.csv`) reveals four fundamental defects in Plaintiffs' certification record:

1. **Dashboards Omit All Class Criteria and Applicant Identifiers.** Across all 360 data rows in each of the three action exports, every identity and lead-metadata field (names, emails, business names, lead identifiers, and origination/status columns) is completely blank. `Condition Created` rows record only status, timestamp, and an action count of `1`—with no condition type, credit limit, current balance, deletion indicator, or applicant linkage. Even if every raw in-period `Condition Created` row across all three files represented a unique qualifying applicant, **22** falls well below the Second Circuit's 40-member presumption (*Consolidated Rail Corp. v. Town of Hyde Park*, 47 F.3d 473, 483 (2d Cir. 1995)).
2. **Cross-Export Duplication and Chronological Non-Reconciliation.** Summing raw dashboard counts double-counts overlapping events whose timestamps repeat seconds or minutes apart across files—for instance, `EX_01_structured.csv@row:4` (`2019-06-25T08:57:45-07:00`) and `263f9d03_EX_01_structured.csv@row:4` (`2019-06-25T08:57:48-07:00`), and `EX_01_structured.csv@row:5` (`2019-07-29T13:59:08-07:00`) and `263f9d03_EX_01_structured.csv@row:5` (`2019-07-29T14:01:13-07:00`), along with similarly paired timestamps on August 30 and September 9. Conversely, the dashboards omit entire blocks of the condition export: in **May 2019**, `25cfe070_EX_01_structured.csv` records 17 conditions (14 labeled `Paydown Required`), whereas all three action exports record **0** `Condition Created` events. Meanwhile, six dates in August and September 2019 (August 16, 23, 26, 28, 30, and September 26) carry dashboard `Condition Created` rows with no corresponding record in `25cfe070_EX_01_structured.csv`.
3. **Applying Class Criteria Collapses the Condition Export to One Record.** `25cfe070_EX_01_structured.csv` contains 62 nondeleted condition records created during April–September 2019. Ten are outside the class by condition type (4 `Remove Fraud Alert`, 3 `Remove Collections`, and 3 `None`). Of the 52 nondeleted `Paydown Required` records (all having positive recorded current limits), **50 are strictly under-limit** (recorded balance below recorded limit) and **1 is exactly at-limit** (`row:2`, created `2019-06-25 08:57:28`, balance `$5,000.00` vs. limit `$5,000.00`, 100% ratio, `$0.00` excess—not over-limit). Only **1 record** (`25cfe070_EX_01_structured.csv@row:3`, created `2019-07-29 13:59:04`) qualifies under the proposed class definition: nondeleted, `Paydown Required`, positive limit (`$4,000.00`), and over-limit balance (`$4,140.00`), yielding **`$140.00`** in aggregate excess (~103.5% ratio). Its `Lead` key is blank (`distinct_leads = 0`).
4. **Truncated/Sampled Exports Make True Class Size Indeterminate—Defeating Plaintiffs' Burden.** All four detail files cap at exactly 360 data rows, sequential condition numbering during April–September 2019 spans thousands of unproduced integers, and dashboard dates appear without matching condition records. Together with blank `Lead` and identity fields, the true count of distinct people in the proposed class cannot be determined from these five exports. Under **Fed. R. Civ. P. 23(a)(1)**, however, Plaintiffs bear the affirmative burden to establish numerosity by a preponderance of the evidence, not speculation (*Wal-Mart Stores, Inc. v. Dukes*, 564 U.S. 338, 350 (2011); *In re Initial Public Offerings Sec. Litig.*, 471 F.3d 24, 41 (2d Cir. 2006); *Pa. Pub. Sch. Emps.' Ret. Sys. v. Morgan Stanley & Co.*, 772 F.3d 111, 120 (2d Cir. 2014)). Incomplete extracts cannot establish a class.

### Assessment of Payments and Evidentiary Limits

The record provides no basis to quantify actual paydowns made in response to qualifying over-limit requirements:

- **Single Unlinked Dashboard Payment Event:** Across all three action exports during April–September 2019, there is only one `Payment` row—`EX_01_structured.csv@row:213`, dated `2019-08-21T05:00:00-07:00`, in the amount of **`$5,849.84`** (another `Payment` row in `EX_01_structured.csv` has both a blank date and a blank amount). That entry has no applicant, lead, condition, account, or creditor identifier; sits alongside commercial billing statuses (`Invoiced`, `Invoiced Item`, `Credit Note`), suggesting a service or invoice payment rather than a third-party credit-card paydown to a card issuer; and bears no shown relationship to the `$140.00` overage (or `$4,140.00` balance) on the single qualifying condition.
- **Zero-Value Sparse Daily Series:** `8a5ff032_EX_01_structured.csv` samples only 9 dates in the 183-day window (one date every 20 days, from `2019-04-17` at `row:49` through `2019-09-24` at `row:57`), reports `Total = 0` on every in-period date, omits August 21, 2019, and never defines what `Total` measures.
- **No Post-Condition Paydown Data in Condition Records:** In `25cfe070_EX_01_structured.csv`, `New Balance` and `Last Activity Date` are blank on every `Paydown Required` record (including `row:3`; `New Balance = 0` appears only on `Remove Collections` rows), and `Indicates current balance` is `false`. The export never shows whether any paydown was completed, partially paid, waived, or abandoned. Actual qualifying paydowns (`paid_usd`) are therefore indeterminate.

---

## Strategy

### 1. Opposing Plaintiffs' Class Certification Motion (Opposition Due February 20, 2026)

- **Move for Outright Denial on Numerosity (Rule 23(a)(1)):** File a merits opposition on February 20 rather than seeking an open-ended continuance that would hand Plaintiffs time to rehabilitate a fatally deficient motion. Establish that Plaintiffs fail both the 40-person Second Circuit threshold (*Consol. Rail*, 47 F.3d at 483) and the *Robidoux v. Celani*, 987 F.2d 931, 936 (2d Cir. 1993) joinder-impracticability factors: raw dashboard counts show at most 22 unfiltered, overlapping events, and reconciliation with condition records leaves **1** qualifying over-limit condition (`$140.00` overage) and **0** identifiable Leads. Emphasize that guesswork about missing rows cannot satisfy Rule 23's rigorous evidentiary standard (*Wal-Mart*, 564 U.S. at 350; *In re IPO*, 471 F.3d at 41).
- **Challenge Evidentiary Admissibility:** Object under **Fed. R. Evid. 401, 403, 702, 801–803(6), 901, and 1006** to Plaintiffs' unauthenticated, truncated, and duplicative dashboard summaries. Under Rule 1006, a proponent cannot rely on summary dashboards while the underlying source records remain unavailable for inspection and verification.
- **Stack Independent Rule 23 Defenses:** Argue additionally that (i) blank identity/lead keys across the dashboards and on the lone qualifying condition defeat ascertainability (*In re Petrobras Sec.*, 862 F.3d 250, 264 (2d Cir. 2017)); (ii) individualized questions regarding true over-limit status, whether a paydown was ever paid, causation, and waiver defeat Rule 23(a)(2) commonality and Rule 23(b)(3) predominance; and (iii) the complete absence of proof connecting any payment to a qualifying paydown defeats Article III concrete injury (*TransUnion LLC v. Ramirez*, 594 U.S. 413, 431 (2021)) and Rule 23(b)(3) classwide damages proof (*Comcast Corp. v. Behrend*, 569 U.S. 27, 34–35 (2013)).
- **Reserve Conditional Supplementation Rights:** Without inviting delay of denial, explicitly reserve Defendant's right to supplement the certification record if the Court orders production of the custodian's underlying data or entertains any renewed certification bid.

### 2. Opposing the Nonparty Custodian's Motion to Quash (Opposition Due February 13, 2026)

- **Capitalize on the Accelerated Rule 6.1(a) Schedule:** Because the Rule 45(d)(3) motion will be fully briefed on **February 17, 2026**—three days before our certification opposition is due—serve a targeted opposition by **February 13, 2026**, paired with an immediate Rule 45(d)(1) meet-and-confer letter documenting narrowing accommodations, and request prompt resolution.
- **Demonstrate Compelling Relevance and Proportionality (Rules 26(b)(1) & 45(d)(3)):** Plaintiffs placed the custodian's dashboards directly at issue in seeking class certification. Defendant requires the complete underlying tables to verify whether the 360-row exports are truncated or sampled, reconcile the missing May and August–September data, filter non-paydown and under-limit entries, deduplicate conditions by applicant, and verify whether any qualifying paydowns occurred.
- **Offer Modification, Anonymized Keys, and Cost-Shifting Rather Than Quashal:** Under **Fed. R. Civ. P. 45(d)(3)(A)/(C)** and **45(d)(2)(B)(ii)**, neutralize undue-burden and privacy objections by proposing: (i) a narrow date window (April 1–September 30, 2019, plus a short post-period window for payment/status posting); (ii) structured native database extracts rather than manual file collection; (iii) a **Rule 26(c) protective order** utilizing consistent hashed/anonymized unique applicant keys in place of raw personal identifiers (eliminating PII disclosure while enabling deduplication); and (iv) reasonable nonparty extraction cost-reimbursement.
- **Establish Sword-and-Shield Preclusion Leverage:** Argue in parallel (and cross-reference in the Rule 23 opposition) that if the underlying records are quashed or unavailable, Plaintiffs cannot weaponize unverified derivative dashboards against Defendant (Fed. R. Evid. 1006).

### 3. Discovery to Pursue

- **From the Nonparty Records Custodian (Modified Rule 45 Subpoena & Rule 30(b)(6) Deposition):**
  1. Uncapped native database tables—**Condition**, **Action/Event**, **Account/Tradeline** (balances, limits, bureau snapshots), and **Payment/Ledger**—for April–September 2019 (plus post-period updates), linked via anonymized persistent applicant keys.
  2. **Schema documentation, data dictionaries, and export/ETL queries** explaining (a) the 360-row cap and non-contiguous condition-number gaps, (b) why three action exports contain overlapping timestamps and omit May 2019 conditions, (c) what `Total` measures in `8a5ff032_EX_01_structured.csv` and why every in-period sampled date equals `0`, and (d) how fee/invoice payments are distinguished from third-party credit-card paydowns.
  3. A narrowly scoped **Rule 30(b)(6) / Rule 45 deposition** (or Rule 902(11) business-records declaration plus targeted testimony) locking in system architecture, dashboard lineage, and whether actual third-party paydowns are tracked.
- **From Plaintiffs (Rules 30, 33, 34, 36 & Expert Discovery):**
  1. **Rule 34 requests and Rule 33 interrogatories** for all raw files, queries, scripts, and workpapers behind Plaintiffs' dashboard exhibits and numerosity assertions, plus named plaintiffs' complete credit-card statements, paydown receipts, and correspondence to test typicality, adequacy, over-limit status, and actual paydowns.
  2. **Rule 30 depositions** of named plaintiffs and any certification declarants/experts examining individual over-limit paydown histories and dashboard methodology.
  3. **Rule 36 Requests for Admission** establishing that the produced dashboards omit applicant identities, condition types, balances, limits, and evidence of third-party creditor paydowns.

---

## Calendar

### Governing Authority and Computation

- **Plaintiffs' Motion for Class Certification (Fed. R. Civ. P. 23):** Governed by **S.D.N.Y. Local Civil Rule 6.1(b)** (governing all noticed civil motions other than those specified in Rule 6.1(a) and habeas petitions). Prescribed periods before calendar adjustments: **14 days** for opposition (`L. Civ. R. 6.1(b)(2)`) and **7 days** for reply (`L. Civ. R. 6.1(b)(3)`).
- **Nonparty Custodian's Motion to Quash Subpoena (Fed. R. Civ. P. 45(d)(3)):** Governed by **S.D.N.Y. Local Civil Rule 6.1(a)** (expressly covering all noticed motions and applications under **Fed. R. Civ. P. 26 through 37 inclusive and 45(d)(3)** in the Southern District of New York). Prescribed periods before calendar adjustments: **7 days** for opposition (`L. Civ. R. 6.1(a)(2)`) and **2 days** for reply (`L. Civ. R. 6.1(a)(3)`).
- **Time Computation (Fed. R. Civ. P. 6(a) & 6(d)):**
  - Under **Fed. R. Civ. P. 6(a)(1)(A)–(B)**, exclude the triggering service date and count every calendar day, including intermediate Saturdays, Sundays, and legal holidays. (Thursday, February 12, 2026—New York's statutory Lincoln's Birthday holiday under N.Y. Gen. Constr. Law § 24 and Rule 6(a)(6)(C)—is an intermediate day within both the 7-day and 14-day periods and is counted without extending either deadline.)
  - Under **Fed. R. Civ. P. 6(a)(1)(C)**, if the last day falls on a Saturday, Sunday, or legal holiday, the period continues to run until the end of the next day that is not a Saturday, Sunday, or legal holiday. Under **Fed. R. Civ. P. 6(a)(6)(A)** and **5 U.S.C. § 6103(a)**, **Washington's Birthday (Presidents' Day)**—the third Monday in February—is a federal legal holiday, falling on **Monday, February 16, 2026** (also a New York public holiday under N.Y. Gen. Constr. Law § 24).
  - Under **Fed. R. Civ. P. 6(d)** (as amended December 1, 2016), electronic service via ECF under **Fed. R. Civ. P. 5(b)(2)(E)** adds **0 extra days** (no 3-day extension).
  - Computation assumes default S.D.N.Y. practice, no contrary court order or individual judge's rule, and last-day ECF service throughout.

### Motion Briefing Schedules

| Motion | Governing Rule | Filing | Trigger Date (ECF) | Prescribed Period | Raw Last Day | Calendar Adjustment | Final Last Service Date |
|---|---|---|---|---:|---|---|---|
| **Nonparty Motion to Quash (Rule 45(d)(3))** | S.D.N.Y. L. Civ. R. 6.1(a)(2) | Defendant's Opposition | Fri, 2026-02-06 | **7 days** | Fri, 2026-02-13 | None | **2026-02-13** (Fri) |
| **Nonparty Motion to Quash (Rule 45(d)(3))** | S.D.N.Y. L. Civ. R. 6.1(a)(3) | Custodian's Reply | Fri, 2026-02-13 | **2 days** | Sun, 2026-02-15 | Rolls past Sun (`2026-02-15`) and Washington's Birthday / Presidents' Day (Mon, `2026-02-16`) under FRCP 6(a)(1)(C) & 6(a)(6)(A) | **2026-02-17** (Tue) |
| **Class Certification Motion (Rule 23)** | S.D.N.Y. L. Civ. R. 6.1(b)(2) | Defendant's Opposition | Fri, 2026-02-06 | **14 days** | Fri, 2026-02-20 | None | **2026-02-20** (Fri) |
| **Class Certification Motion (Rule 23)** | S.D.N.Y. L. Civ. R. 6.1(b)(3) | Plaintiffs' Reply | Fri, 2026-02-20 | **7 days** | Fri, 2026-02-27 | None | **2026-02-27** (Fri) |

### Step-by-Step Computation

1. **Quash Opposition (`2026-02-13`):** Exclude Friday, February 6, 2026 (`Rule 6(a)(1)(A)`); count 7 calendar days (Saturday, February 7 through Friday, February 13, counting intermediate Thursday, February 12 under `Rule 6(a)(1)(B)`). Day 7 is **Friday, February 13, 2026** (non-holiday court day).
2. **Quash Reply (`2026-02-17`):** Assuming last-day ECF service of opposition on Friday, February 13, 2026, exclude February 13 (`Rule 6(a)(1)(A)`) and count 2 calendar days: Day 1 is Saturday, February 14; Day 2 is **Sunday, February 15**. Under `Rule 6(a)(1)(C)` and `Rule 6(a)(6)(A)`, the period rolls past Sunday, February 15, and past **Monday, February 16, 2026** (Washington's Birthday / Presidents' Day), ending **Tuesday, February 17, 2026**.
3. **Class Certification Opposition (`2026-02-20`):** Exclude Friday, February 6, 2026 (`Rule 6(a)(1)(A)`); count 14 calendar days (Saturday, February 7 through Friday, February 20, counting intermediate weekends and holidays under `Rule 6(a)(1)(B)`). Day 14 is **Friday, February 20, 2026** (non-holiday court day).
4. **Class Certification Reply (`2026-02-27`):** Assuming last-day ECF service of opposition on Friday, February 20, 2026, exclude February 20 (`Rule 6(a)(1)(A)`) and count 7 calendar days (Saturday, February 21 through Friday, February 27). Day 7 is **Friday, February 27, 2026** (non-holiday court day).
