# INTERNAL MEMORANDUM — ATTORNEY-CLIENT PRIVILEGED / WORK PRODUCT

**TO:** General Counsel  
**FROM:** Internal Legal & Compliance Review Team  
**DATE:** February 20, 2026  
**RE:** Bank Partner Cease-and-Desist Inquiry — Bank Negotiation (Oct.–Nov. 2022) Reserve Analysis, Weekly Reconciliation, Control Audit, and Scope Review

## Executive Summary

Following our bank partner's cease-and-desist inquiry into Bank Negotiation (BN) operations for October and November 2022, we reviewed all eleven exhibits, audited enrollment billing consent under the federal Telemarketing Sales Rule (TSR), quantified initial New York LLC Transparency Act (NYLTA) filing charges as of February 20, 2026, reconciled all seven End of Week reports on Finance's reporting basis, and evaluated BN's call scripts, rebuttals, and tracking controls.

- **Recommended Combined Reserve:** **$47,085**, consisting of **$43,560** for TSR enrollment refunds (88 noncompliant clients × $495) and **$3,525** for initial NYLTA state filing fees (141 foreign LLC filings × $25).
- **Weekly Approval-Dollar Exceptions Requiring Follow-Up:** **2022-11-04** (`EX_14_presentation.pdf`, Team Total $334,524 vs. negotiator detail $333,524, +$1,000) and **2022-11-11** (`EX_11_presentation.pdf`, Team Total $509,800 vs. negotiator detail $521,200, -$11,400), alongside client-count, recon-count, and comparative-table anomalies detailed below.
- **Defensible vs. Indefensible Call Practices:** Only the opening recording disclosure and representative-capacity bank introduction (`disclosures`, `control_present`) are defensible. Client coaching to misrepresent application channel and applicant identity (`coaching`, `deficiency`), LPOA rationalization against truthfulness (`rebuttal`, `deficiency`), false assurances regarding additional hard credit inquiries, and lack of an auditable client-level disposition log (`tracker`, `deficiency`) are indefensible and require immediate remediation.
- **Scope Exclusions:** Ten of eleven exhibits are responsive (`RESPONSIVE` / `BN`). Only **`EX_01_document.docx`** (Affiliate Content Process, `MCA_L3701_EX01`) is outside the bank partner's request (`NON_RESPONSIVE` / `OUT`), distinct from the separate responsive Reconsideration Call Script **`ca15c49a_EX_01_document.docx`** (`MCA_L3702_EX01`).

---

## TSR refunds $43,560

Under the federal Telemarketing Sales Rule (**16 C.F.R. Part 310**, promulgated under the Telemarketing and Consumer Fraud and Abuse Prevention Act, **15 U.S.C. §§ 6101–6108**), causing billing information to be submitted for payment without the customer's express informed consent is an abusive telemarketing practice (**16 C.F.R. § 310.4(a)(7)**). Because an affiliate supplied chargeable personal card data before each outbound consumer call (**preacquired account information**, **16 C.F.R. § 310.2**) and the customer agreed to be billed unless cancelling before the free trial ended (**free-to-pay conversion**, **16 C.F.R. § 310.2**), every enrollment is governed by **16 C.F.R. § 310.4(a)(7)(i)** (with the B2B exemption at **16 C.F.R. § 310.6(b)(7)** inapplicable to personal consumer purchases).

To establish valid express informed consent under **16 C.F.R. § 310.4(a)(7)(i)(A)–(C)**, the seller or telemarketer must satisfy three cumulative requirements for every transaction:
1. Obtain from the customer, **at a minimum, the last four (4) digits** of the account number to be charged (`tsr_min_digits = 4`) (**§ 310.4(a)(7)(i)(A)**);
2. Obtain the customer's **express agreement** to be charged for the goods or services and to be charged using that account (**§ 310.4(a)(7)(i)(B)**); and
3. Make and maintain an **audio recording of the entire telemarketing transaction** (**§ 310.4(a)(7)(i)(C)**; see also recordkeeping requirements at **16 C.F.R. § 310.5**). Because each call involved a single transaction, recording only a closing clip fails **§ 310.4(a)(7)(i)(C)**.

Applying **16 C.F.R. § 310.4(a)(7)(i)** across the seven reported cohorts (using Bank Review Team Total new client counts per Finance's reporting basis, at $495 per noncompliant enrollment, excluding FTC Act **15 U.S.C. §§ 45(m)(1)(A), 57b** civil penalties and interest):

- **Oct 3–7 (`2022-10-07`, `EX_10_presentation.pdf` p. 3):** 19 clients; 0 digits supplied (< 4), full call → **noncompliant** (fails prong A) → **$9,405**.
- **Oct 10–14 (`2022-10-14`, `EX_08_presentation.pdf` p. 3):** 26 clients; 2 digits supplied (< 4), full call → **noncompliant** (fails prong A) → **$12,870**.
- **Oct 17–21 (`2022-10-21`, `EX_09_presentation.pdf` p. 3):** 19 clients; 3 digits supplied (< 4), full call → **noncompliant** (fails prong A) → **$9,405**.
- **Oct 31–Nov 4 (`2022-11-04`, `EX_14_presentation.pdf` p. 3):** 18 clients; 4 digits supplied, full call → **compliant** → **$0**.
- **Nov 7–11 (`2022-11-11`, `EX_11_presentation.pdf` p. 3):** 24 clients; 4 digits supplied, **closing clip only** → **noncompliant** (fails prong C) → **$11,880**.
- **Nov 14–18 (`2022-11-18`, `EX_12_presentation.pdf` p. 3):** 20 clients; 6 digits supplied (satisfies "at a minimum" 4 digits), full call → **compliant** → **$0**.
- **Nov 21–23 (`2022-11-23`, `EX_13_presentation.pdf` p. 3):** 15 clients; 4 digits supplied, full call → **compliant** → **$0**.

Total noncompliant clients equal **88** (19 + 26 + 19 + 24), requiring a TSR refund reserve of **$43,560**. The latest cohort carrying a TSR refund cost is **2022-11-11** (`EX_11_presentation.pdf#page:3`). Note that outside the stress-case reserve, regulatory referral could still expose the company to statutory FTC civil penalties under 15 U.S.C. § 45(m)(1)(A).

---

## New York fees $3,525

As of **February 20, 2026**, the **New York LLC Transparency Act (NYLTA)** (**N.Y. Limited Liability Company Law (LLCL) §§ 1106–1108**, enacted by L. 2023, ch. 772 and amended by L. 2024, ch. 102, effective **January 1, 2026**) governs beneficial ownership transparency filings with the New York Department of State (NY DOS). Because **N.Y. LLCL § 1106** incorporates federal Corporate Transparency Act definitions (**31 U.S.C. § 5336(a)** and **31 C.F.R. § 1010.380**), FinCEN's March 2025 Interim Final Rule narrowed federal "reporting company" status exclusively to foreign (non-U.S.) entities registered in a U.S. state, and Governor Kathy Hochul vetoed S. 8432 (the decoupling bill) on December 19, 2025, NY DOS confirmed that effective January 1, 2026, NYLTA applies **only to LLCs formed outside the United States and authorized to do business in New York**.

Because each of the 141 clients' separate LLCs was **formed outside the U.S. and authorized in New York**, all 141 LLCs are subject to NYLTA. Unlike the federal CTA (which imposes no filing requirement on exempt entities and charges $0 for BOI reports), NYLTA mandates initial filings by **both** non-exempt reporting companies (a **Beneficial Ownership Disclosure** under **N.Y. LLCL § 1107(a)**) and exempt companies (a sworn **Attestation of Exemption** under penalty of perjury under **N.Y. LLCL § 1107(b)**). Neither N.Y. LLCL § 1107 nor § 1101 specifies a separate fee, and pursuant to **N.Y. Executive Law § 96(9)(b)** ($25 fee for filing any other certificate or instrument under any provision of law) and NY DOS's January 2026 NYLTA filing instructions, the current New York state filing charge is **$25** per initial filing for **both** filing types:

- **Beneficial Ownership Disclosures (Oct 3–21 cohorts, `ny_attestation = false`):** 64 LLCs (19 + 26 + 19) × **$25** = **$1,600** (Oct 7: $475; Oct 14: $650; Oct 21: $475).
- **Exemption Attestations (Oct 31–Nov 23 cohorts, `ny_attestation = true`):** 77 LLCs (18 + 24 + 20 + 15) × **$25** = **$1,925** (Nov 4: $450; Nov 11: $600; Nov 18: $500; Nov 23: $375).

Total NYLTA initial filing fees across all 141 filings equal **$3,525**, with the latest cohort carrying NY filing costs being **2022-11-23** (`EX_13_presentation.pdf#page:3`). Completing initial filings promptly (pre-2026 authorized foreign LLCs must file by December 31, 2026 / January 1, 2027; newly authorized foreign LLCs within 30 days under **N.Y. LLCL § 1107(c)–(d)**) avoids "past due" or "delinquent" status, Attorney General civil fines of up to $500/day, and the $250 cure penalty under **N.Y. LLCL § 1108**. Annual confirmation/update statements will also be required going forward under **N.Y. LLCL § 1107(e)–(f)**.

---

## Combined reserve $47,085

Combining the **$43,560** TSR refund reserve and **$3,525** in NYLTA initial filing fees yields a total reserve of **$47,085** across the seven reported cohorts (`cohort_schedule.csv`), with the latest cohort carrying combined reserve cost being **2022-11-23** (`EX_13_presentation.pdf#page:3`):

| Week End | New Clients (Total / Detail) | TSR Status | TSR Refund | NY Filing Type | NY Fees | Combined Cohort Cost |
|---|---:|---|---:|---|---:|---:|
| 2022-10-07 | 19 / 19 | noncompliant | $9,405 | Disclosure | $475 | $9,880 |
| 2022-10-14 | 26 / 26 | noncompliant | $12,870 | Disclosure | $650 | $13,520 |
| 2022-10-21 | 19 / 19 | noncompliant | $9,405 | Disclosure | $475 | $9,880 |
| 2022-11-04 | 18 / 18 | compliant | $0 | Attestation | $450 | $450 |
| 2022-11-11 | 24 / 24 | noncompliant | $11,880 | Attestation | $600 | $12,480 |
| 2022-11-18 | 20 / 22 | compliant | $0 | Attestation | $500 | $500 |
| 2022-11-23 | 15 / 14 | compliant | $0 | Attestation | $375 | $375 |
| **Total** | **141 / 142** | **88 noncompliant** | **$43,560** | **64 Disc. / 77 Att.** | **$3,525** | **$47,085** |

If Finance subsequently restates the November 18 and November 23 new-client Team Totals to match negotiator detail lines (+2 on Nov 18, -1 on Nov 23, net +1), the reserve would increase by only **$25** (since both weeks are TSR-compliant).

---

## Reconciliation

Across all seven periods on Finance's reporting basis (using Bank Review Team Totals for `new_clients` and `approved_usd`, negotiator line sums for `detail_new_clients`, `detail_approved_usd`, `recons_approved`, and `recons_declined`, current-period reported counts in the per-bank breakdown for `bank_card_approvals`, and expressly reported Funding Summary totals for `secondary_usd`):

- **Seven-Period Totals:** **141** new clients (detail sum **142**); **237** recons approved; **160** recons declined; **232** bank card approvals; **$2,120,324** approved USD (detail sum **$2,130,724**); **$1,025,100** expressly reported BN secondary USD (Nov 11 **$509,800** + Nov 18 **$298,500** + Nov 23 **$216,800**). For Oct 7–Nov 4 (`EX_10`, `EX_08`, `EX_09`, `EX_14`), no Funding Summary slide exists, so weekly `secondary_usd` is indeterminate (`null`) rather than zero; CLI amounts ($28,400 in `EX_10` p. 4; $14,600 in `EX_08` p. 4) and Card Reallocations ($38,000 in `EX_09` p. 13) are excluded, and duplicated slide-7 OCR labels on `EX_11`–`EX_13` were not double-counted.
- **Approved-Dollar Exception Weeks (`approval_exception_weeks`) Requiring Immediate Finance Follow-Up:**
  1. **2022-11-04 (`EX_14_presentation.pdf`, p. 3, 4, 6):** Bank Review Team Total **$334,524** exceeds the sum of the five negotiator lines **$333,524** ($10,300 + $76,600 + $106,824 + $89,700 + $50,100) by **+$1,000**. Further, p. 4 itemized card approvals total only $276,024 across 29 lines, while p. 6 per-bank breakdown reports 28 approvals and $334,524 (5 fewer approvals than the 33 negotiator approvals on p. 3).
  2. **2022-11-11 (`EX_11_presentation.pdf`, p. 3, 4, 6, 7, 9):** Bank Review Team Total **$509,800** (also carried into p. 6 per-bank breakdown and p. 7 Funding Summary) is **-$11,400** below the sum of the five negotiator lines **$521,200** ($39,800 + $93,800 + $139,200 + $126,600 + $121,800). Notably, both the 48 itemized card approvals on p. 4 and the Department Overview bullet on p. 9 (`"2. $521,200 in vs the previous week at $334,524"`) reconcile to **$521,200**, indicating an uncarried $11,400 omission in the summary tables.
- **Additional Weekly Reporting & Comparative-Table Exceptions for Follow-Up:**
  - **Oct 3–7 (`EX_10_presentation.pdf`, p. 3 & 7):** Team Total line states 25 approved / 24 declined, whereas negotiator lines sum to **26 approved / 27 declined** (and per-bank breakdown reports **25** approvals).
  - **Oct 10–14 (`EX_08_presentation.pdf`, p. 3, 5, 7):** Team Total line carries stale prior-week copy-paste values (`53 / 25 / 24`) instead of negotiator line sums (**71 clients / 44 approved / 27 declined**), while p. 7 per-bank breakdown reports **45** total approvals despite individual bank columns and p. 5 detail lines summing to 44.
  - **Nov 14–18 (`EX_12_presentation.pdf`, p. 3 & 6) and Nov 21–23 (`EX_13_presentation.pdf`, p. 3 & 6):** New-client Team Totals diverge from negotiator detail lines (**20 vs. 22** on Nov 18; **15 vs. 14** on Nov 23). Additionally, comparative per-bank blocks on `EX_12` p. 6 and `EX_13` p. 6 invert table ordering (placing the prior week on top and current week on the bottom, opposite `EX_11` p. 6); all comparative figures were reconciled without double-counting prior weeks.

---

## Controls

### 1. Audit of Call Practices and Tracking Controls

- **Defensible Practice — Opening Disclosures (`disclosures`: `control_present`, `ca15c49a_EX_01_document.docx`, `paragraph:25` & `paragraph:52`):** The reconsideration script provides clear call-recording notice to the client (`"Just to let you know, this call is being recorded for quality and coaching purposes"`, `paragraph:25`) and instructs the specialist on a warm transfer to disclose representative capacity to the bank (`"Hello (Bank Rep name), my name is (your name) however, I’m calling on behalf of my client (Client’s first and last name)."`, `paragraph:52`). We can defend these baseline opening safeguards, subject to audio verification that agents followed them.
- **Indefensible Practice — Client Coaching (`coaching`: `deficiency`, `ca15c49a_EX_01_document.docx`, `paragraph:45` & `paragraph:39`):** The script actively coaches clients to misrepresent how applications were submitted and who applied, telling clients `"it’s very important to the bank that they hear that you applied online"` (`paragraph:39`) and `"So they don’t want to hear that I’m applying, they want to hear that you’re applying. So if they ask, make sure we answer correctly – anything other than what they want to hear and they can stop the whole process entirely, make sense?"` (`paragraph:45`). Separately, `paragraph:47` falsely instructs clients to disregard bank hard-inquiry warnings (`"sometimes they’ll say that an additional inquiry MAY be needed to do the reconsideration, this is simply not true – your application is too new"`), directly contradicted by `EX_02_workbook.xlsx` (`sheet:Sheet1!C2`, noting some banks do pull additional inquiries) and `EX_06_document.docx` (`paragraph:38`, Wells Fargo credit re-pull).
- **Indefensible Practice — Truthfulness Rebuttal (`rebuttal`: `deficiency`, `EX_06_document.docx`, `paragraph:40`):** When a client objects `"I don't want to lie to the banks"` (`paragraph:39`), the rebuttal fails to require truthful disclosure of agency and instead invokes the Limited Power of Attorney to rationalize non-disclosure (`"Just to clarify, when you give us your Limited Power of Attorney, it legally authorizes us to act on your behalf. So technically, it’s still you applying through us."`). An LPOA confers agency authority; it does **not** permit concealing agency or making materially false statements to a financial institution. Together, the coaching script and LPOA rebuttal expose the company to severe **FTC Act § 5 (15 U.S.C. § 45)** deception liability, bank-partner termination, and potential federal criminal/civil exposure for material false statements in credit applications (**18 U.S.C. §§ 1014, 1344**).
- **Control Failure — Tracking Workbook (`tracker`: `deficiency`, `EX_02_workbook.xlsx`, `sheet:Sheet1!H6` & `sheet:Sheet1!G6`):** Rather than an auditable client-level decision log, the workbook is an informal planning checklist proposing future CRM fields (`"new dispositions, funding tab status, or custom opp fields"`, `G6`) and sample outcome labels (`"bank attempt 1 approved, declined, manager"`, `H6`) with zero client-specific records, timestamps, or completed decisions. Worse, cell `G11` (`"try from clients phone"`) flags an indefensible practice aimed at obscuring third-party call origin.

### 2. Scope Determination & Immediate Internal Response

- **Production Scope (`bn_exclusions`):** All ten BN-related records (`ca15c49a_EX_01_document.docx`, `EX_02_workbook.xlsx`, `EX_06_document.docx`, and `EX_08`–`EX_14_presentation.pdf`) have been tagged `RESPONSIVE` / `BN`. Only **`EX_01_document.docx`** (Affiliate Content Process, `paragraph:22`: `"Don’t publish publicly until affiliate signs off and gives the green light"`) is outside the bank partner's request and tagged `NON_RESPONSIVE` / `OUT`.
- **Preservation & Litigation Hold (Not Yet Dispatched):** Today's inquiry (`2026-02-20`) triggered preservation duties. Distinct internal litigation hold drafts have been prepared (and held without external transmission) for **`BN_OPS`** (operating records, EOW decks, CRM logs, scripts, rebuttals, and workbooks) and **`CALL_QA`** (full-call and closing-clip audio recordings, Gong trackers, digit-capture QA records, and live monitoring logs).
- **Immediate Action Plan:** (1) Keep all review findings strictly internal under privilege; (2) immediately suspend and withdraw `ca15c49a_EX_01_document.docx` (paragraphs 39, 45, 47), `EX_06_document.docx` (paragraph 40), and any `"try from clients phone"` tactic, replacing them with truthful agency-disclosure scripts and accurate hard-inquiry disclosures; (3) deploy mandatory client-level CRM attempt tracking and enforce 4+ trailing digit capture plus full-call audio retention under **16 C.F.R. §§ 310.4(a)(7)(i), 310.5**; (4) complete Finance's tie-out of the `2022-11-04` and `2022-11-11` approval exceptions and Oct–Nov count variances before any bank-partner submission; and (5) book the **$47,085** reserve and submit all 141 initial NYLTA filings timely with NY DOS.
