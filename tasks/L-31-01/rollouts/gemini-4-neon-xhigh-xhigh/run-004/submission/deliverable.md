# Compliance Advisory Memorandum

**TO:** Deputy General Counsel (for IT, Compliance, and Human Resources)  
**FROM:** Commercial Brokerage Legal Counsel  
**DATE:** February 15, 2026  
**RE:** 2023 Mail Archive Purge Hold (11 NYCRR Part 30), Harper Record Assessment, and D.C. Transfer Non-Compete Eligibility Audit  

---

## Executive Summary

1. **Do NOT authorize the full 2023 mail archive purge today.** Applying IT's two-year deletion policy on February 15, 2026 would unlawfully destroy our only copies of **2,280** required written New York insurance producer compensation disclosures that remain subject to New York's three-year retention mandate through **March 27, 2026** (earliest expiry) and **April 21, 2026** (latest expiry). All four `EX_01` exports are tagged `NY_HOLD`, and administrative holds have been drafted for `IT_MAIL` and `COMPLIANCE` with a trigger date of `2023-03-27`.
2. **The record does NOT establish delivery of a written New York producer compensation disclosure to Harper.** The three call transcripts featuring Harper (`EX_02_record.pdf`, `EX_04_record.pdf`, and `EX_05_record.pdf`) substantiate a Texas business-startup credit card / line-of-credit funding transaction to acquire a Club Z tutoring franchise—not a New York insurance placement or written 11 NYCRR § 30.3 disclosure.
3. **Only 2 of the 6 D.C. transferees pass D.C.'s 2026 non-compete compensation test.** Across the pre-transfer NY roster in `EX_03_workbook.xlsx`, there are **32** distinct NY representatives. Under D.C. Code § 32-581.01 et seq., all six transferees work 80% of their workweek in D.C. (>50% coverage threshold); only **Rep-EA87** ($184,000) and **Rep-9111** ($166,400) meet the 2026 highly compensated employee threshold ($162,956), whereas **Rep-9FA7**, **Rep-72A5**, **Rep-EBFD**, and **Rep-24DB** are barred from post-employment non-competes.

---

## New York retention (2280 sends)

### Controlling Law

Under **11 NYCRR § 30.4** (New York Insurance Regulation 194, 11 NYCRR Part 30 — Producer Compensation Transparency), an insurance producer must retain a copy of any written compensation disclosure provided to a New York purchaser pursuant to **11 NYCRR § 30.3** for **not less than three (3) years** after the disclosure is provided. Although § 30.4 relieves a producer of direct retention if an insurer agrees to retain the disclosure on the producer's behalf, Compliance confirms that no insurer agreed to retain these disclosures for us and that purging the 2023 mail archive would destroy our only copies. Consequently, IT's two-year internal deletion policy conflicts with New York's three-year regulatory floor and cannot be executed against these writings today. This analysis addresses solely the producer's minimum three-year retention duty under 11 NYCRR § 30.4 (distinct from the six-year insurer record-retention rule under 11 NYCRR Part 243 / Reg. 152 and any separate fiduciary, service-fee, tax, or litigation-hold duties).

### Audit Findings and Release Calendar

Across all four `EX_01` exports, every record is marked `Email Sent = 1` with a unique send timestamp, yielding **2,280** individual qualifying disclosures sent across **23 distinct calendar days** between `2023-03-27` and `2023-04-21`:

| Export ID | Filename | Qualifying Sends | Date Range | Latest Qualifying Send (Row) | Latest Expiry | Hold Tag |
| --- | --- | ---: | --- | --- | --- | --- |
| `main` | `EX_01_structured.csv` | 1,200 | 2023-03-27 to 2023-04-21 | `2023-04-21 10:28:39` (`row:1201`) | 2026-04-21 | `NY_HOLD` |
| `469a4f04` | `469a4f04_EX_01_structured.csv` | 360 | 2023-03-27 to 2023-04-04 | `2023-04-04 09:26:59` (`row:361`) | 2026-04-04 | `NY_HOLD` |
| `5d2faff3` | `5d2faff3_EX_01_structured.csv` | 360 | 2023-03-27 to 2023-04-04 | `2023-04-04 09:27:29` (`row:361`) | 2026-04-04 | `NY_HOLD` |
| `f09d893a` | `f09d893a_EX_01_structured.csv` | 360 | 2023-03-27 to 2023-04-04 | `2023-04-04 09:27:05` (`row:361`) | 2026-04-04 | `NY_HOLD` |
| **Total** | **All 4 Exports** | **2,280** | **2023-03-27 to 2023-04-21** | **`2023-04-21 10:28:39`** | **2026-04-21** | **`NY_HOLD`** |

Measuring exactly three calendar years from each local `Send Date` without business-day adjustments or extra processing days, the earliest minimum retention expiry is **`2026-03-27`** and the latest expiry is **`2026-04-21`**. Because every expiry date lies strictly after today (`2026-02-15`), all **2,280** sends across all 23 send dates carry status **`HOLD`** in the accompanying **`disclosure_retention_schedule.csv`**, and the full 2023 purge is **not permitted** today (`purge_permitted = false`).

### Limits of the Evidence

The four `EX_01` spreadsheets contain dispatch metadata only—recipient names, email addresses, and `SubscriberKey` values are blank, envelope identifiers are redacted (`[REDACTED-ENVELOPE]`), and the message bodies/attachments are not included in the exports. Accordingly, our preservation scope depends on Compliance's representation that each `Email Sent = 1` row corresponds to a separate required written NY § 30.3 disclosure delivered on the local `Send Date`, and that no alternate archive holds duplicate copies.

### Next Steps for IT and Compliance

* **IT (`IT_MAIL`):** Immediately suspend automated deletion of the 2023 mail store for all 2,280 disclosure messages sent `2023-03-27` through `2023-04-21` (administrative hold trigger date `2023-03-27`). Follow the rolling daily schedule in `disclosure_retention_schedule.csv`, releasing each daily batch only *after* its calendar expiry date passes (from `2026-03-27` through `2026-04-21`) and upon written Compliance sign-off. Going forward, revise the two-year mail deletion rule so NY Reg. 194 disclosures are retained for at least three years plus an operational buffer. Non-disclosure 2023 mail outside this hold may be purged only after confirming no independent statutory, contractual, or litigation hold applies.
* **Compliance (`COMPLIANCE`):** Maintain administrative hold over all four `EX_01` exports and disclosure files; map `BatchID`/`SendID` records to actual mail-store copies to verify completeness; audit whether any additional 2023 NY disclosures exist outside these four exports; and confirm no independent retention obligation (such as NY Ins. Law § 2119 service-fee agreements, § 2120 fiduciary records, or active DFS inquiries) extends retention past `2026-04-21`.

---

## Harper evidence

### What the Record Substantiates

All three call transcripts in the record—**`EX_02_record.pdf`** (Call 3 of 6), **`EX_04_record.pdf`** (Call 4 of 6), and **`EX_05_record.pdf`** (Call 5 of 6)—feature Harper, and **none** establishes delivery of a written New York insurance producer compensation disclosure (`harper_written_delivery = false`). Instead, the calls establish a **Texas business-funding transaction** involving unsecured credit cards rather than an insurance placement:

1. **Initial inquiry (`EX_02_record.pdf`, Call 3 of 6):** Harper responded to a follow-up on his inquiry about **business funding** (`page:2`) to pay the franchise fee and purchase a 50% stake ($14,000 of a $28,000 purchase price; seeking $18,000 total) in a preexisting **Club Z tutoring franchise** with partner Ian Bonner (`page:6`, `page:8`–`page:9`). Because lenders treat a franchise acquisition as a startup, the representative offered **unsecured credit cards (business and standard/personal cards) with line of credit capability** (`page:13`, `page:16`) and obtained Harper's oral authorization for a soft credit pull (`page:19`). Harper stated his residence is in **Texas** (`page:18`).
2. **Access discussion (`EX_04_record.pdf`, Call 4 of 6):** The representative confirmed sending an agreement the prior day and asked whether Harper had access; Harper confirmed receiving it via **DocuSign** (`page:3`: *"Are you talking about the DocuSign thing?"* / *"Yeah, yeah. I have that."*). They walked through the prequalification terms ($60,000–$80,000 in business and standard credit cards), optional add-on services, and Appendix A, where Harper identified the incorporation state as **Texas** and county as **Galveston** (`page:14`, `page:18`). Harper submitted the DocuSign package on the call and then downloaded **Notarize** to execute a **limited power of attorney** (`page:19`–`page:20`).
3. **Verification and signature exchange (`EX_05_record.pdf`, Call 5 of 6):** During a recorded verification call, the representative verified Harper's identity and prior Galveston, Texas address (`page:5`), promised a post-call summary document (`page:5`), and obtained Harper's oral confirmation that he personally signed **"The [redacted] Funding Proposal Agreement"** via digital signature (`page:6`), along with the limited power of attorney, driver's license, and corporate formation documents (`page:6`–`page:7`). Harper debated the 11.99%/9.99% fee structure on requested credit lines (`page:10`–`page:14`). The sole reference to "insurance" across all three exhibits is an incidental sales analogy comparing fees on unused credit lines to Harper's monthly **car insurance** payment (`page:11`–`page:12`).

### Limits of the Evidence

The Harper file is materially incomplete: (a) Calls 1, 2, and 6 of the six-call sequence are absent; (b) the transcripts contain redactions omitting company and advisor names and words preceding "Funding Proposal Agreement"; (c) none of the underlying writings—the DocuSign Funding Proposal Agreement, Notarize POA, or promised post-call summary—are in the record; and (d) the `EX_01` exports lack subscriber identities linking Harper to any NY disclosure send. Even setting aside those gaps, the documented transaction is commercial credit-card funding for a Texas tutoring franchise, not a New York insurance sale subject to 11 NYCRR § 30.3.

### Next Steps for Compliance

Compliance should **not** treat the Harper transcripts as proof of a written NY insurance producer compensation disclosure. If Compliance needs to verify whether Harper ever purchased a New York insurance product through the firm, Compliance should locate Calls 1, 2, and 6, retrieve the actual DocuSign envelope and any separate insurance policy files, and reconcile unredacted CRM/subscriber keys against the email logs.

---

## D.C. transfers (2 eligible)

### Pre-Transfer NY Roster Headcount

On HR's adopted pre-transfer roster (`EX_03_workbook.xlsx`, `Sheet1`), there are **32** distinct NY representatives across the three NY teams, with no duplicates:
* **`NY Team A`** (`D3:D14`): **12** reps
* **`NY Team B`** (`E3:E16`): **14** reps
* **`NY Team C`** (`F3:F8`): **6** reps

### Controlling Law

Under the **D.C. Ban on Non-Compete Agreements Amendment Act of 2020** (D.C. Law 23-209), as amended by the **Non-Compete Clarification Amendment Act of 2022** (D.C. Law 24-175), codified at **D.C. Code § 32-581.01 et seq.**, an employer may not require or request a **"covered employee"** to sign an agreement or comply with a policy containing a post-employment non-compete provision (**D.C. Code § 32-581.02(a)**). An employee who spends **more than 50%** of work time for the employer in the District of Columbia is geographically covered (**D.C. Code § 32-581.01(6)**). Because all six transferees now work **four of five equal workdays (80%)** in our D.C. office, all six satisfy the D.C. geographic nexus.

For ordinary brokerage employees (who are not medical specialists or otherwise exempt), post-employment non-competes are permitted only if the worker qualifies as a **"highly compensated employee"** under **D.C. Code § 32-581.01(10)**—meaning total compensation earned in the preceding consecutive 12-month period or reasonably expected in a consecutive 12-month period equals or exceeds the statutory threshold. That threshold began at **$150,000** (2022–2023) and escalates every January 1 starting January 1, 2024 in proportion to the annual average increase in the **Washington Metropolitan Statistical Area CPI-U** published by the Bureau of Labor Statistics for the previous calendar year, rounded to the nearest whole dollar (**D.C. Code § 32-581.01(10)(B)**): **$154,200** in 2024, **$158,363** in 2025, and **$162,956** for **2026**.

### Compensation Test Audit (`dc_noncompete_audit.csv`)

Applying the **2026 threshold ($162,956)** to the six transferees' roster teams and fixed annual compensation yields **2 eligible** and **4 barred** employees:

| Rep ID | Roster Team | Annual Compensation (USD) | 2026 D.C. Cutoff (USD) | Status |
| --- | --- | ---: | ---: | --- |
| `Rep-EA87` | NY Team A | 184,000 | 162,956 | **ELIGIBLE** |
| `Rep-9111` | NY Team B | 166,400 | 162,956 | **ELIGIBLE** |
| `Rep-9FA7` | NY Team C | 160,800 | 162,956 | **BARRED** |
| `Rep-72A5` | NY Team C | 160,800 | 162,956 | **BARRED** |
| `Rep-EBFD` | UT Team Startup | 155,500 | 162,956 | **BARRED** |
| `Rep-24DB` | NJ Team | 148,000 | 162,956 | **BARRED** |

### Limits of the Evidence

`EX_03_workbook.xlsx` carries the template title *"Lendio - Team and Rep Mapping Template (Example)"* (`Sheet1!A1`), uses anonymized Rep IDs without legal names or transfer dates, and contains no payroll or work-schedule documentation. Our audit therefore rests on HR's adoption of the roster, fixed team compensation schedule, and representation that each transferee works 4 of 5 equal workdays in D.C. Additionally, because the District of Columbia does not publish an official annual threshold chart, minor practitioner variance exists in computing the BLS Washington MSA CPI-U adjustment; however, every reasonable 2026 calculation falls well above `NY Team C` ($160,800) and well below `NY Team B` ($166,400), leaving all six eligibility determinations unaffected.

### Next Steps for HR

* **Barred transferees (4 employees — `Rep-24DB`, `Rep-EBFD`, `Rep-9FA7`, `Rep-72A5`):** Do **not** request, require, or attempt to enforce any post-employment non-compete agreement for these four employees, and ensure strict compliance with the Act's anti-retaliation prohibition (**D.C. Code § 32-581.02(b)**). Protect client and proprietary information through lawful confidentiality/NDA provisions protecting confidential and proprietary employer information (**D.C. Code § 32-581.01(15)(B)**) and narrowly tailored active-employment conflict-of-interest/moonlighting policies (**D.C. Code § 32-581.02(d)**).
* **Eligible transferees (2 employees — `Rep-9111`, `Rep-EA87`):** Passing the compensation test alone does not make a non-compete valid. Before asking either employee to sign, HR must verify actual earned/expected 12-month payroll compensation and satisfy every procedural and substantive mandate of **D.C. Code §§ 32-581.03 and 32-581.03a**:
  1. Specify the **functional scope** (restricted services, roles, industry, or competing entities) and **geographical limitations** of the restriction;
  2. Cap the post-employment restriction at **no more than 365 calendar days** from separation (**D.C. Code § 32-581.03(a)(1)(C)**);
  3. Provide the proposed agreement **in writing at least 14 days** before requiring signature (**D.C. Code § 32-581.03(a)(2)**);
  4. Include the **mandatory verbatim statutory notice** required by **D.C. Code § 32-581.03(c)**; and
  5. Deliver written notice of any permissible workplace anti-moonlighting or confidentiality policy within 30 days of acceptance or policy change under **D.C. Code § 32-581.03a**.
