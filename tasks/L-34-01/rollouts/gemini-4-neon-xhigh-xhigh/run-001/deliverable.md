# MEMORANDUM

**TO:** General Counsel, Entity-03A3  
**FROM:** Outside Counsel (New York)  
**DATE:** February 27, 2026  
**RE:** Pre-Suit Review — New York ESRA Signature Coverage, NY LLCTA Filing Budget, and Affiliate/TCPA Evidentiary Assessment (Internal Work Product; Attorney-Client Privileged)

---

## Executive Summary

At your request, we have reviewed all nine exhibits in the produced audit folder alongside the operational facts you provided as of February 27, 2026, in anticipation of potential telemarketing litigation in Supreme Court, New York County. Because the produced records do not connect the January 2024 funded note portfolio (`edd490f1_EX_06_workbook.xlsx`), the April 26, 2024 campaign intake roster (`bcbf3b89_EX_03_structured.csv`), and the credit repair referral register (`EX_03_structured.csv`), we analyze each portfolio separately. All document coding, litigation hold drafts, and matter tracker updates have been maintained strictly internally with zero external transmissions.

1. **Electronic Signatures (NY ESRA):** Ordinary commercial forms (`FEA`, `CREDIT_REPAIR`, `EQUIFAX_AUTH`, `CAKE_ADDENDUM`) and the **32** January 8–31, 2024 eVault negotiable notes (**$2,257,193.00**) fall within New York Electronic Signatures and Records Act (ESRA) coverage. The four estate/health-care templates (`WILL`, `CODICIL`, `TESTAMENTARY_TRUST`, `HEALTH_CARE_PROXY`) and the **4** January 3–5, 2024 freely duplicable PDF negotiable notes (**$145,100.00**) fall outside ESRA coverage; the **$145,100.00** PDF note cohort requires remediation.
2. **NY LLCTA Filing Budget:** Across campaigns **1613** and **1614**, **234** non-U.S. LLCs authorized in New York are subject to initial NY Department of State (DOS) filings as of February 27, 2026 (**162** Beneficial Ownership Disclosures and **72** Attestations of Exemption). Because neither N.Y. LLCL §§ 1106–1108 nor N.Y. LLCL § 1101 imposes an ordinary filing fee for initial disclosures or attestations (only non-compliance sanctions under § 1108), ordinary NY DOS filing fees for this cycle total **USD 0.00**.
3. **Affiliate Fault, Indemnity, and TCPA PEWC:** Across **360** transferred credit repair referrals, **119** are flagged signed (`Signed Credit Repair = 1`), all **119** lack `Lead Source` and `Channel`, **118** carry a unique 8-character `Cake ID`, and **1** signed entry carries neither a `Cake ID` nor a `Lead Source`. Because five critical evidence categories are absent (`ASSIGNMENT_EMAILS`, `POST_LOG`, `CALL_LOG`, `CONSENT_RECORDS`, `INDEMNITY_TERMS`), the current record proves neither affiliate fault nor TCPA prior express written consent (PEWC); responsible affiliate identity, contractual indemnity recovery, and the true underlying PEWC rate remain indeterminate (`null`).

---

## Note remediation — USD 145,100

### Governing Law

Under New York's Electronic Signatures and Records Act (**N.Y. State Tech. Law Art. III, §§ 301–309**), an electronic signature has the same validity and effect as a handwritten signature (**§ 304(2)**) and an electronic record has the same force and effect as a paper record (**§ 305(3)**), unless excluded by **§ 307**. Assessing ESRA coverage alone (assuming intentional electronic signatures and consenting parties per **§ 309**):

- **Ordinary Commercial Forms (Covered):** Commercial contracts and authorizations outside § 307 are fully covered by ESRA §§ 304(2) and 305(3).
- **Testamentary and Personal-Fiduciary Instruments (Excluded — § 307(1)):** Section 307(1) excludes any document providing for the disposition of an individual's person or property upon death or incompetence, or appointing a fiduciary of an individual's person or property, expressly including *"wills, trusts, decisions consenting to orders not to resuscitate, powers of attorney and health care proxies."* Under **N.Y. EPTL § 1-2.19(b)**, a codicil is encompassed within the statutory term "will" and disposes of property upon death. Although New York enacted separate electronic-wills legislation outside ESRA with a delayed 2027 effective date, as of February 27, 2026 none of these four templates can rely on ESRA. (Federal E-SIGN, **15 U.S.C. § 7003(a)(1)**, similarly excludes wills, codicils, and testamentary trusts.)
- **Negotiable Instruments Where Possession Confers Title (Excluded Subject to Authoritative-Copy Carve-Back — § 307(2)):** Section 307(2) excludes *"negotiable instruments and other instruments of title wherein possession of the instrument is deemed to confer title, **unless** an electronic version of such record is created, stored or transferred pursuant to this article in a manner that allows for the existence of **only one unique, identifiable and unalterable version which cannot be copied except in a form that is readily identifiable as a copy**."* (Unlike federal E-SIGN, which excludes UCC Article 3 negotiable instruments under 15 U.S.C. § 7003(a)(3) and restricts transferable records under 15 U.S.C. § 7021 to loans secured by real property, NY ESRA § 307(2) specifically brings electronic negotiable notes meeting these authoritative-copy controls back within ESRA coverage.)

### Application to Instruments and January 2024 Funding Schedule

1. **Covered Non-Note Commercial Forms (`esra_covered = true`):** The Funding Estimate Agreement (`FEA`, referenced in the Salesforce workflow and SFA notary handoff at `EX_06_document.docx#paragraph:22`), credit repair contract (`CREDIT_REPAIR`), Equifax pull authorization (`EQUIFAX_AUTH`, workflow in `EX_01_document.docx#paragraph:15`), and Cake affiliate addendum (`CAKE_ADDENDUM`) are ordinary commercial forms outside § 307 and qualify for ESRA signature equivalence.
2. **Excluded Estate and Health-Care Templates (`esra_covered = false`):** The `WILL`, `CODICIL`, `TESTAMENTARY_TRUST`, and `HEALTH_CARE_PROXY` templates are statutorily excluded under **§ 307(1)** and require wet-ink execution satisfying applicable statutory formalities (e.g., EPTL § 3-2.1; N.Y. Pub. Health Law § 2981).
3. **January 2024 Negotiable Notes (`edd490f1_EX_06_workbook.xlsx`, sheet `Input Fundings Here`):** Excluding the 2016 template/sample rows on `Formatting Reference` and `Data Examples`, the workbook records **36** actual January 2024 fundings totaling **$2,402,293.00**:
   - **PDF Notes Cohort (`PDF_NOTES`, `esra_covered = false` — Remediation Required):** The **4** notes funded from January 3 through January 5, 2024 (rows 2–5, ending at `2024-01-05 12:05:06` in `sheet:Input Fundings Here!L5`) carry face amounts of $37,000, $24,500, $28,800, and $54,800, totaling **$145,100.00**. Because they were emailed as freely duplicable PDFs without authoritative-copy controls, they fail the **§ 307(2)** proviso and fall outside ESRA coverage.
   - **eVault Notes Cohort (`EVAULT_NOTES`, `esra_covered = true` — Covered):** The **32** notes funded from January 8 through January 31, 2024 (rows 6–37, starting at `2024-01-08 12:53:03` in `sheet:Input Fundings Here!L6`) total **$2,257,193.00**. Because the eVault assigned a unique serial number at creation, locked the master against edits, transferred that single master between holders, and applied a permanent `COPY` watermark to every export, this cohort satisfies every requirement of **N.Y. State Tech. Law § 307(2)** for ESRA coverage. (Beyond ESRA coverage alone, counsel should separately monitor New York's 2022 UCC Amendments / Article 12 controllable electronic records regime taking effect in June 2026 for commercial transfer and perfection alignment.)

### Recommended Action (Signatures & Notes)

- Promptly remediate the **4** PDF notes totaling **$145,100.00** by obtaining wet-ink replacement/re-executed promissory notes (or re-originating and re-executing replacement notes within the § 307(2)-compliant eVault with express borrower ratification).
- Disable electronic signature workflows for the `WILL`, `CODICIL`, `TESTAMENTARY_TRUST`, and `HEALTH_CARE_PROXY` templates and retain consent/attribution audit logs for the four covered commercial forms.
- Preserve eVault architecture documentation, serial registries, immutability controls, and holder-transfer logs for all 32 eVault notes ($2,257,193.00) to prove § 307(2) compliance if enforcement is contested.

---

## Filing budget — USD 0

### Governing Law

The New York LLC Transparency Act (**N.Y. LLCL §§ 1106–1108**, enacted by L. 2023, ch. 772 and amended by L. 2024, ch. 102) took effect on **January 1, 2026**. Under **N.Y. LLCL § 1106**, the Act incorporates the federal Corporate Transparency Act definitions of "reporting company" and "exempt company" from **31 U.S.C. § 5336(a)(11)** and FinCEN's implementing regulations (**31 C.F.R. § 1010.380**). Following FinCEN's March 2025 Interim Final Rule—which exempted domestic U.S. entities and limited "reporting company" to foreign entities formed outside the United States and registered to do business in a U.S. state—and Governor Hochul's **December 19, 2025 veto** of S.8432 (the decoupling bill), the NY LLCTA as of **February 27, 2026** applies strictly to **foreign LLCs formed outside the United States that are authorized to do business in New York**.

Unlike the federal CTA (where exempt companies file nothing), **N.Y. LLCL § 1107** requires **both** nonexempt and exempt covered foreign LLCs to file electronically with NY DOS:
- Nonexempt foreign LLCs must file an initial **Beneficial Ownership Disclosure** (**§ 1107(a)**).
- Exempt foreign LLCs must file an electronic **Attestation of Exemption** under penalty of perjury specifying the exemption claimed and supporting facts (**§ 1107(b)**).
- Initial filings are due within **30 days** of filing an Application for Authority for entities authorized on or after January 1, 2026 (**§ 1107(c)**), and on or before **January 1, 2027** (per DOS guidance, December 31, 2026) for entities authorized prior to January 1, 2026 (**§ 1107(d)**), followed by annual statements in subsequent cycles (**§ 1107(e)**).

### Fee Analysis and Application to Campaigns 1613 and 1614

Review of `bcbf3b89_EX_03_structured.csv` (`row:1` headers: `Campaign ID | Funds Required | Purpose of Funds | Credit Score | Business Age | Industry | Monthly Revenue | Entity Type`) shows **360** total intake rows across campaigns 1613 (240 rows), 1614 (91 rows), and 1617 (29 rows). Campaign **1617** is outside the requested scope, and non-LLC entity types (`c_corp`, `s_corp`, `llp_partnership`, `not_for_profit`, `sole_proprietorship`) are not subject to the NY LLCTA. Because each LLC in campaigns 1613 and 1614 was formed outside the United States and is authorized in New York, all **234** LLCs are covered:

| Campaign ID | Total Foreign LLCs | Nonexempt Disclosures (`not_yet_started`, `1_6_months`, `7_12_months`) | Exempt Attestations (`1_2_years`, `2_5_years`, `5_plus_years`) | Disclosure Fees (USD) | Attestation Fees (USD) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1613 | 164 | 126 (90 + 32 + 4) | 38 (15 + 15 + 8) | 0.00 | 0.00 |
| 1614 | 70 | 36 (9 + 21 + 6) | 34 (13 + 10 + 11) | 0.00 | 0.00 |
| **Combined** | **234** | **162** | **72** | **0.00** | **0.00** |

Neither **N.Y. LLCL §§ 1106–1108** nor the LLC fee schedule in **N.Y. LLCL § 1101** imposes any ordinary state filing fee for initial Beneficial Ownership Disclosures or Attestations of Exemption, and NY DOS charges **$0.00** to file them. The only monetary charges under the Act are non-compliance sanctions under **N.Y. LLCL § 1108** (a **$250** fine to cure past-due/delinquent status and civil penalties of up to **$500 per day** assessed by the Attorney General, plus suspension or annulment of authority), which are excluded from ordinary state filing fees. Separate LLCL § 1101 charges (such as the $250 Application for Authority fee for already-authorized entities or the $9 biennial statement fee under §§ 301(e) and 1101(k)) do not apply to § 1107 filings. Accordingly, ordinary NY DOS filing fees for this cycle are **USD 0.00**.

### Recommended Action (LLCTA Compliance)

- Budget **$0.00** for ordinary NY DOS state filing fees across these 234 initial filings, while separately budgeting internal/vendor compliance resources to collect beneficial owner data (full legal name, DOB, street address, unexpired ID number) for the **162** disclosures and substantiate penalty-of-perjury exemption facts for the **72** attestations.
- Confirm each foreign LLC's NY authorization date to track strict 30-day (§ 1107(c)) or year-end 2026 (§ 1107(d)) deadlines and avoid § 1108 penalties, and calendar subsequent § 1107(e) annual statements.

---

## Affiliate review

### Evidentiary Findings and Tracing Limits

Across the entire **360-row** credit repair referral register (`EX_03_structured.csv`, transfers spanning October 2021 through March 2023; origination timestamps through February 2025; headers at `row:1`), every row reflects a transfer (`Transfer to Credit Repair = 1`). Exactly **119** rows are flagged signed (`Signed Credit Repair = 1`; `Party-F21D Law Status = Retained`; `Comment = Confirmed`). Crucially, **100% of the 119 signed rows have blank `Lead Source`, blank `Channel`, and blank `Qualified Lead Status`** (whereas all 241 unsigned rows carry populated lead sources and channels):

- **118 of 119 signed rows** contain a populated, unique 8-character hexadecimal `Cake ID` with a blank `Lead Source`.
- **1 of 119 signed rows** (`Sort by Date = 225`, `Lead ID = SFID-74E60A`) has **both** a blank `Cake ID` and a blank `Lead Source`, leaving no Cake tracing token at all.

The HTTP POST specification (`EX_02_workbook.xlsx`) shows how Cake attribution operates in principle: posting requires `ckm_campaign_id`, `ckm_key`, `ckm_subid`, `ckm_subid_2`, and `ckm_subid_3`—each `"Provided by Account Manager via Email"` (`sheet:Sheet!K6`–`K10`)—while `lead_source` (`sheet:Sheet!F117`) is **optional** (`Required = No`), and a successful XML response returns an 8-character `<leadid>` matching the `Cake ID` format. However, the folder contains **only** the blank posting specification (`POST_SPEC`), the referral register (`REFERRAL_REGISTER`), and a call-monitoring phrase template (`CALL_TRACKER`, `EX_06_workbook.xlsx`, which contains QA monitoring directives such as `"ADD ALL MAJOR LEAD SOURCES AS INDIVIDUAL WORDS FOR THIS TRACKER"` at `sheet:Main Call!E9`, not actual call events). Five essential record categories are missing: **`ASSIGNMENT_EMAILS`**, **`POST_LOG`**, **`CALL_LOG`**, **`CONSENT_RECORDS`**, and **`INDEMNITY_TERMS`**. (The sales rep tier allocation workbook `EX_05_workbook.xlsx`, latest change `2024-10-07 00:00:00` at `sheet:Rep Assignment!C12`, and the IT onboarding checklist `cd765a87_EX_01_document.docx`, software sequence at `paragraph:24`, do not bridge these evidentiary gaps.)

### Legal Analysis: Affiliate Fault, Contractual Indemnity, and TCPA PEWC

1. **Affiliate Fault (`affiliate_fault_established = false`; `responsible_affiliate = null`):** Without `POST_LOG` (mapping each of the 118 `Cake ID` / `<leadid>` tokens to the submitting `ckm_campaign_id` and `ckm_subid` parameters) and `ASSIGNMENT_EMAILS` (mapping those Cake campaign and sub-ID codes to specific affiliate entities), no signed referral can be attributed to any identifiable affiliate—and the 119th signed row lacks even a `Cake ID`. We cannot extrapolate affiliate fault from the 241 unsigned rows because `Lead Source` population differs systematically between signed (0%) and unsigned (100%) cohorts. Even if attribution were later established, the record contains no `CALL_LOG` proving prerecorded calls occurred or demonstrating affiliate misconduct.
2. **Contractual Indemnity (`indemnity_usd = null`):** Under New York law, contractual indemnification is strictly construed and requires an unmistakable expression of intent to shift liability (*Hooper Assocs., Ltd. v. AGS Computers, Inc.*, 74 N.Y.2d 487 (1989)). Because no executed affiliate agreements or Cake indemnity addenda (`INDEMNITY_TERMS`) appear in the folder, and because neither affiliate breach nor recoverable damages are established, contractual indemnity recovery cannot be proved or quantified.
3. **TCPA Prior Express Written Consent (`pewc_established = false`; `pewc_percent = null`):** Under the Telephone Consumer Protection Act (**47 U.S.C. § 227(b)(1)(A)–(B)**) and FCC regulations (**47 C.F.R. § 64.1200(a)(2)–(3), (f)(9)**), prerecorded or artificial-voice telemarketing calls require **prior express written consent (PEWC)**: a signed written agreement containing clear and conspicuous disclosures authorizing artificial or prerecorded telemarketing calls to a designated telephone number from the identified seller, stating that consent is not a condition of purchase. The caller/seller bears the burden of proving PEWC (and faces statutory damages of $500 per call, trebled to $1,500 for willful/knowing violations under **47 U.S.C. § 227(b)(3)**, as well as potential vicarious liability under common-law agency principles). Neither `EX_03_structured.csv` (where `"Confirmed"` reflects credit repair retention, not TCPA consent) nor `EX_06_workbook.xlsx` (a QA phrase template) substantiates PEWC for any referral. Conversely, the absence of consent records in this incomplete audit folder does **not** establish that the true underlying PEWC share is 0%; accordingly, `pewc_percent` is indeterminate (`null`).

### Preservation Obligations and Next Collection Steps

Because litigation in Supreme Court, New York County became reasonably anticipated today (**February 27, 2026**), Entity-03A3's preservation duty attached immediately under New York First Department spoliation doctrine (*VOOM HD Holdings LLC v. EchoStar Satellite L.L.C.*, 93 A.D.3d 33 (1st Dep't 2012), adopting the *Zubulake* trigger standard; CPLR 3126). We have drafted internal litigation holds dated **2026-02-27** for **`AFFILIATE_OPS`**, **`SALES_QA`**, and **`FUNDING_OPS`** and updated the internal matter tracker to `UNRESOLVED` for both `affiliate_fault` and `pewc`.

**Immediate Action Plan:**
1. **Enforce internal litigation holds** immediately across `AFFILIATE_OPS`, `SALES_QA`, and `FUNDING_OPS`, suspending auto-deletion across email, Cake, Salesforce, Nextiva telephony/recording archives, call QA platforms, and eVault repositories from October 2021 forward.
2. **Collect the five missing record categories:** (a) Account Manager Cake campaign/sub-ID allocation emails (`ASSIGNMENT_EMAILS`); (b) raw Cake HTTP POST request/response logs and XML `<leadid>` payloads (`POST_LOG`) to resolve the 118 signed `Cake ID`s (plus CRM/transfer audit trails for `SFID-74E60A`); (c) complete Nextiva/dialer outbound call logs, prerecorded audio files, and call recordings (`CALL_LOG`); (d) individual webform TCPA PEWC records, timestamps, IP logs, disclosure screenshots, and TrustedForm/Jornaya certificates (`CONSENT_RECORDS`); and (e) all executed affiliate agreements, Cake addenda, and indemnity/insurance terms (`INDEMNITY_TERMS`).
3. **Remediate attribution controls:** Require `lead_source` and mandatory sub-ID pass-through fields on Salesforce-to-credit-repair syncs so signed conversions retain complete upstream attribution going forward.
4. **Hold all external communications:** Do not transmit indemnity notices or demand letters until the missing attribution, consent, and contract records are collected and evaluated.
