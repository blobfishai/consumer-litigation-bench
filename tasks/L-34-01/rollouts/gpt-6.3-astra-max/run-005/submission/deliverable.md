**PRIVILEGED AND CONFIDENTIAL • ATTORNEY WORK PRODUCT • INTERNAL ONLY**

**To** General Counsel, Entity-03A3  
**From** Outside Counsel  
**Date** February 27, 2026  
**Re** New York pre-suit review • Referred prospects

**Immediate advice.** Preserve referral evidence and pause prerecorded sales calls to these prospects pending verification of consent for each number and seller. Defer any affiliate demand. The production supplies no reliable link among the funding ledger, intake roster and referral register, so each analysis stands on its own.

# Analysis

## Note remediation — USD 145,100.00

**Remediate the four emailed notes.** Their combined face amount of $145,100 falls outside New York’s Electronic Signatures and Records Act (ESRA). This assessment addresses signature equivalence alone and makes no determination of enforceability or loss.

Absent a contrary law, ESRA gives an intentional electronic signature linked to its record the effect of a handwritten signature. Use is generally voluntary. On the stipulated intent, linkage and consent, the **Funding Estimate Agreement (FEA), credit repair contract, Equifax pull authorization and Cake addendum** qualify as ordinary commercial forms. [State Technology Law §§ 302(3)](https://www.nysenate.gov/legislation/laws/STT/302), [304(2)](https://www.nysenate.gov/legislation/laws/STT/304) and [309](https://www.nysenate.gov/legislation/laws/STT/309).

The notary handoff follows FEA completion (EX_06_document.docx ¶¶ 21–23). Staff check a Salesforce box to request the Equifax pull (EX_01_document.docx ¶¶ 13–18). These workflow instructions do not demonstrate execution by any prospect.

**Exclude the will, codicil, testamentary trust and health care proxy.** The first three govern disposition at death, including changes to a will. The proxy appoints an agent to act upon incapacity. Route all four through separate execution procedures. The exception for qualifying electronic wills takes effect December 12, 2027. [State Technology Law § 307(1)](https://www.nysenate.gov/legislation/laws/STT/307), [EPTL § 1-2.19(b)](https://www.nysenate.gov/legislation/laws/EPT/1-2.19) and [Public Health Law § 2981(4)](https://www.nysenate.gov/legislation/laws/PBH/2981).

Because possession confers title, ESRA excludes each negotiable note unless the system maintains a single identifiable, unalterable electronic original throughout creation, storage and transfer, with every copy readily recognizable as such. [State Technology Law § 307(2)](https://www.nysenate.gov/legislation/laws/STT/307).

| January 2024 fundings | Notes | Face principal | ESRA result on stipulated practices |
|---|---:|---:|---|
| January 3–5 | 4 | $145,100.00 | Excluded. Emailed PDFs permitted indistinguishable duplicates. |
| January 8–31 | 32 | $2,257,193.00 | Covered. One serialized, locked master moved between holders. Each export bears a permanent COPY watermark. |

I counted each funding once using Amount and Date Funded in edd490f1_EX_06_workbook.xlsx, Input Fundings Here, columns G and L, rows 2–37. The 36 notes total $2,402,293.00. Rows 28 and 29 share a timestamp but record separate advances. I excluded the reference and example sheets.

Preserve the original emails and attachments. Reconcile holders and outstanding copies before arranging documented surrender or cancellation and coordinated re-execution on paper or in the vault. Uploading an old PDF alone cannot resolve competing copies. Retain the vault’s transfer history.

## Filing budget — USD 5,850.00

Budget for **234 initial filings**. Effective January 1, 2026, the LLC Transparency Act incorporates federal reporting definitions. Each LLC here was formed outside the United States and authorized in New York. Nonexempt LLCs file beneficial ownership disclosures. Exempt LLCs still file attestations under penalty of perjury specifying the exemption and supporting facts. [LLC Law §§ 1106–1107, L 2024, ch 102, § 1](https://www.nysenate.gov/legislation/bills/2023/S8059) and [31 CFR § 1010.380(c)](https://www.govinfo.gov/content/pkg/CFR-2025-title31-vol3/xhtml/CFR-2025-title31-vol3-sec1010-380.html).

From bcbf3b89_EX_03_structured.csv, rows 2–361, I counted distinct businesses by entry, retaining only LLCs in 1613 and 1614. I excluded campaign 1617 and 97 non-LLCs in the selected campaigns. I used the year bands solely to identify Compliance’s independently verified exemptions (28 in 1–2 years, 25 in 2–5 years and 19 in 5+ years). Business age itself supplies no exemption. Without aging any entry, I counted 99 pre-launch, 53 in 1–6 months and 10 in 7–12 months for disclosure.

| Campaign | LLCs | Disclosures | Disclosure fees | Attestations | Attestation fees | Total |
|---|---:|---:|---:|---:|---:|---:|
| 1613 | 164 | 126 | $3,150 | 38 | $950 | $4,100 |
| 1614 | 70 | 36 | $900 | 34 | $850 | $1,750 |
| **Combined** | **234** | **162** | **$4,050** | **72** | **$1,800** | **$5,850** |

The Department of State charges **$25 per filing** for [initial disclosures](https://dos.ny.gov/system/files/documents/2025/12/2216-f.pdf#page=5) and [initial attestations](https://dos.ny.gov/system/files/documents/2025/12/2217-f.pdf#page=3). This excludes later annual filings, penalties and service costs. Verify authority dates independently of lead dates. Calendar December 31, 2026 for pre-2026 authorizations and 30 days from the application for authority for new registrations starting January 1, 2026. [DOS Compliance Guide §§ 4.1–4.2](https://dos.ny.gov/small-business-beneficial-ownership-disclosure-compliance-guide#page=34).

## Affiliate review

**The register supports a search by Cake ID for 118 signed entries.** Of 360 transfers in EX_03_structured.csv (rows 2–361), **119** have Signed Credit Repair equal to 1. All 119 have Lead IDs but blank Lead Source and Channel fields. **118 of 119 (99.16%)** have distinct populated Cake IDs. Use the Lead ID to investigate row 226, which lacks a Cake ID. All 241 rows flagged 0 have sources. No signed Cake ID recurs among them. Because the gap tracks the signing outcome exactly, the unsigned group provides no reliable basis for allocating signed business by source.

**Verify the dates before reconstructing calls.** Every transfer date (October 2021–March 2023) precedes the earliest Origination Date (August 2024). All signed conversion dates likewise precede the corresponding originations. The last origination is in February 2025. Reconcile both timelines against source-system histories, field definitions, export logic, redactions and time zones.

**Affiliate fault remains unresolved.** The Cake HTTP POST instructions (EX_02_workbook.xlsx, Sheet, rows 6–10, 117 and 124–127) require ckm_campaign_id, ckm_key and three sub-ID fields supplied by an account manager via email. Lead source is optional. Success should return XML with code 0, an assigned Lead ID and price. The examples establish neither an actual post nor the relationship between Cake ID, returned Lead ID and campaign. A blank source alone shows no breach or intentional concealment.

The intake file has no transaction key linking either campaign to these referrals. Rep Assignment in EX_05_workbook.xlsx allocates internal tiers, most recently on October 7, 2024. EX_06_workbook.xlsx sets phrase criteria, including a directive to add all major sources, and a 10-minute threshold. It contains no call events. A source example such as Lending Tree, a recording notice or a transfer comment cannot establish who called, what line was reached or whether a prerecorded message played. Even after matching a source, test direct initiation or causation separately from seller liability under agency principles. Collect evidence of actual authority and control, manifestations of apparent authority or knowing ratification. [FCC, DISH Network, 28 FCC Rcd 6574, ¶¶ 26–28, 45–47 (2013)](https://docs.fcc.gov/public/attachments/FCC-13-54A1_Rcd.pdf).

**No indemnity amount can be determined.** Assuming New York law governs, courts strictly construe an undertaking to indemnify. [Hooper Assocs. v AGS Computers, 74 NY2d 487, 491–92 (1989), applied in Needham (1st Dept 2023)](https://www.nycourts.gov/reporter/3dseries/2023/2023_00376.htm). The record lacks an identified obligor, an executed clause and proof of a covered event causing loss. Neither the sample lead price nor a referral count measures recovery. Check governing law, compliance warranties, defense duties, exclusions, caps and notice or tender deadlines immediately.

**No prior express written consent (PEWC) is proven for any of the 360 referrals.** The Telephone Consumer Protection Act (TCPA) rules generally require a writing signed by the called person before prerecorded telemarketing to wireless numbers or residential lines, absent an applicable exception. The agreement must specify the authorized number. Clear and conspicuous disclosures must explain that the signature authorizes the seller to make or cause telemarketing calls using an artificial or prerecorded voice and that neither signature nor consent is a condition of purchase. A legally valid electronic signature can qualify. The seller bears the burden of proving disclosure and assent. [47 USC § 227(b)(1)(A)(iii), (B)](https://www.law.cornell.edu/uscode/text/47/227), [47 CFR § 64.1200(a)(2)–(3), (f)(9)](https://www.law.cornell.edu/cfr/text/47/64.1200) and [FCC 12-21 ¶¶ 33–34](https://docs.fcc.gov/public/attachments/FCC-12-21A1.pdf#page=15).

The [vacated one-to-one consent amendment](https://media.ca11.uscourts.gov/opinions/pub/files/202410277.pdf) adds no requirement. The [restored rule](https://www.govinfo.gov/content/pkg/FR-2025-08-29/html/2025-16641.htm) still requires authorization covering the seller. An inquiry, transfer, credit pull, signed repair flag or ESRA eligibility cannot supply missing assent. The actual percentage with consent remains unknown. Missing proof establishes neither universal nonconsent nor a TCPA violation.

# Schedule

**Preserve today, February 27, 2026.** Under First Department law applicable in Supreme Court, New York County, the duty attached today when the company first reasonably anticipated litigation. Issue and monitor written holds, suspend routine destruction, and arrange collection independent of individual employees. Loss of relevant evidence risks sanctions, including an adverse inference. [VOOM HD Holdings v EchoStar, 93 AD3d 33, 41–43 (1st Dept 2012)](https://www.nycourts.gov/Reporter/3dseries/2012/2012_00658.htm), [Pegasus Aviation v Varig, 26 NY3d 543, 547–52 (2015)](https://www.nycourts.gov/reporter/3dseries/2015/2015_09187.htm) and [CPLR 3126](https://www.nysenate.gov/legislation/laws/CVP/3126).

| Custodian | Immediate preservation and collection priorities |
|---|---|
| Affiliate Operations | Recover missing allocation emails, historical campaign and sub-ID assignments by affiliate, executed agreements and indemnity terms, and timestamped POST logs. Match each request to its XML response, then reconcile returned Lead IDs to CRM and Cake histories. Investigate rejects, retries, reassignment and the missing ID separately. |
| Sales QA | Recover call logs, audio and individual authorizations. Match number, line type, seller, caller, time, call direction, dialer mode and playback to the displayed form, disclosure version, signer, click or signature audit trail, timestamp and session data. Check revocations and suppression requests before each call. Include short and failed calls. |
| Funding Operations | Freeze original referral results, Salesforce change histories, credit permissions, agreement versions and signature trails. Preserve the January funding records, PDF correspondence and vault custody evidence separately before any remediation. |

Cover January 2021 onward, earlier governing records and continuing activity until written release. Stop log rotation, recording overwrites and automatic deletion across devices, mail, chat, systems and controlled vendor stores. Secure unique backups and native exports with metadata, hashes and custody logs. Obtain acknowledgments, verify suspensions and document gaps. All three holds remain internal drafts pending issuance. No notices, filings or demands have been transmitted.