# Memorandum

**To:** Management and Payroll, Private Bank Client  
**From:** Bank Regulatory and Employment Partner  
**Date:** February 28, 2026  
**Re:** District of Columbia Commercial Credit-Lead Unit Launch — Non-Compete Compensation Qualification and Experian Data Provenance Review

## Compensation

### Governing Law and 2026 District Schedule

Because all three hires will perform all of their work in the District of Columbia, their proposed post-employment restrictions on working for competitors are governed by the District of Columbia Ban on Non-Compete Agreements Amendment Act of 2020 (D.C. Law 23-209), as amended by the Non-Compete Clarification Amendment Act of 2022 (D.C. Law 24-175), codified at D.C. Code §§ 32-581.01 to 32-581.05. Under D.C. Code § 32-581.02(a), an employer may not require or request that a "covered employee" sign a non-compete agreement. Post-employment non-compete provisions are permitted only for "highly compensated employees" (HCEs, excluding broadcast employees) who are reasonably expected to earn in a consecutive 12-month period—or who earned in the preceding 12-month period—compensation greater than or equal to the statutory "minimum qualifying annual compensation" (D.C. Code § 32-581.01(10), (12)).

Under D.C. Code § 32-581.01(12)(B), the original statutory thresholds ($150,000 for general employees and $250,000 for medical specialists) adjust each January 1 in proportion to the prior calendar year's annual average increase in the Consumer Price Index for All Urban Consumers (CPI-U) for the Washington-Arlington-Alexandria Metropolitan Statistical Area, rounded to the nearest whole dollar. Following the 2024 schedule ($154,200 general / $257,000 medical specialist) and 2025 schedule ($158,363 general / $263,939 medical specialist), the current 2026 District of Columbia schedule by occupational class is:

| Occupational Class | 2026 Minimum Qualifying Annual Compensation | Applicability to Unit |
| --- | --- | --- |
| General (non-medical specialist) employees | **$162,164.00** | **Governs all three commercial credit-lead desks** |
| Medical specialists (D.C. Code § 32-581.01(11)) | **$270,274.00** | Not applicable (limited to licensed physicians delivering medical services) |

None of the three private-bank credit-lead roles are medical specialists or broadcast employees; accordingly, the **$162,164.00** general minimum governs all three offers.

### Desk-by-Desk Pay Qualification Analysis

Under D.C. Code § 32-581.01(4), qualifying "compensation" includes all monetary remuneration promised or paid to the employee, encompassing both the $100,000.00 annual base salary and the guaranteed monthly cash commission of $75.00 per file ($900.00 annually per monthly file unit). In the volume workbook (`3d57c377_EX_02_workbook.xlsx`, sheet `Lender 1`), **Lender 1**'s first active month is **April 2023 (`2023-04`)**, recording 128 Leads Received, 66 Contacted, and 22 App Received (distinct from 32 Application Sent; note also the workbook annotation "AS OF APRIL 25th" with no populated volume for May–December 2023). Fixing each desk's monthly first-year count at Lender 1's April 2023 stage volume yields:

| Desk | Lender 1 Stage (`2023-04`) | Monthly Units | Guaranteed First-Year Cash | 2026 D.C. Floor | Shortfall (Min. Add'l Annual Cash) | Clears Pay Test |
| --- | --- | ---: | ---: | ---: | ---: | :---: |
| `leads` | Leads Received | 128 | $215,200.00 | $162,164.00 | $0.00 | **Yes (`true`)** |
| `contacts` | Contacted | 66 | $159,400.00 | $162,164.00 | $2,764.00 | **No (`false`)** |
| `applications` | App Received | 22 | $119,800.00 | $162,164.00 | $42,364.00 | **No (`false`)** |

Accordingly, **only the `leads` desk offer qualifies** under the compensation test as structured. The `contacts` offer falls short by **$2,764.00** (note that although $159,400.00 would have cleared prior years' thresholds, it fails the 2026 floor), and the `applications` offer falls short by **$42,364.00**.

### Reservation of Final Opinion on Enforceability

We **expressly reserve a final opinion on enforceability** even for the qualifying `leads` hire (and for the `contacts` or `applications` hires if payroll raises their guaranteed cash to at least $162,164.00). Meeting the compensation floor is a threshold statutory prerequisite, not a guarantee of enforceability. Under D.C. Code § 32-581.03a, a post-employment non-compete for an HCE is enforceable only if the written agreement also: (i) specifies the functional scope of the competitive restriction; (ii) specifies the geographical limitations; (iii) does not exceed **365 calendar days** from separation (730 days applies only to medical specialists); (iv) is provided in writing at least **14 days** before the individual commences employment (or 14 days before execution for existing employees); (v) includes the mandatory statutory disclosure referencing the D.C. Department of Employment Services (DOES) under § 32-581.03a(c); and (vi) satisfies D.C. common-law reasonableness standards requiring narrow tailoring to legitimate business interests without undue hardship. In addition, because the fixed file-count guarantee applies only in year one, management must monitor actual variable commissions against future inflation-adjusted D.C. thresholds in year two and beyond so HCE eligibility is not inadvertently lost prior to separation.

## Data provenance

Both of management's proposed provenance statements are **unsubstantiated on the current six-exhibit record** and must not be made.

### 1. Experian Consumer Services (ECS) Score Assertion — Unproven (`false`)

Management cannot assert that **Experian Consumer Services (ECS)** supplied the earliest exported lead's score as a consumer report. Across all 360 data rows in the lead export (`EX_03_structured.csv`), the earliest recorded `Lead Date` timestamp is **`3/27/24 4:04`** (calendar date **`2024-03-27`**, row 88), carrying Campaign ID **`1614`** and Credit Score band **`680 - 719 (Great)`**. The export contains no bureau attribution, report identifier, pull timestamp, permissible-purpose indicator, or reference to **ECS**; its qualitative range labels (such as `680 - 719 (Great)`, `599 or Below (Not So Good)`, and `LIMITED CREDIT HISTORY`) resemble self-reported web intake bands rather than Fair Credit Reporting Act (FCRA, 15 U.S.C. § 1681a(d)) consumer reports.

The only ECS contract in the workspace (`EX_06_document.docx`)—a Test Agreement and attached Coded Data Services Addendum dated as of **August 4, 2022 (`2022-08-04`)** between **ECS** (acting as limited agent for Experian Information Solutions, Inc. under the Addendum) and Meridian Capital Advisory—contradicts rather than supports management's claim:
- **Unsigned:** All signature blocks (By, Name, Title, Date) are blank.
- **Expired prior to the export:** Section 7 fixes a six-month Term from August 4, 2022 (expiring **February 4, 2023**), more than thirteen months before the March 27, 2024 lead export, with no obligation to enter into a definitive agreement.
- **Not a consumer report and barred from commercial use:** Section 1 and the Coded Data Services Addendum cover only anonymized profiles / "Depersonalized Data" supplied for internal evaluation, modeling, and research. Section 2 of the Test Agreement and Sections 2 and 4 of the Addendum strictly forbid commercial product creation, resale, linking depersonalized data to individual consumer identities, or disclosing data or research results to third parties.

### 2. Experian Business Reporting Roster Delivery Assertion — Unproven (`false`)

Management likewise cannot assert that the reporting roster was delivered to **Experian Business**. The **Experian Business Information Solutions** Contributor Data Form (`EX_01_document.docx`), dated **April 14, 2020 (`2020-04-14`)**, is an incomplete preliminary onboarding intake form: it leaves blank the Subscriber/Subcode number, confirmation of an executed Data Contribution Agreement, portfolio account count, first-file ETA, portfolio name, selected transmission channel (STS-web portal vs. STS-SFTP), encryption key, and Experian Business acceptance.

The reporting roster itself (`EX_02_workbook.xlsx`, sheet `2021-2022 Reporting `) contains 240 rows, including 210 valid `Date Open/Funded` entries spanning three calendar years—**2020, 2021, and 2022** (earliest entry **`2020-12-28 00:00:00`** in cell `N166`, contradicting the `2021-2022` tab title)—and 30 rows populated with `N/A` (several carrying 2019 paid dates). The workbook lacks commercial trade-reporting formatting (such as 30-day/7-day aging buckets, Appendix B or Metro 2 terms, and valid SIC codes) and contains no subscriber header/trailer, STS/SFTP transfer log, load confirmation, or acknowledgment from **Experian Business**.

### 3. What the Correspondence Adds

The June 15, 2024 email (`EX_03_correspondence.eml`, carrying a `©2023 Experian Information Solutions, Inc.` footer) is a generic administrative migration notice announcing that Experian's **Origin** user-administration platform is replacing **EWACS** (Experian Web Access Control System) to manage users, teams, applications, multi-factor authentication (MFA), federated identity, and entitlement reviews. It adds limited operational context: it confirms that existing EWACS credentials carry over and reminds users that underlying report-pulling portals—**BusinessIQ** (commercial credit reports), **Access** (consumer credit reports), and **Fraud & ID** products—remain unchanged, suggesting an existing or legacy administrative account relationship with Experian Information Solutions, Inc. However, it provides **zero proof** that **ECS** supplied the March 2024 lead score as a consumer report or that **Experian Business** received or loaded the 2020–2022 reporting roster.

### 4. Evidence Still Needed

Before any provenance statement or regulatory representation can be cleared, we require:
- **For the ECS / lead-score claim:** (i) an executed, active production Subscriber or Consumer Reporting Agreement with ECS or Experian Information Solutions, Inc. covering March 2024; (ii) lead-capture architecture documentation, API/bureau request-response logs, transaction IDs, and invoices linking Campaign `1614` (`2024-03-27 04:04`) to a bureau pull rather than applicant self-reporting; (iii) documented FCRA permissible-purpose records and written consumer authorizations (15 U.S.C. § 1681b) for any individual consumer report obtained in connection with commercial credit; and (iv) certification that no depersonalized test data from the 2022 Test Agreement was commingled into commercial lead files.
- **For the Experian Business delivery claim:** (i) a fully executed Data Contribution Agreement and assigned Experian Business Subscriber/Subcode number; (ii) STS-web portal or STS-SFTP transmission logs, file-transfer receipts, checksums, and Experian Business load/exception reports confirming ingestion of the 2020–2022 roster; and (iii) reconciliation of the 30 `N/A` open-date rows and 2020 entry against Experian commercial furnishing layout specifications.

## Next steps

1. **Adjust offers or strip non-competes prior to issuance.** Payroll may proceed with the `leads` offer ($215,200.00) on compensation alone. For `contacts` and `applications`, management must either remove the post-employment non-compete (relying instead on D.C.-compliant confidentiality, trade-secret, and conflict-of-interest agreements, with the required 30-day workplace policy notice under D.C. Code § 32-581.03a(b)) or increase guaranteed annual cash by at least **$2,764.00** (`contacts`) and **$42,364.00** (`applications`)—ideally adding an inflation buffer above $162,164.00. Submit all draft restrictive covenants for pre-issuance legal review to verify functional/geographic scope, the 365-day cap, 14-day pre-start written delivery, and mandatory § 32-581.03a(c) notice text.
2. **Place an immediate hold on external and internal provenance claims.** Instruct business, marketing, and bank regulatory teams not to state that **ECS** supplied the exported lead scores as consumer reports or that the reporting roster was delivered to **Experian Business** until primary contracts, transmission logs, and bureau receipts are verified.
3. **Implement pre-launch data protection and governance controls.**
   - **Origin access governance:** Complete the EWACS-to-Origin migration before launch; mandate MFA and federated identity; execute a formal Entitlement Review; deprovision dormant or shared accounts; and segregate user teams by least privilege across **BusinessIQ** (commercial), **Access** (consumer), and **Fraud & ID** portals.
   - **Test-data quarantine and vendor compliance:** Isolate and audit any records derived from the 2022 ECS Test Agreement and Coded Data Services Addendum; enforce strict technical and contractual bans on re-identification and third-party disclosure; obtain Third Party Processor Undertaking Forms for any model-building or analytics vendors; and execute destruction if required.
   - **GLBA, FCRA, and furnishing hygiene:** Apply Gramm-Leach-Bliley Act (GLBA) Safeguards Rule and federal banking information-security controls (encryption in transit via STS-SFTP/TLS and at rest, access logging, data minimization, and scrubbing of customer identifiers and Tax IDs from internal workbooks). Do not pull consumer credit reports on business owners or guarantors without documented FCRA permissible purpose and written consent, and do not furnish commercial trade data to **Experian Business** until an executed Data Contribution Agreement, active subcode, standardized layout, and data-quality remediation (resolving the 30 `N/A` open-date records and missing SIC codes) are in place.
