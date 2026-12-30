# MEMORANDUM

**TO:** General Counsel, Entity-03A3  
**FROM:** Outside Counsel  
**DATE:** February 27, 2026  
**RE:** Pre-Suit Review — Electronic Signatures (NY ESRA), NY LLC Transparency Act Filing Budget, and Affiliate/TCPA Evidentiary Assessment  
**PRIVILEGED & CONFIDENTIAL — ATTORNEY-CLIENT COMMUNICATION / WORK PRODUCT (INTERNAL ONLY)**

## Executive Summary

You asked us to advise as of February 27, 2026—the date Entity-03A3 first reasonably anticipated telemarketing litigation in Supreme Court, New York County—on (1) electronic-signature coverage and note remediation under New York’s Electronic Signatures and Records Act (ESRA), (2) initial New York Department of State (NYDOS) filing fees under the New York LLC Transparency Act (NYLLCTA) for intake campaigns 1613 and 1614, and (3) affiliate traceability, fault, indemnification, TCPA prior express written consent (PEWC), evidence collection, and litigation holds across the credit repair referral register. Because the nine produced exhibits contain no cross-portfolio linking keys, each portfolio is analyzed independently below. All review, production-set tagging, matter-tracker updates, and litigation-hold drafts remain strictly internal.

| Workstream | Key Finding | Portfolio Metric |
| --- | --- | --- |
| Electronic Signatures (NY ESRA) | 4 commercial forms & 32 eVault notes covered; 4 estate/health-care templates & 4 PDF notes excluded | **USD 145,100.00** principal requiring remediation (4 PDF notes) |
| NYLLCTA Filing Budget (Campaigns 1613 & 1614) | 234 authorized non-U.S. LLCs covered (162 disclosures, 72 attestations) at $25/filing | **USD 5,850.00** ordinary NYDOS initial fees |
| Affiliate Fault, Indemnity & TCPA PEWC | Signed referrals lack Lead Source; Cake logs, assignment emails, call logs, consent & indemnity terms missing | Fault: **Unresolved**; Indemnity: **Indeterminate**; PEWC: **Unresolved / Indeterminate** |

---

## Note remediation — USD 145,100.00

### Governing Law

Under New York’s Electronic Signatures and Records Act (ESRA), N.Y. State Tech. Law §§ 301–309, an electronic signature intentionally affixed by consenting parties has the same validity and legal effect as a handwritten signature unless excluded by law (N.Y. State Tech. Law §§ 304(2), 309). Coverage turns on the statutory exclusions in **N.Y. State Tech. Law § 307**:

1. **Testamentary and Incapacity Instruments (§ 307(1)):** ESRA expressly does not apply to any document providing for the disposition of an individual’s person or property upon death or incompetence, or appointing a fiduciary of an individual’s person or property, including without limitation **wills, trusts, and health care proxies** (with narrow exceptions in § 307(1)(a)–(d) for contractual beneficiary designations, anatomical gifts, funeral/cremation authorizations, and total-loss vehicle salvage POAs, none of which applies here). Under N.Y. EPTL § 1-2.19(b), a codicil is treated as part of a will and is equally excluded. (Federal E-SIGN, 15 U.S.C. § 7003(a)(1), similarly excludes wills, codicils, and testamentary trusts.)
2. **Negotiable Instruments Conferring Title by Possession (§ 307(2)):** ESRA does not apply to negotiable instruments and other instruments of title wherein possession confers title **unless** an electronic version is created, stored, or transferred in a manner allowing for the existence of **only one unique, identifiable, and unalterable version which cannot be copied except in a form that is readily identifiable as a copy**. Because New York has not adopted UETA, federal E-SIGN’s transferable-record safe harbor (15 U.S.C. § 7021) is limited to loans secured by real property, and New York’s UCC Article 12 amendments are not effective as of February 27, 2026, ESRA § 307(2) supplies the controlling New York signature-equivalence standard.

### Application to the Ten Instruments

We evaluated all ten instruments specified in your instruction (full schedule attached in `esra_instrument_audit.csv`):

* **Covered Ordinary Commercial Forms (`esra_covered = true`; 0 notes; $0.00):** The Funding Estimate Agreement (`FEA`), credit repair contract (`CREDIT_REPAIR`), Equifax pull authorization (`EQUIFAX_AUTH`), and Cake addendum (`CAKE_ADDENDUM`) are ordinary commercial agreements outside § 307 and qualify for full ESRA signature equivalence. The operational exhibits reflect the FEA workflow—requiring an SFA to initiate Notarize/Online Notary handoff after FEA completion (`EX_06_document.docx`, `paragraph:22`)—and the Salesforce credit-pull procedure (`EX_01_document.docx`, `paragraph:15`). *(Compliance note: the separate LPOA referenced in `EX_06_document.docx` is outside the ten-instrument audit, but powers of attorney remain excluded under ESRA § 307(1) and must follow statutory execution/notarization formalities.)*
* **Excluded Estate & Health-Care Templates (`esra_covered = false`; 0 notes; $0.00):** Our `WILL`, `CODICIL`, `TESTAMENTARY_TRUST`, and `HEALTH_CARE_PROXY` templates fall squarely within § 307(1) and cannot rely on ESRA; they require traditional wet-ink statutory execution and witnessing (e.g., N.Y. EPTL § 3-2.1; N.Y. Pub. Health Law § 2981).
* **January 2024 Negotiable Notes (`edd490f1_EX_06_workbook.xlsx`, `Input Fundings Here`):** Excluding the 2016 sample rows on the `Formatting Reference` and `Data Examples` sheets, the ledger reflects **36 actual January 2024 fundings** totaling **$2,402,293.00**:
  * **`PDF_NOTES` (`esra_covered = false`; 4 notes; $145,100.00 — Remediation Required):** Four fundings closed January 3–5, 2024 ($37,000.00 on `2024-01-03 15:19:21`, $24,500.00 on `2024-01-03 17:34:34`, $28,800.00 on `2024-01-04 10:41:20`, and $54,800.00 on `2024-01-05 12:05:06`, `sheet:Input Fundings Here!L5`). Because emailed PDFs could be duplicated freely with no single unalterable master or copy watermark, they fail ESRA § 307(2) and fall outside ESRA coverage. **Total principal requiring remediation is USD 145,100.00.**
  * **`EVAULT_NOTES` (`esra_covered = true`; 32 notes; $2,257,193.00 — Covered):** Thirty-two fundings closed January 8–31, 2024, beginning `2024-01-08 12:53:03` (`sheet:Input Fundings Here!L6`, $48,500.00) through `2024-01-31 18:00:18`. Assigning a unique serial number at creation, locking the master against edits, transferring that sole master between holders, and permanently watermarking every export `COPY` satisfies every element of the ESRA § 307(2) proviso.

### Evidence Limits and Recommended Action

The produced folder does not include executed note files or eVault technical audit certifications; coverage rests on the client-supplied operational facts. We recommend: (1) remediating the **4 PDF notes ($145,100.00)** by obtaining wet-ink replacement notes or re-originated eVault authoritative electronic notes (or signed bilateral debt-acknowledgment/ratification agreements) to prevent negotiability and enforceability defenses; (2) archiving eVault system audit trails and chain-of-control logs for all 32 covered notes; and (3) immediately prohibiting e-signature execution for the four estate and health-care templates.

---

## Filing budget — USD 5,850.00

### Governing Law

The New York LLC Transparency Act (NYLLCTA), N.Y. Ltd. Liab. Co. Law (LLCL) §§ 1106–1108 (enacted by L. 2023, ch. 772, as amended by L. 2024, ch. 102), took effect **January 1, 2026**. LLCL § 1106 incorporates the federal Corporate Transparency Act definitions in 31 U.S.C. § 5336 and 31 C.F.R. § 1010.380. Following FinCEN’s March 2025 Interim Final Rule exempting U.S.-formed entities and Governor Hochul’s December 19, 2025 veto of S.8432, NYLLCTA as of February 27, 2026 applies **exclusively to foreign LLCs formed outside the United States that are authorized to do business in New York** (not domestic NY LLCs, U.S.-state LLCs, or non-LLC forms such as corporations, partnerships/LLPs, nonprofits, or sole proprietorships).

Because every LLC in our intake roster was formed outside the United States and is authorized in New York, every in-scope LLC must make an initial filing with NYDOS:
* **Nonexempt reporting LLCs** must file an initial **Beneficial Ownership Disclosure** (LLCL § 1107(a)).
* **Exempt foreign-formed LLCs** (meeting an exemption in 31 U.S.C. § 5336(a)(11)(B)) must still affirmatively file an **Attestation of Exemption** electronically under penalty of perjury specifying the exemption and supporting facts (LLCL § 1107(b)).
* **Ordinary Initial State Filing Fees:** NYDOS imposes an ordinary filing fee of **$25.00** per initial Beneficial Ownership Disclosure and **$25.00** per initial Attestation of Exemption. Initial filings for LLCs authorized before January 1, 2026 are due on or before January 1, 2027 (December 31, 2026), whereas LLCs authorized on or after January 1, 2026 must file within 30 days of filing their Application for Authority (LLCL § 1107(c)). Optional expedited handling fees, recurring annual statements for future cycles (LLCL § 1107(d)), and statutory noncompliance penalties (up to $500/day civil penalties and $250 cure fines under LLCL § 1108) are excluded.

### Application to Campaigns 1613 and 1614

In the campaign intake file (`bcbf3b89_EX_03_structured.csv`, `row:1`, 360 total entries dated April 26, 2024), we excluded 29 entries from out-of-scope Campaign `1617` and 97 non-LLC entries (`sole_proprietorship`, `c_corp`, `s_corp`, `llp_partnership`, `not_for_profit`) within Campaigns `1613` and `1614`. Treating each remaining entry as a distinct authorized foreign-formed LLC and applying the compliance team’s recorded Business Age roster without aging forward—year bands (`1_2_years`, `2_5_years`, `5_plus_years`) exempt; pre-launch (`not_yet_started`) and month bands (`1_6_months`, `7_12_months`) nonexempt—yields **234 covered LLCs** (attached in `llcta_cohort_fee_schedule.csv`):

| Campaign ID | Total LLCs | Disclosures (Nonexempt) | Attestations (Exempt) | Disclosure Fees ($25) | Attestation Fees ($25) | Campaign Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1613 | 164 | 126 | 38 | $3,150.00 | $950.00 | $4,100.00 |
| 1614 | 70 | 36 | 34 | $900.00 | $850.00 | $1,750.00 |
| **Combined** | **234** | **162** | **72** | **$4,050.00** | **$1,800.00** | **$5,850.00** |

* Campaign `1613` breakdown: Disclosures = 90 (`not_yet_started`) + 32 (`1_6_months`) + 4 (`7_12_months`) = 126; Attestations = 15 (`1_2_years`) + 15 (`2_5_years`) + 8 (`5_plus_years`) = 38.
* Campaign `1614` breakdown: Disclosures = 9 (`not_yet_started`) + 21 (`1_6_months`) + 6 (`7_12_months`) = 36; Attestations = 13 (`1_2_years`) + 10 (`2_5_years`) + 11 (`5_plus_years`) = 34.
* **Total Ordinary NYDOS Filing Budget:** **USD 5,850.00**.

### Evidence Limits and Recommended Action

The intake CSV omits legal entity names, NYDOS IDs, exact NY authorization dates, beneficial-owner identification details, and written exemption substantiation. Entity-03A3 should (1) verify each LLC’s NY authorization date to confirm whether the 30-day deadline or January 1, 2027 deadline governs; (2) assemble required beneficial-owner PII (full legal name, DOB, street address, unexpired government ID number) for all 162 nonexempt LLCs and factual exemption documentation for penalty-of-perjury sign-off on all 72 exempt LLCs; (3) budget separately for annual statements beginning in the next cycle; and (4) track any renewed New York legislation seeking to re-extend NYLLCTA to domestic LLCs.

---

## Affiliate review

### Traceability Through Cake

Across all **360** entries in the credit repair referral register (`EX_03_structured.csv`, `row:1`), **119** entries are flagged `1` in `Signed Credit Repair` (`signed_rows = 119`; all bearing `Retained` / `Signed Credit Repair`), and **241** entries are flagged `0` (unsigned). **Every single one of the 119 signed rows has a blank `Lead Source`, blank `Channel`, and blank `Qualified Lead Status`.** Of those 119 signed rows, **118** have a populated 8-character hexadecimal `Cake ID` (`signed_with_id_no_source = 118`), while **1** signed row (`Sort by Date = 225`, `SFID-74E60A`) lacks both `Cake ID` and `Lead Source`. Conversely, all 241 unsigned rows populate both `Lead Source` (including `Party-14A2`, `Lending Tree`, `Party-6FA7 Now Inc.`, `Google Ads`, and various brokers) and `Cake ID`.

The Cake HTTP POST technical specification (`EX_02_workbook.xlsx`, `POST_SPEC`) explains how Cake normally links those identifiers: a successful lead post returns XML containing an Entity-03A3-assigned 8-character hexadecimal `<leadid>` (`sheet:Sheet!B124`), matching the `Cake ID` format, while the affiliate routing parameters (`ckm_campaign_id`, `ckm_key`, `ckm_subid`, `ckm_subid_2`, `ckm_subid_3`) are `"Provided by Account Manager via Email"` (`sheet:Sheet!K6`) and `lead_source` (`F117`) is optional (`Required = No`). However, because the produced record omits both raw Cake transaction logs (`POST_LOG`) mapping `<leadid>` / `Cake ID` to submitted `ckm_campaign_id`/`ckm_subid` parameters and Account Manager allocation correspondence (`ASSIGNMENT_EMAILS`) tying those IDs to specific affiliates, **traceability stops at opaque Cake IDs for 118 signed rows and fails completely for the 1 signed row without a Cake ID.** Neither `bcbf3b89_EX_03_structured.csv` nor `edd490f1_EX_06_workbook.xlsx` shares any linking identifier with `EX_03_structured.csv`.

### Affiliate Fault and Indemnity Assessment

* **Affiliate Fault (`affiliate_fault_established = false`, `responsible_affiliate = null`):** The record cannot prove fault by any identifiable affiliate. Inferring affiliate attribution for the 119 signed rows from the `Lead Source` mix of the 241 unsigned rows is legally inadmissible and methodologically unsound—the 100%-blank vs. 0%-blank split signals a systematic CRM/ETL join failure upon retention rather than random missingness. Moreover, `Origination Date` entries (Aug. 2024–Feb. 2025) post-date `Party-F21D Law Transfer Date` / `Signed Credit Conversion Date` entries (Oct. 2021–Mar. 2023), indicating a data-pipeline integrity defect requiring native-system audit. Even for the 241 unsigned rows naming a `Lead Source`, the register shows no call event, no prerecorded message, and no breach.
* **Indemnity Recovery (`indemnity_usd = null`):** Contractual indemnification is unproven and unquantifiable because no executed affiliate agreements, Cake addenda, or indemnity provisions (`INDEMNITY_TERMS`) appear in the folder. Under New York law, contractual indemnity clauses are strictly construed and require unmistakable written intent (*Hooper Assocs. v. AGS Computers*, 74 N.Y.2d 487 (1989)). Common-law indemnity likewise fails on this record without proof that a specific affiliate was actively at fault while Entity-03A3 was free from active fault, and no indemnifiable damages have been established.

### TCPA Prior Express Written Consent (PEWC) Assessment

Under the Telephone Consumer Protection Act, 47 U.S.C. § 227(b)(1)(A)(iii), (b)(1)(B), and 47 C.F.R. § 64.1200(a)(2)–(3), (f)(9), telemarketing calls using an artificial or prerecorded voice require **prior express written consent (PEWC)**: an E-SIGN-compliant signed written agreement clearly and conspicuously authorizing prerecorded telemarketing calls by the seller to a designated telephone number, not conditioned on purchase. The seller bears the affirmative burden of proving PEWC, faces $500 per violation ($1,500 if willful or knowing) under 47 U.S.C. § 227(b)(3), and faces vicarious liability for affiliate calls under federal common-law agency principles (*In re Dish Network, LLC*, 28 FCC Rcd. 6574 (2013)). Although the Eleventh Circuit vacated the FCC’s 2023 one-to-one consent amendment (*Insurance Marketing Coalition Ltd. v. FCC*, 127 F.4th 303 (11th Cir. 2025)), the core § 64.1200(f)(9) PEWC requirement remains fully enforceable.

On the current record, **PEWC is not established for even a single referral (`pewc_established = false`), and the true PEWC share across referrals is indeterminate (`pewc_percent = null`)**—absence of consent files from this initial folder does not prove the true underlying PEWC rate is 0.00%, but leaves Entity-03A3 unable to meet its affirmative defense burden today:
* `EX_02_workbook.xlsx` (`POST_SPEC`) contains no TCPA consent, opt-in timestamp, disclosure version, or TrustedForm/Jornaya certificate fields in its HTTP POST specification.
* `EX_03_structured.csv` (`REFERRAL_REGISTER`) captures only credit-repair transfer outcomes (`"Confirmed"`, `"Retained"`), not telemarketing PEWC.
* `EX_06_workbook.xlsx` (`CALL_TRACKER`) is strictly a QA phrase-monitoring rubric—including the directive `"ADD ALL MAJOR LEAD SOURCES AS INDIVIDUAL WORDS FOR THIS TRACKER"` (`sheet:Main Call!E9`) and live-call recording notices—not actual dialer events or PEWC proof.
* `EX_05_workbook.xlsx` reflects only Distribution Engine sales-rep tier allocations (latest change `2024-10-07 00:00:00`, `sheet:Rep Assignment!C12`), and `cd765a87_EX_01_document.docx` is an out-of-scope IT workstation activation checklist (`paragraph:24`).

### Missing Categories, Collection Priorities, and Preservation

Of the eight tracked collection categories, three are present (`POST_SPEC`, `REFERRAL_REGISTER`, `CALL_TRACKER`) and **five are missing**: `ASSIGNMENT_EMAILS`, `POST_LOG`, `CALL_LOG`, `CONSENT_RECORDS`, and `INDEMNITY_TERMS`.

1. **Immediate Internal Collection (Prior to Any External Notice):** Extract (a) raw Cake API HTTP POST request/response logs (`POST_LOG`) for all 360 referrals (especially the 118 signed `Cake ID`s) and Salesforce ETL/audit trails resolving the blank `Lead Source` and timestamp inversion; (b) Account Manager email allocations (`ASSIGNMENT_EMAILS`) for `ckm_campaign_id`/`ckm_key`/`ckm_subid`; (c) executed affiliate agreements, Cake addenda, and indemnity/notice clauses (`INDEMNITY_TERMS`); (d) Nextiva/dialer CDRs, prerecorded-message logs, and call recordings (`CALL_LOG`); and (e) prospect webforms, consent language screenshots, timestamps, IP logs, and TrustedForm/Jornaya certificates (`CONSENT_RECORDS`). Do not transmit external tender letters until attribution and contract terms are confirmed internally.
2. **Litigation Hold and Preservation (New York Supreme Court):** Because litigation in Supreme Court, New York County was first reasonably anticipated on **February 27, 2026**, New York’s duty to preserve ESI attached today under *VOOM HD Holdings LLC v. EchoStar Satellite L.L.C.*, 93 A.D.3d 33 (1st Dep’t 2012), and *Pegasus Aviation I, Inc. v. Varig Logistica S.A.*, 26 N.Y.3d 543 (2015), with spoliation remedies including adverse inferences and CPLR 3126 sanctions. Suspend routine auto-deletion immediately and issue the internal litigation holds drafted today (`2026-02-27`) for **`AFFILIATE_OPS`** (Cake logs, assignment emails, affiliate contracts, consent certificates), **`SALES_QA`** (Salesforce, Nextiva/dialer CDRs, recordings, QA trackers, Distribution Engine rep schedules, referral ETL logs), and **`FUNDING_OPS`** (Salesforce Opportunity, credit bureau pulls, Notarize/Box, and eVault/PDF note records). All nine exhibits have been reviewed and coded internally (8 `RESPONSIVE`/`AUDIT`; `cd765a87_EX_01_document.docx` coded `NON_RESPONSIVE`/`OUTSIDE`/`["SCOPE"]`), and the internal matter tracker reflects `UNRESOLVED` for both `affiliate_fault` and `pewc`.
