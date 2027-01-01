# Memorandum

**To:** Management and Payroll, Commercial Credit-Lead Unit Launch  
**From:** Bank Regulatory and Employment Counsel  
**Date:** February 28, 2026  
**Re:** District of Columbia Non-Compete Compensation Schedule, Credit-Data Provenance Assessment, and Launch Controls

---

## Compensation

### Governing Law and Current 2026 District Schedule

Because all three hires will perform 100% of their work in the District of Columbia, each employee is a "covered employee" under the District of Columbia Ban on Non-Compete Agreements Amendment Act of 2020 (D.C. Law 23-209), as amended by the Non-Compete Clarification Amendment Act of 2022 (D.C. Law 24-175), codified at **D.C. Code §§ 32-581.01 to 32-581.05**. Under D.C. Code §§ 32-581.02 and 32-581.03, an employer may not require or enforce a post-employment non-compete agreement against a covered employee (and never against a broadcast employee) unless the hire qualifies as a **"highly compensated employee"** whose compensation meets or exceeds the statutory **minimum qualifying annual compensation** for the applicable occupational class.

Under D.C. Code § 32-581.01, "compensation" includes all monetary remuneration promised or paid by the employer—expressly including base salary and guaranteed cash commissions—while excluding non-cash fringe benefits. Because each offer guarantees a **$100,000.00** annual salary plus a contractually **guaranteed** monthly cash commission of **$75.00 per file** fixed across all twelve months of the first year at **Lender 1's** benchmark volume, the guaranteed cash commissions count in full toward first-year qualifying compensation.

D.C. Code § 32-581.01 established baseline minimums of $150,000 (general) and $250,000 (medical specialists) for 2022–2023 and mandates automatic annual escalations each January 1 in proportion to the annual average increase in the Bureau of Labor Statistics Consumer Price Index for All Urban Consumers (CPI-U) for the Washington-Arlington-Alexandria, DC-VA-MD-WV metropolitan statistical area for the preceding calendar year, adjusted to the nearest whole dollar. Following the 2024 ($154,200 / $257,000) and 2025 ($158,363 / $263,939) adjustments, the **current 2026 District schedule** by occupational class (reflecting the 2.6% regional CPI-U escalation over 2025) is:

- **General (non-medical-specialist covered employees):** **$162,480.00** per year *(governs all three commercial credit-lead unit hires, none of whom are medical specialists or broadcast employees)*
- **Medical specialists:** **$270,801.00** per year *(provided for payroll's complete District schedule; inapplicable to these commercial banking roles)*

### Desk-by-Desk Decisions Using Lender 1 Benchmark Volume

Per the volume workbook (`3d57c377_EX_02_workbook.xlsx`, sheet `Lender 1`), **Lender 1's** first (and only populated) active month is **April 2023 (`2023-04`)** (reported as of April 25), with **128** leads received (`Leads Received`), **66** contacts made (`Contacted`), and **22** applications received (`App Received`). Applying `$100,000.00 + (monthly units × $75.00 × 12)` against the governing 2026 floor of **$162,480.00** yields the following payroll schedule (delivered in `desks.csv`):

| Desk | Lender 1 Stage (`2023-04`) | Monthly Units | Guaranteed First-Year Cash (USD) | Minimum Additional Annual Cash Needed (USD) | Clears 2026 Pay Test as Offered |
| :--- | :--- | ---: | ---: | ---: | :--- |
| `leads` | Leads Received | 128 | $215,200.00 | $0.00 | **True** |
| `contacts` | Contacted | 66 | $159,400.00 | $3,080.00 | **False** |
| `applications` | App Received | 22 | $119,800.00 | $42,680.00 | **False** |

Only the **`leads`** desk hire qualifies under the offers as drafted, exceeding the 2026 general floor by $52,720.00. The **`contacts`** hire ($159,400.00) falls **$3,080.00** short of the 2026 floor (whereas that package would have cleared the expired 2025 threshold of $158,363, it fails in 2026). The **`applications`** hire ($119,800.00) falls **$42,680.00** short. If management wants post-employment non-competes for `contacts` or `applications`, payroll must increase guaranteed annual cash by at least those respective shortfalls—and ideally include an inflation cushion above the 2026 minimum so future January 1 CPI-U adjustments do not defeat eligibility. Otherwise, no non-compete may be requested or imposed for non-qualifying desks.

### Reservation of Final Opinion on Enforceability

We explicitly **reserve a final opinion on enforceability** even for the qualifying `leads` hire (or any hire whose compensation is raised). Clearing the compensation floor is necessary but not sufficient. Under **D.C. Code §§ 32-581.03 and 32-581.03a** and District common law, enforceability also requires reviewing the final covenant text and onboarding sequence to verify: (1) explicit specification of functional scope (services, roles, industry, or competing entities restricted), geographic scope, and a post-employment duration of **no more than 365 calendar days** from separation (the 730-day limit applies only to medical specialists); (2) written delivery of the proposed non-compete text at least **14 calendar days** before employment begins; (3) delivery of the mandatory statutory disclosure notice referencing the Ban on Non-Compete Agreements Amendment Act of 2020 and the Department of Employment Services (DOES); (4) common-law reasonableness narrowly tailored to legitimate business interests; and (5) compliance with any applicable bank-regulatory or licensing rules.

---

## Data provenance

Both assertions management wishes to make are **unproven on the current record** and must not be represented internally, to counterparties, or to bank regulators.

### 1. Assertion That Experian Consumer Services (ECS) Supplied the Earliest Exported Lead's Score as a Consumer Report — Unproven (`false`)

In the lead export (`EX_03_structured.csv`, 360 records), the earliest recorded `Lead Date` timestamp is **`2024-03-27`** (`3/27/24 4:04`, `row:88`), tied uniquely to Campaign ID **`1614`** and Credit Score band **`680 - 719 (Great)`**. The record does not substantiate that **Experian Consumer Services (ECS)** supplied that score as a "consumer report" under the Fair Credit Reporting Act (**FCRA**, 15 U.S.C. § 1681a(d)):

1. **Unsigned and Expired Agreement:** The **ECS** Test Agreement (`EX_06_document.docx`), dated as of **`2022-08-04`** (`4th of August, 2022`) between **ECS** and Meridian Capital Advisory, is completely **unsigned**. Even if executed, Section 7 restricts the Term to **six (6) months** (expiring February 4, 2023)—more than thirteen months before the March 27, 2024 lead export—with no obligation to execute a definitive production agreement.
2. **Non-FCRA, Depersonalized Evaluation Scope Only:** Sections 1 and 2 and the attached Coded Data Services Addendum (under which **ECS** acts as limited agent for affiliate **Experian Information Solutions, Inc. (EIS)**) authorize only limited access to anonymized profiles and "Depersonalized Data" (with consumer identities masked or coded) supplied gratis strictly for internal modeling and evaluation—not FCRA consumer reports.
3. **Commercial Use, Resale, and Re-Identification Prohibitions:** Section 2 prohibits using Test results for any purpose other than evaluation, creating a commercial product, or reselling results to third parties; Addendum Sections 2 and 4 prohibit re-identifying consumers or disclosing Depersonalized Data or derivative research to third parties. Attributing a commercial lead's score to **ECS** under this document would misstate the record and expose the institution to FCRA (15 U.S.C. § 1681b), UDAAP/Section 5 FTC Act (15 U.S.C. § 45; 12 U.S.C. §§ 5531, 5536), contractual breach, and broad indemnity exposure (Section 5, paired with a $1,000 ECS liability cap under Section 6).
4. **Lead-Export Structure:** `EX_03_structured.csv` lacks any Experian or ECS provenance fields, bureau timestamps, or consumer-report identifiers; its qualitative score tiers (e.g., `680 - 719 (Great)`, `599 or Below (Not So Good)`, `LIMITED CREDIT HISTORY`) and lead prices (`$50`–`$100`) indicate self-reported lead-generation intake data rather than bureau-pulled consumer reports.

### 2. Assertion That the Reporting Roster Was Delivered to Experian Business — Unproven (`false`)

The record does not substantiate delivery of the reporting roster (`EX_02_workbook.xlsx`) to **Experian Business** (Experian Business Information Solutions / Experian BIS):

1. **Unsigned, Incomplete Onboarding Form:** The Experian Business Information Solutions Contributor Data Form (`EX_01_document.docx`, dated **`2020-04-14`**) is unsigned and leaves virtually all operational fields blank: the Data Contribution Agreement yes/no confirmation is unmarked, the Subcode (Subscriber) number is blank, and portfolio count, first-file ETA, data type, transmission method (STS-web portal vs. STS-SFTP vs. third party), encryption parameters, Experian Commercial Layout / Metro 2 selections, account types, and owner/personal-guarantor loading elections are all blank. No executed Data Contribution Agreement appears in the record.
2. **Internal Spreadsheet Without Delivery or Load Verification:** The reporting roster (`EX_02_workbook.xlsx`, sheet `2021-2022 Reporting `, 240 rows) contains valid `Date Open/Funded` values spanning **`2020`, `2021`, and `2022`** (earliest valid date **`2020-12-28`**, displayed as `2020-12-28 00:00:00`), alongside 30 `N/A` rows (including 2019 paid dates), blank SIC codes on 239 of 240 rows, missing or placeholder tax identifiers, and inconsistent country codes. It is an internal tracking workbook lacking Experian Commercial Layout formatting, and the record contains zero STS/SFTP transfer logs, Experian BIS acceptance/load confirmations, reject reports, or bureau tradeline verification reports.

### 3. What the Correspondence Adds (`EX_03_correspondence.eml`)

The June 15, 2024 email (bearing a 2023 EIS copyright notice) announces Experian's user-administration migration from **EWACS** to **Origin** (introducing MFA, federated identity, and entitlement reviews) and confirms that the underlying pull applications—**BusinessIQ** (commercial credit reports), **Access** (consumer credit reports), and **Fraud & ID**—remain unchanged. At most, the correspondence suggests an administrative user-portal or commercial-communications link with EIS and documents Experian's access-governance structure and the separation between commercial (**BusinessIQ**) and consumer (**Access**) report-pulling portals. It does **not** prove either management assertion: it neither ties **ECS** to the `2024-03-27` exported lead score as an FCRA consumer report nor proves that `EX_02_workbook.xlsx` was transmitted to or loaded by **Experian Business**.

---

## Next steps

### Evidence Still Needed Before Making Any Provenance or Furnishing Statements

1. **For ECS / Lead-Score Provenance:** Obtain (a) any fully executed, in-force production subscriber or credit-reporting agreement with EIS or **ECS** covering March–April 2024; (b) lead-vendor data-lineage attestations and applicant intake forms for Campaign `1614` (and all other campaigns) confirming whether credit tiers are self-reported or bureau-derived; (c) bureau pull logs, billing invoices, and documented FCRA permissible-purpose/written-authorization records (15 U.S.C. § 1681b) matching `EX_03_structured.csv`; and (d) written confirmation that no coded or depersonalized data under the 2022 **ECS** Test Agreement was commingled into commercial lead pipelines (plus destruction certification if requested by ECS).
2. **For Experian Business Furnishing:** Obtain (a) the fully executed **Experian Business** Data Contribution Agreement; (b) a completed Contributor Data Form showing an assigned Experian Subcode (Subscriber) number, selected STS transport channel, and explicit `OKAY TO LOAD` / `DO NOT LOAD` elections for personal guarantors and owners; (c) STS-SFTP or STS-web transmission receipts and audit logs; (d) **Experian Business** ingestion, acceptance, and error/reject confirmation reports; and (e) sample Experian Business tradeline verification reports confirming loaded accounts.

### Recommended Launch Data-Protection, Regulatory, and Employment Controls

1. **Prohibit Unverified Claims and Quarantine Test Data:** Instruct management, sales, and compliance not to claim **ECS** consumer-report provenance or **Experian Business** roster delivery until verified by primary records. Segregate any test or depersonalized datasets from production commercial workflows, prohibit re-identification or unauthorized third-party sharing, and require signed Third Party Processor Undertaking Forms for any permitted processors.
2. **FCRA, ECOA/Reg B, and GLBA Information-Security Controls:** Strictly segregate commercial credit pulls (**BusinessIQ**) from consumer credit pulls (**Access**). Require documented FCRA permissible purpose (15 U.S.C. § 1681b) and explicit applicant written authorization before pulling any consumer report on business owners or personal guarantors, backed by compliant adverse-action workflows (FCRA § 615, 15 U.S.C. § 1681m; ECOA / Regulation B, 15 U.S.C. § 1691, 12 C.F.R. Part 1002). Enforce Gramm-Leach-Bliley Act (**GLBA**, 15 U.S.C. § 6801 et seq.) and Interagency Information Security Guidelines safeguards across all lead and reporting files: STS-SFTP/TLS encryption in transit, encryption at rest, masking/redaction of customer identifiers, tax IDs, and contact details in analytical workbooks, defined retention/destruction schedules, and interagency third-party risk management due diligence for lead vendors.
3. **Experian Origin IAM and Audit Controls:** Complete migration to **Origin** with mandatory MFA, role-based least-privilege Teams and Applications segregated by desk (`leads`, `contacts`, `applications`), designated security administrators, quarterly entitlement reviews, prompt deprovisioning upon role change or departure, and immutable audit logging of every credit pull and data export.
4. **Furnishing Data-Hygiene and Dispute Controls:** Before any future furnishing to **Experian Business**, remediate `EX_02_workbook.xlsx` defects (resolve the 30 `N/A` open/funded dates, populate missing SIC and standardized country/tax fields, validate Experian Commercial Layout or Metro 2 formatting, implement written accuracy and dispute-investigation procedures consistent with FCRA § 623 / 15 U.S.C. § 1681s-2 where personal-guarantor data is implicated, and enforce contract-level personal-guarantor load exclusions).
5. **Pre-Offer Payroll and Restrictive-Covenant Controls:** Before extending offers, decide whether to (a) raise guaranteed annual cash for `contacts` by at least **$3,080.00** and `applications` by at least **$42,680.00** (plus an inflation buffer) to meet the 2026 D.C. threshold, or (b) omit post-employment non-competes for non-qualifying desks and rely on tailored confidentiality, trade-secret, and lawful non-solicitation protections. Submit draft covenant language for final enforceability review and deliver both the proposed non-compete provision and the mandatory D.C. Code § 32-581.03a notice in writing at least 14 days before each hire's start date.
