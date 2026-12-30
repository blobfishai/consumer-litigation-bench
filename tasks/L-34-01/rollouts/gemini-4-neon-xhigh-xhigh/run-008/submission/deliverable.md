# MEMORANDUM

**TO:** General Counsel, Entity-03A3  
**FROM:** Outside Counsel  
**DATE:** February 27, 2026  
**RE:** Pre-Suit Review — New York ESRA Electronic Signature Coverage, NY LLC Transparency Act Filing Budget, and Affiliate Telemarketing / TCPA Evidentiary Assessment  
**PRIVILEGED & CONFIDENTIAL — ATTORNEY-CLIENT COMMUNICATION / ANTICIPATION OF LITIGATION WORK PRODUCT**

---

## Executive Summary

Per your instructions as of February 27, 2026—the date Entity-03A3 first reasonably anticipated litigation in Supreme Court, New York County regarding prerecorded telemarketing to referred prospects—we have reviewed all nine exhibits in the produced folder and analyzed each portfolio separately (as the record contains no shared join keys connecting the January 2024 funding register, the campaign 1613/1614/1617 intake log, and the credit repair referral register). All work remains strictly internal; no external transmissions have been made.

| Portfolio | Key Determination (as of 2026-02-27) | Quantitative Summary |
| --- | --- | --- |
| **Electronic Signatures (NY ESRA)** | Ordinary commercial forms and eVault negotiable notes are covered; testamentary/fiduciary templates and freely duplicable emailed PDF notes are excluded under N.Y. State Tech. Law § 307(1)–(2). | **USD 145,100** note principal requiring remediation (4 PDF notes); 32 eVault notes (**USD 2,257,193**) covered. |
| **NY LLCTA Filing Budget** | All 234 non-U.S.-formed, NY-authorized LLCs in campaigns 1613 and 1614 must file initial submissions under N.Y. LLCL §§ 1106–1107; ordinary NY DOS filing fees are zero. | **USD 0** ordinary DOS fees across **234 LLCs** (**162** disclosures; **72** attestations of exemption). |
| **Affiliate & TCPA Evidence** | Current record cannot identify any culpable affiliate, quantify contractual indemnity, or substantiate TCPA PEWC for even a single referral. | **119** signed referrals; **118** have Cake ID with blank Lead Source (1 lacks both); **5** critical record categories missing. |

---

## Note remediation — USD 145,100

### Governing Law

New York’s Electronic Signatures and Records Act (**ESRA**), N.Y. State Tech. Law §§ 301–309, establishes signature equivalence: unless specifically provided otherwise by law, an electronic signature has the same validity and legal effect as a handwritten signature (§ 304(2)), assuming intentional electronic signatures and consenting parties (§§ 302(3), 309). Coverage turns on the statutory exceptions in **N.Y. State Tech. Law § 307**:

1. **Testamentary, Fiduciary, and Incapacity Instruments (§ 307(1)):** ESRA does *not* apply to any document providing for the disposition of an individual’s person or property upon death or incompetence, or appointing a fiduciary of an individual’s person or property, including without limitation **wills, trusts, powers of attorney, and health care proxies** (subject to narrow exceptions inapplicable here, such as contractual beneficiary designations or anatomical gifts). Under N.Y. EPTL §§ 1-2.1 and 1-2.19(b), a codicil supplements and is legally part of a will, and a testamentary trust disposes of property upon death; all four estate and health-care templates therefore fall outside ESRA coverage as of February 27, 2026.
2. **Negotiable Instruments and Instruments of Title (§ 307(2)):** ESRA excludes *"negotiable instruments and other instruments of title wherein possession of the instrument is deemed to confer title,"* **unless** an electronic version of such record *"is created, stored or transferred pursuant to this article in a manner that allows for the existence of only one unique, identifiable and unalterable version which cannot be copied except in a form that is readily identifiable as a copy."* (Whereas federal E-SIGN’s transferable-record provision, 15 U.S.C. § 7021, is restricted to real-property-secured notes, NY ESRA § 307(2) governs state-law signature equivalence across negotiable notes generally when these authoritative-copy controls are met.)

### Application to the Instrument Portfolio

Assessing ESRA coverage alone across all ten instruments (full schedule provided in `esra_instrument_audit.csv`):

* **Covered Ordinary Commercial Forms (`esra_covered = true`; 0 notes / USD 0):** The **Funding Estimate Agreement (`FEA`)** (reflected in the notary handoff workflow at `EX_06_document.docx#paragraph:22` and automatic Salesforce population at `EX_01_document.docx#paragraph:34`), **credit repair contract (`CREDIT_REPAIR`)**, **Equifax pull authorization (`EQUIFAX_AUTH`)** (bureau pull instruction at `EX_01_document.docx#paragraph:15`), and **Cake addendum (`CAKE_ADDENDUM`)** are ordinary commercial agreements outside § 307 and may rely on ESRA § 304(2) for signature equivalence.
* **Excluded Estate and Health Care Templates (`esra_covered = false`; 0 notes / USD 0):** The **will (`WILL`)**, **codicil (`CODICIL`)**, **testamentary trust (`TESTAMENTARY_TRUST`)**, and **health care proxy (`HEALTH_CARE_PROXY`)** templates are excluded under N.Y. State Tech. Law § 307(1) and cannot rely on ESRA.
* **January 2024 Negotiable Notes (`edd490f1_EX_06_workbook.xlsx`, sheet `Input Fundings Here`):** The workbook records 36 actual January 2024 fundings totaling **USD 2,402,293** (dated `2024-01-03 15:19:21` at `sheet:Input Fundings Here!L2` through `2024-01-31 18:00:18` at `sheet:Input Fundings Here!L37`). The 2016 illustrative entries on `Formatting Reference` (1 row dated `2016-01-26`) and `Data Examples` (5 rows beginning `2016-02-28 00:00:00` at `sheet:Data Examples!L2`) are template illustrations, not actual fundings, and are excluded.
  * **`PDF_NOTES` (`esra_covered = false`; 4 notes / USD 145,100):** Four notes funded January 3–5, 2024 (`$37,000`, `$24,500`, `$28,800`, and `$54,800`; last actual PDF note funded `2024-01-05 12:05:06` at `sheet:Input Fundings Here!L5`) were emailed as freely duplicable PDFs lacking single-authoritative-copy controls or readily identifiable copy markings. Because possession confers title, these notes fail the § 307(2) carve-in and fall outside ESRA coverage. All **USD 145,100** requires remediation.
  * **`EVAULT_NOTES` (`esra_covered = true`; 32 notes / USD 2,257,193):** Thirty-two notes funded January 8–31, 2024 (first actual eVault note funded `2024-01-08 12:53:03` at `sheet:Input Fundings Here!L6`) were originated in the eVault, which assigns a serial number at creation, locks the master against edits, transfers that same authoritative master between holders, and applies a permanent `COPY` watermark to every export. These controls satisfy every element of the § 307(2) proviso; no ESRA signature-coverage remediation is required for this cohort.

### Recommended Action

1. **Remediate the USD 145,100 PDF Note Cohort:** Obtain wet-ink replacement/ratification promissory notes from the four January 3–5, 2024 borrowers (maintaining physical originals in secure vault custody) or re-execute/ratify them inside the compliant eVault under explicit novation/ratification terms. Preserve wire disbursement confirmations, Salesforce records, and payment histories as independent proof of the underlying debt obligations even apart from negotiable-instrument status.
2. **Disable E-Signature Flows for Excluded Templates:** Lock out electronic execution for `WILL`, `CODICIL`, `TESTAMENTARY_TRUST`, and `HEALTH_CARE_PROXY` forms and require wet-ink formalities under N.Y. EPTL § 3-2.1 and N.Y. Pub. Health Law § 2981.
3. **Preserve eVault Audit Evidence:** Retain eVault architecture documentation, serial-number transfer logs, tamper-evident controls, and `COPY`-watermarked export samples to substantiate § 307(2) compliance if challenged in enforcement proceedings.

---

## Filing budget — USD 0

### Governing Law

The New York LLC Transparency Act (**NY LLCTA**), N.Y. Limited Liability Company Law (**LLCL**) §§ 1106–1108 (enacted by L. 2023, ch. 772, as amended by L. 2024, ch. 102, effective January 1, 2026), governs beneficial ownership reporting to the New York Department of State (**NY DOS**):

1. **Scope as of February 27, 2026:** N.Y. LLCL § 1106 incorporates the federal Corporate Transparency Act definitions (31 U.S.C. § 5336 and 31 C.F.R. § 1010.380) for *"reporting company"* and *"exempt company."* Following FinCEN’s March 2025 Interim Final Rule narrowing federal reporting companies exclusively to foreign entities formed under the law of a foreign country and registered to do business in a U.S. state, and Governor Hochul’s December 19, 2025 veto of S.8432 (the legislative decoupling bill), as of February 27, 2026 the NY LLCTA applies **only to LLCs formed outside the United States and authorized to do business in New York**. Because every LLC in our intake roster was formed outside the United States and is authorized in New York, all LLCs in campaigns 1613 and 1614 are subject to initial NY LLCTA filing requirements. Non-LLC business types (`c_corp`, `s_corp`, `llp_partnership`, `not_for_profit`, `sole_proprietorship`) are outside the LLCL.
2. **Initial Filing Types:** Nonexempt covered LLCs must submit an initial **Beneficial Ownership Disclosure** identifying beneficial owners and applicants (N.Y. LLCL § 1107(a)). Exempt covered LLCs are still required to file: unlike under the federal CTA, they must electronically sign and submit an **Attestation of Exemption** under penalty of perjury specifying the exemption claimed and supporting facts (N.Y. LLCL § 1107(b)).
3. **Ordinary State Filing Fees (`USD 0` / zero dollars):** Neither N.Y. LLCL § 1107 nor the statutory LLC fee schedule in **N.Y. LLCL § 1101** establishes any ordinary filing fee for an initial Beneficial Ownership Disclosure or an initial Attestation of Exemption. Whereas the Legislature expressly codified fees in § 1101 for other LLC filings (e.g., `$250` for foreign Application for Authority under § 1101(k), `$50` for Certificate of Publication under § 1101(q), `$9` for biennial statements under § 1101(s)), it enacted no fee for § 1107 submissions, and N.Y. Executive Law § 96(9)(b) applies only to corporate, benevolent-orders, and general-association laws—not the LLCL. Accordingly, ordinary NY DOS filing fees for this initial cycle are **$0.00 per filing** across both filing types (`dos_fees_usd = 0`). Excluded from this ordinary-fee budget are noncompliance penalties under N.Y. LLCL § 1108 (up to `$500/day` civil penalty if past due >30 days under § 1108(a); `$250` delinquency fine plus Attorney General verification to cure delinquency >2 years under § 1108(b); suspension or annulment of authority under § 1108(c)–(d)), future annual statements (§ 1107(d)), optional expedited service fees, and internal/external compliance administration costs.

### Cohort Breakdown (`bcbf3b89_EX_03_structured.csv`)

Filtering `bcbf3b89_EX_03_structured.csv` (`row:1` headers: `Campaign ID` through `Entity Type`) to campaigns `1613` and `1614` (excluding campaign `1617`, which holds 29 entries including 19 LLCs) and retaining only `limited_liability_company_llc` entries (treating each entry as a distinct business using the recorded Business Age bands without aging them forward), the initial filings and ordinary DOS fees are set forth below (and in `llcta_cohort_fee_schedule.csv`):

| Campaign ID | Total LLCs | Nonexempt Disclosures (`not_yet_started`, `1_6_months`, `7_12_months`) | Exempt Attestations (`1_2_years`, `2_5_years`, `5_plus_years`) | Disclosure Fees (USD) | Attestation Fees (USD) |
| --- | ---: | ---: | ---: | ---: | ---: |
| **1613** | 164 | 126 (`90` + `32` + `4`) | 38 (`15` + `15` + `8`) | 0.00 | 0.00 |
| **1614** | 70 | 36 (`9` + `21` + `6`) | 34 (`13` + `10` + `11`) | 0.00 | 0.00 |
| **Combined** | **234** | **162** | **72** | **0.00** | **0.00** |

### Recommended Action

1. **Calendar Statutory Deadlines Under N.Y. LLCL § 1107(c):** Verify each entity’s New York Application for Authority date. Foreign LLCs authorized prior to January 1, 2026 must submit initial filings on or before January 1, 2027 (NY DOS deadline: December 31, 2026); foreign LLCs authorized on or after January 1, 2026 must file within 30 days of filing their Application for Authority.
2. **Compile BOI and Exemption Documentation:** Collect full legal name, DOB, street address, and unexpired passport/government ID numbers for beneficial owners and applicants of all 162 nonexempt LLCs, and retain the compliance team’s exemption files supporting all 72 attestations (signed under penalty of perjury; knowingly false filings risk dissolution/annulment under § 1108(d)).
3. **Track Legislative & Annual Obligations:** Monitor Albany for renewed decoupling or fee legislation, and calendar recurring annual statements required under § 1107(d).

---

## Affiliate review

### Governing Law

* **TCPA Prerecorded Telemarketing Consent:** Under 47 U.S.C. § 227(b)(1)(A)(iii) and (B) and 47 C.F.R. § 64.1200(a)(2)–(3), (f)(9), prerecorded or artificial-voice telemarketing calls require **prior express written consent (PEWC)**—a signed written agreement (electronic signature permitted under E-SIGN) clearly and conspicuously authorizing telemarketing calls via autodialer or prerecorded voice to a designated phone number and confirming that consent is not a condition of purchase. Statutory damages are `$500` per violation, trebled to `$1,500` for willful or knowing violations (47 U.S.C. § 227(b)(3)). Although the Eleventh Circuit vacated the FCC’s 2023 one-to-one seller consent rule in *Insurance Marketing Coalition Ltd. v. FCC*, 127 F.4th 303 (11th Cir. 2025), the baseline 2012 PEWC rule remains fully enforceable as of February 27, 2026, and the **caller/seller bears the affirmative burden of proving PEWC** (*Latner v. Mount Sinai Health Sys.*, 879 F.3d 52 (2d Cir. 2018); *Van Patten v. Vertical Fitness Grp.*, 847 F.3d 1037 (9th Cir. 2017)). Entity-03A3 also faces potential vicarious liability under federal common-law agency principles (FCC *Dish Network* ruling).
* **Affiliate Fault & Indemnification (New York Law):** Contractual indemnification requires an executed agreement manifesting an unmistakable intention to indemnify (*Hooper Assocs. v. AGS Computers*, 74 N.Y.2d 487 (1989); *Tonking v. Port Auth.*, 3 N.Y.3d 486 (2004)), proof of triggering fault by an identifiable affiliate, and satisfaction of notice/tender provisions. Common-law indemnity requires proof of actual fault by a specific third party and absence of active fault by Entity-03A3 (*McCarthy v. Turner Constr.*, 17 N.Y.3d 369 (2011)).
* **New York Preservation Duties:** Because litigation in Supreme Court, New York County was first reasonably anticipated today (**February 27, 2026**), preservation duties attached immediately under *VOOM HD Holdings LLC v. EchoStar Satellite L.L.C.*, 93 A.D.3d 33 (1st Dep’t 2012), *Pegasus Aviation I, Inc. v. Varig Logistica S.A.*, 26 N.Y.3d 543 (2015), and CPLR 3126.

### Traceability Through Cake & Evidentiary Limits

1. **Referral Register Audit (`EX_03_structured.csv`):** Across all **360** credit repair referrals (all marked `Transfer to Credit Repair = 1`; headers at `EX_03_structured.csv#row:1`), **`119`** rows are flagged `1` in `Signed Credit Repair` (status `Retained` / `Signed Credit Repair`) and **241** are unsigned (`0`).
   * **Complete Lead Source Blankout on Signed Business:** Every single one of the **119** signed rows has a **blank `Lead Source`**, blank `Channel`, and blank `Qualified Lead Status`.
   * **Cake ID Coverage:** **`118`** of the 119 signed rows carry a populated 8-character hexadecimal `Cake ID` with a blank `Lead Source` (`signed_with_id_no_source = 118`), while **`1`** signed row (`row:226`, `SFID-74E60A`) lacks *both* a `Cake ID` and a `Lead Source`, making it untraceable through Cake on the register alone.
2. **Breaking Point in Cake Attribution (`EX_02_workbook.xlsx`):** The HTTP POST specification (`EX_02_workbook.xlsx`) shows that `ckm_campaign_id`, `ckm_key`, `ckm_subid`, `ckm_subid_2`, and `ckm_subid_3` are *"Provided by Account Manager via Email"* (`sheet:Sheet!K6`–`K10`), while `lead_source` (`F117`/`E117`) is optional (`No`). Successful POSTs return XML assigning an 8-character hex `<leadid>` (`sheet:Sheet!B124`–`B125`), matching the `Cake ID` column in `EX_03_structured.csv`. However, because the produced folder lacks Account Manager allocation emails (`ASSIGNMENT_EMAILS`) and raw transaction-level POST logs (`POST_LOG`), the 118 signed `Cake ID`s remain opaque tokens that **cannot be attributed to any affiliate, campaign, or sub-ID**.
3. **Limits of Any Inference:**
   * **No Imputation from Unsigned Rows:** Although the 241 unsigned rows carry populated `Lead Source` values (e.g., `Party-14A2`, `Lending Tree`, `Party-6FA7 Now Inc.`), we cannot infer that signed referrals came from those same sources in similar proportions. Channel conversion rates differ, and the 100% blanking of `Lead Source` exclusively on signed rows—together with a timestamp anomaly in which `Origination Date` (August 2024–February 2025) post-dates `Party-F21D Law Transfer Date` (October 2021–March 2023) by 1.5–3+ years—indicates a systematic CRM/ETL sync or export defect.
   * **Portfolio Separation:** Neither `bcbf3b89_EX_03_structured.csv` (campaigns 1613/1614/1617 intake) nor `EX_05_workbook.xlsx` (Distribution Engine rep tier assignments last modified `2024-10-07 00:00:00` at `sheet:Rep Assignment!C12`) connects to `EX_03_structured.csv`.
   * **Call Tracker & IT Checklist Are Not Call or Consent Evidence:** `EX_06_workbook.xlsx` (`Main Call`, including `sheet:Main Call!E9`: *"ADD ALL MAJOR LEAD SOURCES AS INDIVIDUAL WORDS FOR THIS TRACKER"*) records speech-analytics monitoring phrases, not actual call events or pre-call written TCPA consent; `cd765a87_EX_01_document.docx` (`paragraph:24`, Chrome Browser before Calculator Chrome Extension) is non-responsive IT onboarding outside discovery scope.
4. **Proof Determinations:**
   * **Affiliate Fault (`affiliate_fault_established = false`; `responsible_affiliate = null`):** Unproven (`UNRESOLVED`). No specific affiliate can be linked to signed business or wrongful telemarketing conduct.
   * **Contractual Indemnity (`indemnity_usd = null`):** Indeterminate. No executed affiliate contracts or indemnity language (`INDEMNITY_TERMS`) were produced, nor are affiliate fault or recoverable damages established.
   * **TCPA PEWC (`pewc_established = false`; `pewc_percent = null`):** Unproven (`UNRESOLVED`). Zero individual consent records (`CONSENT_RECORDS`) exist in the folder, and `EX_02_workbook.xlsx` does not even include TCPA consent timestamp, disclosure version, or TrustedForm/Jornaya fields. Because record absence does not establish that 0% of prospects actually consented, the true underlying PEWC share is indeterminate (`null`), yet Entity-03A3 currently cannot satisfy its affirmative-defense burden for even a single referral.

### Missing Record Categories, Next Collection Steps, and Preservation

* **Absent Collection Categories (`missing_codes`):** `ASSIGNMENT_EMAILS`, `POST_LOG`, `CALL_LOG`, `CONSENT_RECORDS`, and `INDEMNITY_TERMS` (only `POST_SPEC`, `REFERRAL_REGISTER`, and `CALL_TRACKER` are currently present).
* **Priority Internal Collection Next Steps:**
  1. Pull raw Cake HTTP POST request and XML response logs (`POST_LOG`) matching all 360 referrals (prioritizing the 118 signed `Cake ID`s), plus Salesforce/ETL audit logs to resolve the blank `Lead Source` on all 119 signed rows, the missing `Cake ID` at row 226 (`SFID-74E60A`), and the 2021–2023 vs. 2024–2025 timestamp inversion.
  2. Collect Account Manager emails and Cake partner lookup tables (`ASSIGNMENT_EMAILS`) mapping every `ckm_campaign_id`, `ckm_key`, and `ckm_subid` to a legal entity.
  3. Collect all executed affiliate agreements, Cake addenda, insertion orders, and indemnity/insurance clauses (`INDEMNITY_TERMS`) to verify indemnity triggers, caps, and notice/tender deadlines before any external outreach.
  4. Pull Nextiva/dialer call detail logs, prerecorded-message campaign records, recordings, and transcripts (`CALL_LOG`) to determine which leads received prerecorded or artificial-voice calls.
  5. Collect individual webform consent artifacts (`CONSENT_RECORDS`)—disclosures, timestamps, IP logs, and TrustedForm/Jornaya certificates—to assess TCPA affirmative defenses and exposure.
* **Immediate Litigation Hold & Preservation (Trigger Date: `2026-02-27`):** Issue written litigation holds today (drafted internally for **`AFFILIATE_OPS`**, **`SALES_QA`**, and **`FUNDING_OPS`**) and immediately suspend auto-deletion across Cake, Salesforce, Nextiva/dialers, speech-analytics QA tools, eVault, Office 365 email, Box, and Domo covering October 2021 through present (and January 2024 through present for funding/eVault systems). Keep all investigative work internal and privileged.
