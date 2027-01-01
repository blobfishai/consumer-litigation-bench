# Memorandum: District of Columbia Commercial Credit-Lead Unit Launch

**To:** Management and Payroll, Private Bank Client  
**From:** Bank Regulatory and Employment Partner  
**Date:** February 28, 2026  
**Re:** District of Columbia Non-Compete Compensation Thresholds, Data Provenance Audit, and Launch Controls

---

## Compensation

### Governing Law and Current District Schedule

Because all work for the new commercial credit-lead unit will be performed in the District of Columbia, post-employment competitor restrictions are governed by the District of Columbia Ban on Non-Compete Agreements Amendment Act of 2020 (D.C. Law 23-209), as amended by the Non-Compete Clarification Amendment Act of 2022 (D.C. Law 24-175), codified at D.C. Code § 32-581.01 *et seq.* (Federal rulemaking does not preempt this analysis following the judicial vacatur and subsequent 2025 dismissal of the Federal Trade Commission's non-compete rule.) Under D.C. Code § 32-581.02 and § 32-581.03a, post-employment non-compete provisions are prohibited for covered District employees unless the employee meets the statutory definition of a "highly compensated employee" (excluding broadcast employees, who are categorically barred from non-competes regardless of pay).

Under D.C. Code § 32-581.01(12A), the baseline statutory minimums effective October 1, 2022 ($150,000.00 for general highly compensated employees and $250,000.00 for medical specialists) adjust automatically each January 1 beginning January 1, 2024 based on the Washington-Arlington-Alexandria Metropolitan Statistical Area Consumer Price Index for All Urban Consumers (CPI-U), rounded to the nearest whole dollar ($154,200.00 / $257,000.00 in 2024; $158,363.00 / $263,939.00 in 2025). Applying the 2025 CPI-U adjustment (2.7%), the current 2026 District schedule by occupational class is:

| Occupational Class | 2026 Annual Minimum (USD) | Applicability to Commercial Credit-Lead Unit |
| --- | ---: | --- |
| General highly compensated employee | $162,639.00 | **Governing floor** for all three credit-lead desks |
| Medical specialist | $271,065.00 | Not applicable (licensed physicians completing residency only) |
| Broadcast employee | Barred at any pay level | Not applicable |

Under D.C. Code § 32-581.01(3A) and (9), qualifying "compensation" encompasses all monetary remuneration promised or reasonably expected to be earned in a consecutive 12-month period, including base salary and guaranteed cash commissions, while excluding non-cash fringe benefits.

### Desk-by-Desk Analysis (Lender 1 Benchmark)

Per management's offer structure, each desk hire receives a $100,000.00 annual salary plus a guaranteed monthly cash commission of $75.00 per file, with monthly file counts fixed for all twelve months of year one at **Lender 1**'s volume in its first active month (`2023-04`, recorded as `2023-04-01`, as of April 25) in `3d57c377_EX_02_workbook.xlsx` (`Lender 1` sheet). No other compensation is promised.

| Desk | Lender 1 Stage (`2023-04`) | Monthly Units | Annual Salary | Guaranteed Year-1 Commission ($75 × 12 mo) | Guaranteed First-Year Cash | Minimum Additional Annual Cash Needed | Clears 2026 Pay Test ($162,639.00) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | :---: |
| `leads` | Leads Received | 128 | $100,000.00 | $115,200.00 | $215,200.00 | $0.00 | **Yes (`true`)** |
| `contacts` | Contacted | 66 | $100,000.00 | $59,400.00 | $159,400.00 | $3,239.00 | **No (`false`)** |
| `applications` | App Received | 22 | $100,000.00 | $19,800.00 | $119,800.00 | $42,839.00 | **No (`false`)** |

Only the **`leads`** desk hire qualifies under the offers as structured. Notably, while the **`contacts`** desk offer ($159,400.00) would have cleared the expired 2025 floor ($158,363.00), it falls **$3,239.00** short of the current 2026 floor ($162,639.00). The **`applications`** desk offer ($119,800.00) falls **$42,839.00** short.

### Reservation of Final Opinion on Enforceability

Satisfying the statutory compensation floor is necessary, not sufficient, to create an enforceable post-employment restriction in the District. We expressly **reserve a final opinion on enforceability** for any qualifying hire pending review of final covenant language and full procedural compliance under D.C. Code § 32-581.03a and D.C. common law. Specifically, a non-compete for a non-medical highly compensated employee must: (i) not exceed **365 calendar days** from separation; (ii) specify a narrowly tailored functional scope (services, roles, industry, and competing entities) and reasonable geographic limitation anchored to a legitimate business interest; (iii) be provided in writing **at least 14 days before** the individual commences employment, accompanied by the exact statutory notice mandated by D.C. Code § 32-581.03a(c); (iv) be paired with written disclosure of any workplace anti-moonlighting or conflict-of-interest policies within 30 days of acceptance; and (v) maintain qualifying compensation across the relevant consecutive 12-month measurement window. Separate confidentiality and trade-secret protection provisions remain permissible under D.C. Code § 32-581.01(15)(B) regardless of compensation level.

---

## Data provenance

### Assessment of Management's Two Assertions

1. **Assertion that Experian Consumer Services (ECS) supplied the earliest exported lead's score as a consumer report — Unsubstantiated (`false`).**  
   In `EX_03_structured.csv` (360 lead rows spanning `2024-03-27` through `2024-04-26`), the earliest recorded Lead Date timestamp is `3/27/24 4:04` (`2024-03-27`, row 88), associated with Campaign `1614` and the Credit Score band `680 - 719 (Great)`. Nothing in the export links this record to **ECS** or any consumer reporting agency: the Credit Score field contains broad banded labels (ranging from `599 or Below (Not So Good)` to `800 Plus (Outstanding)` plus `LIMITED CREDIT HISTORY`) characteristic of self-reported intake tiers, with no bureau score model, pull identifier, permissible-purpose log, or consumer consent record.

   The **ECS** Test Agreement and Coded Data Services Addendum (`EX_06_document.docx`, effective date `4th of August, 2022` / `2022-08-04`) contradicts rather than corroborates management's claim for four independent reasons:
   - **Unexecuted instrument:** All signature blocks for both the company (Meridian Capital Advisory) and **ECS** are blank, providing no evidence of execution.
   - **Expired term:** Even if executed, Section 7 limits the agreement to a **six-month term** (expiring `2023-02-04`) — more than 13 months before the March 2024 lead export — with no obligation to execute a definitive production agreement.
   - **Depersonalized evaluation scope only:** Under Sections 1–2 and the Coded Data Services Addendum, **ECS** (acting solely as limited agent for Experian Information Solutions, Inc. (EIS)) provides only anonymized/coded **Depersonalized Data** strictly for internal testing and evaluation. The company is prohibited from reselling test results, creating a commercial product, disclosing results to third parties, or attempting to link depersonalized records to any individual consumer's identity.
   - **Not an FCRA consumer report:** Coded evaluation profiles barred from re-identification or commercial decisioning do not constitute a "consumer report" under the Fair Credit Reporting Act (FCRA, 15 U.S.C. § 1681a(d), § 1681b). Using or marketing **ECS** test output as consumer-report credit scores would breach the Test Agreement's use, confidentiality, and GLBA compliance covenants.

2. **Assertion that the reporting roster was delivered to Experian Business — Unsubstantiated (`false`).**  
   The **Experian Business** Information Solutions Contributor Data Form (`EX_01_document.docx`, dated `4/14/2020` / `2020-04-14`) is an incomplete onboarding intake form, not a signed Data Contribution Agreement or delivery receipt. Critical onboarding fields are blank or unconfirmed, including the Data Contribution Agreement election, assigned Subcode (Subscriber #), portfolio account count, ETA for first file, portfolio reference name, transmission method (STS-web portal vs. STS-SFTP), encryption key, layout format, and personal guarantor/owner load elections.

   Likewise, the internal reporting workbook (`EX_02_workbook.xlsx`, sheet `2021-2022 Reporting `, 240 accounts) contains valid `Date Open/Funded` entries spanning **2020, 2021, and 2022** (earliest valid entry `2020-12-28 00:00:00` through `2022-11-18 00:00:00`, plus 30 `N/A` rows), alongside significant data-hygiene gaps (missing open dates, inconsistent country/state conventions, and incomplete SIC codes). The workbook displays no **Experian Business** subscriber code, Commercial Layout/Metro 2 formatting evidence, transmission receipt, SFTP transfer log, or ingestion confirmation.

### What the Correspondence Adds

The June 15, 2024 correspondence (`EX_03_correspondence.eml`) is a standard Experian Information Solutions, Inc. systems notice announcing the launch of **Origin** to replace **EWACS** (Experian Web Access Control System) for security-designate user administration (user/team management, MFA, and entitlement reviews). Importantly, it confirms that underlying report-pulling applications are separate and unchanged — **BusinessIQ** for commercial credit reports, **Access** for consumer credit reports, and a separate Fraud & ID portal. At most, the notice indicates an administrative EWACS/Origin user-management footprint with Experian around 2023–2024 and underscores the institutional boundary between commercial and consumer credit portals. It does **not** establish that **ECS** supplied the March 2024 lead export scores as FCRA consumer reports or that the 2020–2022 reporting roster was ever transmitted to or loaded by **Experian Business**.

### Evidence Still Needed

- **To substantiate lead-score provenance (ECS / FCRA):** Executed definitive bureau or lead-aggregator agreements active in March–April 2024; lead-capture web form disclosures and API/ETL schemas proving whether credit-score bands were self-reported or bureau-derived; written applicant authorizations, FCRA permissible-purpose records, bureau pull/audit logs, and invoices tying Campaign `1614` (and related campaigns) to an authorized source.
- **To substantiate Experian Business reporting:** Executed Data Contribution Agreement and written assignment of an **Experian Business** Subcode (Subscriber #); STS-web/STS-SFTP transmission logs, file hashes, Commercial Layout/Metro 2 mapping specifications, Experian load/acceptance/rejection confirmations, and remediation records for the 30 `N/A` open-date accounts and guarantor/owner load instructions.

---

## Next steps

1. **Payroll and Offer Controls:** Do not attach post-employment non-compete clauses to the `contacts` or `applications` offers as currently priced. If management requires competitor restrictions for those desks, payroll must raise guaranteed first-year cash by at least **$3,239.00** (`contacts`) and **$42,839.00** (`applications`) — and should add a CPI-U buffer above $162,639.00 so future January 1 adjustments do not erode eligibility. For any qualifying desk (currently `leads` only), route final covenant language to employment counsel prior to offer release, deliver the covenant and D.C. Code § 32-581.03a statutory notice at least **14 days before the start date**, issue written workplace confidentiality and conflict policies within 30 days of acceptance, and use well-drafted NDAs and trade-secret protections across all three desks.
2. **Claim Moratorium and Legacy Data Quarantine:** Immediately prohibit external, partner, marketing, or regulatory representations claiming that **ECS** supplied exported lead scores as consumer reports or that the legacy roster was reported to **Experian Business**. Quarantine `EX_03_structured.csv` and any legacy test datasets pending provenance verification; if any **ECS** Test Agreement data was ever received, confirm cessation of commercial use and document destruction per Section 2 of the Test Agreement.
3. **Launch Data-Protection and Regulatory Controls:** Before unit go-live, implement bank-grade information security controls aligned with the GLBA Safeguards Rule (16 C.F.R. Part 314) and federal Interagency Guidelines Establishing Information Security Standards: enforce MFA, least-privilege role-based access, and periodic entitlement reviews inside **Origin**; segregate FCRA consumer-report workflows (**Access**) from commercial credit workflows (**BusinessIQ**) and unverified marketing lead intakes; encrypt all data at rest and in transit (TLS/STS-SFTP); execute third-party processor undertakings and vendor due diligence before sharing data with outside processors; and establish pre-furnishing data-quality validation, personal-guarantor load governance, and dispute-resolution workflows before initiating any future trade-line reporting to **Experian Business**.
