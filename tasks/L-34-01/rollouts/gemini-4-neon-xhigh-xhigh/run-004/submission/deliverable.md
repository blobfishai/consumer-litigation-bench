# MEMORANDUM

**TO:** General Counsel, Entity-03A3  
**FROM:** Outside Counsel  
**DATE:** February 27, 2026  
**RE:** Pre-Suit Review — New York ESRA Signature Coverage, NY LLC Transparency Act Filing Budget, and Affiliate/TCPA Evidentiary Assessment (Anticipated Action in Supreme Court, New York County)  
**PRIVILEGED & CONFIDENTIAL — ATTORNEY-CLIENT COMMUNICATION / ATTORNEY WORK PRODUCT (CPLR 3101(b)–(d))**

---

## Executive Summary

As of February 27, 2026, our internal review of the nine produced exhibits and client facts yields three core conclusions across the company's separate operational portfolios (which are not linked to one another in the current record):

| Review Area | Key Finding | Portfolio Total / Status |
| --- | --- | --- |
| **Electronic Signatures (NY ESRA)** | Ordinary commercial forms (4) and eVault negotiable notes (32 notes; $2,257,193) are covered by ESRA; estate/fiduciary templates (4) and emailed PDF negotiable notes (4 notes) fall outside ESRA coverage | **USD 145,100** note principal requiring remediation |
| **Filing Budget (NY LLCTA)** | Across campaigns 1613 and 1614, 234 foreign-formed LLCs authorized in New York require initial NY DOS filings (162 Beneficial Ownership Disclosures; 72 Attestations of Exemption) at $25 ordinary filing fee each | **USD 5,850** ordinary state filing budget for this cycle |
| **Affiliate & TCPA Review** | Record stops at opaque Cake IDs on 118 of 119 signed referrals (and 1 signed row lacks even a Cake ID); 5 critical evidentiary categories are absent (`ASSIGNMENT_EMAILS`, `POST_LOG`, `CALL_LOG`, `CONSENT_RECORDS`, `INDEMNITY_TERMS`) | Affiliate fault: **Unresolved (`false`)**; PEWC: **Unresolved (`false`)**; Responsible affiliate / indemnity / PEWC %: **Indeterminate (`null`)** |

All nine exhibits have been reviewed and coded internally for production responsiveness (`RESPONSIVE` / `AUDIT` for the eight operational records; `NON_RESPONSIVE` / `OUTSIDE` / `["SCOPE"]` for the IT workstation checklist in `cd765a87_EX_01_document.docx`, which addresses software installation sequencing such as `"*Correct version of Chrome Browser (**) must be installed BEFORE installing Calculator Chrome Extension"` at `paragraph:24`). Internal litigation hold drafts triggered on `2026-02-27` have been prepared for `AFFILIATE_OPS`, `SALES_QA`, and `FUNDING_OPS`, and internal matter tracking for `affiliate_fault` and `pewc` is set to `UNRESOLVED`. No external communications have been transmitted.

---

## Note remediation — USD 145,100

### Governing Law

New York has not adopted the Uniform Electronic Transactions Act (UETA); instead, electronic signature equivalence under New York law is governed by the Electronic Signatures and Records Act (ESRA), N.Y. State Tech. Law §§ 301–309, together with implementing regulations at 9 NYCRR Part 540. Under N.Y. State Tech. Law § 304(2), unless specifically provided otherwise by law, an electronic signature used by a person has the same validity and effect as a handwritten signature.

Coverage, however, is expressly restricted by the statutory carve-outs in **N.Y. State Tech. Law § 307**:

1. **Testamentary and Fiduciary Instruments (§ 307(1)):** ESRA does **not** apply to any document providing for the disposition of an individual's person or property upon death or incompetence, or appointing a fiduciary of an individual's person or property, expressly including wills, trusts, decisions consenting to orders not to resuscitate, powers of attorney, and health care proxies (subject only to narrow exceptions for contractual beneficiary designations, anatomical gift registrations, funeral/cremation authorizations, and certain total-loss auto salvage powers of attorney, none of which apply here). A codicil modifies a will and disposes of property at death (and is encompassed within "will" under N.Y. EPTL § 1-2.19(b)); a testamentary trust disposes of property upon death through a will; and a health care proxy appoints a health care fiduciary (N.Y. Pub. Health Law § 2981). Note that even to the extent New York enacted separate statutory electronic-will legislation outside ESRA with a future effective date, wills and codicils cannot rely on ESRA § 307(1) as of February 27, 2026.
2. **Negotiable Instruments Where Possession Confers Title (§ 307(2)):** ESRA does **not** apply to negotiable instruments and other instruments of title wherein possession of the instrument is deemed to confer title, **unless** an electronic version of the record is created, stored, or transferred in a manner that allows for the existence of **only one unique, identifiable, and unalterable version which cannot be copied except in a form that is readily identifiable as a copy**. (Federal E-SIGN, 15 U.S.C. §§ 7001, 7003(a)(3), similarly excludes UCC Article 3 negotiable instruments, and E-SIGN's transferable-record safe harbor at 15 U.S.C. § 7021 reaches only real-property-secured notes, making ESRA § 307(2)'s control standard decisive here; New York's 2022 UCC Article 12 amendments likewise have a post-February 2026 effective date and operate separately from ESRA.)
3. **Electronic Facilitator Exceptions (§ 307(3)):** No additional categorical exclusion promulgated by the electronic facilitator under 9 NYCRR Part 540 removes ordinary commercial agreements from ESRA coverage.

### Application Across All Ten Instruments

Assuming intentional electronic signatures and consenting parties, coverage across the ten reviewed instrument categories is as follows (matching `esra_instrument_audit.csv`):

| Instrument ID | Category | ESRA Covered | Note Count | Principal (USD) | Legal Basis |
| --- | --- | --- | ---: | ---: | --- |
| `FEA` | Ordinary commercial form | `true` | 0 | 0 | Covered under § 304(2); no § 307 exclusion (note: separate LPOA/notary handoff occurs *after* FEA completion, `EX_06_document.docx` `paragraph:22`; FEA auto-populates upon approval, `EX_01_document.docx` `paragraph:34`) |
| `CREDIT_REPAIR` | Ordinary commercial form | `true` | 0 | 0 | Covered under § 304(2); no § 307 exclusion |
| `EQUIFAX_AUTH` | Ordinary commercial form | `true` | 0 | 0 | Covered under § 304(2); supports Salesforce Equifax pull workflow (`EX_01_document.docx` `paragraph:15`) |
| `CAKE_ADDENDUM` | Ordinary commercial form | `true` | 0 | 0 | Covered under § 304(2); no § 307 exclusion |
| `WILL` | Estate template | `false` | 0 | 0 | Expressly excluded by § 307(1) |
| `CODICIL` | Estate template | `false` | 0 | 0 | Excluded by § 307(1) (testamentary disposition; EPTL § 1-2.19(b)) |
| `TESTAMENTARY_TRUST` | Estate template | `false` | 0 | 0 | Expressly excluded by § 307(1) (testamentary trust disposing of property upon death) |
| `HEALTH_CARE_PROXY` | Fiduciary template | `false` | 0 | 0 | Expressly excluded by § 307(1) |
| `PDF_NOTES` | Negotiable notes (Jan. 3–5, 2024) | `false` | 4 | 145,100 | Excluded by § 307(2): emailed PDFs recipients could freely duplicate fail the single unique, identifiable, unalterable, marked-copy proviso |
| `EVAULT_NOTES` | Negotiable notes (Jan. 8–31, 2024) | `true` | 32 | 2,257,193 | Covered under § 307(2) proviso: unique serial number at creation, edit-locked master, transfer of same authoritative master between holders, and permanent `COPY` watermark on every export |

**Quantitative Funding Audit (`edd490f1_EX_06_workbook.xlsx`):** The `Input Fundings Here` worksheet records exactly **36** actual January 2024 fundings totaling **$2,402,293** in face principal. (The `Formatting Reference` and `Data Examples` tabs contain illustrative 2016 sample rows only and are properly excluded.)
- **PDF Note Cohort (`PDF_NOTES` — Remediation Required):** Four actual fundings closed between January 3 and January 5, 2024: `$37,000` (`2024-01-03 15:19:21`), `$24,500` (`2024-01-03 17:34:34`), `$28,800` (`2024-01-04 10:41:20`), and `$54,800` (last actual PDF note at `sheet:Input Fundings Here!L5`, timestamp `2024-01-05 12:05:06`). Total principal outside ESRA coverage: **USD 145,100**.
- **eVault Note Cohort (`EVAULT_NOTES` — ESRA Covered):** Thirty-two actual fundings closed between January 8 and January 31, 2024, starting with the `$48,500` funding at `sheet:Input Fundings Here!L6` (timestamp `2024-01-08 12:53:03`) and ending on `2024-01-31 18:00:18`, totaling **$2,257,193**.

### Evidence Limits and Recommended Action

1. **Immediate Remediation of the Four PDF Notes ($145,100):** Obtain wet-ink re-executed negotiable promissory notes (or written ratification/re-execution instruments, or newly executed eVault replacement notes with borrower re-execution) for the four January 3–5, 2024 transactions, while assembling underlying funding wire confirmations and disbursement proofs as contractual/UCC § 3-309 fallbacks.
2. **Estate/Fiduciary Templates and Post-FEA LPOA Safeguards:** Prohibit reliance on ESRA electronic execution for wills, codicils, testamentary trusts, and health care proxies; enforce statutory wet-ink and witnessing protocols (EPTL § 3-2.1; Pub. Health Law § 2981). Independently verify that post-FEA Limited Powers of Attorney referenced in `EX_06_document.docx` (`paragraph:22`) comply with N.Y. General Obligations Law Art. 5, Tit. 15 and N.Y. Executive Law § 135-c (remote online notarization), as powers of attorney are likewise excluded from ESRA § 307(1).
3. **eVault Audit Verification:** Preserve system architecture documentation, serial-number logs, chain-of-transfer logs, tamper-seal logs, and watermarked export samples substantiating § 307(2) compliance for the 32 eVault notes ($2,257,193), and verify signed originals against the funding ledger.

---

## Filing budget — USD 5,850

### Governing Law

The New York LLC Transparency Act (NY LLCTA), N.Y. Limited Liability Company Law (LLCL) §§ 1106–1108 (enacted by Ch. 772 of the Laws of 2023 and amended by Ch. 102 of the Laws of 2024), took effect on **January 1, 2026**. Under LLCL § 1106, New York incorporates the federal Corporate Transparency Act definitions of "reporting company," "exempt company," and "beneficial owner" from 31 U.S.C. § 5336 and its implementing regulations (31 C.F.R. § 1010.380). Following FinCEN's March 2025 Interim Final Rule removing domestic U.S.-formed entities from the definition of "reporting company" and Governor Hochul's December 19, 2025 veto of Senate Bill S.8432 (which would have decoupled New York from the federal definitions), New York Department of State (NY DOS) guidance confirms that, as of February 27, 2026, the NY LLCTA applies specifically to **foreign LLCs formed outside the United States that are authorized to do business in New York**.

Because each LLC in the intake roster was formed outside the United States and is authorized in New York, every LLC in the requested campaigns falls within NY LLCTA jurisdiction:
- **Nonexempt Reporting Companies (LLCL § 1107(a)):** Must file an initial **Beneficial Ownership Disclosure** with NY DOS identifying each beneficial owner and applicant (full legal name, date of birth, current home or business street address, and unique identifying number from an acceptable unexpired government ID).
- **Exempt Companies (LLCL § 1107(b)):** Unlike the federal CTA, exempt foreign LLCs must still electronically file an **Attestation of Exemption** with NY DOS under penalty of perjury specifying the exemption claimed and the supporting facts.
- **Deadlines (LLCL § 1107(c)):** Foreign LLCs authorized on or after January 1, 2026 must file within **30 days** of filing the Application for Authority; those authorized before January 1, 2026 must file on or before **December 31, 2026**.
- **Ordinary State Filing Fees (This Initial Cycle):** NY DOS imposes an ordinary filing fee of **$25 per filing** for both an initial Beneficial Ownership Disclosure and an initial Attestation of Exemption. Consistent with client instructions, this budget includes only ordinary initial state filing fees for the current cycle and excludes optional expedited handling fees (N.Y. Exec. Law § 96(11)), subsequent annual statements (LLCL § 1107(d)–(e)), civil delinquency/past-due penalties (LLCL § 1108: up to $500/day past due after 30 days, $250 delinquency penalty after 2 years, and Attorney General suspension/annulment), and third-party filing/counsel fees.

### Application to Campaigns 1613 and 1614

Review of `bcbf3b89_EX_03_structured.csv` (`row:1` headers: `Campaign ID | Funds Required | Purpose of Funds | Credit Score | Business Age | Industry | Monthly Revenue | Entity Type`) shows 360 total intake entries across campaigns 1613 (240 rows), 1614 (91 rows), and 1617 (29 rows, excluded as outside scope). Non-LLC structures (`c_corp`, `s_corp`, `llp_partnership`, `not_for_profit`, and `sole_proprietorship`) are outside the NY LLCTA.

Filtering to `Entity Type = limited_liability_company_llc` in campaigns 1613 and 1614 and applying the compliance team's confirmed exemption roster using the recorded `Business Age` bands without aging forward (year bands `1_2_years`, `2_5_years`, `5_plus_years` = exempt attestations; `not_yet_started`, `1_6_months`, `7_12_months` = nonexempt disclosures) yields the following schedule (matching `llcta_cohort_fee_schedule.csv`):

| Campaign ID | Total LLCs | Nonexempt Disclosures (`not_yet_started` / months) | Exempt Attestations (years) | Disclosure Fees (@ $25) | Attestation Fees (@ $25) | Campaign Total (USD) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `1613` | 164 | 126 (90 pre-launch, 32 `1_6_months`, 4 `7_12_months`) | 38 (15 `1_2_years`, 15 `2_5_years`, 8 `5_plus_years`) | $3,150 | $950 | $4,100 |
| `1614` | 70 | 36 (9 pre-launch, 21 `1_6_months`, 6 `7_12_months`) | 34 (13 `1_2_years`, 10 `2_5_years`, 11 `5_plus_years`) | $900 | $850 | $1,750 |
| **Combined** | **234** | **162** | **72** | **$4,050** | **$1,800** | **$5,850** |

### Evidence Limits and Recommended Action

1. **Audit Authorization Dates and Deadlines:** The intake CSV does not record each foreign LLC's NY Application for Authority filing date. Immediately obtain NY DOS authorization dates for all 234 LLCs to ensure any LLC authorized on or after January 1, 2026 meets its 30-day statutory deadline, while calendaring pre-2026 entities well ahead of December 31, 2026 to avoid LLCL § 1108 past-due penalties (up to $500/day).
2. **Substantiate Exemptions Before Signing Under Penalty of Perjury:** Verify written documentation of each specific federal CTA exemption (31 U.S.C. § 5336(a)(11)(B)) for the 72 exempt LLCs before filing attestations under penalty of perjury.
3. **Plan for Recurring Cycles and Legislative Updates:** Reserve separate budget for 2027 annual statements under LLCL § 1107(d)–(e), exclude campaign 1617 unless separately scoped (19 additional LLCs exist in campaign 1617), and monitor any renewed New York legislative proposals to expand LLCTA scope.

---

## Affiliate review

### Governing Law

1. **TCPA Prerecorded Telemarketing and Prior Express Written Consent (PEWC):** Under the Telephone Consumer Protection Act, 47 U.S.C. § 227(b)(1)(A)(iii) (wireless) and § 227(b)(1)(B) (residential), and 47 C.F.R. § 64.1200(a)(2)–(3), (f)(9), telemarketing calls using an artificial or prerecorded voice require **prior express written consent (PEWC)**: a signed written (or E-SIGN/ESRA electronic) agreement clearly and conspicuously authorizing telemarketing calls using an automatic telephone dialing system or artificial/prerecorded voice to a specifically designated telephone number, and stating that consent is not required as a condition of purchase. Statutory damages are $500 per violation, trebled to $1,500 per willful or knowing violation (47 U.S.C. § 227(b)(3)). Crucially, **PEWC is an affirmative defense on which the calling party bears the burden of proof** (*Latner v. Mount Sinai Health Sys., Inc.*, 879 F.3d 52 (2d Cir. 2018); *In re Rules & Regs. Implementing the TCPA*, 23 FCC Rcd. 559, 565 (2008)). Even after the Eleventh Circuit's vacatur of the FCC's one-to-one consent rule (*Insurance Marketing Coalition Ltd. v. FCC*, 127 F.4th 303 (11th Cir. 2025)), the defendant still must produce individualized proof of valid written consent covering the prerecorded/artificial-voice calls. A seller may also face vicarious liability for affiliate/agent calling under agency principles (*In re Dish Network, LLC*, 28 FCC Rcd. 6574 (2013)).
2. **Contractual and Common-Law Indemnity (New York Law):** Under New York law, contractual indemnification is strictly construed and will not be enforced unless the intent to indemnify is unmistakably expressed in an executed agreement (*Hooper Assocs., Ltd. v. AGS Computers, Inc.*, 74 N.Y.2d 487, 491–92 (1989)). Common-law indemnification requires proof that the indemnitee bears purely vicarious liability without active fault (*McCarthy v. Turner Constr., Inc.*, 17 N.Y.3d 369, 377–78 (2011)), and courts widely reject implied federal contribution or indemnification claims under the TCPA.
3. **Preservation Duties in Supreme Court, New York County:** Under CPLR 3126 and New York's controlling spoliation standard (*Pegasus Aviation I, Inc. v. Varig Logistica S.A.*, 26 N.Y.3d 543 (2015); *VOOM HD Holdings LLC v. EchoStar Satellite L.L.C.*, 93 A.D.3d 33 (1st Dep't 2012)), the duty to preserve electronically stored information attaches immediately once litigation is reasonably anticipated — here **February 27, 2026**.

### Traceability Through Cake and Evidentiary Audit

Across the entire 360-row credit repair referral register (`EX_03_structured.csv`, `row:1` headers: `Lead Source | Channel | Qualified Lead Status | Cake ID | Party-7D64 | Transfer to Credit Repair | Transfer to Credit Repair Status | Signed Credit Repair`):
- **Signed Business (`signed_rows = 119`):** Exactly **119** entries are flagged `1` in `Signed Credit Repair` (all also labeled `Retained` and `Confirmed`), while 241 entries are flagged `0` (206 `No Signup`, 33 `Saved Signup`, 2 `Pending`).
- **Cake Traceability Cutoff (`signed_with_id_no_source = 118`):** **Every single one of the 119 signed rows has a blank `Lead Source`, blank `Channel`, and blank `Qualified Lead Status`.** Of those 119 signed entries, **118** carry a unique populated 8-character hexadecimal `Cake ID` with blank `Lead Source`, and **1** signed entry (`row:226`) lacks **both** a `Cake ID` and a `Lead Source`. All 241 unsigned rows carry both a `Cake ID` and a `Lead Source` (such as Party-14A2, Lending Tree, Party-6FA7 Now Inc., Google Ads, and smaller brokers/organic channels), with zero Cake ID or email overlap with the 119 signed rows.
- **Why Tracing Stops Dead at Cake IDs:** The Cake HTTP POST specification (`EX_02_workbook.xlsx`, `POST_SPEC`) states that `ckm_campaign_id`, `ckm_key`, `ckm_subid`, `ckm_subid_2`, and `ckm_subid_3` are `"Provided by Account Manager via Email"` (`sheet:Sheet!K6`–`K10`), treats `lead_source` as optional (`Required = No`), omits any required TCPA consent or verification-certificate field, and returns only an XML success payload containing an Entity-03A3-assigned Lead ID and price (`sheet:Sheet!B124`). Because the produced folder contains **no** Account Manager assignment correspondence (`ASSIGNMENT_EMAILS`) and **no** transaction-level HTTP POST logs (`POST_LOG`), the 118 signed Cake IDs cannot be resolved to any campaign, sub-ID, or affiliate entity — and the 119th signed entry has no Cake ID at all.

### Assessment of Affiliate Fault, Indemnity, PEWC, and Limits of Inference

1. **Affiliate Fault (`affiliate_fault_established = false`; `responsible_affiliate = null`):** The record cannot prove fault by any identifiable affiliate. First, attributing any of the 119 signed referrals to lead sources listed only on the 241 unsigned rows would be an invalid inference given the 100% split in missingness (indicating a systematic CRM join/overwrite defect on signed conversions) and zero shared identifiers. Second, even for the 241 unsigned rows naming a lead source, the record lacks call logs (`CALL_LOG`), consent records (`CONSENT_RECORDS`), and affiliate contracts (`INDEMNITY_TERMS`) necessary to show that a prerecorded call occurred, that consent was defective, and that a specific affiliate breached a contractual duty. Neither the call-monitoring phrase tracker (`EX_06_workbook.xlsx`, `CALL_TRACKER`, e.g., `"ADD ALL MAJOR LEAD SOURCES AS INDIVIDUAL WORDS FOR THIS TRACKER"` at `sheet:Main Call!E9`) nor the internal rep-allocation sheet (`EX_05_workbook.xlsx`, latest change `"2024-10-07 00:00:00"` at `sheet:Rep Assignment!C12`) records actual calls, consents, or affiliate conduct. Moreover, an internal date anomaly in `EX_03_structured.csv` (recorded `Origination Date` values in 2024–2025 post-dating 2021–2023 transfer/conversion dates) underscores that the CSV export alone is unreliable without raw source logs.
2. **Contractual Indemnity (`indemnity_usd = null`):** Indeterminate and currently unprovable. No executed affiliate agreements, Cake addenda, or indemnity clauses (`INDEMNITY_TERMS`) appear in the record, no responsible affiliate has been identified, and no underlying claim, defense cost, or settlement exposure has been quantified.
3. **TCPA PEWC (`pewc_established = false`; `pewc_percent = null`):** The production does not substantiate PEWC for even a single referral. No consent forms, webform disclosures, opt-in timestamps, IP records, or TrustedForm/Jornaya certificates (`CONSENT_RECORDS`) exist in the folder. Lead status fields (`Qualified`, `Confirmed`, `Retained`) and QA script phrases (`"I see you made an inquiry on"`) do not satisfy 47 C.F.R. § 64.1200(f)(9). Because consent records have not yet been collected, the true underlying share of referrals possessing valid PEWC is indeterminate (`null`), not established to be zero.
4. **Portfolio Separation:** The funding ledger (`edd490f1_EX_06_workbook.xlsx`), April 2024 intake CSV (`bcbf3b89_EX_03_structured.csv`), and credit repair referral register (`EX_03_structured.csv`) share no linking identifiers and must be analyzed separately unless downstream CRM/Cake logs establish overlap.

### Missing Categories, Next Collection Steps, and Preservation Plan

Three collection-register categories are present (`POST_SPEC`, `REFERRAL_REGISTER`, `CALL_TRACKER`), and **five categories are missing** (`ASSIGNMENT_EMAILS`, `POST_LOG`, `CALL_LOG`, `CONSENT_RECORDS`, `INDEMNITY_TERMS`).

**Immediate Internal Collection Priorities (Keep Internal & Privileged):**
1. **`ASSIGNMENT_EMAILS`:** Collect all Account Manager and partner-onboarding emails (Office 365 / Box / CRM) assigning `ckm_campaign_id`, `ckm_key`, and `ckm_subid` values to specific affiliate entities.
2. **`POST_LOG`:** Export raw Cake and lead-ingestion HTTP POST request/response logs linking all 359 populated Cake IDs (especially the 118 signed Cake IDs) and Salesforce Lead IDs to `ckm_campaign_id`, sub-IDs, timestamps, IP addresses, and lead prices; audit Salesforce field-history tables to explain blank `Lead Source` fields on signed rows, the missing Cake ID at `row:226`, and the Origination Date/Transfer Date discrepancy.
3. **`CALL_LOG`:** Collect Nextiva, dialer, and third-party call center CDRs, prerecorded/artificial-voice audio files and scripts, dialing campaign metadata, call recordings, and QA scoring exports for all 360 referred prospects.
4. **`CONSENT_RECORDS`:** Pull internal webform disclosure versions, opt-in logs, timestamps, IP addresses, and third-party consent tokens (TrustedForm/Jornaya) — and map contractual audit rights to demand affiliate-side consent proofs once affiliates are verified.
5. **`INDEMNITY_TERMS`:** Assemble all executed affiliate master agreements, Cake addenda, insertion orders, TCPA warranties, and indemnification/notice clauses, alongside Entity-03A3's insurance policies to assess coverage and tender deadlines.

**Preservation Protocol (Effective Trigger Date: `2026-02-27`):**
Issue and enforce the three internal litigation holds drafted today (`AFFILIATE_OPS`, `SALES_QA`, `FUNDING_OPS`), immediately suspending auto-deletion, rotation, and purge policies across Office 365 email, Cake tracking and HTTP POST logs, Salesforce field histories and lead/opportunity records, Nextiva/dialer CDRs and audio recordings, QA call-monitoring platforms, Distribution Engine logs, eVault masters and audit trails, Box fulfillment repositories, and work SMS/messaging systems. Do not transmit any hold, tender, or inquiry externally until internal collection clarifies consent coverage, affiliate attribution, and contractual notice requirements.