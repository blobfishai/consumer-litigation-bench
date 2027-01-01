# Memorandum

**TO:** Management and Payroll, Private Bank Client  
**FROM:** Bank Regulatory and Employment Counsel  
**DATE:** February 28, 2026  
**RE:** District of Columbia Commercial Credit-Lead Unit Launch — Non-Compete Compensation Schedule, Data Provenance Assessment, and Launch Controls

---

## Compensation

### Governing District of Columbia Non-Compete Law and 2026 Schedule

Because all three hires will perform 100% of their work in the District of Columbia, they are covered employees governed by the District of Columbia Ban on Non-Compete Agreements Amendment Act of 2020 (D.C. Law 23-209), as amended by the Non-Compete Clarification Amendment Act of 2022 (D.C. Law 24-175), codified at **D.C. Code § 32-581.01 et seq.** Under D.C. Code §§ 32-581.02 and 32-581.03, post-employment restrictions on working for competitors are prohibited unless the individual qualifies as a **highly compensated employee** ("HCE") whose expected consecutive 12-month compensation (or trailing 12-month compensation preceding the restriction) meets or exceeds the statutory **minimum qualifying annual compensation** under D.C. Code § 32-581.01(9) and (12).

Under **D.C. Code § 32-581.01(12)**, the initial statutory minimums ($150,000 for general employees and $250,000 for medical specialists) escalate every January 1 beginning in 2024 in proportion to the prior calendar year's annual average increase in the Consumer Price Index for All Urban Consumers (CPI-U) for the Washington-Arlington-Alexandria Metropolitan Statistical Area published by the Bureau of Labor Statistics, adjusted to the nearest whole dollar. Following the 2024 adjustment (+2.8% to $154,200 / $257,000), the 2025 adjustment (+2.7% to $158,363 / $263,939), and the 2026 adjustment (+2.4%, rounded to the nearest whole dollar), the current 2026 District schedule by occupational class is:

| Occupational Class (D.C. Code § 32-581.01) | 2026 Minimum Qualifying Annual Compensation |
| --- | ---: |
| **General employees** (non-medical specialists, non-broadcast) | **$162,164.00** |
| **Medical specialists** (licensed physicians who completed residency, primarily delivering medical services) | **$270,274.00** |
| **Broadcast employees** (excluded from HCE status regardless of pay) | **Ineligible (prohibited)** |

Commercial credit-lead desk hires at a private bank are neither medical specialists under D.C. Code § 32-581.01(10) nor broadcast employees under § 32-581.01(3)/(9). Accordingly, the **$162,164.00** general floor governs all three positions.

### Desk-by-Desk Pay Test Analysis (Lender 1 Benchmark)

Under D.C. Code § 32-581.01(4), countable "compensation" includes all monetary remuneration promised to an employee, encompassing both the $100,000.00 annual base salary and the guaranteed monthly cash commission of $75.00 per file. Per `3d57c377_EX_02_workbook.xlsx` (sheet `Lender 1`), **Lender 1**'s first and only active month recorded is **April 2023 (`2023-04`)**, which shows `128` Leads Received, `66` Contacted, and `22` App Received (noted as of April 25th). Fixing each desk's monthly volume at Lender 1's April 2023 counts for all 12 months of Year 1 yields the following payroll results (summarized in `desks.csv`):

| Desk | Lender 1 Monthly Units (`2023-04`) | Annual Guaranteed Commission ($75 × 12 × Units) | Total First-Year Guaranteed Cash | 2026 D.C. Floor | Qualifies as Offered? | Minimum Additional Annual Cash Needed |
| --- | ---: | ---: | ---: | ---: | :---: | ---: |
| **Leads (`leads`)** | 128 | $115,200.00 | $215,200.00 | $162,164.00 | **Yes (`true`)** | **$0.00** |
| **Contacts (`contacts`)** | 66 | $59,400.00 | $159,400.00 | $162,164.00 | **No (`false`)** | **$2,764.00** |
| **Applications (`applications`)** | 22 | $19,800.00 | $119,800.00 | $162,164.00 | **No (`false`)** | **$42,364.00** |

Only the **leads** desk qualifies under the offers as structured. Notably, while the **contacts** desk offer ($159,400.00) would have exceeded the 2025 District floor ($158,363.00), it falls **$2,764.00** short of the 2026 floor of $162,164.00. The **applications** desk falls **$42,364.00** short. Because Lender 1's April 2023 ledger reflects partial-month activity ("AS OF APRIL 25th"), offer letters must clearly bind the bank to the guaranteed monthly file count rather than variable actuals so expected 12-month compensation is legally enforceable.

### Reservation of Final Opinion on Enforceability

We **expressly reserve a final opinion on enforceability** of any proposed post-employment restriction. Clearing the $162,164.00 compensation threshold is a statutory prerequisite, not a guarantee of validity. Under **D.C. Code § 32-581.03**, any HCE non-compete must also: (1) be in writing and specify functional scope, geographic limitations, and a duration not exceeding **365 calendar days** from separation; (2) be provided in writing at least **14 days** before employment begins; and (3) include the mandatory verbatim statutory notice referencing the D.C. Department of Employment Services (DOES) (§ 32-581.03(c)), alongside timely delivery of any workplace conflict-of-interest or confidentiality policies within 30 days of acceptance (§ 32-581.03a). Even when statutory formalities are met, enforceability remains subject to D.C. common-law reasonableness scrutiny (legitimate business interest, narrow tailoring, public policy), ongoing CPI indexing if qualification is later tested against trailing 12-month earnings at separation, and any applicable bank regulatory or securities/FINRA rules.

---

## Data provenance

Neither of management's two proposed factual representations is substantiated on the current record. Management must not make either claim externally or internally in reliance on these six exhibits.

### 1. Experian Consumer Services (ECS) Assertion — Unproven (`ecs_source_proven: false`)

Management's proposed statement that **Experian Consumer Services (ECS)** supplied the earliest exported lead's credit score as a consumer report is **not proven** and is undermined by the exhibits:

- **Earliest Exported Lead (`EX_03_structured.csv`):** Across all 360 lead rows (spanning March 27 to April 26, 2024), the earliest recorded timestamp is **`3/27/24 4:04`** (`2024-03-27`) at `row:88`, tied to Campaign ID **`1614`** and Credit Score label **`680 - 719 (Great)`**. The export contains no bureau attribution, credit score model identifier, bureau transaction ID, permissible-purpose indicator, or exact numeric score. Its broad descriptive score bands (`599 or Below (Not So Good)` through `800 Plus (Outstanding)` and `LIMITED CREDIT HISTORY`) resemble self-reported lead-capture responses rather than an FCRA bureau consumer report.
- **Unsigned, Expired, Non-Commercial ECS Test Agreement (`EX_06_document.docx`):** The only ECS instrument in the workspace is a **Test Agreement** between ECS and Meridian Capital Advisory bearing an effective date of **August 4, 2022 (`2022-08-04`)**. First, the signature blocks for both parties are completely blank, leaving execution unproven. Second, Section 7 limits the Term to **six (6) months** (expiring **February 4, 2023**, more than 13 months before the March 27, 2024 lead), with no obligation to enter a definitive agreement and no renewal or production contract on file. Third, Sections 1 and 2 and the **Coded Data Services Addendum** restrict ECS's services solely to **anonymized profiles / Depersonalized Data** supplied for internal evaluation and modeling, expressly barring commercial use, resale, third-party disclosure, or any attempt to re-identify individual consumers. Under the Fair Credit Reporting Act (**15 U.S.C. § 1681a(d)** and **§ 1681b**), depersonalized modeling data governed by an expired evaluation-only license cannot substantiate that ECS furnished a live consumer report for credit-lead export.

### 2. Experian Business Roster Delivery Assertion — Unproven (`roster_delivery_proven: false`)

Management's proposed statement that the reporting roster was delivered to **Experian Business** (Experian Business Information Solutions) is likewise **not proven**:

- **Reporting Roster (`EX_02_workbook.xlsx`):** The workbook (`2021-2022 Reporting `) contains 240 commercial account records with valid `Date Open/Funded` entries spanning three calendar years — **2020, 2021, and 2022** — beginning with **`2020-12-28 00:00:00`** (`N166`), along with 52 entries in 2021, 157 in 2022, and 30 `N/A` entries. The file contains no reference to Experian, is formatted as an internal Excel tracking sheet rather than an Experian Commercial Layout (`.CSV`/`.TXT`) trade tape, lacks required commercial trade-reporting aging/terms fields, and includes incomplete funding dates (`N/A`).
- **Incomplete Contributor Data Form (`EX_01_document.docx`):** The Experian Business Information Solutions **Contributor Data Form** is dated **April 14, 2020 (`2020-04-14`)** — more than eight months before the roster's earliest funded entry — and is materially incomplete and unsigned. The Data Contribution Agreement selection (`Yes`/`No`) is unmarked, the **Subcode (Subscriber) #** is blank, and Section 3 (portfolio size, first-file ETA, data type, STS-web portal or STS-SFTP transmission method, encryption, layout, format, account types, and personal guarantor/owner load instructions) is entirely blank. No executed Data Contribution Agreement, upload log, transmission receipt, or Experian Business load confirmation appears in the record.

### What the Correspondence Adds (`EX_03_correspondence.eml`)

The June 15, 2024 email ("The New Experian User Administration System is now LIVE!") adds useful **contextual and architectural information**, but **does not prove either assertion**. Specifically, it indicates that the recipient organization held an **Experian Web Access Control System (EWACS)** user-administration credential with **Experian Information Solutions, Inc. (EIS)** migrating to Experian's **Origin** administration portal, and it identifies Experian's separate operational portals — **BusinessIQ** (for pulling commercial credit reports), **Access** (for pulling consumer credit reports), and Fraud & ID products — along with Origin's security features (MFA, federated identity, entitlement reviews). However, it is a generic broadcast migration notice (bearing a 2023 EIS copyright and commercial unsubscribe footer), not an account-specific audit log. It does not establish which applications were actively provisioned, does not link ECS (a separate affiliate) to the March 27, 2024 CSV score, and does not show trade-tape *furnishing* to Experian Business (BusinessIQ is a *pull* tool, not a data-contribution channel).

### Evidence Still Needed

- **To verify lead-score provenance (ECS/EIS):** Executed definitive production/subscriber agreements covering March–April 2024; FCRA permissible-purpose documentation and written consumer authorizations (15 U.S.C. § 1681b); Origin/EWACS entitlement logs and Access/Experian API pull logs and invoices matching Campaign `1614` on March 27, 2024; lead-aggregator contracts and web-form field capture logs establishing whether `Credit Score` was self-reported; and written verification that any ECS Test Agreement Depersonalized Data was segregated or destroyed upon expiration.
- **To verify commercial reporting delivery (Experian Business):** Executed Experian Business Data Contribution Agreement; assigned Subscriber Subcode; completed Section 3 onboarding specifications (including explicit `DO NOT LOAD` elections for unauthorized personal guarantor/owner fields); STS-web portal or STS-SFTP upload receipts, file checksums, Experian acceptance/rejection feedback files, and billing/confirmation records matching the 2020–2022 roster accounts.

---

## Next steps

1. **Freeze Unsubstantiated Provenance Claims:** Instruct management, commercial teams, and vendor diligence leads to omit any claim that ECS furnished the exported lead scores as FCRA consumer reports or that the 2020–2022 roster was reported to Experian Business until documentary proof is obtained, avoiding federal/state UDAAP (12 U.S.C. § 5531; FTC Act § 5) and FCRA exposure.
2. **Align Offers and D.C. Non-Compete Execution:** Before issuing offers containing competitor restrictions, either (a) limit post-employment non-competes to the **leads** desk as currently priced, or (b) increase guaranteed first-year cash by at least **$2,764.00** for the **contacts** desk and **$42,364.00** for the **applications** desk — ideally adding a multi-year CPI buffer to absorb future January 1 District indexing. Deliver draft non-competes and mandatory DOES notices at least 14 days before start dates, cap restrictions at 365 days, narrow scope to protectable bank interests, and submit final drafts to employment counsel for enforceability review.
3. **Implement GLBA, FCRA, and Data-Protection Controls at Launch:**
   - **Data Security & Minimization (GLBA § 501(b) / Interagency Safeguards Guidelines):** Quarantine and encrypt the historical reporting roster (which contains sensitive customer identifiers, addresses, and tax identification numbers) at rest and in transit, restrict access via role-based least privilege, and strip unnecessary PII/TIN fields from operational analytics workspaces.
   - **Strict Segregation of Evaluation Data:** Confirm no ECS Coded Data / Depersonalized Data from the expired 2022 Test Agreement is commingled into commercial production models, exported to third parties, or re-identified.
   - **Experian Portal Governance (Origin):** Designate formal security administrators in **Origin**, enforce MFA and federated identity, separate **BusinessIQ** (commercial) and **Access** (consumer) entitlements by desk need, and institute quarterly entitlement reviews and same-day termination deprovisioning.
   - **FCRA, ECOA/Reg B, and Furnisher Governance:** Before pulling consumer reports on business owners or guarantors, document FCRA permissible purpose and clear written consumer consent, maintain Reg B adverse-action/recordkeeping workflows, and distinguish self-reported lead bands from bureau-verified scores in underwriting files. Before furnishing any commercial credit roster to Experian Business, execute a Data Contribution Agreement, remediate invalid `N/A` dates, enforce personal-guarantor load controls, and establish written data-accuracy and dispute-resolution procedures.
   - **Third-Party Risk Management:** Subject lead-generation vendors and any external data processors to bank interagency third-party risk management due diligence, written data-protection agreements (including processor undertakings where required), and review of vendor indemnification and liability limits (avoiding nominal liability caps such as the $1,000 cap in the 2022 Test Agreement).
