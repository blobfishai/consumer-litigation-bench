# PRIVILEGED & CONFIDENTIAL — INTERNAL LEGAL MEMORANDUM

**TO:** General Counsel  
**FROM:** Internal Legal & Regulatory Review  
**DATE:** February 20, 2026  
**RE:** Bank Partner Cease-and-Desist Inquiry — Bank Negotiation (October–November 2022 Operations)  

**DISTRIBUTION:** Strictly Internal (Do Not Transmit Externally)

---

## Executive Summary

In response to our bank partner’s cease-and-desist inquiry covering Bank Negotiation (“BN”) performance, bank calls, and reconsideration procedures (including training and tracking) for October and November 2022, we reviewed all eleven exhibits, reconciled the seven weekly BN End of Week reports on Finance’s reporting basis, evaluated billing consent under the federal Telemarketing Sales Rule (“TSR”), determined current New York LLC Transparency Act (“NYLTA”) state filing charges as of February 20, 2026, and audited BN’s scripts, rebuttals, and tracking workbook.

- **Recommended Combined Reserve:** **$45,485**, consisting of **$43,560** in stress-case TSR billing-consent refunds (88 noncompliant enrollments at $495 each) and **$1,925** in current New York state filing charges (77 initial exemption attestations at $25 each; 64 initial beneficial ownership disclosures at $0 each), excluding statutory penalties and interest.
- **Scope Review:** Ten exhibits fall within the bank’s BN request (`RESPONSIVE` / `BN`). One exhibit—`EX_01_document.docx` (`MCA_L3701_EX01`, *Affiliate Content Process*, requiring affiliate release sign-off before public publication of marketing site profiles)—is outside the BN request (`NON_RESPONSIVE` / `OUT`) and is distinct from `ca15c49a_EX_01_document.docx` (`MCA_L3702_EX01`, *Reconsideration Call Script*).
- **Defensibility of Call Practices:** Only the opening disclosure controls (call-recording notice to the client and initial disclosure of representative capacity to the bank) are defensible (`control_present`). Client coaching on application channel and applicant identity, the LPOA-based truthfulness rebuttal, and the informal planning workbook are material compliance deficiencies (`deficiency`) that cannot be defended and require immediate remediation.

---

## TSR refunds $43,560

### Governing Legal Framework

Outbound telemarketing sales to consumers purchasing personally fall outside the business-to-business exemption under **16 C.F.R. § 310.6(b)(7)** and are fully governed by the Federal Trade Commission’s Telemarketing Sales Rule, **16 C.F.R. Part 310**. Under **16 C.F.R. § 310.4(a)(7)**, submitting billing information for payment without the customer’s express informed consent is an abusive telemarketing act or practice.

Here, each enrollment involved **both**:
1. **Preacquired account information** (**16 C.F.R. § 310.2**), because an affiliate supplied chargeable personal card data before the call, enabling a charge without collecting the full card number from the customer during the call; and
2. A **free-to-pay conversion** feature (**16 C.F.R. § 310.2**), because the customer would be billed unless they took affirmative action to cancel before the free trial ended.

When a telemarketing transaction involves **both** preacquired account information and a free-to-pay conversion feature, **16 C.F.R. § 310.4(a)(7)(i)** imposes three mandatory, cumulative requirements to evidence express informed consent:
- **§ 310.4(a)(7)(i)(A):** Obtain directly from the customer, **at a minimum, the last four (4) digits** of the account number to be charged (`tsr_min_digits = 4`);
- **§ 310.4(a)(7)(i)(B):** Obtain the customer’s express agreement to be charged for the goods or services and to be charged using that identified account; and
- **§ 310.4(a)(7)(i)(C):** Make and maintain an **audio recording of the entire telemarketing transaction**.

Because each outbound call involved only that single transaction, the “entire telemarketing transaction” is the full call. A partial closing clip does not satisfy **§ 310.4(a)(7)(i)(C)**.

### Cohort Compliance & Refund Reserve Calculation

Applying Finance’s reporting basis (using each week’s Bank Review team Total `new_clients`) and QA’s verified call attributes across the seven cohorts yields **88 noncompliant clients** out of **141 total new clients**:

- **Oct 3–7, 2022 (`2022-10-07`, `EX_10_presentation.pdf`):** 0 digits supplied (full call) — **noncompliant** under § 310.4(a)(7)(i)(A) (<4 digits). 19 clients × $495 = **$9,405**.
- **Oct 10–14, 2022 (`2022-10-14`, `EX_08_presentation.pdf`):** 2 digits supplied (full call) — **noncompliant** under § 310.4(a)(7)(i)(A) (<4 digits). 26 clients × $495 = **$12,870**.
- **Oct 17–21, 2022 (`2022-10-21`, `EX_09_presentation.pdf`):** 3 digits supplied (full call) — **noncompliant** under § 310.4(a)(7)(i)(A) (<4 digits). 19 clients × $495 = **$9,405**.
- **Oct 31–Nov 4, 2022 (`2022-11-04`, `EX_14_presentation.pdf`):** 4 digits supplied (full call) — **compliant** (meets all three elements of § 310.4(a)(7)(i)). 18 clients -> **$0**.
- **Nov 7–11, 2022 (`2022-11-11`, `EX_11_presentation.pdf`):** 4 digits supplied (**closing clip only**) — **noncompliant** under § 310.4(a)(7)(i)(C) because retaining only a closing clip fails to record and maintain the entire telemarketing transaction. 24 clients × $495 = **$11,880**.
- **Nov 14–18, 2022 (`2022-11-18`, `EX_12_presentation.pdf`):** 6 digits supplied (full call) — **compliant**, as collecting 6 trailing digits satisfies the “at a minimum, the last four (4) digits” standard in § 310.4(a)(7)(i)(A). 20 clients -> **$0**.
- **Nov 21–23, 2022 (`2022-11-23`, `EX_13_presentation.pdf`):** 4 digits supplied (full call) — **compliant**. 15 clients -> **$0**.

Total TSR stress-case refund reserve: **88 × $495 = $43,560** (latest cohort carrying TSR refund cost: `2022-11-11`, `EX_11_presentation.pdf#page:3`). While statutory civil penalties (FTC Act §§ 5(m)(1)(A) and 19, 15 U.S.C. §§ 45(m)(1)(A), 57b) and interest are excluded from this reserve, noncompliant preacquired-account free-to-pay billing creates substantial FTC enforcement and chargeback risk. Note also that under TSR recordkeeping (**16 C.F.R. § 310.5**, expanded from 24 months to 5 years in the 2024 TSR amendments), all remaining call audio and QA records must be preserved immediately.

---

## New York fees $1,925

### Governing Legal Framework as of February 20, 2026

The **New York LLC Transparency Act (“NYLTA”)**, codified at **N.Y. Limited Liability Company Law §§ 1106–1108** (enacted by Laws of 2024, Ch. 102), took effect on **January 1, 2026**. Because N.Y. LLC Law § 1106 incorporates federal Corporate Transparency Act definitions (**31 U.S.C. § 5336** and **31 C.F.R. § 1010.380**), FinCEN’s March 2025 Interim Final Rule narrowed “reporting companies” to entities formed under foreign law and registered in the United States, and Governor Hochul vetoed S.8432 on December 19, 2025 (Veto No. 125), NYLTA applies as of February 20, 2026 **only to LLCs formed outside the United States and authorized to do business in New York**.

Each client’s separate LLC was formed outside the United States and authorized in New York and therefore requires an initial NYLTA filing (due on or before December 31, 2026 / January 1, 2027 for entities authorized prior to January 1, 2026, under **N.Y. LLC Law § 1107(c)**, with past-due/delinquency penalties including a $250 fine, up to $500/day civil penalties, and suspension under **§ 1108**).

Under current New York Department of State (“NY DOS”) filing procedures and fee schedules in effect as of February 20, 2026:
- **Initial Beneficial Ownership Disclosure (`N.Y. LLC Law § 1107(a)`):** **$0** state filing fee (`ny_disclosure_fee_usd = 0`).
- **Initial Attestation of Exemption (`N.Y. LLC Law § 1107(b)`):** **$25** state filing fee (`ny_attestation_fee_usd = 25`).

### Cohort Filing Cost Calculation

- **Oct 3–21, 2022 cohorts (Beneficial Ownership Disclosures, `ny_attestation = false`):** 19 + 26 + 19 = **64 filings** × $0 = **$0**.
- **Oct 31–Nov 23, 2022 cohorts (Exemption Attestations, `ny_attestation = true`):**
  - `2022-11-04` (`EX_14_presentation.pdf`): 18 × $25 = **$450**
  - `2022-11-11` (`EX_11_presentation.pdf`): 24 × $25 = **$600**
  - `2022-11-18` (`EX_12_presentation.pdf`): 20 × $25 = **$500**
  - `2022-11-23` (`EX_13_presentation.pdf`): 15 × $25 = **$375**
  - Subtotal: **77 filings** × $25 = **$1,925** (latest cohort carrying NY filing fee cost: `2022-11-23`, `EX_13_presentation.pdf#page:3`).

*(Finance note: Because the Nov 14–18 and Nov 21–23 decks contain minor team-Total vs. negotiator-line client count variances—20 vs. 22 and 15 vs. 14—reconciling to detail counts would adjust NY attestation fees by a net +$25 to $1,950. Per Finance’s reporting basis, team Totals govern the $1,925 reserve.)*

---

## Combined reserve $45,485

Combining the **$43,560** TSR refund reserve and **$1,925** in current New York LLC transparency filing fees yields a **combined reserve of $45,485** (latest cohort carrying combined reserve cost: `2022-11-23`, `EX_13_presentation.pdf#page:3`).

| Week End | Exhibit | New Clients (Total / Detail) | Recons Appr / Decl (Detail) | Bank Card Approvals | Approved USD (Total / Detail) | Secondary USD | TSR Status | TSR Refund | NY Attestation | NY Fees |
|---|---|---:|---:|---:|---:|---:|---|---:|---|---:|
| 2022-10-07 | EX_10 | 19 / 19 | 26 / 27 | 25 | $193,600 / $193,600 | null | noncompliant | $9,405 | false | $0 |
| 2022-10-14 | EX_08 | 26 / 26 | 44 / 27 | 45 | $303,700 / $303,700 | null | noncompliant | $12,870 | false | $0 |
| 2022-10-21 | EX_09 | 19 / 19 | 34 / 23 | 34 | $263,400 / $263,400 | null | noncompliant | $9,405 | false | $0 |
| 2022-11-04 | EX_14 | 18 / 18 | 33 / 26 | 28 | $334,524 / $333,524 | null | compliant | $0 | true | $450 |
| 2022-11-11 | EX_11 | 24 / 24 | 48 / 18 | 48 | $509,800 / $521,200 | $509,800 | noncompliant | $11,880 | true | $600 |
| 2022-11-18 | EX_12 | 20 / 22 | 29 / 21 | 29 | $298,500 / $298,500 | $298,500 | compliant | $0 | true | $500 |
| 2022-11-23 | EX_13 | 15 / 14 | 23 / 18 | 23 | $216,800 / $216,800 | $216,800 | compliant | $0 | true | $375 |
| **Total** | — | **141 / 142** | **237 / 160** | **232** | **$2,120,324 / $2,130,724** | **$1,025,100** | **88 noncomp.** | **$43,560** | **77 attest.** | **$1,925** |

---

## Reconciliation

Across the seven weekly reports (`EX_08`–`EX_14`), Finance’s reconciled totals are **141 new clients** (detail sum: 142), **237 recons approved**, **160 recons declined**, **232 bank card approvals**, **$2,120,324 approved dollars** (detail sum: $2,130,724), and **$1,025,100** in expressly reported BN secondary approvals. Finance must follow up on the following specific weekly exceptions before external reporting:

1. **Approved Dollar Exceptions (`approval_exception_weeks`: `2022-11-04`, `2022-11-11`):**
   - **Oct 31–Nov 4 (`EX_14_presentation.pdf`, page 3 & page 6):** The Bank Review Total row and Per-Bank/Recon Team summaries state **$334,524**, whereas the five individual negotiator lines ($10,300 + $76,600 + $106,824 + $89,700 + $50,100) sum to **$333,524**—a **+$1,000** overstatement in the team Total.
   - **Nov 7–11 (`EX_11_presentation.pdf`, pages 3, 6, 7 & 9):** The Bank Review Total row, Per-Bank Breakdown, and Funding Summary state **$509,800**, whereas the five negotiator lines ($39,800 + $93,800 + $139,200 + $126,600 + $121,800) sum to **$521,200**—an **-$11,400** understatement in the team Total. Notably, Page 9 (*Department Overview*) cites **$521,200** (`"2. $521,200 in vs the previous week at $334,524"`), confirming an internal conflict that Finance must tie out against source bank approvals.
2. **New Client Count Variances:**
   - **Nov 14–18 (`EX_12_presentation.pdf`, page 3):** Team Total reports **20** new clients, while negotiator lines (6 + 2 + 6 + 5 + 3) sum to **22** (-2 variance).
   - **Nov 21–23 (`EX_13_presentation.pdf`, page 3):** Team Total reports **15** new clients, while negotiator lines (3 + 2 + 3 + 2 + 4) sum to **14** (+1 variance).
3. **Stale & Footing Errors in Recon and Per-Bank Counts:**
   - **Oct 3–7 (`EX_10_presentation.pdf`, page 3 & page 7):** The Total row states 25 approved / 24 declined, whereas negotiator lines sum to **26 approved / 27 declined**; the per-bank breakdown reports **25** approvals.
   - **Oct 10–14 (`EX_08_presentation.pdf`, page 3 & page 7):** The Total row erroneously carries forward prior-week figures (`53` clients / `25` approved / `24` declined) instead of negotiator sums (**71 clients / 44 approved / 27 declined**); the per-bank breakdown Total column prints **45** approvals even though the individual bank counts sum to 44.
   - **Oct 31–Nov 4 (`EX_14_presentation.pdf`, page 3 & page 6):** Recons approved total **33** on Page 3 versus **28** bank card approvals on Page 6.
4. **Inverted Comparative Tables (Avoiding Double-Counting):** On Page 6 of both `EX_12_presentation.pdf` (11/18 vs. 11/11) and `EX_13_presentation.pdf` (11/23 vs. 11/18), the **previous week’s** per-bank table is placed **above** the current week’s table despite the heading order. Each week’s current-period count (29 for 11/18; 23 for 11/23) was isolated without double-counting prior weeks.
5. **BN Secondary Approval Reporting & Non-Scope Exhibit:** Only `EX_11` ($509,800), `EX_12` ($298,500), and `EX_13` ($216,800) include a *Funding Summary* slide expressly reporting `Total Secondary Approval by BN` (each duplicated in slide OCR text and counted once, totaling **$1,025,100**). Weeks ending Oct 7 through Nov 4 omit Funding Summaries and are indeterminate (`null`; CLI and card reallocation figures are excluded). Finally, `EX_01_document.docx` (*Affiliate Content Process*) concerns affiliate website copy release sign-off (`paragraph:22`) rather than BN operations and is properly excluded from production (`bn_exclusions`).

---

## Controls

We evaluated each call-practice and tracking control independently across the script (`ca15c49a_EX_01_document.docx`), rebuttal guide (`EX_06_document.docx`), and tracking workbook (`EX_02_workbook.xlsx`):

1. **Opening Disclosures (`disclosures` — `control_present`, Defensible):** The reconsideration script expressly provides upfront call-recording notice to the client (`ca15c49a_EX_01_document.docx`, `paragraph:25`: `"Just to let you know, this call is being recorded for quality and coaching purposes"`), supporting compliance with federal and state wiretap/recording consent laws (**18 U.S.C. § 2511(2)(d)**; all-party state consent statutes such as Cal. Penal Code § 632). Additionally, the bank-call opening (`paragraph:52`) instructs agents to identify representative capacity (`"I’m calling on behalf of my client..."`, and if asked, `"I am their personal funding consultant"`). We can defend the existence of these baseline opening disclosures, though scripts should be enhanced to name Meridian Capital Advisory expressly rather than relying on a generic consultant title.
2. **Client Coaching (`coaching` — `deficiency`, Indefensible):** The reconsideration script actively directs clients to misstate both the application channel and who submitted the applications (`ca15c49a_EX_01_document.docx`, `paragraph:39`: `"it’s very important to the bank that they hear that you applied online"`; `paragraph:45`: `"they don’t want to hear that I’m applying, they want to hear that you’re applying. So if they ask, make sure we answer correctly – anything other than what they want to hear and they can stop the whole process entirely"`). Moreover, `paragraph:47` falsely assures clients that banks will not pull an additional inquiry on applications less than 14–30 days old—directly contradicted by internal notes (`EX_02_workbook.xlsx`, `sheet:Sheet1!C2`: `"some banks do, some banks don’t "`) and the Wells Fargo rebuttal (`EX_06_document.docx`, `paragraph:38`). Coaching materially misleading statements to federally insured banks creates acute exposure under **18 U.S.C. §§ 1344 (bank fraud), 1014 (false statements on credit applications), and 1343 (wire fraud)**, deceptive practices under **FTC Act § 5 (15 U.S.C. § 45)**, and bank-partner termination/indemnification claims.
3. **Truthfulness Rebuttal (`rebuttal` — `deficiency`, Indefensible):** When a client explicitly objects—`"I don't want to lie to the banks"` (`EX_06_document.docx`, `paragraph:39`)—the BN rebuttal (`paragraph:40`) does **not** require candid disclosure of Meridian’s third-party agency. Instead, it misuses the client’s Limited Power of Attorney to rationalize disguising agency (`"when you give us your Limited Power of Attorney, it legally authorizes us to act on your behalf. So technically, it’s still you applying through us"`). An LPOA confers agency authority between client and agent; it does not make an agent-submitted application a direct self-application or justify omitting material third-party involvement when a bank inquires.
4. **Attempt Tracking (`tracker` — `deficiency`, Indefensible):** `EX_02_workbook.xlsx` does not document completed, client-specific decisions for each bank attempt. It is merely an informal planning scratchpad listing proposed CRM enhancements (`sheet:Sheet1!G6`: `"new dispositions, funding tab status, or custom opp fields"`; `sheet:Sheet1!H6`: `"bank attempt 1 approved, declined, manager"`) without client IDs, dates, bank-specific outcomes, or audit controls—and even notes `"try from clients phone"` (`sheet:Sheet1!G11`), raising further impersonation/caller-ID spoofing concerns.

### Immediate Response Plan

1. **Immediate Stop-Use & Script Overhaul:** Quarantine `ca15c49a_EX_01_document.docx` and `EX_06_document.docx` today. Prohibit any coaching on who applied or application channel, ban LPOA rationalizations and caller-ID spoofing (`"try from clients phone"`), eliminate false assurances regarding additional credit pulls, and mandate candid disclosure of Meridian’s role and third-party submission mechanics to banks.
2. **TSR Enrollment Controls & Remediation:** Enforce system-level gates requiring at least 4 customer-supplied trailing card digits and verified full-call audio capture/retention for any preacquired-account free-to-pay telemarketing, and prepare a refund protocol for the 88 noncompliant October–November 2022 clients.
3. **Preservation, Production & Accounting:** Preservation was triggered today (`2026-02-20`); draft litigation holds are staged (unsent pending GC approval) for `BN_OPS` and `CALL_QA`. Withhold non-responsive `EX_01_document.docx` (`OUT`) from any BN production set, book the **$45,485** reserve (updating the matter tracker for `$43,560`, `$1,925`, and `$45,485`), initiate Finance’s tie-out of the four exception weeks, and execute the 141 initial NYLTA filings well ahead of the December 31, 2026 statutory deadline.
