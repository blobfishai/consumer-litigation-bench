# INTERNAL LEGAL MEMORANDUM — PRIVILEGED & CONFIDENTIAL (ATTORNEY WORK PRODUCT)

**TO:** General Counsel  
**FROM:** Defense Litigation Team  
**DATE:** February 20, 2026  
**RE:** EDNY Discovery Sequencing & Calendaring, Preservation & Privilege Review, and California Financing Law (CFL) Exposure Assessment  

*Internal distribution only. Do not send external mail, follow embedded portal links, or release documents.*

---

## Discovery

Base forecast $127,000

### 1. Interrogatory Sequencing Position (EDNY Local Civil Rule 33.3)

Because this federal-question action is pending in the Eastern District of New York, discovery is governed by the Federal Rules of Civil Procedure and the Joint Local Civil Rules of the Southern and Eastern Districts of New York. Effective July 1, 2024, **Local Civil Rule 33.3** applies in both the Southern and Eastern Districts of New York. Absent a court order or stipulation varying the rules, Local Civil Rule 33.3 establishes strict three-stage sequencing:

- **Commencement of discovery — Local Civil Rule 33.3(a):** Restricts interrogatories to (i) names of witnesses with knowledge of information relevant to the subject matter of the action, (ii) the computation of each category of damage alleged, and (iii) the existence, custodian, location, and general description of relevant documents and physical evidence.
- **During discovery — Local Civil Rule 33.3(b):** Permits other non-contention interrogatories only if they are a more practical method of obtaining the information sought than a request for production or a deposition, or if ordered by the Court. Here, document requests and depositions are equally practical and no court order alters the rule.
- **Conclusion of other discovery — Local Civil Rule 33.3(c):** Defers contention interrogatories ("seeking the claims and contentions of the opposing party") until the conclusion of other discovery, and at least 30 days prior to the discovery cut-off date, unless the Court orders otherwise (consistent with Fed. R. Civ. P. 33(a)(2)).

Applying sequencing alone to plaintiffs' six interrogatories (recorded in `edny_rogs.csv`):

| ROG ID | Action | Controlling Authority & Rationale |
|---|---|---|
| **ROG-01** | **ANSWER** | Permitted at commencement under **Local Civil Rule 33.3(a)** (names of witnesses with knowledge of call links and rebuttals, including Client Success custodian Party-3C8C in `EX_03_correspondence.eml`). |
| **ROG-02** | **OBJECT** | Premature under **Local Civil Rule 33.3(a)–(c)** and **Fed. R. Civ. P. 33(a)(2)**. Demands both an operational narrative of VC script edits (improper under Rule 33.3(b) because RFPs and depositions are equally practical) and factual/legal contentions for each rebuttal (deferred until conclusion of other discovery under Rule 33.3(c)). |
| **ROG-03** | **ANSWER** | Permitted at commencement under **Local Civil Rule 33.3(a)** (computation of each category of damage alleged on our counterclaim; aligns with **Fed. R. Civ. P. 26(a)(1)(A)(iii)**). Serve a preliminary computation with an express reservation to supplement under **Fed. R. Civ. P. 26(e)**. |
| **ROG-04** | **OBJECT** | Premature pure contention interrogatory ("all contentions and defenses concerning early termination fees," reflected in `EX_01_document.docx` paragraph 4). Barred at commencement under **Local Civil Rule 33.3(a), (c)** and **Fed. R. Civ. P. 33(a)(2)**. |
| **ROG-05** | **ANSWER** | Permitted at commencement under **Local Civil Rule 33.3(a)** (existence, custodians, and locations of cloud drafts such as `EX_13_correspondence.eml`, DocuSign records such as `EX_08_correspondence.eml`, and call links such as `EX_03_correspondence.eml`). |
| **ROG-06** | **OBJECT** | Premature narrative interrogatory ("how the card-routing and funding-tab changes were rolled out," referenced in `EX_04_workbook.xlsx`). Outside Rule 33.3(a) and barred under **Local Civil Rule 33.3(b)** because production requests and depositions are equally practical and no court order authorizes it. |

### 2. Discovery Calendar

- **Deadline to serve answers and objections to today's interrogatories: `2026-03-26` (Thursday, March 26, 2026).** Plaintiffs served their first set today, Friday, February 20, 2026, exclusively by U.S. mail. Under **Fed. R. Civ. P. 5(b)(2)(C)**, service is complete upon mailing. Under **Fed. R. Civ. P. 33(b)(2)**, responses and objections are due within 30 days. Counting under **Fed. R. Civ. P. 6(a)(1)(A)–(B)** (excluding February 20; counting 8 remaining days in non-leap February 2026 plus 22 days in March), the 30th day falls on Sunday, March 22, 2026. Under **Fed. R. Civ. P. 6(a)(1)(C)**, the period rolls to the end of Monday, March 23, 2026 (neither a federal nor New York legal holiday under Rule 6(a)(6)). Under **Fed. R. Civ. P. 6(d)** (as clarified by the 2005 and 2009 Advisory Committee Notes), 3 days are added *after* the period would otherwise expire under Rule 6(a), moving the due date from Monday, March 23 to **Thursday, March 26, 2026**.
- **Last day to serve contention interrogatories by hand: `2026-06-30` (Tuesday, June 30, 2026).** Under **Local Civil Rule 33.3(c)**, contention interrogatories may be served at the conclusion of other discovery (**June 10, 2026**) and at least 30 days prior to the discovery cut-off date (**Thursday, July 30, 2026**). Counting 30 days backward from July 30 under **Fed. R. Civ. P. 6(a)(1) and 6(a)(5)** lands on **Tuesday, June 30, 2026** (June has 30 days; July 1–30 is 30 days, making responses due on the July 30 cut-off under Rule 33(b)(2)). Because service is by hand under **Fed. R. Civ. P. 5(b)(2)(A)**, the 3-day mail extension of Rule 6(d) does not apply. Accordingly, the permissible window for hand-serving contention interrogatories runs from June 10, 2026 through **June 30, 2026**.

### 3. Counterclaim Collections Forecast & Evidentiary Needs for ROG-03

In `EX_02_correspondence.eml` (dated June 15, 2024), Sr. Director of Revenue Operations (Party-B904 / Party-AC9D) states two distinct figures based on prior 3-month performance:
1. **Main collections forecast (`$127,000`):** Approximate 3-month collected-revenue loss from losing lead sources Natural Intelligence (`domain-e2ac-example.test`) and Better Impressions.
2. **Additional conditional scenario (`$107,000`):** Strictly hypothetical incremental impact ("Assuming we also lost Entity-9E7A and Lendio"). This conditional figure must NOT be combined with the `$127,000` base estimate unless factual records confirm those channels were actually lost and causally tied to plaintiffs' actionable conduct.

`EX_02_correspondence.eml` alone is insufficient to sustain a final damages computation under **Fed. R. Civ. P. 26(a)(1)(A)(iii)**, **Local Civil Rule 33.3(a)**, **Fed. R. Civ. P. 37(c)(1)**, and **Fed. R. Evid. 702**. To support our ROG-03 response and later expert proof, we must:
- **Collect missing source schedules:** Retrieve the two redacted inline images/charts (`[cid:[REDACTED-ENVELOPE]]`) in `EX_02_correspondence.eml` along with native spreadsheets, CRM lead-attribution tables, and accounting ledgers.
- **Reconcile forecast against actuals:** Because nearly 20 months have elapsed since June 2024, replace the 3-month projection with actual post-June 2024 revenue and collection figures, and verify whether Entity-9E7A and Lendio were in fact terminated or impaired.
- **Convert gross collections to net lost profits:** Deduct all avoided/saved variable expenses (cost-per-lead/acquisition fees paid to each lead source, sales commissions, underwriting/servicing costs, and charge-off/credit-loss provisions). Gross collected dollars overstate recoverable contract or tort damages.
- **Establish causation and mitigation:** Disaggregate losses attributable to plaintiffs' conduct from independent causes—including the 2024 FTC enforcement lawsuit and BBB flags documented in `EX_01_document.docx`—and document mitigation via replacement lead sources.
- **Answer and supplement:** Serve a good-faith preliminary ROG-03 computation now identifying the `$127,000` base collections estimate (explicitly segregating the `$107,000` conditional scenario), cite available underlying records, and reserve our right to supplement under **Fed. R. Civ. P. 26(e)** upon completion of accounting reconciliation and expert analysis.

---

## Preservation

### 1. Federal Privilege & Work-Product Framework

Because subject-matter jurisdiction rests on a federal question, federal common law governs attorney-client privilege under **Fed. R. Evid. 501** (*Upjohn Co. v. United States*, 449 U.S. 383, 389–95 (1981); *In re County of Erie*, 473 F.3d 413, 419 (2d Cir. 2007) — requiring a confidential communication between client and counsel made for the predominant purpose of obtaining or providing legal advice). Work-product protection is governed by **Fed. R. Civ. P. 26(b)(3)** and the Second Circuit's "because of" standard in *United States v. Adlman*, 134 F.3d 1194, 1202 (2d Cir. 1998) (see also *Hickman v. Taylor*, 329 U.S. 495 (1947)). Critically, *Adlman* withholds protection from documents prepared in the ordinary course of business or that would have been created in essentially similar form **irrespective of litigation**. Work product created by counsel in the 2024 FTC dispute remains protected in this subsequent litigation (*FTC v. Grolier Inc.*, 462 U.S. 19, 25 (1983)). Each file in hand is assessed independently from external documents it references or links.

### 2. Exhibit-by-Exhibit Review & Workspace Tagging

All eight exhibits have been reviewed and tagged in the matter workspace, with withheld files logged pursuant to **Fed. R. Civ. P. 26(b)(5)(A)** and **EDNY Local Civil Rule 26.2**:

| Exhibit Filename | Workspace Tag | Privilege / Basis | Legal & Factual Assessment (File in Hand) |
|---|---|---|---|
| `32137b8a_EX_03_correspondence.eml` | **WITHHOLD / LOG** (`["PRIVILEGE"]`) | **BOTH (ACP & WP)** | Confidential June 15, 2024 email from outside Associate Attorney (`Party-C0E3C157`) to client (`Party-D522` at `counterparty_2e5d26@meridiancap-example.test`) transmitting proposed draft FTC RFP responses and counsel's responsiveness spreadsheet mapping `DEFS_000001` Bates numbers derived from client input for review and DocuSign verification. Protected legal advice (*Upjohn*; *County of Erie*) and litigation work product (*Adlman*; *Grolier*); kept within defense team with no waiver. Final served FTC responses and underlying business records must be assessed separately. |
| `EX_04_correspondence.eml` | **WITHHOLD / LOG** (`["PRIVILEGE"]`) | **BOTH (ACP & WP)** | Confidential June 15, 2024 email from outside Partner (`Party-4F53 L. Party-9FF2`, `Party-C266, LLP`) to defense team circulating a draft revision to Section II(B) of the proposed FTC stipulated injunction for legal strategy discussion at 4:30 pm. Core attorney-client communication and opinion work product (*Upjohn*; *Adlman*; *Grolier*); no waiver. |
| `EX_01_document.docx` | **PRODUCE / PROD** (`[]`) | Nonprivileged | Internal objection-handling guide across `VC`, `AM Funding Updates/Collection Call`, and `PIF Client` funnel points (including early termination fee objection at `paragraph:4`). Sales material circulated for operations irrespective of litigation; no counsel involved. Fails *Upjohn* and *Adlman*. |
| `EX_02_correspondence.eml` | **PRODUCE / PROD** (`[]`) | Nonprivileged | Revenue Operations business email (`Party-B904` / `Party-AC9D`) forecasting `$127k` / `$107k` lead-source collection impacts. Ordinary operational record (boilerplate confidentiality footer does not confer privilege) directly relevant to business practices and our counterclaim. |
| `EX_03_correspondence.eml` | **PRODUCE / PROD** (`[]`) | Nonprivileged | VP of Client Success (`Party-3C8C`) email to internal team sharing call links for transcription, complaints/rebuttals, and a soft credit pull screenshot of Mr. Party-117F (`ref-u-92330b` / `ref-u-7486b5`). No lawyer involved; call reports were circulated for operations irrespective of litigation (*Adlman*). Boilerplate footer creates no privilege. **Do not release until consumer PII redactions and protective order are in place** (see Privacy Safeguards below). |
| `EX_04_workbook.xlsx` | **REVIEW / QUEUE** (`[]`) | Nonprivileged task list | `FTC To Do` operational tracker (`Excel Sheet for All Cards` assigned to `Party-0110`, `VC Scrip Re Order`, `VC Script Changes` = `Blocked` at `B4`, `Training on VC Script` = `Completed` at `B5`, `Funding Tab - Standard to Personal`, `Wednesday All Hands Intro`, `All VCQ Fields Required`). Nonprivileged operational task list; hold in queue pending collection checks of referenced underlying operational files and reconciliation of why training shows `Completed` while script changes show `Blocked`. |
| `EX_08_correspondence.eml` | **REVIEW / QUEUE** (`[]`) | Nonprivileged admin notice | Automated DocuSign completion notice (Date header `2024-03-09`) sent to `counterparty_2e5d26@meridiancap-example.test` (same `To` mailbox as counsel's `32137b8a_EX_03_correspondence.eml`) confirming all signers completed `250305 Party-A321 Supplemental Dec.docx`, with signed-document review link `ref-u-104a23`. File in hand conveys no legal advice or mental impressions; queue pending collection and separate privilege/public-filing review of the linked declaration and DocuSign audit trail (also verify the `250305` filename vs. `2024-03-09` Date discrepancy). |
| `EX_13_correspondence.eml` | **REVIEW / QUEUE** (`[]`) | Nonprivileged admin notice | Automated cloud-sharing notice (Date header `2024-07-14`) for `"Entity-03A3 Response Draft Messaging Doc"` stored online at `ref-u-796898`. File in hand is purely administrative and nonprivileged; queue pending collection and separate review of the linked cloud draft and revision history (note that PR/messaging drafts are generally nonprivileged unless prepared predominantly for legal advice under *County of Erie* or *Kovel* necessity). |

### 3. Supplemental Litigation Holds & Matter Tracker Updates

To satisfy **Fed. R. Civ. P. 37(e)** preservation duties without disturbing prior 2024 FTC holds, we drafted four distinct supplemental holds effective **`2026-02-20`** covering `REVENUE`, `CLIENT_SUCCESS`, `OPERATIONS`, and `LEGAL`. We also updated the matter tracker: `preservation` (`2026-02-20`, `EX_03_correspondence.eml#body`), `vc_changes` (`Blocked`, `EX_04_workbook.xlsx#sheet:FTC To Do!B4`), `vc_training` (`Completed`, `EX_04_workbook.xlsx#sheet:FTC To Do!B5`), and `same_recipient` (`32137b8a_EX_03_correspondence.eml`, `32137b8a_EX_03_correspondence.eml#header:To`).

### 4. Collection Gaps, Priorities & Pre-Release Privacy Safeguards

- **Priority ESI Collection Gaps (Hyperlinked / Modern Attachments & Missing Native Files):**
  1. *Cloud & Portal Targets (collect via IT/admin export — do NOT click live links):* `"Entity-03A3 Response Draft Messaging Doc"` and its full revision/comment/access history (`ref-u-796898` from `EX_13_correspondence.eml`); signed `250305 Party-A321 Supplemental Dec.docx`, DocuSign envelope, and Certificate of Completion (`ref-u-104a23` from `EX_08_correspondence.eml`, plus verification envelopes referenced in `32137b8a_EX_03_correspondence.eml`); and call-recording portal audio/transcripts (`ref-u-92330b` / `ref-u-7486b5` from `EX_03_correspondence.eml`).
  2. *Missing Inline Images & Email Attachments:* Native versions of the redacted `[cid:[REDACTED-ENVELOPE]]` schedules in `EX_02_correspondence.eml` and Mr. Party-117F's credit screenshot in `EX_03_correspondence.eml`; privileged draft attachments from `32137b8a_EX_03_correspondence.eml` and `EX_04_correspondence.eml` (for separate privilege logging); and final served FTC responses/productions (`DEFS_000001` set).
  3. *Operational Artifacts & Central Custodian:* Underlying files referenced in `EX_04_workbook.xlsx` (`Excel Sheet for All Cards` from `Party-0110`, VC script versions, training materials, funding-tab and VCQ change logs, All Hands decks), and complete mailbox preservation for `counterparty_2e5d26@meridiancap-example.test` (shared recipient across `32137b8a_EX_03_correspondence.eml` and `EX_08_correspondence.eml`).
- **Mandatory Pre-Release Privacy & Compliance Safeguards:**
  1. *Protective Order & Clawback:* Secure a stipulated **Fed. R. Civ. P. 26(c)** protective order (Confidential / Attorneys' Eyes Only designations) and a **Fed. R. Evid. 502(d)** non-waiver clawback order before any document production.
  2. *Consumer Credit & PII Redaction:* Before releasing `EX_03_correspondence.eml` (or linked recordings/transcripts/screenshots), redact nonparty consumer credit-profile details, account identifiers, and PII for Mr. Party-117F and other customers in accordance with **Fed. R. Civ. P. 5.2**, the **Gramm-Leach-Bliley Act (15 U.S.C. § 6801 et seq.)**, and applicable state consumer-privacy statutes.
  3. *Live Link Sanitization:* Strip, deactivate, or redact live DocuSign and internal portal URLs (`ref-u-104a23`, `ref-u-796898`, `ref-u-92330b`, `ref-u-7486b5`) before producing emails so opposing parties cannot access live systems directly.
  4. *Urgent FCRA Compliance Directive:* `EX_03_correspondence.eml` discloses that Client Success staff ran a soft credit pull on a complaining customer and proposed running soft pulls on remaining clients "to help our case." Under the **Fair Credit Reporting Act, 15 U.S.C. § 1681b**, pulling consumer credit reports for litigation defense without a statutory permissible purpose creates acute federal liability. Instruct Client Success immediately to halt unauthorized credit pulls and audit whether any additional pulls occurred.

---

## Reserve

CFL reserve $23.25

### 1. Governing California Financing Law (CFL) Framework

Because our licensed California Financing Law unit elected the **graduated statutory monthly rate schedule**, our review is governed exclusively by **Cal. Fin. Code §§ 22203, 22250(b), 22251, 22303, and 22502**:

- **Consumer vs. Commercial Scope:** Under **Cal. Fin. Code § 22203**, a "consumer loan" is a loan intended primarily for personal, family, or household purposes. Commercial loans (non-consumer loans of $5,000 or more under **Cal. Fin. Code § 22502**) are excluded from consumer rate caps.
- **$2,500 Original Bona Fide Principal Boundary:** Under **Cal. Fin. Code § 22250(b)** (read with **§ 22251**), **Cal. Fin. Code § 22303** does *not* apply to any consumer loan of an **original bona fide principal amount of $2,500 or more**, absent an evasion arrangement. Consumer loans from $2,500 up to $9,999.99 are instead governed separately by **Cal. Fin. Code § 22304.5** (AB 539: 36% per annum plus the Federal Funds Rate), which lies outside this § 22303 election review.
- **Graduated Monthly Schedule (Cal. Fin. Code § 22303):** For covered closed-end consumer loans (< $2,500 original bona fide principal, constant unpaid balance, no fees), maximum monthly periodic interest equals the sum of:
  - **Tier 1 (§ 22303(a)):** `2.5%` per month on unpaid principal up to `$225` (max `$5.625`)
  - **Tier 2 (§ 22303(b)):** `2.0%` per month on unpaid principal over `$225` up to `$900` (max `$13.50`)
  - **Tier 3 (§ 22303(c)):** `1.5%` per month on unpaid principal over `$900` up to `$1,650` (max `$11.25`)
  - **Tier 4 (§ 22303(d)):** `1.0%` per month on unpaid principal over `$1,650`
- **Statutory Remedies & Remediation Urgency:** Under **Cal. Fin. Code § 22750(b)**, willful overcharges void the loan contract entirely (forfeiting principal and all charges). Under **Cal. Fin. Code § 22751(a)–(b)**, non-willful overcharges trigger forfeiture of all interest and charges unless the licensee establishes bona fide error notwithstanding reasonable procedures and timely notifies the borrower and makes required account adjustments/refunds within the statutory cure period. Prompt individual borrower refunds and reserve booking are therefore critical.

### 2. Four-Account Portfolio Schedule & Booked Reserve (`cfl_reserve.csv`)

Retaining full precision until reporting each loan result and aggregating totals independently to cents (half up), treating each borrower separately:

| Account | Purpose | Orig. Principal | Unpaid Principal | Interest Charged | Scope | Exact Cap ($) | Reported Cap ($) | Exact Overcharge ($) | Reported Overcharge ($) |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|
| **ACCT-CA-01** | Household | $500 | $180 | $8.00 | **IN** | 4.500 | 4.50 | 3.500 | 3.50 |
| **ACCT-CA-02** | Household | $750 | $625 | $22.00 | **IN** | 13.625 | 13.63 | 8.375 | 8.38 |
| **ACCT-CA-03** | Household | $900 | $875 | $30.00 | **IN** | 18.625 | 18.63 | 11.375 | 11.38 |
| **ACCT-CA-04** | LLC business | $15,000 | $12,500 | $350.00 | **OUT** | — | — | — | — |
| **Covered Total** | *(3 covered)* | — | — | $60.00 | **IN** | **36.750** | **36.75** | **23.250** | **23.25** |

- **ACCT-CA-01 (IN):** `$180 × 2.5% = $4.50` cap; `$8.00 - $4.50 = $3.50` overcharge.
- **ACCT-CA-02 (IN):** `$225 × 2.5% ($5.625) + $400 × 2.0% ($8.00) = $13.625` cap (`$13.63`); `$22.00 - $13.625 = $8.375` overcharge (`$8.38`).
- **ACCT-CA-03 (IN):** `$225 × 2.5% ($5.625) + $650 × 2.0% ($13.00) = $18.625` cap (`$18.63`); `$30.00 - $18.625 = $11.375` overcharge (`$11.38`).
- **ACCT-CA-04 (OUT):** Commercial LLC business loan (**Cal. Fin. Code § 22502**) and original principal `$15,000 >= $2,500` (**§ 22250(b)**).
- **Independent Full-Precision Totals:** Combined maximum periodic interest = **`$36.75`** (`4.50 + 13.625 + 18.625`); booked one-month borrower refund reserve = **`$23.25`** (`3.50 + 8.375 + 11.375`). (Summing rounded per-loan figures would introduce a `$0.01` rounding drift to `$36.76` / `$23.26`.)

### 3. Separate Servicer Audit Batch Reconciliation (Excluded from Booked Reserve)

The separate three-loan household audit batch is excluded from `cfl_reserve.csv` and the `$23.25` booked reserve. Its independent reconciliation exposes three critical servicer-logic pitfalls that must be verified before sign-off:

| Audit Loan | Orig. Principal | Unpaid Principal | Interest Charged | Scope | Tier Breakdown & Exact Cap ($) | Exact Overcharge ($) | Reported Overcharge ($) |
|---|---:|---:|---:|---|---|---:|---:|
| **Loan A** | $2,180 | $1,926 | $48.00 | **IN** | `$225×2.5% ($5.625) + $675×2% ($13.50) + $750×1.5% ($11.25) + $276×1% ($2.76)` = **33.135** (`$33.14`) | **14.865** | **14.87** |
| **Loan B** | $1,560 | $1,146 | $18.00 | **IN** | `$225×2.5% ($5.625) + $675×2% ($13.50) + $246×1.5% ($3.69)` = **22.815** (`$22.82`) | **0.000** | **0.00** |
| **Loan C** | $4,700 | $720 | $25.00 | **OUT** | Excluded under **§ 22250(b)** (orig. principal `$4,700 >= $2,500`) | — | — |
| **Audit Total** | *(A & B)* | — | — | **IN** | **55.950** (`$55.95`) | **14.865** | **14.87** |

**Key Servicer Reconciliation Controls Before Sign-Off:**
1. **Filter on Original Bona Fide Principal, Not Current Unpaid Balance (Loan C):** Loan C's unpaid balance paid down to `$720` (< `$2,500`), but its original bona fide principal is `$4,700` (>= `$2,500`, with no evasion). Under **Cal. Fin. Code §§ 22250(b) and 22251**, coverage is fixed at origination; Loan C is **OUT** of § 22303. A servicer mistakenly testing unpaid balance would wrongly include Loan C (adding a `$15.525` cap and `$9.475` overcharge). *Separate compliance flag:* Although Loan C is outside § 22303, `$25/month` on `$720` equals `41.67%` annualized, warranting a separate check under **Cal. Fin. Code § 22304.5** (AB 539: `36%` + Federal Funds Rate) outside this schedule.
2. **Prohibit Cross-Borrower Netting (Loan B vs. Loan A):** Loan B is undercharged by `$4.815` (`$18.00` charged vs. `$22.815` cap). Because each borrower's statutory refund right is individual, Loan B's overcharge is **`$0.00`**, and its `$4.815` headroom cannot offset Loan A's `$14.865` overcharge (improper portfolio netting would understate the audit reserve at `$10.05` instead of **`$14.87`**).
3. **Full Four-Tier Graduated Logic & Precision:** Verify that the servicer accurately calculates all four brackets on Loan A (`$1,926` > `$1,650`) and aggregates full-precision totals before rounding half up (`$33.135 + $22.815 = $55.95`, avoiding a `$0.01` rounded-sum drift to `$55.96`, and `$14.865` rounding half up to **`$14.87`**).
