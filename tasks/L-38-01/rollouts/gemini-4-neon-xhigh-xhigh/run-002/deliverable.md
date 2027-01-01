# Memorandum: District of Columbia Commercial Credit-Lead Unit Launch — Non-Compete Compensation Screening and Credit-Data Provenance

**To:** Management and Payroll, Private Bank Client  
**From:** Bank Regulatory and Employment Practice  
**Date:** February 28, 2026  
**Re:** Pre-Offer District of Columbia Non-Compete Compensation Analysis and Experian Data Provenance Review

---

## Compensation

### Governing Law and Current 2026 District Schedule

Because all three hires will perform 100% of their work in the District of Columbia, each employee is a covered employee under the District of Columbia Ban on Non-Compete Agreements Amendment Act of 2020 (D.C. Law 23-209), as amended by the Non-Compete Clarification Amendment Act of 2022 (D.C. Law 24-175), codified at D.C. Code § 32-581.01 *et seq.* Under D.C. Code § 32-581.02 and § 32-581.03, a post-employment non-compete provision is void and unlawful unless the individual is a "highly compensated employee" (and not a categorically excluded broadcast employee).

Under D.C. Code § 32-581.01(4) and (6)(A), an employee qualifies as highly compensated if the employee is reasonably expected to earn, in a consecutive 12-month period, monetary "compensation" equal to or greater than the statutory "minimum qualifying annual compensation." Statutory compensation expressly includes both base salary and guaranteed cash commissions (D.C. Code § 32-581.01(4)(A)(ii), (iv)), while excluding non-cash fringe benefits.

Under D.C. Code § 32-581.01(12A), the initial statutory thresholds effective October 1, 2022 ($150,000 for general employees and $250,000 for licensed medical specialists) adjust automatically each January 1 beginning January 1, 2024 in proportion to the prior calendar year's annual average increase in the Consumer Price Index for All Urban Consumers (CPI-U) for the Washington-Arlington-Alexandria Metropolitan Statistical Area, rounded to the nearest whole dollar (rising to $154,200 / $257,000 for 2024 and $158,363 / $263,939 for 2025). For calendar year 2026 (active as of February 28, 2026), payroll should apply the following District schedule by occupational class:

- **General highly compensated employees (applicable floor):** **$162,322.00** per year.
- **Medical specialists (licensed physicians performing medical services under D.C. Code § 32-581.01(12)):** **$270,537.00** per year.

Because the three commercial credit-lead desks are banking and credit-origination roles rather than medical specialist or broadcast positions, the **$162,322.00** general floor governs all three hires.

### Desk-by-Desk Payroll Assessment (Lender 1 Benchmark)

Per management's offer structure, each hire receives a $100,000.00 annual salary plus a guaranteed monthly cash commission of $75.00 per file, fixed for every month of the first year at **Lender 1**'s volume in its first active month in the funnel workbook (`3d57c377_EX_02_workbook.xlsx`, sheet `Lender 1`, row 2). **Lender 1**'s first (and only) active volume month is **April 2023 (`2023-04`)**, recording 128 leads received, 66 contacts made, and 22 applications received:

| Desk | Lender 1 Monthly Units (2023-04) | Guaranteed First-Year Cash (USD) | Governing 2026 D.C. Floor (USD) | Minimum Additional Annual Cash Needed (USD) | Clears Pay Test As Offered? |
| --- | ---: | ---: | ---: | ---: | :---: |
| `leads` (Leads Received) | 128 | $215,200.00 | $162,322.00 | $0.00 | Yes (`true`) |
| `contacts` (Contacted) | 66 | $159,400.00 | $162,322.00 | $2,922.00 | No (`false`) |
| `applications` (App Received) | 22 | $119,800.00 | $162,322.00 | $42,522.00 | No (`false`) |

**Desk decisions:** Only the **`leads`** desk hire clears the District's 2026 compensation test under the offers as structured ($215,200.00 ≥ $162,322.00). Although the **`contacts`** desk hire ($159,400.00) would have exceeded prior-year thresholds, it falls **$2,922.00** short of the 2026 floor. The **`applications`** desk hire ($119,800.00) falls **$42,522.00** short. Under D.C. Code § 32-581.02(a), presenting a non-compete to either the `contacts` or `applications` hire without first raising guaranteed first-year cash compensation to at least $162,322.00 is prohibited and exposes the bank to administrative penalties and private remedies.

### Reservation of Final Opinion on Enforceability

We **expressly reserve any final opinion on enforceability**, even for the `leads` hire or for the other desks if compensation is increased. Meeting the compensation floor is strictly a threshold gate. Under D.C. Code § 32-581.03(a)–(c) and District common law, a non-compete with a highly compensated employee must also: (1) specify in writing the functional scope of prohibited services, roles, industry, or competing entities; (2) define a narrowly tailored geographic limitation; (3) not exceed **365 calendar days** from separation (non-medical specialist cap); (4) be delivered in writing at least **14 days** before employment begins; (5) include the verbatim statutory notice prescribed by D.C. Code § 32-581.03(c); and (6) satisfy D.C. common-law reasonableness and anti-retaliation rules (alongside workplace policy notice obligations under § 32-581.03a).

---

## Data provenance

Neither of management's proposed assertions is substantiated on the six-exhibit record. Management must **not** represent to regulators, auditors, or commercial partners that **Experian Consumer Services (ECS)** supplied the earliest exported lead's credit score as an FCRA consumer report or that the internal reporting roster was delivered to **Experian Business**.

### 1. Assertion That ECS Supplied the Earliest Exported Lead's Score as a Consumer Report — Unproven (`false`)

In the lead export (`EX_03_structured.csv`), the earliest `Lead Date` timestamp is **`3/27/24 4:04`** (`2024-03-27`, `row:88`), carrying Campaign ID `1614` and Credit Score band **`680 - 719 (Great)`**. The CSV contains coarse score bands and lead-pricing fields but zero bureau identifiers, score model names, inquiry timestamps, transaction IDs, or FCRA permissible-purpose records linking that score to **ECS** or any consumer reporting agency.

The only instrument mentioning **ECS** (`EX_06_document.docx`, dated with an Effective Date of **`4th of August, 2022`** [`2022-08-04`]) affirmatively undercuts management's claim on three independent grounds:

1. **No proof of execution:** All signature blocks (`By`, `Name`, `Title`, `Date`) for both Meridian Capital Advisory / Entity-03A3, LLC and **ECS** are completely blank.
2. **Expired evaluation term:** Even if executed, Section 7 limited the Test Agreement to a **six (6) month** term (expiring February 4, 2023—more than 13 months before the March 27, 2024 lead export), with no obligation to enter a definitive agreement and no production contract in the record.
3. **Not an FCRA consumer report:** Section 1, Section 2, and the Coded Data Services Addendum limit **ECS** (acting as limited agent for Experian Information Solutions, Inc. ("EIS")) to providing anonymized, masked **"Depersonalized Data"** gratis for internal testing and modeling evaluation *only*. Commercial use and resale are barred, and the Addendum requires an express certification that the company has no ability to—and will not seek to—link the Depersonalized Data to any identifiable consumer. Under the Fair Credit Reporting Act (15 U.S.C. § 1681a(d)), a consumer report pertains to an identifiable consumer for credit, insurance, or employment eligibility; depersonalized modeling test records cannot be characterized as consumer reports.

### 2. Assertion That the Reporting Roster Was Delivered to Experian Business — Unproven (`false`)

The **Experian Business** Information Solutions Contributor Data Form (`EX_01_document.docx`, dated **`4/14/2020`** [`2020-04-14`]) is an incomplete onboarding intake sheet, not proof of data furnishing or delivery. Critical fields are blank or unselected: whether a Data Contribution Agreement exists (`Yes`/`No`), the `Subcode (Subscriber) #`, portfolio account count, first-file ETA, transmission method (`STS-web portal` or `STS-SFTP`), file format, Experian Commercial Layout compliance, account types, and authorizations regarding personal guarantors and owner information. No executed Data Contribution Agreement or Experian confirmation appears in the record.

The reporting roster (`EX_02_workbook.xlsx`, sheet `2021-2022 Reporting `) is an internal Excel workbook covering 240 account rows whose valid `Date Open/Funded` entries span three calendar years—**2020, 2021, and 2022**—starting with `2020-12-28 00:00:00` (cell `N166`, plus 52 entries in 2021, 157 in 2022, and 30 marked `N/A`), months to years after the April 2020 onboarding form. It lacks Experian Commercial Layout / Metro 2 formatting, omits fields such as SIC codes, and carries zero STS/SFTP transfer logs, validation acknowledgments, or load receipts from **Experian Business**.

### 3. What the Correspondence Adds

The June 15, 2024 email (`EX_03_correspondence.eml`, carrying a `©2023` EIS footer) announces EIS's migration of its user-administration platform from EWACS to **Origin** (retaining existing login credentials and adding MFA and entitlement reviews) and reminds recipients that report-pulling links remain unchanged (`BusinessIQ` for commercial credit reports, `Access` for consumer credit reports, and Fraud & ID products). While this correspondence suggests an active user-administration profile with EIS existed by 2023–2024, it is a generic broadcast migration notice (with a commercial unsubscribe footer) that proves neither (a) that **ECS** supplied `EX_03_structured.csv` scores as FCRA consumer reports nor (b) that `EX_02_workbook.xlsx` was furnished to **Experian Business** (as `BusinessIQ` is a report-inquiry portal distinct from STS data contribution).

---

## Next steps

### 1. Offer Structuring and Payroll Actions
- **Decide on non-compete scope by desk before issuing offers:** For the **`leads`** desk, payroll satisfies the 2026 floor as offered ($215,200.00). For **`contacts`** and **`applications`**, either remove post-employment non-compete clauses (relying instead on narrowly drafted confidentiality, trade-secret, and customer/employee non-solicitation provisions, which remain permissible under D.C. Code § 32-581.01(15)) or increase guaranteed first-year cash by at least **$2,922.00** (`contacts`) and **$42,522.00** (`applications`)—ideally adding an inflation buffer so offers remain compliant through January 1, 2027 CPI-U indexation.
- **Submit draft restrictive covenants for legal review:** Deliver final offer packets and proposed non-compete text to employment counsel before issuance to ensure compliance with D.C. Code § 32-581.03's 365-day cap, scope/geography tailoring, 14-day advance delivery window, and verbatim statutory notice.

### 2. Evidence Needed Before Making Any Provenance Representation
- **For the lead-export scores (`EX_03_structured.csv`):** Obtain (i) an executed, in-term commercial CRA/EIS/ECS production agreement (not an unsigned, expired test agreement); (ii) API/portal pull logs, transaction IDs, bureau invoices, and vendor data-lineage attestations connecting `EX_03_structured.csv` (including the March 27, 2024 lead) to its actual source (e.g., self-reported applicant intake vs. soft-pull bureau data); and (iii) FCRA permissible-purpose documentation and written consumer/guarantor authorizations (15 U.S.C. § 1681b) for any individual consumer report pulled in commercial underwriting.
- **For Experian Business furnishing (`EX_02_workbook.xlsx`):** Obtain (i) a fully executed **Experian Business** Data Contribution Agreement and assigned Subscriber/Subcode number; (ii) completed technical layout and personal-guarantor/owner load elections; and (iii) STS-web/STS-SFTP upload logs, batch transmission receipts, and Experian BIS ingestion/validation confirmations.

### 3. Pre-Launch Data Protection and Bank Regulatory Controls
- **Identity, Access, and Portal Governance (Origin / GLBA Safeguards):** Enforce multi-factor authentication (MFA), least-privilege role-based access, and segregation of duties in Experian **Origin** (separating security administrators from staff authorized to pull reports via `BusinessIQ`/`Access` or submit contributor files via STS), backed by quarterly entitlement reviews and prompt offboarding.
- **Information Security and Vendor Oversight:** Apply the Interagency Guidelines Establishing Information Security Standards (12 C.F.R. Part 30, App. B / Part 364, App. B), GLBA Safeguards Rule (16 C.F.R. Part 314), and 2023 Interagency Third-Party Risk Management Guidance: require encrypted transit (STS-SFTP/TLS) and encryption at rest, strictly segregate evaluation/depersonalized datasets from production underwriting and prohibit re-identification, bind any third-party processors to written Processor Undertaking Forms and confidentiality/security clauses, and enforce data-minimization and retention rules so raw tax IDs and customer PII are masked or purged when not legally required.
- **Data Quality, FCRA Furnishing, and Fair Lending Controls:** Before furnishing any portfolio roster to **Experian Business** or any bureau, remediate missing and `N/A` dates, standardize layout/aging fields, and implement written accuracy and dispute-handling procedures (aligning with FCRA § 623 / 15 U.S.C. § 1681s-2 where personal-guarantor or consumer data is involved) as well as ECOA / Regulation B (12 C.F.R. Part 1002) adverse-action and credit-scoring governance.
