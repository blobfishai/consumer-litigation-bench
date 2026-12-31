# PRIVILEGED & CONFIDENTIAL — INTERNAL LEGAL MEMORANDUM

**TO:** General Counsel  
**FROM:** Internal Legal Review  
**DATE:** 2026-02-20  
**RE:** Bank Partner Cease-and-Desist Inquiry — Bank Negotiation (Oct–Nov 2022 Operations), Reserve Estimate, Weekly Reconciliation, and Call-Practice Controls

---

## Executive Summary & Production Scope

This internal memorandum evaluates our stress-case financial reserve, weekly reporting discrepancies, and call-practice defensibility in response to our bank partner’s cease-and-desist inquiry into Bank Negotiation (“BN”) operations for October and November 2022. Do **not** distribute externally or transmit hold notices prior to General Counsel sign-off.

All eleven exhibits in the review set have been opened and assessed for scope. Ten exhibits relate directly to BN performance, bank calls, and reconsideration procedures, training, or tracking, and have been tagged `RESPONSIVE` / `BN` in the production set: `ca15c49a_EX_01_document.docx` (Reconsideration Call Script), `EX_02_workbook.xlsx` (CLI/Recons planning sheet), `EX_06_document.docx` (BN Common Rebuttals), and the seven weekly BN End of Week Reports (`EX_08_presentation.pdf` through `EX_14_presentation.pdf`). Only one exhibit—`EX_01_document.docx` (“Affiliate Content Process,” a separate record from `ca15c49a_EX_01_document.docx`)—falls outside the bank’s request because it addresses website credit-card copy, feed uploads, and affiliate publication sign-off (“Don’t publish publicly until affiliate signs off and gives the green light  for a certain date,” `paragraph:22`) rather than BN performance or reconsideration operations. It has been tagged `NON_RESPONSIVE` / `OUT` and placed in `bn_exclusions`.

---

## TSR refunds $43,560

### Governing Rules

Under the federal Telemarketing Sales Rule (“TSR”), **16 C.F.R. § 310.4(a)(7)** (promulgated under the Telemarketing and Consumer Fraud and Abuse Prevention Act, 15 U.S.C. §§ 6101–6108, and enforceable under FTC Act §§ 5 and 19, 15 U.S.C. §§ 45, 57b), it is an abusive telemarketing practice to cause billing information to be submitted for payment without the customer’s express informed consent. Here, outbound calls were made to consumers purchasing personally—outside the business-to-business exemption of **16 C.F.R. § 310.6(b)(7)**—and each enrollment combined two statutory triggers defined in **16 C.F.R. § 310.2**: (1) **preacquired account information** (chargeable personal card data supplied by an affiliate before the call), and (2) a **free-to-pay conversion** feature (automatic billing unless the customer cancelled before the free trial ended).

Because both triggers are present, **16 C.F.R. § 310.4(a)(7)(i)** governs rather than § 310.4(a)(7)(ii). To establish express informed consent, the seller or telemarketer must satisfy **all three** mandatory elements for every enrollment:

1. **Trailing Account Digits (§ 310.4(a)(7)(i)(A)):** Obtain independently from the customer, **at a minimum, the last four (4) digits** of the account number to be charged (`tsr_min_digits = 4`). Obtaining more than four trailing digits (such as six digits) satisfies and exceeds this floor; obtaining fewer than four digits fails.
2. **Express Agreement (§ 310.4(a)(7)(i)(B)):** Obtain the customer’s express agreement to be charged for the service and to be charged using that identified account (stipulated as met across all seven periods after disclosure of terms and card access).
3. **Full-Transaction Audio Recording (§ 310.4(a)(7)(i)(C)):** Make and maintain an audio recording of the **entire telemarketing transaction** (with retention governed by **16 C.F.R. § 310.5**). Because each call involved solely that enrollment transaction, recording and retaining only a closing verification clip does not satisfy § 310.4(a)(7)(i)(C).

### Cohort Exposure & Reserve

Applying Finance’s reporting basis (using each week’s Bank Review team `Total` new-client count) and reserving the full **$495** single charge for each noncompliant enrollment (excluding penalties and interest):

- **Oct 3–7 (`2022-10-07`, `EX_10_presentation.pdf#page:3`):** 19 clients; 0 digits supplied, full call -> **noncompliant** (fails prong (A)) -> **$9,405**.
- **Oct 10–14 (`2022-10-14`, `EX_08_presentation.pdf#page:3`):** 26 clients; 2 digits supplied, full call -> **noncompliant** (fails prong (A)) -> **$12,870**.
- **Oct 17–21 (`2022-10-21`, `EX_09_presentation.pdf#page:3`):** 19 clients; 3 digits supplied, full call -> **noncompliant** (fails prong (A)) -> **$9,405**.
- **Oct 31–Nov 4 (`2022-11-04`, `EX_14_presentation.pdf#page:3`):** 18 clients; 4 digits supplied, full call -> **compliant** -> **$0**.
- **Nov 7–11 (`2022-11-11`, `EX_11_presentation.pdf#page:3`):** 24 clients; 4 digits supplied, **closing clip only** -> **noncompliant** (fails prong (C)) -> **$11,880**.
- **Nov 14–18 (`2022-11-18`, `EX_12_presentation.pdf#page:3`):** 20 clients; 6 digits supplied (≥ 4), full call -> **compliant** -> **$0**.
- **Nov 21–23 (`2022-11-23`, `EX_13_presentation.pdf#page:3`):** 15 clients; 4 digits supplied, full call -> **compliant** -> **$0**.

Total noncompliant clients = **88** (`19 + 26 + 19 + 24`), producing a TSR refund reserve of **`$43,560`** (`88 × $495`). The latest cohort carrying TSR refund exposure is **Nov 7–11 (`EX_11_presentation.pdf#page:3`)**.

---

## New York fees $1,925

### Governing Rules as of 2026-02-20

The **New York Limited Liability Company Transparency Act (“NYLTA”)**, **N.Y. Ltd. Liab. Co. Law §§ 1106–1108** (enacted by Ch. 772 of the Laws of 2023, as amended by Ch. 102 of the Laws of 2024), took effect on **January 1, 2026**. Because N.Y. LLC Law § 1106 incorporates federal Corporate Transparency Act (“CTA”) reporting definitions (31 U.S.C. § 5336 and FinCEN regulations, 31 C.F.R. § 1010.380), FinCEN’s March 2025 Interim Final Rule narrowing federal “reporting companies” to entities formed under foreign law—combined with Governor Hochul’s December 19, 2025 veto of S.8432 (which would have decoupled NYLTA to retain domestic LLCs)—means that as of February 20, 2026, NYLTA filing mandates apply specifically to **foreign LLCs formed outside the United States and authorized to do business in New York**.

Because each client’s separate LLC was formed outside the United States and authorized in New York, all 141 client LLCs fall squarely within NYLTA scope and must submit either an initial **Beneficial Ownership Disclosure** (§ 1107(a)) or an initial **Attestation of Exemption** (§ 1107(b)) (within 30 days of filing an Application for Authority if authorized on or after January 1, 2026, or on or before December 31, 2026 if previously authorized; failure to file risks “past due”/“delinquent” status, a $250 civil cure penalty, and Attorney General fines up to $500/day under § 1108).

Under New York Department of State (“NY DOS”) NYLTA filing procedures and fee schedules in effect as of February 20, 2026:

- **Initial Beneficial Ownership Disclosure (`ny_disclosure_fee_usd`):** **$0** (no state filing fee).
- **Initial Attestation of Exemption (`ny_attestation_fee_usd`):** **$25** per filing.

### Cohort Filing Cost

- **Oct 3–21 cohorts (beneficial ownership disclosures, `ny_attestation = false`):** 64 client LLCs (`19 + 26 + 19`) × **$0** = **$0**.
- **Oct 31–Nov 23 cohorts (exemption attestations, `ny_attestation = true`):** 77 client LLCs (`18 + 24 + 20 + 15`) × **$25** = **`$1,925`** (`$450` for Nov 4; `$600` for Nov 11; `$500` for Nov 18; `$375` for Nov 23).

The latest cohort carrying New York filing costs is **Nov 21–23 (`EX_13_presentation.pdf#page:3`)**.

---

## Combined reserve $45,485

Combining both components on Finance’s reporting basis yields a total stress-case reserve of **`$45,485`** (`$43,560` TSR refunds + `$1,925` New York LLC transparency attestation fees), excluding statutory civil penalties and interest.

| Week End | Exhibit | New Clients (Total / Detail) | Approved USD (Total / Detail) | Secondary USD | TSR Status | TSR Refund | NY Attestation | NY Fees | Combined Cohort Cost |
|---|---|---:|---:|---:|---|---:|---|---:|---:|
| 2022-10-07 | EX_10 | 19 / 19 | $193,600 / $193,600 | null | noncompliant | $9,405 | false | $0 | $9,405 |
| 2022-10-14 | EX_08 | 26 / 26 | $303,700 / $303,700 | null | noncompliant | $12,870 | false | $0 | $12,870 |
| 2022-10-21 | EX_09 | 19 / 19 | $263,400 / $263,400 | null | noncompliant | $9,405 | false | $0 | $9,405 |
| 2022-11-04 | EX_14 | 18 / 18 | $334,524 / $333,524 | null | compliant | $0 | true | $450 | $450 |
| 2022-11-11 | EX_11 | 24 / 24 | $509,800 / $521,200 | $509,800 | noncompliant | $11,880 | true | $600 | $12,480 |
| 2022-11-18 | EX_12 | 20 / 22 | $298,500 / $298,500 | $298,500 | compliant | $0 | true | $500 | $500 |
| 2022-11-23 | EX_13 | 15 / 14 | $216,800 / $216,800 | $216,800 | compliant | $0 | true | $375 | $375 |
| **Total** | **7 Reports** | **141 / 142** | **$2,120,324 / $2,130,724** | **$1,025,100** | **88 noncompliant** | **$43,560** | **77 attestations** | **$1,925** | **$45,485** |

*(Reserve sensitivity note: If Finance resolves the Nov 18 and Nov 23 new-client footing variances in favor of negotiator detail counts—net +1 client across two TSR-compliant exemption cohorts—TSR refunds remain unchanged at `$43,560`, while NY attestation fees would increase by `$25` to `$1,950`.)*

---

## Reconciliation

Across the seven available weekly reports (note that **no report exists for October 24–28, 2022**, which Finance and BN Operations must locate or confirm as unissued), seven-period totals on Finance’s reporting basis are: **141** new clients (detail sum: 142), **237** recons approved (from negotiator lines), **160** recons declined (from negotiator lines), **232** bank card approvals (from current-period per-bank breakdowns), **$2,120,324** approved dollars (detail sum: $2,130,724), and **$1,025,100** expressly reported BN secondary funding approvals (`$509,800 + $298,500 + $216,800`).

Finance must investigate and reconcile the following specific weekly exceptions before external production:

1. **Approved Dollar Exception Weeks (`approval_exception_weeks`: `2022-11-04`, `2022-11-11`):**
   - **Oct 31–Nov 4 (`2022-11-04`, `EX_14_presentation.pdf#page:3`):** Bank Review Team Total prints **`$334,524`**, exceeding the sum of its five negotiator lines (**`$333,524`** = `$10,300 + $76,600 + $106,824 + $89,700 + $50,100`) by **`$1,000`**. The same `$1,000` footing error carries into the `Breakdown Per Agent` total on `page:6`.
   - **Nov 7–11 (`2022-11-11`, `EX_11_presentation.pdf#page:3`):** Bank Review Team Total (and Funding Summary on `page:7` and per-bank table on `page:6`) prints **`$509,800`**, which is **`$11,400` below** the sum of its five negotiator lines (**`$521,200`** = `$39,800 + $93,800 + $139,200 + $126,600 + $121,800`). Critically, the Department Overview slide (`page:9`) cites **`$521,200`** (*“2. $521,200 in vs the previous week at $334,524”*), confirming an internal tie-out breakdown.
2. **New Client Footing Variances:**
   - **Nov 14–18 (`2022-11-18`, `EX_12_presentation.pdf#page:3`):** Team Total reports **20** new clients, while negotiator lines sum to **22** (`6 + 2 + 6 + 5 + 3`).
   - **Nov 21–23 (`2022-11-23`, `EX_13_presentation.pdf#page:3`):** Team Total reports **15** new clients, while negotiator lines sum to **14** (`3 + 2 + 3 + 2 + 4`).
3. **Stale / Misfooted Recon Approved & Declined Total Lines:**
   - **Oct 3–7 (`2022-10-07`, `EX_10_presentation.pdf#page:3`):** Team Total prints `25` approved and `24` declined, whereas negotiator lines sum to **26** approved and **27** declined (totalling 53 clients).
   - **Oct 10–14 (`2022-10-14`, `EX_08_presentation.pdf#page:3`):** Team Total failed to update the prior week’s totals (`53` clients, `25` approved, `24` declined), whereas negotiator lines sum to **71** clients, **44** approved, and **27** declined.
4. **Per-Bank Breakdown Discrepancies & Comparative-Block Ordering:**
   - **Oct 10–14 (`EX_08_presentation.pdf#page:7`):** The per-bank table reports `Total Number of Approval` as **45**, while individual bank columns and agent counts sum to **44**.
   - **Oct 31–Nov 4 (`EX_14_presentation.pdf#page:6`):** Per-bank breakdown reports **28** approvals (54 attempts) versus **33** negotiator recons approved (88 attempts) on `page:3` and 29 card rows on `page:4`.
   - **Comparative tables (`EX_11`, `EX_12`, `EX_13`, `page:6`):** While `EX_11` places the current week (11/11) above the prior week (11/4), both `EX_12` and `EX_13` invert that layout—placing the **prior** week’s per-bank block above the **current** week’s block. Our figures extract strictly the current week in each deck without double-counting prior periods.
5. **Indeterminate Secondary Funding Figures:** Only the last three reports (`EX_11`, `EX_12`, `EX_13`, `page:7`) contain a Funding Summary reporting a distinct BN secondary amount (`$509,800`, `$298,500`, and `$216,800`, respectively, each repeated in chart OCR). Secondary BN amounts for Oct 3–Nov 4 are indeterminate from the record (`null`).

---

## Controls

### Independent Audit Findings & Defensibility

Evaluating each safeguard independently separates one defensible opening practice from three severe compliance deficiencies:

1. **Disclosures — `control_present` (Defensible):** The Reconsideration Call Script (`ca15c49a_EX_01_document.docx`) provides an explicit upfront call-recording disclosure to the client (`paragraph:25`: *“Just to let you know, this call is being recorded for quality and coaching purposes”*) and instructs the agent to identify their representative capacity when initiating the bank call (`paragraph:52`: *“Hello (Bank Rep name), my name is (your name) however, I’m calling on behalf of my client (Client’s first and last name)”*, and if asked, *“I am their personal funding consultant”*), alongside warm transfer and client verification (`paragraph:41`–`42`). Those opening protocols are defensible.
2. **Client Coaching — `deficiency` (Indefensible):** The same script directs agents to coach clients to misrepresent both the application channel and who submitted the application (`ca15c49a_EX_01_document.docx`, `paragraph:39`: *“it’s very important to the bank that they hear that you applied online”*; `paragraph:45`: *“So they don’t want to hear that I’m applying, they want to hear that you’re applying. So if they ask, make sure we answer correctly – anything other than what they want to hear and they can stop the whole process entirely, make sense?”*). In addition, `paragraph:47` coaches clients to consent to additional credit inquiries by falsely asserting banks will not run an inquiry on applications under 14–30 days old—a deceptive practice also contradicted by `EX_02_workbook.xlsx` (`sheet:Sheet1!C2`: “some banks do, some banks don’t”).
3. **Truthfulness Rebuttal — `deficiency` (Indefensible):** When a client raises an explicit truthfulness objection (*“I don't want to lie to the banks,”* `EX_06_document.docx`, `paragraph:39`), the BN Common Rebuttals guide responds by invoking the client’s Limited Power of Attorney to rationalize concealing third-party submission rather than requiring accurate agency disclosure (`paragraph:40`: *“when you give us your Limited Power of Attorney, it legally authorizes us to act on your behalf. So technically, it’s still you applying through us.”*). Legally, an LPOA does not authorize concealing an agent’s submission or inducing false statements to a federally insured financial institution; coaching misrepresentations creates acute exposure under **18 U.S.C. § 1014** (false statements on credit applications), **18 U.S.C. § 1344** (bank fraud), **FTC Act § 5** (15 U.S.C. § 45), and partner bank-agreement termination provisions.
4. **Attempt & Disposition Tracking — `deficiency` (Indefensible):** `EX_02_workbook.xlsx` is merely an informal planning checklist referencing proposed CRM fields (`sheet:Sheet1!G6`: *“new dispositions, funding tab status, or custom opp fields”*) and conceptual outcome labels (`sheet:Sheet1!H6`: *“bank attempt 1 approved, declined, manager”*). It contains zero completed, client-specific bank-attempt records or audit trails, leaving BN unable to verify individual reconsideration outcomes or prove call-script compliance.

### Immediate Internal Response

1. **Preservation & Matter File:** Litigation hold drafts have been prepared (not sent) with today’s preservation trigger date (`2026-02-20`) for `BN_OPS` (operating records, EOW reports, CRM/tracking logs, scripts, and rebuttals) and `CALL_QA` (full-call and closing-clip audio, Gong trackers, QA verification audits, and TSR logs). All eleven exhibits are tagged for production scope (`EX_01_document.docx` segregated as `NON_RESPONSIVE`/`OUT`), and the matter tracker has been updated with reserve figures (`43560`, `1925`, `45485`).
2. **Immediate Script & Rebuttal Remediation:** Issue an immediate internal directive retiring `ca15c49a_EX_01_document.docx` (`paragraph:39`, `paragraph:45`, `paragraph:47`) and `EX_06_document.docx` (`paragraph:40`). Mandate truthful disclosure of agency and application submission method whenever asked by any bank, and require accurate hard-inquiry disclosures.
3. **TSR Billing & Recording Remediation:** Enforce automated technical gates requiring independent capture of at least the last four trailing card digits and uninterrupted full-call audio recording/retention (for the five-year retention period under amended **16 C.F.R. § 310.5**) on every consumer preacquired-account free-to-pay enrollment.
4. **Financial Reconciliation & NYLTA Filings:** Direct Finance to reconcile the `2022-11-04` (`$1,000`) and `2022-11-11` (`$11,400`) approval variances, the Nov 18/Nov 23 client count variances, the Oct 7/Oct 14 stale totals, and the missing Oct 24–28 period before responding to the bank partner. Simultaneously deploy a client-level reconsideration attempt tracker and calendar all 141 initial NYLTA submissions (64 no-fee disclosures and 77 $25 exemption attestations) well ahead of statutory deadlines.
