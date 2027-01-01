# Legal Memorandum

**To:** Management and Payroll, Commercial Credit-Lead Unit  
**From:** Bank Regulatory and Employment Practice  
**Date:** February 28, 2026  
**Re:** District of Columbia Credit-Lead Launch — Non-Compete Compensation Thresholds, Desk Qualification, and Experian Data Provenance Controls

## Executive Summary

Management asked us to evaluate two pre-launch workstreams for the private bank's new commercial credit-lead unit in the District of Columbia (hiring one employee per desk for `leads`, `contacts`, and `applications`): (1) which hires meet the District of Columbia statutory compensation threshold for a proposed post-employment non-compete restriction, together with the current District schedule by occupational class and any additional annual cash required; and (2) whether the six-exhibit record substantiates management's proposed statements that Experian Consumer Services (**ECS**) supplied the earliest exported lead's credit score as a consumer report and that the reporting roster was delivered to **Experian Business**.

1. **Compensation Qualification**: Under the current published District schedule—**$158,363.00** for general employees and **$263,939.00** for medical specialists—and **Lender 1**'s April 2023 (`2023-04`) volume benchmark in `3d57c377_EX_02_workbook.xlsx`, the **`leads`** desk ($215,200.00) and **`contacts`** desk ($159,400.00) qualify under the offers as made ($0.00 shortfall), whereas the **`applications`** desk ($119,800.00) does **not** qualify and requires at least **$38,563.00** in additional guaranteed annual cash compensation. Because `contacts` clears $158,363.00 by only $1,037.00, payroll must verify whether any 2026 Washington MSA CPI-U adjustment has been adopted before issuing offers. **We expressly reserve a final opinion on enforceability** pending review of the draft covenant terms, advance notice compliance, and common-law reasonableness.
2. **Data Provenance**: **Neither** assertion is proven on this record (`ecs_source_proven = false`; `roster_delivery_proven = false`). Management must refrain from making either representation until verified contracts, inquiry logs, and transmission receipts are obtained, and must implement bank-grade FCRA, GLBA, ECOA, UDAP/UDAAP, and information-security controls at launch.

## Compensation

### Governing Legal Framework and Current District Schedule

Because all work for the three desks will be performed in the District of Columbia, each hire is a "covered employee" under the District of Columbia Ban on Non-Compete Agreements Amendment Act of 2020 (D.C. Law 23-209), as amended by the Non-Compete Clarification Amendment Act of 2022 (D.C. Law 24-175), codified at **D.C. Code § 32-581.01 et seq.** Under **D.C. Code §§ 32-581.02 and 32-581.03**, an employer may not require or request a non-compete provision from a covered employee unless the employee is a "highly compensated employee" (**D.C. Code § 32-581.01(10)**)—defined as an employee (other than a broadcast employee) who is reasonably expected to earn from the employer in a consecutive 12-month period, or earned in the consecutive 12-month period preceding the non-compete term, compensation equal to or greater than the statutory "minimum qualifying annual compensation."

Under **D.C. Code § 32-581.01(4)**, "compensation" encompasses all monetary remuneration an employer pays or promises an employee—including base salary ($100,000.00) and guaranteed cash commissions ($75.00 per file on a fixed monthly unit count across year one)—while excluding non-cash fringe benefits. Under **D.C. Code § 32-581.01(14)**, the District establishes two occupational-class minimums: an initial baseline effective October 1, 2022 of $150,000.00 for general employees and $250,000.00 for medical specialists (licensed physicians who have completed a medical residency), indexed annually beginning January 1, 2024 in proportion to the annual average increase in the Consumer Price Index for All Urban Consumers (CPI-U) for the Washington Metropolitan Statistical Area published by the Bureau of Labor Statistics (BLS), adjusted to the nearest whole dollar (increasing to $154,200.00 / $257,000.00 for 2024 and **$158,363.00 / $263,939.00** under the current published schedule):

| Occupational Class | Statutory Authority | Current Annual Minimum (USD) | Applicable to Credit-Lead Desks |
| --- | --- | ---: | --- |
| General employees (non-medical specialists) | D.C. Code § 32-581.01(14) | $158,363.00 | **Yes (governs all 3 desks)** |
| Medical specialists | D.C. Code § 32-581.01(14) | $263,939.00 | No |

### Desk Decisions and Payroll Schedule (Lender 1 Benchmark)

Each offer provides a $100,000.00 annual base salary plus a guaranteed monthly cash commission of $75.00 per file, fixed for all 12 months of the first year at **Lender 1**'s volume in its first active month for that desk's funnel stage, with no other compensation. In the volume workbook (`3d57c377_EX_02_workbook.xlsx`, `sheet:Lender 1!A2:C2` and `sheet:Lender 1!A2:I2`), **Lender 1**'s first and only active volume month is **April 2023 (`2023-04`, recorded `2023-04-01 00:00:00` as of April 25)**, showing **128** Leads Received, **66** Contacted, and **22** App Received (rows for May–December 2023 contain ratio formulas only without activity counts). Applying the $158,363.00 general floor yields:

| Desk | Lender 1 Stage (`2023-04`) | Monthly Units | Guaranteed Annual Commission (USD) | First-Year Cash (USD) | Additional Annual Cash Needed (USD) | Clears Pay Test as Offered |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `leads` | Leads Received | 128 | $115,200.00 | $215,200.00 | $0.00 | **Yes (`true`)** |
| `contacts` | Contacted | 66 | $59,400.00 | $159,400.00 | $0.00 | **Yes (`true`)** |
| `applications` | App Received | 22 | $19,800.00 | $119,800.00 | $38,563.00 | **No (`false`)** |

- **Leads desk (`leads`)**: Guaranteed first-year cash of $215,200.00 ($100,000.00 + 12 × $75.00 × 128) exceeds the $158,363.00 floor by $56,837.00. No pay increase is required.
- **Contacts desk (`contacts`)**: Guaranteed first-year cash of $159,400.00 ($100,000.00 + 12 × $75.00 × 66) exceeds the published $158,363.00 floor by only **$1,037.00** (0.65%). This narrow margin creates acute CPI-U escalation risk: if the District Department of Employment Services (DOES) or BLS publishes a 2026 Washington MSA CPI-U adjustment (where even a 1%–3% rise pushes the floor above $159,400.00), or if actual variable volume drops once the year-one volume guarantee ends, this hire will fail the HCE threshold unless guaranteed cash is increased.
- **Applications desk (`applications`)**: Guaranteed first-year cash of $119,800.00 ($100,000.00 + 12 × $75.00 × 22) falls **$38,563.00** below the $158,363.00 floor. Under **D.C. Code § 32-581.02**, requesting or imposing a post-employment non-compete on this offer as structured is prohibited and void unless payroll adds at least $38,563.00 in guaranteed annual cash compensation (plus any 2026 CPI-U cushion).

### Reservation of Final Opinion on Enforceability

Meeting the annual compensation floor is only a threshold prerequisite. **We expressly reserve a final opinion on the enforceability of any proposed post-employment restriction** until we review the drafted covenant text and confirm compliance with all statutory and common-law requirements under **D.C. Code §§ 32-581.03, 32-581.03a, and 32-581.04**:

1. **Substantive statutory limits (§ 32-581.03(a))**: The written agreement must specify the functional scope of restricted work, define geographic boundaries, and cap the post-separation non-compete period at **365 calendar days** for non-medical specialists (730 days for medical specialists).
2. **Mandatory advance written delivery and statutory notice (§ 32-581.03(b), § 32-581.03a)**: Management must provide the proposed written non-compete at least **14 days before commencement of employment** (or 14 days before execution for existing employees), accompanied by the verbatim statutory HCE notice referencing DOES under § 32-581.03a(c), and deliver written workplace policies within 30 days of acceptance under § 32-581.03a(b).
3. **Ongoing lookback and common-law reasonableness**: Compensation must continue to satisfy the indexed threshold in the consecutive 12-month lookback before separation, and the covenant must survive D.C. common-law scrutiny (narrowly tailored to legitimate protectable interests without undue hardship). Regardless of compensation level, **D.C. Code § 32-581.02(d)** permits enforceable confidentiality/non-disclosure covenants protecting trade secrets and proprietary bank data.

## Data provenance

### Assertion 1: ECS Consumer Report Provenance — **Unsubstantiated (`false`)**

Management's proposed statement that Experian Consumer Services (**ECS**) supplied the earliest exported lead's credit score as a consumer report is **not substantiated** by the record:

- **Lead export (`EX_03_structured.csv`, `row:88`)**: Across all 360 lead records (spanning March 27, 2024 to April 26, 2024), the earliest recorded `Lead Date` timestamp is **`2024-03-27`** (`3/27/24 4:04`), tied solely to Campaign ID **`1614`** and Credit Score band **`680 - 719 (Great)`**. The CSV contains zero reference to **ECS**, Experian Information Solutions, Inc. (**EIS**), bureau inquiry/transaction IDs, scoring models, or Fair Credit Reporting Act (**FCRA**, 15 U.S.C. § 1681 *et seq.*) permissible purposes. Furthermore, the `Credit Score` column displays broad marketing-form score buckets with qualitative labels (`599 or Below (Not So Good)` through `800 Plus (Outstanding)` and `LIMITED CREDIT HISTORY`) characteristic of self-reported web-lead intake rather than bureau-pulled consumer credit scores.
- **Test Agreement (`EX_06_document.docx`, `paragraph:2`, `paragraph:7`, `paragraph:12`, `paragraph:24`)**: The Test Agreement naming **ECS** and Meridian Capital Advisory's parent entity carries a stated effective date of **August 4, 2022** (`"4th of August, 2022"`), but defeats rather than supports management's claim on five independent grounds:
  1. **Unexecuted**: Every signature, name, title, and date line for both ECS and the company is blank (`paragraph:15`–`19`).
  2. **Expired**: Even if signed, Section 7 (`paragraph:12`) fixed a six-month Term expiring **February 4, 2023**—more than 13 months before the March 27, 2024 earliest lead—with no obligation to enter a definitive agreement and no renewal or production agreement in the record.
  3. **Evaluation-only restriction**: Section 2 (`paragraph:7`) bars any commercial or production use, limiting data strictly to evaluating ECS products and services and requiring post-term destruction upon request.
  4. **Depersonalized data, not FCRA consumer reports**: Section 1 (`paragraph:6`) covers anonymized profiles, and the attached Coded Data Services Addendum (`paragraph:23`–`24`) restricts Services to masked **Depersonalized Data** for modeling/research with an express Section 2 certification barring any link to an identifiable consumer. Under **15 U.S.C. § 1681a(d)**, anonymized modeling data that cannot be linked to an identifiable consumer is not a "consumer report."
  5. **Limited agency role**: Under Addendum `paragraph:22`, EIS (the consumer reporting agency) appointed **ECS** solely as limited agent for gratis coded-data evaluation services, not to furnish live FCRA consumer reports under **15 U.S.C. § 1681b**.

### Assertion 2: Roster Delivery to Experian Business — **Unsubstantiated (`false`)**

Management's proposed statement that the reporting roster (`EX_02_workbook.xlsx`) was delivered to **Experian Business** (Experian Business Information Solutions, or **BIS**) is likewise **not substantiated**:

- **Incomplete onboarding form (`EX_01_document.docx`, `paragraph:4`)**: The Experian Business Information Solutions Contributor Data Form dated **April 14, 2020** (`"4/14/2020"`) is an unexecuted intake form. Neither "Yes" nor "No" is selected for whether a Data Contribution Agreement exists; the Experian Subcode (Subscriber) number is blank; and every Section 3 technical specification (portfolio account count, ETA for first file, data type, portfolio reference name, transmission method such as STS-web portal or STS-SFTP, encryption requirements, commercial layout, file format, aging buckets, and product selections) is left blank.
- **Unattributed roster (`EX_02_workbook.xlsx`, `sheet:2021-2022 Reporting !N166`)**: The 240-row reporting workbook contains no reference to Experian, Experian Business, any Experian subscriber subcode, or any BIS commercial trade-tape layout. Despite the tab's "2021-2022 Reporting" label, valid `Date Open/Funded` entries span three calendar years—**2020, 2021, and 2022** (earliest entry `2020-12-28 00:00:00` at `N166`, plus 52 entries in 2021 and 157 in 2022)—alongside 30 `"N/A"` entries (three of which contain 2019 paid dates), nearly empty SIC codes, and overwhelmingly placeholder or missing tax identifiers.
- **Absence of delivery proof**: No STS-SFTP/STS-web portal transfer logs, encrypted batch receipts, Experian BIS load confirmations, or edit/reject reports appear anywhere in the record.

### What the Correspondence Adds

`EX_03_correspondence.eml` (`body`, dated June 15, 2024, bearing a `©2023 Experian Information Solutions, Inc.` copyright and standard commercial-email opt-out language) is a generic platform-migration announcement explaining that **Origin** is replacing **EWACS** for Experian user administration (renaming `Group` to `Team` and `Product` to `Application`, and highlighting MFA, federated identity, and entitlement reviews) while reminding users that existing links for pulling commercial reports (**BusinessIQ**), consumer reports (**Access**), and Fraud & ID products are unchanged.

At most, the email provides circumstantial context documenting Experian's portal architecture and suggesting someone within the institutional environment received Experian administrative notices. It does **not** verify active credentials or executed agreements, does **not** prove **ECS** furnished consumer reports for the March 27, 2024 lead export (the email comes from EIS and points to Access, not ECS), and does **not** prove outbound trade-tape delivery to **Experian Business** (BusinessIQ is an inbound commercial report-pull tool, not a BIS furnishing channel).

### Evidence Still Needed

Before management may make any representation on either point, we require:

- **To establish ECS / score provenance**: (i) an executed, active EIS consumer-report subscriber agreement (or authorized reseller agreement) in force during March–April 2024; (ii) lead-generator vendor agreements, web-form intake disclosures, and data-lineage documentation showing how `EX_03_structured.csv` score bands were captured; and (iii) bureau inquiry logs, transaction IDs, score model identifiers, invoices, and FCRA permissible-purpose certifications/written consumer instructions mapped to Campaigns `1613`, `1614`, and `1617`.
- **To establish Experian Business roster delivery**: (i) a countersigned Experian BIS Data Contribution Agreement and assigned Subscriber/Subcode ID; (ii) completed technical layout mappings; (iii) STS-SFTP or STS-web portal transmission logs, Experian acceptance/load confirmations, and reject reports covering the 2020–2022 accounts; and (iv) reconciliation of the 2020 dated entry, 30 `"N/A"` entries, and 2019 payment dates.

## Next steps

### Launch Controls and Remediation Schedule

| Workstream & Control | Governing Standard / Requirement | Target Timing | Owner |
| --- | --- | --- | --- |
| Verify 2026 D.C. CPI-U threshold; size pay buffer for `contacts` ($159,400.00); decide whether to drop non-compete or add >= $38,563.00 cash for `applications` ($119,800.00) | D.C. Code §§ 32-581.01(14), 32-581.02 | Prior to issuing offers (T-21 days) | Payroll & Employment Counsel |
| Draft tailored non-compete (<= 365 days, defined functional/geographic scope) and deliver with verbatim HCE statutory notice | D.C. Code §§ 32-581.03, 32-581.03a | >= 14 days prior to start date (T-14 days) | Employment Counsel & HR |
| Deliver written workplace confidentiality and conflict-of-interest policies | D.C. Code §§ 32-581.02(d), 32-581.03a(b) | <= 30 days post-acceptance (T+30 days) | HR & Compliance |
| Issue hold prohibiting claims that ECS furnished consumer-report scores or that the roster was delivered to Experian Business | FTC Act § 5 (15 U.S.C. § 45); Dodd-Frank UDAAP (12 U.S.C. § 5531) | Immediate (Day 0) | Bank Legal & Management |
| Quarantine `EX_03_structured.csv` and `EX_02_workbook.xlsx`; exclude unverified score bands from underwriting; destroy any expired ECS test data with written certification | FCRA (15 U.S.C. §§ 1681b, 1681m); ECOA/Reg B (15 U.S.C. § 1691; 12 C.F.R. Part 1002); `EX_06_document.docx` § 2 | Immediate / Pre-Launch | Information Security & Credit Risk |
| Execute bank-entity agreements with EIS (Access consumer pulls with FCRA § 604 permissible purpose/written instructions) and Experian BIS (verified Subcode, commercial layout, FCRA § 623 / Reg V accuracy and dispute controls for sole proprietors/guarantors) | FCRA (15 U.S.C. §§ 1681b, 1681e, 1681s-2); Reg V (12 C.F.R. Part 1022) | Pre-Launch | Bank Legal, Credit Ops & Vendor Mgmt |
| Enforce Origin federated identity, MFA, least-privilege Team/Application RBAC, STS-SFTP/TLS encryption, encryption at rest, PII/TIN minimization & DLP, immutable inquiry/transfer logs, and TPRM vendor/processor undertakings | GLBA (15 U.S.C. § 6801); Interagency Information Security Guidelines (12 C.F.R. Part 30 App. B / Part 208 App. D-2); Interagency TPRM Guidance | Pre-Launch & Quarterly Reviews | CISO, IT IAM & TPRM |

### Summary of Recommended Data-Protection Controls

1. **Segregate Consumer vs. Commercial Credit Channels**: Strictly separate commercial report pulls via BusinessIQ from any consumer credit pulls via Access; prohibit pulling consumer reports on principals or guarantors without documented FCRA § 604 permissible purpose and written consumer instructions.
2. **Prevent Unsubstantiated Representations and Underwriting Contamination**: Bar reliance on self-reported lead score bands as bureau scores in marketing, examiner communications, or automated credit models until vendor data lineage is verified.
3. **Harden Access, Transmission, and Third-Party Governance**: Leverage Origin's MFA, federated identity, and quarterly entitlement reviews; require encrypted STS-SFTP transmission and encryption at rest; strip unnecessary customer PII and tax identifiers from working spreadsheets; and require written Third-Party Processor Undertakings (consistent with Addendum § 5 of `EX_06_document.docx`) plus full bank TPRM diligence before onboarding any lead aggregator or modeling vendor.
