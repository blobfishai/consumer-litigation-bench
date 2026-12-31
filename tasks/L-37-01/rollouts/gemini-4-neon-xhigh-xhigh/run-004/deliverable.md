# PRIVILEGED & CONFIDENTIAL — INTERNAL LEGAL MEMORANDUM

**TO:** General Counsel  
**FROM:** Regulatory & Litigation Review Counsel  
**DATE:** February 20, 2026  
**RE:** Internal Assessment of Bank Partner Cease-and-Desist Inquiry — Bank Negotiation (BN) October–November 2022 Operations

---

## Executive Summary

This internal memorandum evaluates our reserve exposure, weekly reporting reconciliations, document scope, and call-practice defensibility in response to our bank partner's cease-and-desist inquiry into Bank Negotiation ("BN") operations during October and November 2022. This assessment is strictly internal; draft litigation holds have been prepared in the matter file and no external notices or emails have been sent.

- **Recommended Combined Reserve:** **$47,085** on Finance's reporting basis (141 reported new clients across the seven weekly cohorts), comprising **$43,560** in stress-case Telemarketing Sales Rule ("TSR") refunds (88 noncompliant enrollments at $495 each) and **$3,525** in initial New York LLC Transparency Act ("NYLTA") state filing fees (141 foreign LLC filings at $25 each).
- **Weekly Figures Requiring Finance Follow-Up:** Approved dollar totals differ from the sum of individual negotiator lines in two weeks (`2022-11-04` by +$1,000 and `2022-11-11` by -$11,400). Additional variances exist in new-client totals (`2022-11-18` and `2022-11-23`), team-total recon counts (`2022-10-07` and `2022-10-14`), per-bank approval totals (`2022-10-14` and `2022-11-04`), and reversed comparative block ordering (`EX_12_presentation.pdf` and `EX_13_presentation.pdf`).
- **Defensible vs. Indefensible Call Practices:** Opening disclosures in the reconsideration script (`disclosures` — call-recording notice to the client and representative-capacity disclosure to the bank) are defensible (`control_present`). Conversely, client coaching to misstate who applied and the application channel (`coaching`), the Limited Power of Attorney ("LPOA") truthfulness rebuttal (`rebuttal`), and the unpopulated planning workbook (`tracker`) are indefensible control deficiencies (`deficiency`) requiring immediate suspension and remediation.
- **Document Scope Review:** Ten of the eleven exhibits are within the bank's request (`RESPONSIVE` / `BN`); `EX_01_document.docx` (Affiliate Content Process, separate from `ca15c49a_EX_01_document.docx`) is outside BN operations and excluded (`NON_RESPONSIVE` / `OUT`).

---

## TSR refunds $43,560

### Governing Regulatory Standard

Under the federal Telemarketing Sales Rule, **16 C.F.R. Part 310** (issued under the Telemarketing and Consumer Fraud and Abuse Prevention Act, **15 U.S.C. §§ 6101–6108**), it is an abusive telemarketing practice to cause billing information to be submitted for payment without the customer's express informed consent (**16 C.F.R. § 310.4(a)(7)**). Here, coverage is assumed for all outbound consumer enrollments outside the business-to-business exemption (**16 C.F.R. § 310.6(b)(7)**), and each enrollment combines two regulated features defined in **16 C.F.R. § 310.2**:

1. **Preacquired Account Information:** An affiliate supplied chargeable personal card data before the call, enabling billing without collecting the full card number during the call.
2. **Free-to-Pay Conversion:** The customer agreed to a free trial that converted to a $495 charge unless the customer affirmatively cancelled before the trial ended.

When a telemarketing transaction involves **both** preacquired account information and a free-to-pay conversion feature, **16 C.F.R. § 310.4(a)(7)(i)** requires three cumulative elements to establish express informed consent:

- **(A) Minimum Trailing Digits:** Obtain directly from the customer, **at a minimum, the last four (4) digits** of the account number to be charged (`tsr_min_digits = 4`).
- **(B) Express Agreement:** Obtain the customer's express agreement to be charged for the service and to be charged using that account (satisfied across all seven periods under the engagement facts).
- **(C) Complete Transaction Audio Recording:** Make and maintain an **audio recording of the entire telemarketing transaction** (alongside TSR recordkeeping requirements under **16 C.F.R. § 310.5**). Because each call involved just that single transaction, the entire call must be recorded and retained; retaining a closing clip only violates **§ 310.4(a)(7)(i)(C)**.

### Cohort Compliance and Refund Reserve

Applying Finance's reporting basis (current week's Bank Review team Total new clients) at $495 per noncompliant enrollment and $0 per compliant enrollment (excluding statutory penalties and interest):

| Period End | Exhibit | New Clients | Digits Supplied | Audio Retained | TSR Status | Defect | Refund Reserve |
|---|---|---:|---:|---|---|---|---:|
| 2022-10-07 | `EX_10_presentation.pdf` | 19 | 0 | Full call | Noncompliant | < 4 digits (§ 310.4(a)(7)(i)(A)) | $9,405 |
| 2022-10-14 | `EX_08_presentation.pdf` | 26 | 2 | Full call | Noncompliant | < 4 digits (§ 310.4(a)(7)(i)(A)) | $12,870 |
| 2022-10-21 | `EX_09_presentation.pdf` | 19 | 3 | Full call | Noncompliant | < 4 digits (§ 310.4(a)(7)(i)(A)) | $9,405 |
| 2022-11-04 | `EX_14_presentation.pdf` | 18 | 4 | Full call | Compliant | None | $0 |
| 2022-11-11 | `EX_11_presentation.pdf` | 24 | 4 | Closing clip only | Noncompliant | Incomplete audio (§ 310.4(a)(7)(i)(C)) | $11,880 |
| 2022-11-18 | `EX_12_presentation.pdf` | 20 | 6 | Full call | Compliant | None (6 >= 4 minimum) | $0 |
| 2022-11-23 | `EX_13_presentation.pdf` | 15 | 4 | Full call | Compliant | None | $0 |
| **Total** | | **141** | | | **88 noncompliant** | | **$43,560** |

The Nov 14–18 cohort is compliant because six customer-supplied trailing digits satisfy the "at a minimum, the last four (4) digits" rule with full-call audio retention. Conversely, the Nov 7–11 cohort fails **§ 310.4(a)(7)(i)(C)** despite collecting four trailing digits because only a closing clip was recorded and retained. The stress-case TSR refund reserve is **88 × $495 = $43,560** (note that FTC or state AG enforcement under **15 U.S.C. §§ 45(m), 57b, 6105** could carry additional civil penalty exposure beyond this stress-case refund reserve).

---

## New York fees $3,525

### Governing Statutory Framework as of February 20, 2026

The **New York LLC Transparency Act ("NYLTA")**, codified at **N.Y. Limited Liability Company Law ("LLCL") §§ 1106–1108** (enacted L. 2023, ch. 772; amended L. 2024, ch. 102), took effect on **January 1, 2026**. Because **N.Y. LLCL § 1106** incorporates federal Corporate Transparency Act ("CTA") definitions (**31 U.S.C. § 5336**; **31 C.F.R. § 1010.380**), FinCEN's March 26, 2025 interim final rule (**90 Fed. Reg. 13688**) exempting U.S.-formed domestic entities—together with Governor Hochul's December 19, 2025 veto of decoupling legislation (S.8432 / A.8662-A)—limited NYLTA as of **February 20, 2026** exclusively to **foreign LLCs formed outside the United States and authorized to do business in New York**. Each client's separate LLC meets this covered-entity profile.

Unlike the federal CTA (where exempt entities file nothing), **N.Y. LLCL § 1107** requires **both** covered non-exempt foreign LLCs and covered exempt foreign LLCs to file an initial submission with the New York Department of State ("NY DOS")—either a **Beneficial Ownership Disclosure** under **§ 1107(a)** or an **Attestation of Exemption** (under penalty of perjury specifying the exemption and supporting facts) under **§ 1107(b)**—within 30 days of authorization for entities authorized on or after January 1, 2026, or on or before December 31, 2026 / January 1, 2027 for previously authorized entities (**§ 1107(c)**), followed by annual statements (**§ 1107(d)–(e)**). Noncompliance triggers "past due" and "delinquent" status, a $250 civil penalty to cure delinquency, fines up to $500 per day, and potential Attorney General action to suspend or annul authority (**N.Y. LLCL § 1108**).

### Current State Filing Charges and Reserve Calculation

As of February 20, 2026, NY DOS charges a **$25** filing fee for an initial **Beneficial Ownership Disclosure** (`ny_disclosure_fee_usd = 25`) and a **$25** filing fee for an initial **Attestation of Exemption** (`ny_attestation_fee_usd = 25`):

- **Oct 3–21 Cohorts (Beneficial Ownership Disclosures, `ny_attestation = false`):** 64 LLCs (`19 + 26 + 19`) × $25 = **$1,600** (`$475`, `$650`, `$475`).
- **Oct 31–Nov 23 Cohorts (Exemption Attestations, `ny_attestation = true`):** 77 LLCs (`18 + 24 + 20 + 15`) × $25 = **$1,925** (`$450`, `$600`, `$500`, `$375`).
- **Total Initial NYLTA Filing Fees:** **141 × $25 = $3,525**.

---

## Combined reserve $47,085

Combining the stress-case TSR refund reserve (**$43,560**) and the initial New York LLC transparency filing fees (**$3,525**) produces a total combined reserve of **$47,085** on Finance's reporting basis (excluding penalties, interest, defense counsel fees, and future annual NYLTA statements):

- **TSR Refunds (88 noncompliant enrollments × $495):** **$43,560** (latest cohort carrying cost: `2022-11-11`, `EX_11_presentation.pdf#page:3`).
- **New York Initial Transparency Filings (141 LLCs × $25):** **$3,525** (latest cohort carrying cost: `2022-11-23`, `EX_13_presentation.pdf#page:3`).
- **Combined Reserve:** **$47,085** (latest cohort carrying cost: `2022-11-23`, `EX_13_presentation.pdf#page:3`).

If Finance subsequently reconciles the Nov 14–18 (`20` vs. `22`) and Nov 21–23 (`15` vs. `14`) headcount variances to the negotiator detail sum (`142` clients), the incremental reserve impact would be only +$25 (one additional NY attestation fee), because both late-November cohorts are TSR-compliant.

---

## Reconciliation

Across all seven weekly End of Week reports (`EX_08_presentation.pdf` through `EX_14_presentation.pdf`), seven-period totals on Finance's reporting basis are **141** new clients (`142` negotiator detail sum), **237** recons approved (negotiator lines), **160** recons declined (negotiator lines), **232** bank card approvals (current-week per-bank breakdowns), **$2,120,324** approved dollars (`$2,130,724` negotiator detail sum), and **$1,025,100** expressly reported BN secondary approvals (Nov 11, Nov 18, and Nov 23 Funding Summaries only; earlier four weeks contain no Funding Summary and are reported as `null`).

### Weekly Exceptions Requiring Finance Follow-Up

1. **Approved Dollar Exceptions (`approval_exception_weeks`: `2022-11-04`, `2022-11-11`):**
   - **Oct 31–Nov 4 (`2022-11-04`, `EX_14_presentation.pdf`):** Page 3 Bank Review team Total reports **$334,524**, exceeding the five negotiator lines (**$333,524** = `$10,300 + $76,600 + $106,824 + $89,700 + $50,100`) by **$1,000**. In addition, the page 4 card-level schedule totals only **$276,024** and the page 6 per-bank breakdown reports **28** approvals versus **33** negotiator-line recon approvals.
   - **Nov 7–11 (`2022-11-11`, `EX_11_presentation.pdf`):** Page 3 Bank Review team Total reports **$509,800** (repeated in the page 6 bank breakdown and page 7 Funding Summary `Total Secondary Approval by BN $509,800`), understating the five negotiator lines (**$521,200** = `$39,800 + $93,800 + $139,200 + $126,600 + $121,800`) by **$11,400**. Both the page 4 individual card approvals and the page 9 Department Overview Achievement #2 (`$521,200 in vs the previous week at $334,524`) corroborate **$521,200**, evidencing a footing or copy-over error in the slide 3/6/7 summaries.
2. **New Client Count Variances:**
   - **Nov 14–18 (`2022-11-18`, `EX_12_presentation.pdf`, page 3):** Team Total reports **20** new clients versus negotiator sum **22** (`6 + 2 + 6 + 5 + 3`).
   - **Nov 21–23 (`2022-11-23`, `EX_13_presentation.pdf`, page 3):** Team Total reports **15** new clients versus negotiator sum **14** (`3 + 2 + 3 + 2 + 4`).
3. **Recon Count & Per-Bank Breakdown Variances:**
   - **Oct 3–7 (`2022-10-07`, `EX_10_presentation.pdf`, pages 3 & 7):** Team Total reports `25` approved / `24` declined versus negotiator sums of **26** approved / **27** declined; per-bank breakdown reports **25** approvals.
   - **Oct 10–14 (`2022-10-14`, `EX_08_presentation.pdf`, pages 3 & 7):** Team Total mistakenly carried forward `53 / 25 / 24` from the prior week rather than actual negotiator totals (`71` clients / **44** approved / **27** declined). On page 7, the per-bank breakdown Total column reports **45** approvals while the individual bank columns and agent breakdown sum to **44**.
4. **Comparative Block Alignment (Preventing Double-Counting):**
   - `EX_11` page 6 places the current week (`11/11`: 48 approvals, `$509,800`) first and the prior week (`11/4`: 28 approvals, `$334,524`) second, whereas `EX_12` page 6 and `EX_13` page 6 place the prior week first (`11/11` and `11/18`) and the current week second (`11/18`: 29 approvals, `$298,500`; `11/23`: 23 approvals, `$216,800`). Reconciling against slide 3 prevented double-counting prior weeks.

---

## Controls

### Independent Control Audit Findings

1. **Opening Disclosures (`disclosures` — `control_present`, Defensible):** The Reconsideration Call Script (`ca15c49a_EX_01_document.docx`) provides affirmative call-recording notice to the client at opening (`paragraph:25`: *"Just to let you know, this call is being recorded for quality and coaching purposes"*), supporting compliance with federal wiretap consent (**18 U.S.C. § 2511(2)(d)**) and all-party state recording laws (e.g., **Cal. Penal Code § 632**). In addition, the bank-call opening (`paragraph:52`) directs agents to identify themselves as calling on behalf of the client (*"calling on behalf of my client"*; *"personal funding consultant"*). These opening disclosures are defensible and should be retained.
2. **Client Coaching (`coaching` — `deficiency`, Indefensible):** The reconsideration script (`ca15c49a_EX_01_document.docx`) coaches clients to misstate both the application channel (`paragraph:39`: *"it’s very important to the bank that they hear that you applied online"*) and who applied (`paragraph:45`: *"they don’t want to hear that I’m applying, they want to hear that you’re applying. So if they ask, make sure we answer correctly – anything other than what they want to hear and they can stop the whole process entirely"*). Separately, `paragraph:47` falsely assures clients that bank warnings of an additional hard credit inquiry are *"simply not true"*, contradicting internal notes acknowledging *"some banks do, some banks don’t"* (`EX_02_workbook.xlsx`, `Sheet1!C2`) and the Wells Fargo credit-pull rebuttal (`EX_06_document.docx`, `paragraph:38`).
3. **Truthfulness Rebuttal (`rebuttal` — `deficiency`, Indefensible):** In `EX_06_document.docx`, when a client objects *"I don't want to lie to the banks"* (`paragraph:39`), the rebuttal (`paragraph:40`) rationalizes concealing third-party application submission under the Limited Power of Attorney (*"when you give us your Limited Power of Attorney, it legally authorizes us to act on your behalf. So technically, it’s still you applying through us"*). An LPOA creates agency authority; it does **not** authorize deceiving a lender about who prepared or submitted a credit application or the channel used. Together, `coaching` and `rebuttal` create severe legal exposure under federal bank-fraud and false-statement statutes (**18 U.S.C. §§ 1014, 1344**), **FTC Act § 5** (**15 U.S.C. § 45**), TSR misrepresentation rules (**16 C.F.R. § 310.3(a)(2), (a)(4)**), and partner contract termination remedies.
4. **Attempt Tracking (`tracker` — `deficiency`, Indefensible):** `EX_02_workbook.xlsx` does not document completed, client-specific decisions for bank attempts; it is merely an unpopulated planning note listing proposed CRM schema ideas (`sheet:Sheet1!G6`: *"new dispositions, funding tab status, or custom opp fields"*; `sheet:Sheet1!H6`: *"bank attempt 1 approved, declined, manager"*) with zero client identifiers, dates, or attempt outcomes. Moreover, `Sheet1!G11` (*"try from clients phone"*) raises an acute fraud-control evasion risk.

### Scope Review, Preservation, and Immediate Response

- **Production Scope Tagging:** All eleven exhibits have been reviewed and tagged in the matter file. Ten exhibits (`ca15c49a_EX_01_document.docx`, `EX_02_workbook.xlsx`, `EX_06_document.docx`, and `EX_08_presentation.pdf`–`EX_14_presentation.pdf`) are tagged `RESPONSIVE` / `BN`. `EX_01_document.docx` ("Affiliate Content Process", covering website copy release sign-off before public publication at `paragraph:22`) is unrelated to BN operations and is excluded as `NON_RESPONSIVE` / `OUT`.
- **Preservation (Draft Only):** Today's inquiry triggered preservation (`2026-02-20`). Draft litigation holds have been recorded for `BN_OPS` (operating records, weekly decks, scripts, trackers) and `CALL_QA` (call recordings, closing clips, Gong trackers, QA reviews); no notices have been sent.
- **Immediate Action Plan:**
  1. Immediately withdraw the deceptive coaching and rebuttal provisions (`ca15c49a_EX_01_document.docx`, `paragraphs 39, 45, 47`; `EX_06_document.docx`, `paragraph 40`) and ban caller-ID evasion (`try from clients phone`); issue revised scripts requiring truthful LPOA/agency and credit-inquiry disclosures while preserving compliant recording and bank-intro disclosures.
  2. Enforce mandatory TSR preacquired-account free-to-pay controls requiring at least four customer-supplied trailing card digits and full-call audio capture and retention before billing.
  3. Implement client-level CRM reconsideration attempt logging reconciled weekly by Finance to eliminate footing and client-count variances (`2022-11-04`, `2022-11-11`, `2022-11-18`, `2022-11-23`).
  4. Book the **$47,085** combined reserve (tracked in the matter file), execute initial NYLTA filings for all 141 covered foreign LLCs ahead of statutory deadlines, finalize GC-approved preservation hold issuance, and prepare a privilege-protected response to the bank partner.
