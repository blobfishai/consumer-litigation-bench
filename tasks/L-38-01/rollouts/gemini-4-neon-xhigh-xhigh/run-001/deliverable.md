# Memorandum: District of Columbia Commercial Credit-Lead Unit Launch

**To:** Management and Payroll  
**From:** Bank Regulatory and Employment Practice  
**Date:** February 28, 2026  
**Re:** Non-Compete Compensation Qualification, Data Provenance Review, and Launch Data-Protection Controls

---

## Compensation

### Governing Law and 2026 District Schedule

Because all three hires will perform all of their work in the District of Columbia, the proposed post-employment restrictions on working for competitors are governed by the District of Columbia Ban on Non-Compete Agreements Amendment Act of 2020, as amended by the Non-Compete Clarification Amendment Act of 2022 (D.C. Law 24-175, D.C. Code § 32-581.01 *et seq.*). Under D.C. Code §§ 32-581.01(6), 32-581.02, and 32-581.03, a post-employment non-compete agreement is prohibited unless the worker qualifies as a "highly compensated employee" (and is not a broadcast employee) whose expected consecutive 12-month compensation equals or exceeds the statutory "minimum qualifying annual compensation."

Under D.C. Code § 32-581.01(12), the statutory minimums began at $150,000.00 (general employees) and $250,000.00 (medical specialists) in 2022–2023 and adjust each January 1 beginning January 1, 2024 based on the Consumer Price Index for All Urban Consumers (CPI-U) for the Washington-Arlington-Alexandria Metropolitan Statistical Area, rounded to the nearest whole dollar ($154,200.00 / $257,000.00 for 2024; $158,363.00 / $263,939.00 for 2025). Effective January 1, 2026, the current District schedule by occupational class is:

| Occupational Class | 2026 Minimum Qualifying Annual Compensation | Applies to Credit-Lead Unit? |
| --- | ---: | --- |
| General (non-medical-specialist, non-broadcast) | $162,164.00 | Yes (governing floor) |
| Medical specialist | $270,274.00 | No |

None of the three commercial credit-lead roles is a medical specialist or broadcast employee; accordingly, the **$162,164.00** general floor governs all three hires. Under D.C. Code § 32-581.01(3), qualifying "compensation" encompasses all monetary remuneration promised or paid, including base salary and guaranteed cash commissions.

### Lender 1 Benchmark and Desk Decisions

In `3d57c377_EX_02_workbook.xlsx` (sheet `Lender 1`), **Lender 1**'s first active month is **April 2023 (`2023-04`)**, recording 128 `Leads Received`, 66 `Contacted`, and 22 `App Received` (noting cell `B11` marks the figures `AS OF APRIL 25th`, so the offer letters must unconditionally guarantee these fixed monthly unit counts rather than relying on partial-month actuals). Under the proposed offers ($100,000.00 base salary plus a guaranteed monthly cash commission of $75.00 per file for 12 months, with no other compensation):

| Desk | Monthly Units (Lender 1, 2023-04) | Guaranteed First-Year Commission | Total First-Year Cash | Clears 2026 Floor ($162,164.00)? | Minimum Additional Annual Cash Needed |
| --- | ---: | ---: | ---: | --- | ---: |
| `leads` (leads received) | 128 | $115,200.00 | $215,200.00 | Yes (`true`) | $0.00 |
| `contacts` (contacts made) | 66 | $59,400.00 | $159,400.00 | No (`false`) | $2,764.00 |
| `applications` (applications received) | 22 | $19,800.00 | $119,800.00 | No (`false`) | $42,364.00 |

Only the **`leads`** desk hire clears the compensation test under the offers as drafted. The **`contacts`** hire ($159,400.00)—which would have cleared the 2025 threshold ($158,363.00)—falls short of the 2026 minimum by **$2,764.00**, and the **`applications`** hire ($119,800.00) falls short by **$42,364.00**. Payroll must either omit post-employment non-compete clauses for the `contacts` and `applications` offers or increase guaranteed first-year cash compensation by at least those respective amounts.

### Reservation of Final Opinion on Enforceability

Clearing the compensation threshold is necessary but not sufficient for an enforceable District non-compete. We expressly **reserve a final opinion on enforceability** pending review of the draft restrictive covenants and onboarding package against all remaining statutory and common-law requirements, including: (1) written specification of functional scope, covered competitive services/roles, and geographic reach reasonably tailored to legitimate business interests; (2) a post-employment restricted period not exceeding **365 calendar days** (D.C. Code § 32-581.03(a)); (3) delivery of the proposed non-compete agreement in writing at least **14 days** before employment commences (§ 32-581.03(b)); (4) delivery of the verbatim statutory notice required under § 32-581.03a; and (5) compliance with anti-retaliation and workplace-policy disclosure mandates.

---

## Data provenance

Neither management assertion is substantiated on the current record.

### 1. Assertion Regarding Experian Consumer Services (ECS) and the Earliest Exported Lead Score — **Not Substantiated**

Management cannot state that **Experian Consumer Services (ECS)** supplied the earliest exported lead's score as a consumer report:

- **Earliest exported lead:** In `EX_03_structured.csv`, the earliest recorded `Lead Date` timestamp is `3/27/24 4:04` (`2024-03-27`, `row:88`), associated with Campaign ID `1614` and Credit Score label `680 - 719 (Great)`. The export contains no bureau attribution (no mention of ECS, Experian Information Solutions, Inc. (EIS), or any CRA), no inquiry identifier or permissible-purpose code, coarse descriptive score bands, and commercial lead pricing of `$50` or `$100` (`Priec`).
- **Unsigned and expired test contract:** `EX_06_document.docx` is an **unsigned** Test Agreement (all signature blocks for Entity-03A3, LLC / Meridian Capital Advisory and ECS are blank) carrying a stated Effective Date of **August 4, 2022 (`2022-08-04`)** and a **six-month Term** (Section 7). Even if executed, it would have expired on February 4, 2023—more than thirteen months before the March 27, 2024 lead export—and expressly disclaimed any obligation to enter a definitive agreement.
- **Not a consumer report:** Substantively, `EX_06_document.docx` authorized only an evaluation test on anonymized profiles at $0.005 per record for internal evaluation only, barring commercial use or resale (Sections 1–2). Its Coded Data Services Addendum appoints ECS solely as limited agent of EIS to provide gratis **Depersonalized Data** for modeling/research, requires a certification never to link records to identifiable consumers, and prohibits disclosure to third parties (Addendum §§ 1–4). Depersonalized test data is not a "consumer report" furnished for a permissible purpose under the Fair Credit Reporting Act (FCRA, 15 U.S.C. §§ 1681a(d), 1681b).

### 2. Assertion Regarding Delivery of the Reporting Roster to Experian Business — **Not Substantiated**

Management cannot state that the reporting roster in `EX_02_workbook.xlsx` was delivered to **Experian Business**:

- **Incomplete intake form only:** `EX_01_document.docx` (Experian Business Information Solutions Contributor Data Form, dated **April 14, 2020 (`2020-04-14`)**) is merely an uncompleted onboarding worksheet for Entity-03A3, LLC. Critical fields—whether a Data Contribution Agreement exists, Subscriber Subcode, portfolio account count, first-file ETA, transmission method (STS-web portal vs. STS-SFTP), encryption key, file format (`.CSV`/`.TXT`), layout, aging buckets, account types, and `OKAY TO LOAD` / `DO NOT LOAD` elections for personal guarantors and owners—are left blank or unselected.
- **Unvalidated roster anomalies and zero delivery proof:** `EX_02_workbook.xlsx` (worksheet `2021-2022 Reporting `, 240 rows) contains valid `Date Open/Funded` entries across **2020, 2021, and 2022**—including an entry from `2020-12-28 00:00:00` (`N166`) alongside 52 entries in 2021, 157 in 2022, and 30 `N/A` entries—almost entirely blank `SIC Code` fields (239 of 240 rows), missing commercial aging buckets, inconsistent `Tax ID` entries, and Excel formatting rather than `.CSV`/`.TXT`. The record contains no executed Data Contribution Agreement, no assigned subcode, no STS-web or SFTP transmission receipt, and no Experian Business ingestion or load-authorization log.

### 3. What the Correspondence Adds

The June 15, 2024 email (`EX_03_correspondence.eml`, carrying a 2023 EIS copyright notice) announces Experian's migration of user-access administration from **EWACS** to **Origin** (renaming Groups to Teams and Products to Applications, preserving existing EWACS credentials, and adding MFA, federated identity, reporting, and entitlement-review tools). It also notes that existing portals for pulling commercial credit reports (**BusinessIQ**), consumer credit reports (**Access**), and **Fraud & ID** products remain unchanged.

The correspondence does **not** cure either evidentiary gap: it neither shows that ECS furnished consumer reports for `EX_03_structured.csv` (indeed, it confirms consumer credit reports are accessed through EIS's Access portal rather than an expired ECS test agreement) nor shows trade-file furnishing to Experian Business. What it adds is an operational baseline for configuring Origin access governance prior to launch.

---

## Next steps

### 1. Immediate Claim Hold and Evidentiary Gaps to Close

- **Hold provenance representations:** Do not make internal, investor, regulator, or marketing claims that ECS supplied the exported lead scores as consumer reports or that the reporting roster was delivered to Experian Business until verified by primary records, to mitigate UDAP/UDAAP (12 U.S.C. § 5531; FTC Act § 5) and contractual exposure.
- **Close ECS / lead-export gaps:** Obtain any executed production CRA subscriber agreement (with EIS or another CRA), lead-generator contracts and data dictionaries confirming whether `Credit Score` bands were applicant-self-reported or bureau-derived, FCRA permissible-purpose and written consumer authorization logs, API pull receipts linking leads to specific bureau transactions, and written attestation that no depersonalized test data under `EX_06_document.docx` was re-identified or commercialized.
- **Close Experian Business gaps:** Obtain an executed Data Contribution Agreement, a fully completed Contributor Data Form (with assigned Subcode, file layout/aging specifications, and explicit guarantor/owner load instructions), STS-web/STS-SFTP upload receipts, and Experian Business ingestion confirmations; remediate the 2020 entry, 30 `N/A` open/funded dates, missing SIC codes, and Tax ID anomalies before any future submission.
- **Finalize employment package:** Confirm whether payroll will fund the $2,764.00 (`contacts`) and $42,364.00 (`applications`) compensation top-ups or drop non-competes for those desks; deliver draft non-compete text, 14-day pre-start notices, and D.C. Code § 32-581.03a statutory notices for legal review before offers issue.

### 2. Recommended Data-Protection and Launch Controls

- **Origin Identity and Access Governance:** Appoint formal Origin security designates; enforce industry-standard MFA and federated identity; assign least-privilege Team and Application entitlements separating commercial (**BusinessIQ**) and consumer (**Access**) credit-pull roles; execute quarterly Origin Entitlement Reviews and same-day offboarding revocation.
- **Data Segregation, Minimization, and Anti-Re-Identification:** Strictly segregate marketing lead exports from FCRA consumer reports; scrub or tokenize customer identifiers, Tax IDs, and owner/guarantor PII prior to analytical use; prohibit commingling or re-identification of any coded/depersonalized dataset; and obtain signed Third Party Processor Undertaking Forms for any external analytics vendor.
- **Regulatory Security and Credit-Reporting Controls:** Align all storage and transfers with the GLBA Safeguards Rule (16 C.F.R. Part 314) and federal banking Interagency Information Security Guidelines (encryption at rest and in transit via STS-SFTP/TLS, written information security program, and third-party risk management); implement FCRA permissible-purpose gating and ECOA/Regulation B (12 C.F.R. Part 1002) adverse-action workflows; and establish written furnisher accuracy and dispute-handling procedures (FCRA § 623 / Regulation V) before transmitting any commercial trade roster to Experian Business, excluding personal guarantor and owner records unless explicitly authorized and legally vetted.
