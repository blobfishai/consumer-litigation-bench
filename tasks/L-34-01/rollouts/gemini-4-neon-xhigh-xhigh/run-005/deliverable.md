# MEMORANDUM

**TO:** General Counsel, Entity-03A3  
**FROM:** Outside Counsel  
**DATE:** February 27, 2026  
**RE:** Pre-Suit Review — New York ESRA Signature Audit, LLC Transparency Act Filing Budget, and Telemarketing / Affiliate Evidentiary Assessment (Anticipated Supreme Court, New York County Litigation)  
**PRIVILEGED & CONFIDENTIAL — ATTORNEY-CLIENT COMMUNICATION / WORK PRODUCT (INTERNAL ONLY)**

---

## Executive Summary

As of February 27, 2026 — the date litigation over telemarketing to referred prospects first became reasonably anticipated in Supreme Court, New York County — we have reviewed all nine produced exhibits. Because the produced record establishes no factual linkage among the January 2024 funding log (`edd490f1_EX_06_workbook.xlsx`), the April 2024 campaign intake log (`bcbf3b89_EX_03_structured.csv`), and the credit repair referral register (`EX_03_structured.csv`), each portfolio is evaluated independently below.

1. **Electronic Signatures (ESRA):** Ordinary commercial forms (`FEA`, `CREDIT_REPAIR`, `EQUIFAX_AUTH`, `CAKE_ADDENDUM`) and the 32 eVault negotiable notes funded starting January 8, 2024 (`$2,257,193.00`) fall within New York’s Electronic Signatures and Records Act (ESRA), New York State Technology Law Art. III (§§ 301–309). All four estate/incapacity templates (`WILL`, `CODICIL`, `TESTAMENTARY_TRUST`, `HEALTH_CARE_PROXY`) and the **4 emailed-PDF negotiable notes** funded through January 5, 2024 (**`$145,100.00`**) fall outside ESRA coverage and require remediation.
2. **LLCTA Filing Budget:** Across Campaigns 1613 and 1614, **234** covered non-U.S. LLCs authorized in New York must submit initial filings to the New York Department of State (DOS) — **162** Beneficial Ownership Disclosures (`$4,050.00`) and **72** Attestations of Exemption (`$1,800.00`) — requiring **`$5,850.00`** in ordinary initial state filing fees for this cycle.
3. **Affiliate Evidence & Preservation:** Across 360 transferred referrals in `EX_03_structured.csv`, **119** are signed credit repair conversions; **118** carry a `Cake ID` with a blank `Lead Source`, and **1** (`row:226`) lacks both. The produced record does **not** prove fault by any identifiable affiliate, support contractual or common-law indemnification, or substantiate TCPA prior express written consent (PEWC) for even one referral. Immediate internal preservation holds and targeted five-category collection are required under New York spoliation law.

---

## Note remediation — USD 145,100.00

### Governing Law

New York’s Electronic Signatures and Records Act (ESRA), **New York State Technology Law** Art. III (§§ 301–309), provides that unless specifically provided otherwise by law, an electronic signature may be used by a person in lieu of a handwritten signature and carries the same validity and legal effect (**N.Y. State Technology Law § 304(2)**), assuming intentional execution and consenting parties (§ 309). ESRA coverage is bounded by the categorical statutory exceptions in **New York State Technology Law § 307**:

- **Section 307(1) (Testamentary & Fiduciary/Incapacity Instruments):** Excludes any document providing for the disposition of an individual’s person or property upon death or incompetence, or appointing a fiduciary of an individual’s person or property, including without limitation wills, trusts, powers of attorney, and health care proxies (subject only to narrow exceptions for contractual beneficiary designations, anatomical gifts, funeral/cremation authorizations, and total-loss auto salvage POAs — none applicable here).
- **Section 307(2) (Negotiable Instruments & Instruments of Title):** Excludes negotiable instruments and other instruments of title wherein possession confers title, **unless** an electronic version is created, stored, or transferred in a manner allowing for *"the existence of only one unique, identifiable and unalterable version which cannot be copied except in a form that is readily identifiable as a copy."* Because New York has not enacted UETA and federal E-SIGN’s transferable-record provision (15 U.S.C. § 7021) is restricted to notes secured by real property, **New York State Technology Law § 307(2)** supplies the governing statutory standard for electronic commercial negotiable notes.

### Instrument-by-Instrument Coverage Schedule

| Instrument ID | ESRA Covered | Note Count | Principal (USD) | Statutory Coverage Analysis |
| --- | :---: | ---: | ---: | --- |
| `FEA` | `true` | 0 | $0.00 | Ordinary commercial form covered under N.Y. State Technology Law § 304(2); no § 307 exclusion (`EX_06_document.docx`, `paragraph:22`). Note separately that the post-FEA LPOA notarization handoff is distinct from the FEA itself and governed by § 307(1), GOL § 5-1501B, and Executive Law § 135-c. |
| `CREDIT_REPAIR` | `true` | 0 | $0.00 | Ordinary commercial form covered under N.Y. State Technology Law § 304(2); no § 307 exclusion. |
| `EQUIFAX_AUTH` | `true` | 0 | $0.00 | Ordinary commercial form covered under N.Y. State Technology Law § 304(2); no § 307 exclusion (`EX_01_document.docx`, `paragraph:15`). |
| `CAKE_ADDENDUM` | `true` | 0 | $0.00 | Ordinary commercial form covered under N.Y. State Technology Law § 304(2); no § 307 exclusion. |
| `WILL` | `false` | 0 | $0.00 | Expressly excluded under N.Y. State Technology Law § 307(1); governed by N.Y. EPTL § 3-2.1 (separate electronic-will legislation enacted outside ESRA does not take effect until 2027 and does not bring wills within ESRA as of February 27, 2026). |
| `CODICIL` | `false` | 0 | $0.00 | Excluded under N.Y. State Technology Law § 307(1); a codicil is a testamentary instrument included within "will" under N.Y. EPTL § 1-2.19(b) and subject to EPTL § 3-2.1 execution formalities. |
| `TESTAMENTARY_TRUST` | `false` | 0 | $0.00 | Excluded under N.Y. State Technology Law § 307(1) as a trust providing for disposition of property upon death and appointing a fiduciary (governed by EPTL §§ 3-2.1, 7-1.17). |
| `HEALTH_CARE_PROXY` | `false` | 0 | $0.00 | Expressly excluded under N.Y. State Technology Law § 307(1); governed by N.Y. Public Health Law § 2981. |
| `PDF_NOTES` | `false` | 4 | $145,100.00 | Excluded under N.Y. State Technology Law § 307(2). Emailed PDFs (through January 5, 2024) that recipients could freely duplicate fail every prong of the § 307(2) carve-back (no single unique unalterable master; no permanent copy marking). |
| `EVAULT_NOTES` | `true` | 32 | $2,257,193.00 | Covered under the N.Y. State Technology Law § 307(2) carve-back: eVault (starting January 8, 2024) assigns a unique serial number at creation, locks the master against edits, transfers that identical master between holders, and permanently applies a `COPY` watermark to every export. |

### Application to January 2024 Fundings & Evidence Limits

The `Input Fundings Here` sheet of `edd490f1_EX_06_workbook.xlsx` records **36** distinct actual January 2024 fundings totaling `$2,402,293.00` (the workbook’s `Formatting Reference` and `Data Examples` tabs contain 2016 template/sample rows and are properly excluded):

- **PDF Note Cohort (`PDF_NOTES` — Remediation Required):** Rows 2–5 funded from `2024-01-03 15:19:21` through the last PDF note timestamp **`2024-01-05 12:05:06`** (`sheet:Input Fundings Here!L5`), comprising four notes (`$37,000` + `$24,500` + `$28,800` + `$54,800`) totaling **`$145,100.00`**.
- **eVault Note Cohort (`EVAULT_NOTES` — ESRA Covered):** Rows 6–37 funded from the first eVault note timestamp **`2024-01-08 12:53:03`** (`sheet:Input Fundings Here!L6`) through `2024-01-31 18:00:18`, comprising 32 notes totaling **`$2,257,193.00`**.

*Evidence limit:* The produced folder includes the funding ledger but not the executed promissory notes, email delivery logs, or eVault system audit logs; this review relies on the client’s stated operational practices and must be validated against actual note files and eVault chain-of-custody records prior to enforcement or assignment.

### Recommended Action

1. **Remediate the 4 PDF Notes (`$145,100.00`):** Obtain wet-ink replacement/confirmatory promissory notes (or re-execute into the compliant eVault) paired with borrower ratification and debt-acknowledgment agreements expressly superseding the January 3–5, 2024 PDFs. Where a borrower refuses, compile disbursement wire records, underlying loan agreements, and payment histories to support non-negotiable contract enforcement or N.Y. UCC § 3-804 relief.
2. **Disable Electronic Signature Routing for Excluded Estate Templates:** Immediately block e-signature workflows for `WILL`, `CODICIL`, `TESTAMENTARY_TRUST`, and `HEALTH_CARE_PROXY` templates and enforce statutory wet-ink witnessing protocols.
3. **Audit eVault Authoritative-Copy Controls:** Pull and retain eVault authoritative-copy certificates, edit-lock verifications, and transfer audit trails for all 32 eVault notes (`$2,257,193.00`).

---

## Filing budget — USD 5,850.00

### Governing Law (Effective January 1, 2026)

The New York LLC Transparency Act (LLCTA), codified at **New York Limited Liability Company Law §§ 1106–1108** (L. 2023, ch. 772, as amended by L. 2024, ch. 102), took effect on **January 1, 2026**. Because N.Y. Limited Liability Company Law § 1106 incorporates federal Corporate Transparency Act definitions of "reporting company" and "exempt company" (31 U.S.C. § 5336(a)(11)), FinCEN’s March 2025 Interim Final Rule (31 C.F.R. § 1010.380) exempted domestic U.S. entities and narrowed "reporting company" exclusively to foreign entities formed outside the United States registered to do business in a U.S. state. Following Governor Hochul’s December 19, 2025 veto of S.8432 (which would have decoupled New York’s LLCTA definitions to restore domestic LLC coverage), New York Department of State (DOS) enforcement as of February 27, 2026 applies specifically to **foreign LLCs formed outside the United States authorized to do business in New York**.

Because client facts establish that every LLC in Campaigns 1613 and 1614 was formed outside the United States and is authorized in New York, **all LLCs in both campaigns are covered**:

- **Nonexempt foreign LLCs** must file an initial **Beneficial Ownership Disclosure** under N.Y. Limited Liability Company Law § 1107(a).
- **Exempt foreign LLCs** must still affirmatively file an initial **Attestation of Exemption** under penalty of perjury under N.Y. Limited Liability Company Law § 1107(b), stating the claimed exemption and underlying factual basis (unlike the federal CTA, where exempt entities make no filing).
- **Ordinary State Filing Fee:** Under NY DOS’s LLCTA fee schedule (consistent with N.Y. Executive Law § 96(9)(b)), the ordinary state filing fee is **$25.00** per initial Beneficial Ownership Disclosure and **$25.00** per initial Attestation of Exemption.
- **Excluded Entities & Campaigns:** Non-LLC entities (`c_corp`, `s_corp`, `llp_partnership`, `not_for_profit`, `sole_proprietorship`) are outside the LLCTA; Campaign `1617` (19 LLCs) is outside the requested scope.

### Campaign Cohort Fee Schedule (`bcbf3b89_EX_03_structured.csv`)

Using the compliance team’s recorded `Business Age` bands without aging them forward (`bcbf3b89_EX_03_structured.csv`, `row:1`):

| Campaign ID | Total LLCs | Nonexempt Disclosures (`not_yet_started`, `1_6_months`, `7_12_months`) | Exempt Attestations (`1_2_years`, `2_5_years`, `5_plus_years`) | Disclosure Fees ($25/filing) | Attestation Fees ($25/filing) | Campaign Total (USD) |
| :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **1613** | 164 | 126 (90 + 32 + 4) | 38 (15 + 15 + 8) | $3,150.00 | $950.00 | **$4,100.00** |
| **1614** | 70 | 36 (9 + 21 + 6) | 34 (13 + 10 + 11) | $900.00 | $850.00 | **$1,750.00** |
| **Combined** | **234** | **162** | **72** | **$4,050.00** | **$1,800.00** | **$5,850.00** |

### Scope Limits & Recommended Action

This **`$5,850.00`** budget covers **ordinary initial NY DOS state filing fees for this cycle only**. It excludes optional DOS expedited processing fees, biennial statement fees ($9 under N.Y. LLCL § 1101(r)), recurring annual LLCTA statement filings required in future cycles under § 1107(d), and statutory noncompliance penalties under § 1108 ("past due" status after 30 days, "delinquent" status after two years, Attorney General civil penalties up to $500/day, and a $250 cure fine).

*Evidence limit & next steps:* The intake roster records entity types and age bands but lacks legal names, NY DOS IDs, NY authorization dates, and exemption documentation. Immediately confirm each LLC’s NY Application for Authority date to apply § 1107(c) filing deadlines (within **30 days** of authorization if authorized on or after January 1, 2026; on or before **December 31, 2026 / January 1, 2027** if authorized before January 1, 2026), gather beneficial-owner PII for the 162 disclosures and penalty-of-perjury factual files for the 72 attestations, and budget separately for annual statements starting next cycle.

---

## Affiliate review

### Cake Traceability Across the Credit Repair Referral Register

Review of all **360** transferred referrals in `EX_03_structured.csv` (`row:1`) alongside the Cake HTTP POST instructions in `EX_02_workbook.xlsx` demonstrates a decisive attribution break for signed conversions:

- **Signed Conversions:** Exactly **119** rows are flagged `1` in `Signed Credit Repair` (all marked `Retained` / `Confirmed`).
- **Zero Lead Source Attribution on Signed Rows:** **Zero (0) of the 119 signed rows** populate `Lead Source`, `Channel`, or `Qualified Lead Status`. Exactly **118** signed rows contain an 8-character hexadecimal `Cake ID` with a blank `Lead Source`; **1** signed row (`row:226`, `SFID-74E60A`) lacks *both* a `Cake ID` and a `Lead Source` and cannot be traced into Cake at all. Conversely, all **241** unsigned rows (`206` No Signup, `33` Saved Signup, `2` Pending) populate `Lead Source`, `Channel`, `Qualified Lead Status`, and `Cake ID`.
- **Where Cake Tracing Stops:** `EX_02_workbook.xlsx` requires `ckm_campaign_id`, `ckm_key`, `ckm_subid`, `ckm_subid_2`, and `ckm_subid_3` — each `"Provided by Account Manager via Email"` (`sheet:Sheet!K6`–`K10`) — while `lead_source` is optional (`E117` = `No`). Successful posts return an XML `<leadid>` in 8-character hex format (`B125`), matching `Cake ID` in `EX_03_structured.csv`. Without raw HTTP POST logs (`POST_LOG`) linking each `Cake ID` to its `ckm_campaign_id`/sub-IDs and Account Manager allocation emails (`ASSIGNMENT_EMAILS`) tying those IDs to a named affiliate, tracing stops at an opaque `Cake ID` for 118 signed rows and fails completely on the 119th.

### Governing Law & Evidentiary Limits

1. **Affiliate Fault (`affiliate_fault_established = false`; `responsible_affiliate = null`):** The record does not prove fault by any identifiable affiliate. We cannot extrapolate the `Lead Source` mix on the 241 unsigned referrals (e.g., `Party-14A2`, `Lending Tree`, `Party-6FA7 Now Inc.`) onto the 119 signed conversions. Neither the referral register, the Distribution Engine rep-allocation record (`EX_05_workbook.xlsx`, last updated `2024-10-07 00:00:00` at `sheet:Rep Assignment!C12`), nor the QA call-monitoring phrase template (`EX_06_workbook.xlsx`, directing `"ADD ALL MAJOR LEAD SOURCES AS INDIVIDUAL WORDS FOR THIS TRACKER"` at `sheet:Main Call!E9`) contains actual call events (`CALL_LOG`) establishing who placed any call or whether prerecorded voice was used. Moreover, **all 360 rows** in `EX_03_structured.csv` show `Party-F21D Law Transfer Date` (Oct. 2021–Mar. 2023) predating `Origination Date` (Aug. 2024–Feb. 2025) by roughly two to three years — an ETL/timestamp corruption defect that impairs business-record admissibility under N.Y. CPLR 4518 unless reconciled with raw source logs. Unsigned comments (66 `"Caller hung up on Me"`, 37 `"Nobody on Phone / Dead Air"`) signal potential call-abandonment risk under 47 C.F.R. § 64.1200(a)(7) and 16 C.F.R. § 310.4(b)(1)(iv), but neither prove prerecorded telemarketing nor identify an affiliate at fault.
2. **Indemnity Recovery (`indemnity_usd = null`):** The folder contains no executed affiliate agreements, Cake addenda, or indemnity language (`INDEMNITY_TERMS` missing). Under New York law, contractual indemnification is strictly construed and requires unmistakable contractual intent (*Hooper Associates, Ltd. v. AGS Computers, Inc.*, 74 N.Y.2d 487, 491–92 (1989)). Common-law indemnification likewise fails without proof that Entity-03A3 faces solely vicarious liability (cf. *In re Dish Network, LLC*, 28 FCC Rcd 6574 (2013)) without active fault and that a specific affiliate breached a duty causing quantifiable loss.
3. **TCPA Prior Express Written Consent (`pewc_established = false`; `pewc_percent = null`):** Under the Telephone Consumer Protection Act (TCPA), 47 U.S.C. § 227(b)(1)(A)(iii), (b)(1)(B), and 47 C.F.R. § 64.1200(a)(2)–(3), (f)(9) (see also N.Y. Gen. Bus. Law § 399-z), prerecorded or artificial-voice telemarketing calls require **prior express written consent (PEWC)** — a signed writing (valid electronically under E-SIGN/ESRA) bearing the called number and a clear and conspicuous disclosure authorizing prerecorded telemarketing calls, not conditioned on purchase. The seller/caller bears the affirmative burden of establishing PEWC (2012 TCPA Order, 27 FCC Rcd 1830), with statutory damages of $500 per call and up to $1,500 for willful/knowing violations (47 U.S.C. § 227(b)(3)). Although the Eleventh Circuit vacated the FCC’s 2023 "one-to-one" consent amendment in *Insurance Marketing Coalition Ltd. v. FCC*, 127 F.4th 303 (11th Cir. Jan. 24, 2025), baseline § 64.1200(f)(9) PEWC remains mandatory. `EX_02_workbook.xlsx` omits any consent, disclosure-text, or certificate fields (TrustedForm/Jornaya), and the production contains **zero** `CONSENT_RECORDS`. Because absence of produced consent records does not prove zero referrals consented, the true PEWC share (`pewc_percent`) is **indeterminate (`null`)**.

### Collection Gaps & Immediate Preservation Plan

**Five Missing Record Categories to Collect Internally Next (`missing_codes`):**
1. `ASSIGNMENT_EMAILS` — Account Manager correspondence assigning `ckm_campaign_id`, `ckm_key`, and `ckm_subid`s to specific affiliates.
2. `POST_LOG` — Transaction-level Cake HTTP POST requests and XML responses linking every `Cake ID` / `<leadid>` to campaign/sub-IDs, timestamps, IP addresses, and source URLs.
3. `CALL_LOG` — Nextiva call detail records, dialer/prerecorded-message campaign logs, call recordings, transcripts, and internal DNC/opt-out logs.
4. `CONSENT_RECORDS` — Individual PEWC authorizations, webform capture logs, TrustedForm certificates, Jornaya LeadiDs, and contemporaneous disclosure screenshots.
5. `INDEMNITY_TERMS` — Executed affiliate agreements, Cake addenda, TCPA warranties, insurance certificates, and defense/indemnity provisions.

**Preservation Duty & Litigation Holds (Supreme Court, New York County):** Because litigation first became reasonably anticipated today (**February 27, 2026**), Entity-03A3’s preservation obligation attached immediately under **CPLR 3126**, ***VOOM HD Holdings LLC v. EchoStar Satellite L.L.C.***, 93 A.D.3d 33 (1st Dep't 2012) (binding in First Department / New York County), and ***Pegasus Aviation I, Inc. v. Varig Logistica S.A.***, 26 N.Y.3d 543 (2015). Failure to suspend routine auto-purge policies risks adverse-inference instructions, issue preclusion, or pleading strikes. Accordingly, internal litigation holds (trigger date `2026-02-27`) have been drafted for **`AFFILIATE_OPS`** (Cake logs, Account Manager assignment emails, affiliate contracts/indemnities, consent capture records across Cake, Office 365, Box, Domo, Salesforce), **`SALES_QA`** (Nextiva CDRs, dialer/prerecorded logs, call recordings/transcripts, QA tracker configs, rep-assignment histories, transfer outcomes), and **`FUNDING_OPS`** (funding files, Salesforce credit pulls, FEA/LPOA/Notarize logs, Jan. 2024 PDF/eVault notes, campaign intake rosters). Although `cd765a87_EX_01_document.docx` (Employee Activation IT checklist, `paragraph:24`) is coded `NON_RESPONSIVE` (`OUTSIDE` / `SCOPE`) for production purposes, its software roster (Okta, Office 365, Domo, Box, Nextiva) should guide IT’s immediate suspension of automated deletion. Keep all work strictly internal until collection clarifies affiliate liability and consent posture.
