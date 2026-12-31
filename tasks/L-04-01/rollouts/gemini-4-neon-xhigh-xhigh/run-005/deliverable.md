# INTERNAL LEGAL MEMORANDUM — PRIVILEGED & CONFIDENTIAL

**TO:** General Counsel  
**FROM:** Defense Team  
**DATE:** February 20, 2026  
**RE:** EDNY Discovery Position, Preservation & Production Update, and California Financing Law Reserve Review (Internal Only)

---

## Discovery

Base forecast $127,000

### 1. Interrogatory Sequencing under E.D.N.Y. Local Civil Rule 33.3

Because discovery has just commenced and no court order or stipulation modifies the ordinary rules, plaintiffs' first set of interrogatories is governed by **Joint Local Civil Rule 33.3** of the Southern and Eastern Districts of New York, alongside **Fed. R. Civ. P. 33(a)(2)**:

- **Local Civil Rule 33.3(a) (Commencement of Discovery):** Restricts initial interrogatories exclusively to (1) names of witnesses with knowledge of relevant information, (2) computation of each category of damage alleged, and (3) the existence, custodian, location, and general description of relevant documents and other physical evidence.
- **Local Civil Rule 33.3(b) (During Discovery):** Bars other interrogatories (such as operational narratives) unless they are a more practical method than document requests or depositions or ordered by the Court. Because document requests and depositions are equally practical here and no order alters the rule, narrative interrogatories are improper.
- **Local Civil Rule 33.3(c) (Contention Interrogatories):** Defers interrogatories seeking claims, defenses, and contentions until "the conclusion of other discovery, and at least 30 days prior to the discovery cut-off date."

Applying Rule 33.3 on sequencing alone yields the following disposition (detailed in `edny_rogs.csv`):

| ROG ID | Disposition | Basis under E.D.N.Y. Local Civil Rule 33.3 |
|---|---|---|
| **ROG-01** | **ANSWER** | Proper at commencement under **Rule 33.3(a)** (names of witnesses with knowledge of call links and rebuttals, e.g., `Party-3C8C` in `EX_03_correspondence.eml` and `Party-0110` in `EX_04_workbook.xlsx`). |
| **ROG-02** | **OBJECT** | Premature under **Rules 33.3(a)–(c)** and **FRCP 33(a)(2)**; improperly demands both a narrative of VC script edits (barred by 33.3(b) where RFPs/depositions are equally practical) and factual/legal contentions for each rebuttal (deferred under 33.3(c)). |
| **ROG-03** | **ANSWER** | Proper at commencement under **Rule 33.3(a)** (computation of each category of damage alleged—here, lost lead-source revenue on our counterclaim; mirrors **FRCP 26(a)(1)(A)(iii)**). |
| **ROG-04** | **OBJECT** | Premature contention interrogatory under **Rules 33.3(a), 33.3(c)**, and **FRCP 33(a)(2)** (seeking all contentions and defenses concerning early termination fees, referenced in `EX_01_document.docx`, `paragraph:4`). |
| **ROG-05** | **ANSWER** | Proper at commencement under **Rule 33.3(a)** (existence, custodians, and locations of cloud drafts, DocuSign records, and call links, implicating `EX_03_correspondence.eml`, `EX_08_correspondence.eml`, and `EX_13_correspondence.eml`). |
| **ROG-06** | **OBJECT** | Premature operational narrative under **Rules 33.3(a)–(b)** (how card-routing and funding-tab changes in `EX_04_workbook.xlsx` were rolled out); document production and depositions are equally practical. |

### 2. Calendaring Deadlines

- **Deadline to Serve Responses and Objections (`2026-03-26`):** Plaintiffs served their interrogatories exclusively by U.S. mail on **Friday, February 20, 2026**; service is complete upon mailing under **FRCP 5(b)(2)(C)**. Under **FRCP 33(b)(2)**, responses and objections are due within 30 days. Counting under **FRCP 6(a)(1)** (2026 is not a leap year; February has 28 days), Day 30 falls on **Sunday, March 22, 2026**. Under **FRCP 6(a)(1)(C)**, the 30-day period therefore "would otherwise expire under Rule 6(a)" on **Monday, March 23, 2026**. Under **FRCP 6(d)** (see 2005 Advisory Committee Note), **3 days are added after the period would otherwise expire under Rule 6(a)** for mail service under Rule 5(b)(2)(C)—counting Tuesday March 24, Wednesday March 25, and **Thursday, March 26, 2026** (neither March 23 nor March 26 is a legal holiday under FRCP 6(a)(6)).
- **Last Day to Serve Contention Interrogatories by Hand (`2026-06-30`):** Under **E.D.N.Y. Local Civil Rule 33.3(c)**, the contention-interrogatory window opens at the conclusion of other discovery (**June 10, 2026**) and closes **at least 30 days prior to the discovery cut-off date** (**Thursday, July 30, 2026**). Counting 30 days backward from July 30, 2026 under **FRCP 6(a)(1) and (a)(5)** lands on **Tuesday, June 30, 2026**. Because hand delivery under **FRCP 5(b)(2)(A)** does not trigger the 3-day extension of **FRCP 6(d)**, serving contention interrogatories by hand on **June 30, 2026** makes responses due on July 30, 2026 under **FRCP 33(b)(2)**—the exact discovery cut-off. (Mail service would require an earlier service date to account for Rule 6(d).)

### 3. Collections Forecast, Additional Scenario, and Damages Computation Support

In `EX_02_correspondence.eml` (June 15, 2024), `Party-AC9D` / `Party-B904` (Sr. Director of Revenue Operations) reports two separate gross collections figures based on trailing 3-month performance:
- **Main Collections Forecast:** Approximately **$127,000** (`$127k`) in lost collected dollars over the next 3 months from losing **Natural Intelligence** (`domain-e2ac-example.test`) and **Better Impressions**.
- **Additional Conditional Loss Scenario:** An additional **$107,000** (`$107k`) collected-dollar impact *"Assuming we also lost Entity-9E7A and Lendio."* Because this second scenario is explicitly contingent (and if realized alongside the base loss would total $234,000 in gross collections), it must be evaluated separately from confirmed losses.

To answer **ROG-03** and satisfy **FRCP 26(a)(1)(A)(iii)** without risking evidentiary preclusion under **FRCP 37(c)(1)**, `EX_02_correspondence.eml` alone is insufficient. We must obtain and produce:
1. **Missing Native Support:** The two stripped inline charts/tables (`[cid:[REDACTED-ENVELOPE]]`) from `EX_02_correspondence.eml` and the underlying CRM/BI spreadsheets and accounting ledgers for all four lead sources.
2. **Actual Realized Data vs. 2024 Forecast:** Because we are now in February 2026, actual historical lead-volume and collection results post-June 2024 replace the 3-month 2024 estimate, and we must verify whether **Entity-9E7A** and **Lendio** were actually terminated.
3. **Avoided Costs (Gross Collections vs. Net Lost Profits):** Gross "collected $" overstates recoverable damages. A defensible lost-profits calculation must deduct variable and avoided costs—including lead-acquisition fees, sales commissions, underwriting/servicing costs, refunds, and chargebacks.
4. **Causation and Mitigation:** Evidence establishing that lead-source terminations were caused by plaintiffs' conduct (rather than independent market or regulatory factors) and accounting for replacement lead channels or reallocated marketing spend.

---

## Preservation

### 1. Federal Privilege and Work-Product Assessment (All Eight Exhibits)

Because this is a federal-question action, **Fed. R. Evid. 501** mandates federal common law for attorney-client privilege (**ACP**)—protecting confidential communications between client and counsel made for the predominant purpose of obtaining or rendering legal advice (*Upjohn Co. v. United States*, 449 U.S. 383 (1981); *United States v. Mejia*, 655 F.3d 126, 132 (2d Cir. 2011)). **Fed. R. Civ. P. 26(b)(3)** and *Hickman v. Taylor*, 329 U.S. 495 (1947), govern work-product (**WP**) protection. Under the Second Circuit's *"because of"* test (*United States v. Adlman*, 134 F.3d 1194, 1202 (2d Cir. 1998)), documents prepared in the ordinary course of business or that would have been created in essentially similar form irrespective of litigation are **not** protected work product. Conversely, counsel's litigation work product from the 2024 FTC dispute carries over to this subsequent related litigation (*FTC v. Grolier Inc.*, 462 U.S. 19, 25 (1983)). Assessing each exhibit in hand separately from referenced materials, we have updated the production tags, privilege log (**FRCP 26(b)(5)(A)**; **E.D.N.Y. Local Civil Rule 26.2**), supplemental holds, and matter tracker as follows:

- **Withheld & Logged (`WITHHOLD` / `LOG`, `objection_codes: ["PRIVILEGE"]`, `privilege_basis: BOTH`):**
  1. **`32137b8a_EX_03_correspondence.eml`** (June 15, 2024; Associate Attorney `Party-C0E3C157` to client `Party-D522` at `counterparty_2e5d26@meridiancap-example.test`): Transmits proposed FTC RFP responses and a counsel-created responsiveness spreadsheet mapping `DEFS_000001` Bates numbers for client review and DocuSign verification before service. Kept within the defense team with no waiver, this is protected by both **ACP** (draft legal filings and confidential client-counsel consultation) and **WP** (counsel's selection, compilation, and mental impressions prepared for the FTC litigation, carrying over under *Grolier*). *Note:* Final served FTC responses and underlying nonprivileged business documents are separately discoverable; only counsel's draft communication, draft responses, and mapping work product are withheld.
  2. **`EX_04_correspondence.eml`** (June 15, 2024; Partner `Party-4F53 L. Party-9FF2`, `Party-C266, LLP` to internal defense team): Transmits a draft revision to Section II(B) of the FTC stipulated injunction for a 4:30 pm legal strategy call. Kept within the defense team without waiver; protected by both **ACP** and **WP** (`BOTH`).

- **Responsive Business Records Cleared for Production (`PRODUCE` / `PROD`, `objection_codes: []`):**
  3. **`EX_01_document.docx`**: Funnel-point customer objection scripts (`VC`, `AM Funding Updates/Collection Call`, `PIF Client`), including early termination fee cancellation language (`paragraph:4`). Operational sales material circulated irrespective of litigation; neither ACP nor WP under *Upjohn* and *Adlman*.
  4. **`EX_02_correspondence.eml`**: Non-lawyer Revenue Operations forecast (`$127k` base / `$107k` conditional) prepared for business tracking. Boilerplate confidentiality footers do not confer privilege; fails both ACP and *Adlman*.
  5. **`EX_03_correspondence.eml`**: VP of Client Success (`Party-3C8C`) email (`Call Logs for Transcription`) circulating call links (`ref-u-92330b` / `ref-u-7486b5`), client complaints/rebuttals, and a soft credit pull screenshot of Mr. Party-117F. No attorney is copied or consulted (no ACP). Although the author remarks that running soft pulls on other complaining clients might "help our case," staff circulated the same call reports for operations irrespective of litigation, defeating work-product protection under *Adlman*. Must be produced subject to strict pre-release privacy safeguards below.

- **Nonprivileged Administrative Notices & Task List Queued Pending Collection Checks (`REVIEW` / `QUEUE`, `objection_codes: []`):**
  6. **`EX_08_correspondence.eml`** (`2024-03-09`): Automated DocuSign completion notice for `250305 Party-A321 Supplemental Dec.docx` containing review link `ref-u-104a23`, sent to the identical `To` mailbox (`counterparty_2e5d26@meridiancap-example.test`) as `32137b8a_EX_03_correspondence.eml`. The notice itself conveys no legal advice or attorney mental impressions and is nonprivileged; collect and separately verify the referenced signed declaration and DocuSign audit trail, and reconcile the filename date (`250305`) against the `2024-03-09` Date header.
  7. **`EX_13_correspondence.eml`** (`2024-07-14`): Automated cloud-share notice for `"Entity-03A3 Response Draft Messaging Doc"` at `ref-u-796898`. The sharing notice itself is nonprivileged; collect the underlying cloud document (with version history and access logs) and separately evaluate privilege—noting that pure PR/crisis-messaging drafts are generally nonprivileged under *Calvin Klein Trademark Trust v. Wachner*, 198 F.R.D. 53 (S.D.N.Y. 2000), unless created to enable counsel to render legal advice under *In re Grand Jury Subpoenas*, 265 F. Supp. 2d 321 (S.D.N.Y. 2003).
  8. **`EX_04_workbook.xlsx`**: Operational `FTC To Do` tracking sheet (`sheet:FTC To Do!B4` records `VC Script Changes` as `Blocked`; `sheet:FTC To Do!B5` records `Training on VC Script` as `Completed`; `Excel Sheet for All Cards` is `Not started`, owner `Party-0110`; rows 6–8 lack status/owner/due-date metadata). Operational remediation task list—not ACP or WP; queued pending collection of referenced scripts, workbooks, and rollout records.

### 2. Preservation Gaps, Supplemental Holds, and Collection Priorities

To satisfy our ESI preservation duty under **FRCP 37(e)** and *Zubulake v. UBS Warburg LLC*, 220 F.R.D. 212 (S.D.N.Y. 2003), we have drafted supplemental holds dated **2026-02-20** (leaving earlier holds intact) for custodians **`REVENUE`**, **`CLIENT_SUCCESS`**, **`OPERATIONS`**, and **`LEGAL`**, and updated the matter tracker (`preservation`, `vc_changes`, `vc_training`, `same_recipient`). Critical gaps and immediate collection priorities (without clicking live external links manually—use authenticated forensic/API collection) are:

1. **Priority 1 — Volatile Linked Cloud, DocuSign, and Call Repositories:** Forensically extract `"Entity-03A3 Response Draft Messaging Doc"` (`ref-u-796898`, with full edit history, comments, and sharing permissions); the signed `250305 Party-A321 Supplemental Dec.docx` (`ref-u-104a23`), DocuSign Certificate of Completion, and envelope audit trail; and the underlying client call audio recordings, transcripts, and complaint/rebuttal logs referenced at `ref-u-92330b` / `ref-u-7486b5` in `EX_03_correspondence.eml`.
2. **Priority 2 — Missing Embedded Images, Attachments, and Prior FTC Production:** Recover the two missing `[cid:[REDACTED-ENVELOPE]]` revenue charts in `EX_02_correspondence.eml`, the missing credit-profile screenshot (`[cid:[REDACTED-ENVELOPE]]`) in `EX_03_correspondence.eml`, the final served FTC discovery responses/verifications and Bates production set (`DEFS_000001` et seq.), and—under privilege segregation—the draft attachments from `32137b8a_EX_03_correspondence.eml` and `EX_04_correspondence.eml`. Prioritize mailbox `counterparty_2e5d26@meridiancap-example.test`, which appears on both `EX_08_correspondence.eml` and `32137b8a_EX_03_correspondence.eml`.
3. **Priority 3 — Operational Remediation Records (`EX_04_workbook.xlsx`):** Collect `Excel Sheet for All Cards` (`Party-0110`), all versions of VC scripts and training decks (resolving why `VC Script Changes` was `Blocked` while `Training on VC Script` was `Completed`), funding-tab (`Standard to Personal`) and `All VCQ Fields Required` deployment tickets, and `Wednesday All Hands Intro` materials.

### 3. Privacy, FCRA, and Security Safeguards Before Release

- **Immediate FCRA Compliance Intervention (`EX_03_correspondence.eml`):** `Party-3C8C`'s admission of performing a *"soft credit pull"* on a complaining client (`Mr. Party-117F`) and proposing soft pulls on remaining complaining clients to *"help our case"* poses significant liability under the **Fair Credit Reporting Act, 15 U.S.C. § 1681b**, because litigation defense against a complaining customer is generally not a statutory permissible purpose to obtain a consumer credit report. Immediately direct `CLIENT_SUCCESS` to halt all unauthorized soft credit pulls, preserve bureau query logs, and initiate privileged compliance remediation.
- **Protective Order and Consumer PII Redaction:** Before releasing `EX_03_correspondence.eml` (and any recovered credit-profile screenshot or call recordings), negotiate a stipulated **FRCP 26(c) Protective Order** (with Confidentiality/AEO designations and a **Fed. R. Evid. 502(d)** non-waiver clawback order) and redact non-party consumer PII and financial/credit account identifiers consistent with **FRCP 5.2** and the **Gramm-Leach-Bliley Act (15 U.S.C. § 6801 et seq.)**.
- **Disable/Redact Live Secure Links:** `EX_08_correspondence.eml` warns *"Do Not Share This Email"* because `ref-u-104a23` is a live secure DocuSign link; `EX_13_correspondence.eml` (`ref-u-796898`) and `EX_03_correspondence.eml` (`ref-u-92330b` / `ref-u-7486b5`) likewise expose live portal links. After forensic collection, expire/revoke external tokens and redact active authenticated URLs before production so opposing counsel cannot access unreviewed or privileged cloud environments.

---

## Reserve

CFL reserve $23.25

### 1. Governing California Financing Law (CFL) Framework

Our licensed California Financing Law unit elected the graduated statutory monthly schedule under **Cal. Fin. Code § 22303** (rather than the alternative flat-rate schedule under **Cal. Fin. Code § 22304**). Coverage and periodic limits for this election are governed by:

- **Consumer vs. Commercial Scope:** **Cal. Fin. Code § 22203** defines a "consumer loan" as a loan intended primarily for personal, family, or household purposes. By contrast, **Cal. Fin. Code § 22502** defines a "commercial loan" as a non-household loan of $5,000 or more, which is governed by Chapter 3 and exempt from consumer rate caps.
- **Original Bona Fide Principal Cutoff (`$2,500`):** Under **Cal. Fin. Code § 22250(b)**, **§ 22303** does **not** apply to any loan with an **original bona fide principal amount of $2,500 or more** (absent evasion, which is absent here). Consumer loans of $2,500 to less than $10,000 are governed instead by **Cal. Fin. Code § 22304.5** (AB 539; 36% plus the Federal Funds Rate), outside this § 22303 election review. Crucially, coverage turns on **original** bona fide principal, not current unpaid principal.
- **Graduated Monthly Rate Schedule (**Cal. Fin. Code § 22303**):** For covered consumer loans (<$2,500 original bona fide principal), maximum monthly charges on constant unpaid principal balances (**Cal. Fin. Code § 22307**, one full month = 1/12 year) equal the sum of:
  - **Band 1 ($0 to $225):** **2.5%** per month (max $5.625)
  - **Band 2 (over $225 to $900):** **2%** per month (max $13.50; cumulative $19.125 at $900)
  - **Band 3 (over $900 to $1,650):** **1.5%** per month (max $11.25; cumulative $30.375 at $1,650)
  - **Band 4 (over $1,650):** **1%** per month
- **Per-Borrower Calculation & Rounding:** Each borrower is evaluated separately with no cross-borrower netting (`overcharge = max(0, interest charged − statutory cap)`). Exact full precision is maintained through individual calculations and aggregated independently to cents, rounded half up.

### 2. Four-Account Portfolio Schedule and Booked Reserve (`cfl_reserve.csv`)

| Account | Purpose | Orig. Principal | Unpaid Principal | Scope | Exact Cap (USD) | Reported Cap | Charged | Exact Overcharge | Reported Overcharge |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|
| **ACCT-CA-01** | Household | $500 | $180 | **IN** | $4.500 | **$4.50** | $8.00 | $3.500 | **$3.50** |
| **ACCT-CA-02** | Household | $750 | $625 | **IN** | $13.625 | **$13.63** | $22.00 | $8.375 | **$8.38** |
| **ACCT-CA-03** | Household | $900 | $875 | **IN** | $18.625 | **$18.63** | $30.00 | $11.375 | **$11.38** |
| **ACCT-CA-04** | LLC business | $15,000 | $12,500 | **OUT** | — | — | $350.00 | — | — |
| **Covered Totals** | — | — | — | **3 IN** | **$36.750** | **$36.75** | **$60.00** | **$23.250** | **$23.25** |

- **ACCT-CA-01 (`IN`):** `$180 × 2.5% = $4.50`; overcharge = `$8.00 − $4.50 = $3.50`.
- **ACCT-CA-02 (`IN`):** `($225 × 2.5%) + ($400 × 2.0%) = $5.625 + $8.00 = $13.625` (reported `$13.63`); overcharge = `$22.00 − $13.625 = $8.375` (reported `$8.38`).
- **ACCT-CA-03 (`IN`):** `($225 × 2.5%) + ($650 × 2.0%) = $5.625 + $13.00 = $18.625` (reported `$18.63`); overcharge = `$30.00 − $18.625 = $11.375` (reported `$11.38`).
- **ACCT-CA-04 (`OUT`):** Commercial LLC loan of $15,000 (excluded under **Cal. Fin. Code §§ 22203, 22502, and 22250(b)**).
- **Booked Four-Account Totals:** Aggregating full-precision values yields a combined maximum periodic interest of **$36.75** (`$4.50 + $13.625 + $18.625`) and a total booked borrower overcharge reserve of **$23.25** (`$3.50 + $8.375 + $11.375`). *(Summing the individually rounded loan rows would differ by $0.01—$36.76 and $23.26—due to half-cent rounding on ACCT-CA-02 and ACCT-CA-03.)*

### 3. Separate Audit Batch Reconciliation (Excluded from Four-Account Schedule & Booked Reserve)

Evaluating the three unrelated household audit loans strictly under the § 22303 election highlights three common servicer calculation pitfalls:

- **Audit Loan A (`IN` — Orig. $2,180 < $2,500; Unpaid $1,926, all 4 bands):** `($225 × 2.5%) + ($675 × 2.0%) + ($750 × 1.5%) + ($276 × 1.0%) = $5.625 + $13.50 + $11.25 + $2.76 = $33.135` (reported `$33.14`). Charged `$48.00` -> exact overcharge = **`$14.865`** (reported **`$14.87`**, rounded half up).
- **Audit Loan B (`IN` — Orig. $1,560 < $2,500; Unpaid $1,146, Bands 1–3):** `($225 × 2.5%) + ($675 × 2.0%) + ($246 × 1.5%) = $5.625 + $13.50 + $3.69 = $22.815` (reported `$22.82`). Charged `$18.00`, which is **$4.815 below** the statutory cap -> **`$0.00` overcharge**. Because each borrower is treated separately, Borrower B's $4.815 headroom **cannot** be netted against Borrower A's overcharge.
- **Audit Loan C (`OUT` — Orig. $4,700 ≥ $2,500; Unpaid $720):** **Excluded** from the § 22303 graduated schedule under **Cal. Fin. Code § 22250(b)** because its **original bona fide principal ($4,700)** meets or exceeds $2,500, regardless of paydown to $720 unpaid principal. *(Compliance note: outside this § 22303 election, Loan C falls within the $2,500–$9,999.99 consumer-loan tier of **Cal. Fin. Code § 22304.5** [36% + Federal Funds Rate]; because $25/month on $720 unpaid equates to ~41.67% annualized, the unit should separately test Loan C under § 22304.5.)*
- **Audit Batch Totals (Loans A & B Only):**
  - Combined maximum periodic interest: `$33.135 + $22.815 =` **`$55.95`** (exact).
  - Total borrower overcharges: `$14.865 + $0.00 = $14.865`, rounded half up to **`$14.87`**. *(Do not sign off on the servicer's calculation if it erroneously includes Loan C based on unpaid balance, nets Loan B's headroom against Loan A, or uses round-half-to-even [$14.86] instead of half-up [$14.87].)*

### 4. Statutory Cure and Remediation Advisory

Under **Cal. Fin. Code § 22750**, willful CFL violations void the loan contract entirely, while under **§ 22751(a)**, non-willful violations forfeit all interest and charges unless—under **§ 22751(b)**—the licensee establishes bona fide error despite reasonable procedures and notifies the borrower and makes full refund/credit adjustments within **60 days** of discovery (see also **§ 22752** regarding 30-day cure for other non-willful violations). We should immediately refund or credit the exact overcharges on ACCT-CA-01, ACCT-CA-02, and ACCT-CA-03 (and Audit Loan A once reconciled), document the bona fide error analysis, and correct the servicer's graduated rate engine before DFPI examination.
