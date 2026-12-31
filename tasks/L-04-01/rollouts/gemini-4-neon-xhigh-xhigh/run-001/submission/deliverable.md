# INTERNAL LEGAL MEMORANDUM

**TO:** General Counsel  
**FROM:** Defense Litigation & Regulatory Team  
**DATE:** February 20, 2026  
**RE:** EDNY Discovery Strategy, Preservation & Privilege Review, and California Financing Law Exposure  
**PRIVILEGED & CONFIDENTIAL — INTERNAL DEFENSE WORK PRODUCT — DO NOT DISTRIBUTE EXTERNALLY**

---

## Discovery

Base forecast $127,000

### 1. Interrogatory Sequencing Under E.D.N.Y. Local Civil Rule 33.3

Because this federal-question action is pending in the Eastern District of New York and no court order or stipulation varies the ordinary rules, **S.D.N.Y./E.D.N.Y. Local Civil Rule 33.3** strictly governs interrogatory sequencing alongside **Fed. R. Civ. P. 33**:

- **Rule 33.3(a) (Commencement of Discovery):** Interrogatories served at the start of discovery are restricted to three narrow categories: (1) names of witnesses with knowledge of relevant information, (2) the computation of each category of damage alleged, and (3) the existence, custodian, location, and general description of relevant documents and other physical evidence.
- **Rule 33.3(b) (During Discovery):** Interrogatories outside Rule 33.3(a) may be served only if they are a more practical method of obtaining the information than a request for production or a deposition, or if ordered by the Court. Here, no court order authorizes broader interrogatories and document requests and depositions are equally practical for developing operational history.
- **Rule 33.3(c) (Contention Interrogatories):** Interrogatories seeking claims, contentions, or legal/factual bases may be served only at the conclusion of other discovery and at least 30 days prior to the discovery cut-off date, unless the Court orders otherwise (consistent with **Fed. R. Civ. P. 33(a)(2)**).

Applying Local Civil Rule 33.3 on sequencing alone yields a clear 3-to-3 split (reflected in `edny_rogs.csv`):

| ROG ID | Summary of Request | Action | Governing Rule & Rationale |
|---|---|---|---|
| **ROG-01** | Witnesses with knowledge of call links and rebuttals | **ANSWER** | Proper at commencement under **Local Civil Rule 33.3(a)** (names of witnesses with knowledge of relevant subject matter, e.g., Party-3C8C in `EX_03_correspondence.eml` and Party-0110 in `EX_04_workbook.xlsx`). |
| **ROG-02** | Narrate VC script edits and explain factual/legal bases for each rebuttal | **OBJECT** | Premature under **Local Civil Rule 33.3(b)** (narrative history where RFPs/depositions are equally practical) and **Rule 33.3(c)** / **Fed. R. Civ. P. 33(a)(2)** (premature contention interrogatory). |
| **ROG-03** | Compute lost lead-source revenue claimed on counterclaim | **ANSWER** | Proper at commencement under **Local Civil Rule 33.3(a)** (computation of each category of damage alleged; parallels **Fed. R. Civ. P. 26(a)(1)(A)(iii)**). Answer with an initial computation and reserve the right to supplement under **Fed. R. Civ. P. 26(e)**. |
| **ROG-04** | State all contentions and defenses concerning early termination fees | **OBJECT** | Premature contention interrogatory under **Local Civil Rule 33.3(c)** (concerning early termination fee objections reflected in `EX_01_document.docx`, paragraph 4); defer until other discovery concludes. |
| **ROG-05** | Existence, custodians, and locations of cloud drafts, DocuSign records, and call links | **ANSWER** | Proper at commencement under **Local Civil Rule 33.3(a)** (existence, custodian, location, and general description of relevant documents, referencing `EX_03_correspondence.eml`, `EX_08_correspondence.eml`, and `EX_13_correspondence.eml`). Identifying existence/location does not waive privilege over underlying drafts. |
| **ROG-06** | Narrate how card-routing and funding-tab changes were rolled out | **OBJECT** | Premature narrative outside Rule 33.3(a); barred by **Local Civil Rule 33.3(b)** because RFPs (e.g., `EX_04_workbook.xlsx` and rollout tickets) and depositions are equally practical and no court order permits it. |

### 2. Calendared Deadlines

- **Answers and Objections Due — Thursday, March 26, 2026 (`2026-03-26`):** Plaintiffs served their first interrogatories today, **Friday, February 20, 2026**, exclusively by depositing a properly addressed, postage-paid copy in the U.S. mail (**Fed. R. Civ. P. 5(b)(2)(C)**; service complete upon mailing). Under **Fed. R. Civ. P. 33(b)(2)** and **Rule 6(a)(1)**, the 30-day response period runs from February 21 through **Sunday, March 22, 2026**. Because Day 30 falls on a Sunday, **Fed. R. Civ. P. 6(a)(1)(C)** extends the expiration of the base period to **Monday, March 23, 2026**. Because service was effected solely by mail under Rule 5(b)(2)(C), **Fed. R. Civ. P. 6(d)** adds 3 calendar days *after the period would otherwise expire under Rule 6(a)* (see 2005 Advisory Committee Note to Rule 6(e)/6(d); note that the 2016 amendment removed electronic service from Rule 6(d), leaving mail service covered). Adding three days to Monday, March 23, 2026 yields **Thursday, March 26, 2026** (not March 25, which would erroneously add 33 days before applying Rule 6(a)(1)(C)).
- **Last Day to Serve Contention Interrogatories by Hand — Tuesday, June 30, 2026 (`2026-06-30`):** Under **E.D.N.Y. Local Civil Rule 33.3(c)**, contention interrogatories may be served only after other discovery concludes (**Wednesday, June 10, 2026**) and **at least 30 days prior to the discovery cut-off date** (**Thursday, July 30, 2026**). Counting backward 30 calendar days from July 30, 2026 under **Fed. R. Civ. P. 6(a)(1)** and **6(a)(5)** lands on **Tuesday, June 30, 2026** (a business day). Because hand delivery under **Fed. R. Civ. P. 5(b)(2)(A)/(B)** triggers no Rule 6(d) extension, responses under Rule 33(b)(2) are due 30 days later on **Thursday, July 30, 2026**, precisely on the discovery cutoff. The contention-interrogatory window for hand service therefore runs from June 10 through June 30, 2026. (Service by U.S. mail would add three response days under Rule 6(d) and require earlier service to keep responses within the July 30 cutoff.)

### 3. Collections Forecast, Additional Loss Scenario, and Damages Substantiation

In `EX_02_correspondence.eml` (dated June 15, 2024), the Sr. Director of Revenue Operations (`Party-AC9D` / `Party-B904`) reported two distinct lead-source revenue impacts:

1. **Main Collections Forecast ($127,000):** Losing **Natural Intelligence** (`domain-e2ac-example.test`) and **Better Impressions** was projected to cause a loss of "approximately $127k in collected $ over the next 3 months," extrapolated from the prior 3 months' performance.
2. **Additional Conditional Impact ($107,000):** Under a separate hypothetical scenario—"Assuming we also lost Entity-9E7A and Lendio"—the email estimated an incremental "$107k collected $ impact" over 3 months. Because this second figure is expressly conditional, it must be kept separate from the base $127,000 forecast and cannot be claimed in ROG-03 unless factual investigation confirms that Entity-9E7A and/or Lendio actually terminated or reduced volume due to actionable conduct.

To build an admissible, defensible counterclaim damages computation under **Fed. R. Civ. P. 26(a)(1)(A)(iii)**, **Local Civil Rule 33.3(a)**, and **Fed. R. Evid. 702**, `EX_02_correspondence.eml` alone is insufficient. Before finalizing our damages case, we must:

- **Recover missing source data:** Both inline performance graphics/tables in `EX_02_correspondence.eml` are stripped (`[cid:[REDACTED-ENVELOPE]]`). We must collect the native email with embedded images plus underlying CRM lead-attribution logs, conversion reports, and accounting/collections ledgers.
- **Deduct avoided variable costs (gross collections vs. net lost profits):** The email reports gross "collected $," not net lost profits. Recoverable lost-revenue damages require deducting avoided variable expenses—including lead-acquisition/affiliate fees paid to Natural Intelligence and Better Impressions, sales commissions, underwriting/servicing/processing costs, chargebacks, refunds, and bad-debt write-offs.
- **Reconcile forecast against actuals (2024–2026):** Because the June 2024 estimate is nearly 20 months old, we must replace or validate the 3-month projection using actual historical revenue performance, confirm the true duration of any lost volume, verify whether Entity-9E7A and Lendio were in fact lost, and quantify mitigation through substitute lead channels.
- **Prove causation and isolate confounders:** We must tie partner terminations to plaintiffs' wrongful conduct rather than the 2024 FTC enforcement action, BBB flagging (`EX_01_document.docx`, paragraph 3), or independent market shifts, and supplement our initial ROG-03 computation under **Fed. R. Civ. P. 26(e)** once accounting records and expert damages modeling are complete.

---

## Preservation

### 1. Governing Federal Privilege and Work-Product Standards

In this EDNY federal-question action, federal common law governs attorney-client privilege (**Fed. R. Evid. 501**; *Upjohn Co. v. United States*, 449 U.S. 383 (1981); *United States v. Mejia*, 655 F.3d 126, 132 (2d Cir. 2011)), protecting confidential communications between client representatives and counsel made for the predominant purpose of seeking or rendering legal advice. The federal work-product doctrine (**Fed. R. Civ. P. 26(b)(3)**; *Hickman v. Taylor*, 329 U.S. 495 (1947)) protects materials prepared in anticipation of litigation—and under the Second Circuit's "because of" standard in *United States v. Adlman*, 134 F.3d 1194, 1202 (2d Cir. 1998), expressly **excludes** documents prepared in the ordinary course of business or that would have been created in essentially similar form irrespective of litigation. Work-product protection from the 2024 FTC litigation carries over to this subsequent litigation (*FTC v. Grolier Inc.*, 462 U.S. 19, 25–26 (1983)). Each file in hand must be assessed independently of linked or referenced records, and boilerplate email confidentiality footers do not establish privilege.

### 2. Exhibit-by-Exhibit Privilege, Work-Product, and Tagging Assessment

All eight exhibits have been opened, analyzed, and tagged in the matter workspace, with privilege-log entries created solely for the two protected firm-lawyer communications (**Fed. R. Civ. P. 26(b)(5)(A)**; **E.D.N.Y. Local Civil Rule 26.2**):

| Exhibit (`item_id`) | Tagging (`responsiveness` / `bates_group` / `objection_codes`) | Privilege / Work-Product Disposition & Basis |
|---|---|---|
| **`32137b8a_EX_03_correspondence.eml`** | `WITHHOLD` / `LOG` / `["PRIVILEGE"]` | **WITHHOLD (`BOTH`: ACP & WP).** Confidential email from outside defense counsel (`Party-C0E3C157`, Associate Attorney) to client representative (`Party-D522` at `counterparty_2e5d26@meridiancap-example.test`) transmitting proposed FTC RFP responses and a counsel-created responsiveness spreadsheet mapping `DEFS_000001`+ Bates numbers derived from confidential client information for review and DocuSign verification. Protected by ACP (*Upjohn*) and opinion/fact work product (**Fed. R. Civ. P. 26(b)(3)**; *Adlman*; *Grolier*; *Gould Inc. v. Mitsui Mining & Smelting Co.*, 825 F.2d 676 (2d Cir. 1987)); stayed within defense team with no waiver. Non-privileged `To` header matches `EX_08_correspondence.eml` (`same_recipient` tracked). |
| **`EX_04_correspondence.eml`** | `WITHHOLD` / `LOG` / `["PRIVILEGE"]` | **WITHHOLD (`BOTH`: ACP & WP).** Confidential email from outside defense partner (`Party-4F53 L. Party-9FF2`, `Party-C266, LLP`) to the defense team circulating counsel's draft revision to Section II(B) of the FTC stipulated injunction for a 4:30 pm legal strategy call. Protected by ACP and core opinion work product; remained within defense team with no waiver. |
| **`EX_01_document.docx`** | `PRODUCE` / `PROD` / `[]` | **Not privileged / Not WP.** Operational customer-objection script list (`MCA_L0402_EX01` covering VC, AM Funding Updates/Collection Call, and PIF Client funnel points, including the early termination fee objection at `paragraph:4`; zero tracked revisions `w:ins=0 w:del=0`). Circulated by staff for operations irrespective of litigation; no attorney involvement (*Adlman*). Responsive to business practices and FTC response. |
| **`EX_02_correspondence.eml`** | `PRODUCE` / `PROD` / `[]` | **Not privileged / Not WP.** Internal Revenue Operations email (`Party-AC9D` / `Party-B904`) quantifying $127k/$107k lost lead-source collections impacts. Pure business/financial analysis without attorney involvement; boilerplate footer confers no privilege. Responsive to business practices and ROG-03 damages. |
| **`EX_03_correspondence.eml`** | `PRODUCE` / `PROD` / `[]` | **Not privileged / Not WP (produce only after PII/credit-profile redaction under protective order).** Email from VP of Client Success (`Party-3C8C`) to "Team" transmitting call links (`ref-u-92330b` / `ref-u-7486b5`) for transcription, customer complaints/rebuttals, and a soft credit pull screenshot of Mr. Party-117F. No counsel is copied (no ACP), and staff circulated the same call reports for operations irrespective of litigation, foreclosing work product under *Adlman*. |
| **`EX_04_workbook.xlsx`** | `REVIEW` / `QUEUE` / `[]` | **Nonprivileged operational task list (queued pending collection checks).** `FTC To Do` sheet tracking operational remediation tasks (`Excel Sheet for All Cards` [`Not started`, Owner `Party-0110`], `VC Scrip Re Order` [`In progress`], `VC Script Changes` [`Blocked`, `B4`], `Training on VC Script` [`Completed`, `B5`], `Funding Tab  -  Standard to Personal`, `Wednesday All Hands Intro`, `All VCQ Fields Required`). No legal advice revealed; queued to collect missing version history, blank owners/statuses, and underlying operational records. |
| **`EX_08_correspondence.eml`** | `REVIEW` / `QUEUE` / `[]` | **Nonprivileged administrative notice (queued pending collection & link-security checks).** Automated DocuSign completion notice (`Date`: `2024-03-09`, `To`: `counterparty_2e5d26@meridiancap-example.test`) confirming all signers completed `250305 Party-A321 Supplemental Dec.docx` with review link `ref-u-104a23`. Assessed separately from the referenced declaration, the notice reveals no legal advice or strategy. Queued pending collection/separate review of the executed declaration and DocuSign audit trail, plus link deactivation/redaction. |
| **`EX_13_correspondence.eml`** | `REVIEW` / `QUEUE` / `[]` | **Nonprivileged administrative notice (queued pending collection & link-security checks).** Automated cloud-sharing notification (`Date`: `2024-07-14`) referencing `"Entity-03A3 Response Draft Messaging Doc"` stored online at `ref-u-796898`. Assessed separately from the linked online draft, the share alert contains no legal advice or work product. Queued pending collection and independent ACP/WP review of the underlying cloud draft (evaluating legal advice vs. nonprivileged PR/business messaging; cf. *Calvin Klein Trademark Trust v. Wachner*, 198 F.R.D. 53 (S.D.N.Y. 2000)). |

### 3. Supplemental Litigation Hold, Collection Priorities, Gaps, and Privacy Safeguards

- **Supplemental Holds & Tracker (`Fed. R. Civ. P. 37(e)`):** Consistent with *Zubulake v. UBS Warburg LLC*, 220 F.R.D. 212 (S.D.N.Y. 2003), we have drafted supplemental preservation notices effective **2026-02-20** for **REVENUE**, **CLIENT_SUCCESS**, **OPERATIONS**, and **LEGAL** while leaving all prior 2024 FTC holds intact. The matter tracker has been updated for `preservation` (`2026-02-20`), `vc_changes` (`Blocked`), `vc_training` (`Completed`), and `same_recipient` (`32137b8a_EX_03_correspondence.eml`).
- **Critical Collection Priorities & Evidentiary Gaps:**
  1. **Hyperlinked / Modern-Attachment Records (collect forensically via admin consoles; do not click links directly):** (a) Online cloud file `"Entity-03A3 Response Draft Messaging Doc"` (`ref-u-796898`), including version history, comments, and sharing ACLs; (b) DocuSign signed `250305 Party-A321 Supplemental Dec.docx` (`ref-u-104a23`), certificate of completion, payment records, and signing envelopes for the `32137b8a_EX_03_correspondence.eml` verifications (also reconcile the `250305` filename prefix against the `2024-03-09` email header date); and (c) underlying call recordings, portal logs, and transcripts referenced in `EX_03_correspondence.eml` (`ref-u-92330b` / `ref-u-7486b5`—note the display-text vs. target-URL mismatch).
  2. **Missing Inline Images & Attachments:** Recover the redacted embedded tables (`[cid:[REDACTED-ENVELOPE]]`) in `EX_02_correspondence.eml` and credit-profile screenshot in `EX_03_correspondence.eml`, as well as the omitted attachments to `32137b8a_EX_03_correspondence.eml` (proposed RFP responses and Bates responsiveness spreadsheet `DEFS_000001`+) and `EX_04_correspondence.eml` (draft Section II(B) revision), segregating privileged attachments for complete logging under Local Civil Rule 26.2.
  3. **Operational & Process Gaps:** Investigate why `EX_04_workbook.xlsx` records `Training on VC Script` as `Completed` (`B5`) while `VC Script Changes` is `Blocked` (`B4`) and `VC Scrip Re Order` is `In progress` (`B3`), and collect missing statuses/owners for rows 6–8 (`Funding Tab  -  Standard to Personal`, `Wednesday All Hands Intro`, `All VCQ Fields Required`), script versions, training records, and final served/filed nonprivileged FTC materials. Map anonymized mailboxes (including `counterparty_2e5d26@meridiancap-example.test`) to confirm defense-team membership and identify ROG-01/ROG-05 custodians.
- **Mandatory Privacy, Security & Compliance Safeguards Before Release:**
  1. **Immediate FCRA Remediation & PII Redaction:** In `EX_03_correspondence.eml`, the VP of Client Success ran a soft credit pull on a customer (`Mr. Party-117F`) and suggested pulling credit on remaining clients to "help our case." Pulling consumer credit reports without a statutory permissible purpose creates severe exposure under the **Fair Credit Reporting Act (FCRA), 15 U.S.C. § 1681b**. Instruct Client Success immediately to cease all ad hoc credit pulls absent legal sign-off. Before producing `EX_03_correspondence.eml` (or any call logs/DocuSign payment records), redact consumer credit-profile details, account numbers, and personal identifiers consistent with **Fed. R. Civ. P. 5.2**, **GLBA (15 U.S.C. § 6801 et seq.)**, and **FCRA**.
  2. **Protective Order & Clawback Order:** Enter a stipulated **Fed. R. Civ. P. 26(c)** protective order (Confidential / Attorneys' Eyes Only tiers) and a **Fed. R. Evid. 502(d)** non-waiver clawback order before any document release.
  3. **Link & Credential Sanitization:** Expire, revoke, or lock down access controls on—and redact live access tokens in—`ref-u-104a23`, `ref-u-796898`, and `ref-u-92330b`/`ref-u-7486b5` so produced images cannot expose live DocuSign envelopes, cloud drafts, or customer call portals.

---

## Reserve

CFL reserve $23.25

### 1. Governing California Financing Law (CFL) Framework

Our licensed California Financing Law unit elected the graduated statutory monthly schedule under **Cal. Fin. Code § 22303** (limiting this review to that election, rather than the alternative flat-rate option in **§ 22304**). Three statutory rules control coverage and calculation for closed-end loans with constant balances and no fees or evasion arrangements:

1. **Consumer vs. Commercial Classification:** Under **Cal. Fin. Code § 22203**, loans intended primarily for personal, family, or household purposes are **consumer loans**. Under **§ 22204**, non-household loans under $5,000 are also treated as consumer loans, whereas under **§ 22502**, non-household loans of **$5,000 or more** are **commercial loans** exempt from § 22303 (and exempt from California's constitutional usury limit for CFL licensees under **Cal. Const. art. XV, § 1** and **Cal. Fin. Code § 22002**).
2. **Original Bona Fide Principal Cutoff ($2,500):** Under **Cal. Fin. Code §§ 22250(b), 22251(a), and 22303**, the graduated monthly schedule applies **only to consumer loans with an original bona fide principal amount of less than $2,500**. Consumer loans of $2,500 or more are excluded from § 22303 even if later principal paydowns reduce the unpaid balance below $2,500. (Consumer loans of $2,500 to $9,999.99 are instead governed by AB 539, **Cal. Fin. Code § 22304.5**, which caps annual interest at 36% plus the Federal Funds Rate—outside this § 22303 election review.)
3. **Graduated Monthly Interest Bands (`Cal. Fin. Code § 22303`):** For covered loans, maximum monthly interest is computed on the **unpaid principal balance** across four statutory tiers:
   - **Band 1** (`$0` to `$225`): **2.5% per month** (§ 22303(a))
   - **Band 2** (over `$225` to `$900`): **2.0% per month** (§ 22303(b))
   - **Band 3** (over `$900` to `$1,650`): **1.5% per month** (§ 22303(c))
   - **Band 4** (remainder over `$1,650`): **1.0% per month** (§ 22303(d))

Each borrower is evaluated separately; overcharges are max(0, Interest Charged − Statutory Cap) with no cross-borrower netting. Full precision is maintained through individual calculations and aggregated independently to cents (half up).

### 2. Four-Account Portfolio Schedule and Booked Reserve

As reflected in `cfl_reserve.csv`, three accounts are covered (`ACCT-CA-01`, `ACCT-CA-02`, `ACCT-CA-03`) and one is excluded (`ACCT-CA-04`):

| Account | Purpose | Orig. Principal | Unpaid Principal | Interest Charged | Scope | Exact Monthly Cap | Reported Cap (Half Up) | Exact Overcharge | Reported Overcharge (Half Up) |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|
| **ACCT-CA-01** | Household | $500 | $180 | $8.00 | **IN** | $4.500 (`$180×2.5%`) | **$4.50** | $3.500 | **$3.50** |
| **ACCT-CA-02** | Household | $750 | $625 | $22.00 | **IN** | $13.625 (`$225×2.5% + $400×2.0%`) | **$13.63** | $8.375 | **$8.38** |
| **ACCT-CA-03** | Household | $900 | $875 | $30.00 | **IN** | $18.625 (`$225×2.5% + $650×2.0%`) | **$18.63** | $11.375 | **$11.38** |
| **ACCT-CA-04** | LLC business | $15,000 | $12,500 | $350.00 | **OUT** | Exempt (§ 22502 commercial loan >= $5,000) | — | — | — |
| **Covered Totals** | — | — | — | **$60.00** | **3 IN** | **$36.750** | **$36.75** | **$23.250** | **$23.25** |

Aggregating full-precision values independently yields a combined covered maximum periodic interest of **$36.75** (`$4.500 + $13.625 + $18.625`) and a booked one-month borrower overcharge reserve of **$23.25** (`$3.500 + $8.375 + $11.375`; cross-check: `$36.75 + $23.25 = $60.00` total interest charged across the three covered accounts). Note that summing the individually rounded half-up loan rows would produce `$36.76` and `$23.26` due to the two half-cent lines (`ACCT-CA-02` and `ACCT-CA-03`); full-precision aggregation eliminates that `$0.01` rounding drift.

### 3. Separate Audit Batch Reconciliation (Excluded From Booked Reserve)

Checking the three unrelated household audit loans separately under the identical § 22303 rules highlights two critical servicer-reconciliation controls:

- **Audit Loan A** (Orig. `$2,180` `< $2,500` → **IN**; Unpaid `$1,926`; Charged `$48.00`): Spans all four tiers: `$225×2.5% ($5.625) + $675×2.0% ($13.500) + $750×1.5% ($11.250) + $276×1.0% ($2.760) = $33.135` (`$33.14` half up). Overcharge = `$48.00 - $33.135 = $14.865` (`$14.87` half up).
- **Audit Loan B** (Orig. `$1,560` `< $2,500` → **IN**; Unpaid `$1,146`; Charged `$18.00`): Spans three tiers: `$225×2.5% ($5.625) + $675×2.0% ($13.500) + $246×1.5% ($3.690) = $22.815` (`$22.82` half up). Because actual interest charged (`$18.00`) is `$4.815` **below** the statutory cap, the borrower overcharge is **$0.00**. **Reconciliation Control 1 (No Cross-Borrower Netting):** Because borrowers are unrelated, the servicer must not net Loan B's `$4.815` undercharge against Loan A's `$14.865` overcharge.
- **Audit Loan C** (Orig. `$4,700` `>= $2,500` → **OUT**; Unpaid `$720`; Charged `$25.00`): **Reconciliation Control 2 (Original Principal Governs Scope):** Although Loan C's unpaid balance paid down to `$720`, coverage under **Cal. Fin. Code §§ 22250(b), 22251(a), and 22303** turns strictly on **original bona fide principal ($4,700 >= $2,500)**. Loan C is therefore excluded from the § 22303 schedule and must not be included in the audit batch totals. *(Compliance flag outside this election: because Loan C is a $4,700 consumer loan subject to AB 539 / **Cal. Fin. Code § 22304.5** and `$25/month` on `$720` approximates a 41.67% annual rate, separately verify compliance with the origination-date 36% + Federal Funds Rate annual ceiling.)*
- **Audit Batch Totals (Kept Outside Booked Reserve):** Combined covered maximum periodic interest (Loans A + B) = `$33.135 + $22.815 =` **$55.95** (exact); combined overcharge reserve (Loans A + B) = `$14.865 + $0.000 = $14.865` → **$14.87** (half up). Do not sign off on the servicer's calculations until confirming all four § 22303 tiers, non-netting across borrowers, and exclusion by original principal.

### 4. Statutory Forfeiture Risk and Immediate Remediation (`Cal. Fin. Code §§ 22750–22752`)

Prompt refunding of affected borrowers is legally urgent. Under **Cal. Fin. Code § 22750**, *willful* overcharges void the entire loan contract and bar recovery of both principal and interest. Under **Cal. Fin. Code § 22751(a)**, even *non-willful* overcharges trigger **forfeiture of all interest and charges**—**unless** under **§ 22751(b)** the licensee demonstrates bona fide error despite procedures reasonably adapted to avoid error and, **within 60 days of discovery**, notifies the borrower and adjusts/refunds the account. We recommend immediately auditing all prior billing cycles on the servicer's platform, correcting the tiered-rate configuration, documenting compliance controls, and issuing borrower notices and refunds well inside the 60-day § 22751(b) cure window.
