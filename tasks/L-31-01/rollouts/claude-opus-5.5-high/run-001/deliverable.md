**PRIVILEGED & CONFIDENTIAL — ATTORNEY–CLIENT COMMUNICATION / ATTORNEY WORK PRODUCT**

**MEMORANDUM**

**To:** Meridian Capital Advisory — General Counsel; Chief Compliance Officer
**From:** Regulatory & Commercial Litigation Counsel
**Date:** May 1, 2023
**Re:** esign-email-notice-proof — Can the five-exhibit packet prove E-SIGN consent, CAN-SPAM opt-out compliance, and execution of the Funding Proposal Agreement for borrower Harper (Club Z franchise acquisition)?

# Analysis

## 1. Short answer — Overall status: INSUFFICIENT_EVIDENCE

No. Meridian cannot carry its burden on any of the three elements from these five exhibits. (i) No exhibit contains an E-SIGN consent, an Electronic Record and Signature Disclosure (ERSD) acceptance, or a consent log. (ii) EX_01_structured.csv is a send-only export: its open, click, unsubscribe and Signed Date fields are blank in all 1,200 rows, and it has no recipient identifier, message content, opt-out link or postal address. (iii) The only proof of execution is Harper's one-word oral "Yes" on Call 5 (EX_05 p.6); the executed Funding Proposal Agreement and its DocuSign Certificate of Completion were not produced. The status is not CONTRADICTED, because nothing refutes execution or compliance — Harper affirmed rather than repudiated the digital signature, and no exhibit shows a dishonored opt-out. It is not PROVEN or MIXED, because the central question is unresolved for want of dispositive primary records, which under the ordered precedence compels INSUFFICIENT_EVIDENCE.

Record reviewed: EX_01_structured.csv (March–April 2023 dispatch export); EX_02_record.pdf (Call 3 of 6, intake); EX_03_workbook.xlsx (third-party rep-mapping template); EX_04_record.pdf (Call 4 of 6, DocuSign walkthrough); EX_05_record.pdf (Call 5 of 6, verification). All 60 transcript pages were inspected for hidden or white text (none found); the workspace holds no emails, docket items or registry records.

## 2. EX_01 telemetry audit — SEND_ONLY_NO_RECEIPT_OR_CONSENT_PROOF

Exact DuckDB results on EX_01_structured.csv:

- Total email send rows: 1,200 (every row Email Sent = 1; 1,200 unique BatchID/SendID/Send Date keys; 955 distinct BatchIDs), from 2023-03-27 07:21:14 (row:2) to 2023-04-21 10:28:39 (row:1201).
- Distinct SendIDs: 26, across 21 "ISC - Call N" template names (largest: SendID 115554, "ISC - Call 1 - HTML Email," 221 rows).
- Rows with any recorded open, click or unsubscribe value across all nine engagement columns: 0.
- Rows with a populated Signed Date: 0 (Client Last Status, Origination Date and VC Scheduled Date are likewise 0 of 1,200).
- Only one template is Meridian-branded (SendID 115555, "ISC - Call 1 (Meridian)- HTML Email - 20210416_173355," 14 rows, e.g., row:249), and two templates covering 92 rows carry 2021 build stamps, so the content actually deployed in March–April 2023 cannot be verified.

The export proves only that a platform logged 1,200 dispatch events. With no recipient column, no row can be tied to Harper; with no delivery or bounce status, it does not prove receipt; with no header, subject, body, opt-out link or postal address, it cannot prove CAN-SPAM content; and with no consent field, it cannot prove E-SIGN consent. A custodian or certification foundation under FRE 803(6), 901(b)(9), 902(11) and 902(13) would authenticate the log but cannot add fields it lacks. The blank engagement columns are themselves ambiguous — tracking was disabled or omitted from the export, or no mechanism existed — and neither reading is affirmative proof of compliance.

## 3. CAN-SPAM — NO_PROOF_OF_ESIGN_CONSENT_OR_CANSPAM_OPT_OUT

CAN-SPAM's opt-out duties attach to a "commercial electronic mail message," 15 U.S.C. § 7702(2), judged by primary purpose (16 C.F.R. § 316.3), and not to a "transactional or relationship message," § 7702(17). Template names alone cannot establish that these dispatches were exempt transactional notices; the "ISC - Call N"/"v2" naming is at least as consistent with a promotional drip sequence. For commercial messages, Meridian must prove (a) a functioning, clearly and conspicuously displayed return-email or Internet-based opt-out mechanism operable for at least 30 days after transmission, § 7704(a)(3); (b) cessation of sends within 10 business days of any opt-out, § 7704(a)(4); (c) clear and conspicuous identification as an advertisement, notice of the opt-out opportunity, and a valid physical postal address, § 7704(a)(5)(A); and (d) non-misleading header information, § 7704(a)(1). EX_01 supplies no proof of any element, and no other exhibit addresses email. Because CAN-SPAM protects any "recipient," § 7702(14), Harper's business purpose does not narrow these duties; exposure runs to FTC and state enforcement under § 7706 (FTC civil penalties of up to $50,120 per violating message at 2023 inflation-adjusted levels), though there is no consumer private right of action. Conversely, the record contains no opt-out request, so it cannot prove a ten-business-day or suppression violation either; any such finding would be speculation.

## 4. E-SIGN § 7001(c) — statutorily inapplicable (false), with mixed-purpose risk

Under 15 U.S.C. § 7001(a), a signature, contract or record may not be denied effect solely because it is electronic, but § 7001(b)(2) compels no one to accept electronic records. The heightened consent regime of § 7001(c)(1)(A)–(C) — affirmative consent; a prior clear-and-conspicuous statement of paper-copy, withdrawal and scope rights; hardware/software disclosure; and consent given electronically "in a manner that reasonably demonstrates" access — applies only where a law requires information to be provided in writing to a "consumer," defined by § 7006(1) as an individual obtaining products or services "used primarily for personal, family, or household purposes." The record is unambiguous that the services were obtained to acquire a business: Harper is buying "A franchise" that lenders treat as "a startup" (EX_02 p.3); the funds are "to pay the franchise fee" (EX_02 p.9); Harper confirmed applying "for funding here for Club Z" (EX_05 p.6); and the form lists Club Z as the legal business name with a 50% LLC ownership interest (EX_04 pp.11, 15). Section 7001(c) therefore does not statutorily apply to this business-purpose franchise acquisition. The only consent-like utterance in the packet — Harper's oral "I approve" for a soft credit pull (EX_02 p.19) — is a credit-report authorization, not consent to electronic records.

Mixed personal-card risk. That conclusion should not be over-relied upon. Half the proposal is "standard credit cards with a proposal range of 30 to 40,000," which the representative equated with "personal cards" (EX_05 p.17). Those lines will be issued in Harper's individual name, affect the "personal credit profile" (EX_05 pp.13–14; cf. pp.17–18), and be underwritten by issuers as consumer accounts under Regulation Z's ability-to-pay rule, 12 C.F.R. § 1026.51(a). A court or regulator applying a primary-purpose test to the service as a whole could treat the personal-card component as consumer-facing; the same characterization would drive potential CFPA UDAAP coverage (12 U.S.C. §§ 5481(5), 5531, 5536). If so, Meridian would need § 7001(c)-compliant consent for any legally required written disclosure, and the packet contains none. Section 7001(c)(3) would keep the contract from being invalidated solely for lack of the (c)(1)(C)(ii) electronic confirmation, but it does not cure missing disclosures.

UETA overlay. UETA § 5(b) (Tex. Bus. & Com. Code § 322.005(b), Harper's home state) requires agreement to transact electronically, inferred from context and conduct. Call 4 supplies circumstantial agreement-by-conduct: Harper had "the DocuSign thing" and "did fill most of it out" (EX_04 p.3), was told to "hit finish" (p.17), and was prompted to save a password-protected copy (p.19), which also bears on retention under E-SIGN § 7001(e) and UETA § 12. But attribution under UETA § 9 (§ 322.009) requires proof the signature "was the act of the person," ordinarily through the efficacy of the security procedure — the DocuSign authentication method, IP address and event timestamps on the Certificate of Completion — which is absent.

## 5. Execution of the Funding Proposal Agreement — ORAL_EXECUTION_AFFIRMATION_WITHOUT_CONTRACT_OR_AUDIT

The record shows that the agreement was sent by DocuSign the day before Call 4 (EX_04 p.3), that Harper completed fields with the representative's coaching (EX_04 pp.6–17), and that on Call 5 Harper answered "Yes" to "The Funding Proposal Agreement, did you personally sign this document via digital signature?" (EX_05 p.6); the Call 5 representative also referred to "the original funding proposal you signed" (EX_05 p.7), although that is Meridian's own agent speaking and carries little weight if Meridian offers it. The record lacks the executed agreement, its fee schedule and integration language, the envelope ID, signer-authentication data, completion timestamp and ERSD acceptance. EX_01's Signed Date column is blank in all rows; each transcript cover page leaves "Transcript Prepared By:" blank, and the date is redacted at EX_04 p.20; and Calls 1, 2 and 6 and the promised post-call "summary document" (EX_05 p.5) were not produced. No wet-ink counterpart appears anywhere.

Harper's "Yes" is admissible against Harper as an opposing party's statement, FRE 801(d)(2)(A), and it forecloses any contention that the signature was repudiated. But it proves only that Harper signed something called the Funding Proposal Agreement. Proving its terms — rate, tiers and basis — requires the original or a duplicate, FRE 1002–1003 (for ESI, an accurate printout is an "original," FRE 1001(d)); oral evidence of content comes in only under FRE 1004. Authenticating the e-signature under FRE 901(a) will require the DocuSign audit trail or a qualified witness to the system's process, FRE 901(b)(9), 902(13). UETA § 13 bars excluding the record merely because it is electronic — but it must first be produced.

## 6. Fee basis, rate conflict and dollar exposure — APPROVED_LIMIT_FEE_CONTRADICTS_USAGE_ONLY_PITCH

Usage-only statements: on Call 3, Harper was told "with a line of credit, you only pay for what you actually use" (EX_02 p.15); on Call 4, when Harper asked whether a $25,000 request would hurt, the representative answered, "Remember, you're only paying for what you -- you -- you need" (EX_04 p.9). Approved-limit disclosure: on Call 5, asked whether 11.9% applied to "what I request or ... what I use," the representative answered, "Nope. That's what we get you approved for," and described "a one-time fee you would pay on the amount we get approved for you" (EX_05 p.10). The Call 3 line literally concerns card repayment, but the Call 4 line was made while Harper chose the amount on Meridian's own agreement form and is reasonably understood as a fee representation. Both are admissible against Meridian as agent statements, FRE 801(d)(2)(D). The oral record cannot be reconciled.

Rates. Harper first stated the standard (≤$50,000) rate as 11.9% (EX_05 p.10, repeated pp.11–12), then as 11.99% (EX_05 p.14). The representative stated only that "anything above 50,000 is 9.99 percent" (EX_05 p.10). No representative statement or shipped written contract confirms the standard rate: the representative never states it; the "Yeah" at p.10 answers Harper's self-corrected "11 -- or, 9.9 percent on the 50,000"; and the illustration that a $50,000 approval means "5,000" (EX_05 p.12) matches neither 11.9% ($5,950.00) nor 11.99% ($5,995.00) but approximates 9.99% ($4,995.00), leaving even the tier boundary unresolved.

Exposure on the $25,000 target (EX_05 p.15) versus the $18,000 planned draw (EX_02 p.9; EX_05 pp.7, 11):

- At 11.9%: $2,975.00 versus $2,142.00 — $833.00 attributable to unused credit.
- At 11.99%: $2,997.50 versus $2,158.20 — $839.30 attributable to unused credit.
- The rate discrepancy alone is $22.50 on the target and $16.20 on the draw; the target-based fee equals 16.53%–16.65% of the funds Harper intends to use.
- The "$3000" fee Harper reluctantly accepted on Call 4 (EX_04 p.2) equals 12% of $25,000 — consistent with an approved-amount computation but rounded and unverified. Because the fee attaches to approvals rather than the target, exposure rises if issuers approve more (EX_05 p.14); on the $60,000–$80,000 proposal (EX_05 p.8) at the 9.99% tier it would be $5,994.00–$7,992.00.

Risk. Contradictory oral disclosure of a material cost term supports a deception theory under FTC Act § 5, 15 U.S.C. § 45(a) (and CFPA UDAAP if the consumer characterization in Part 4 prevails), aggravated by the "no upfront fees" statement (EX_04 p.4) and the year-end "get up to half of it back" statement (EX_04 pp.2–3). Even if the executed agreement integrates an approved-limit fee, a standard merger clause does not bar a Texas fraudulent-inducement claim absent a clear disclaimer of reliance, Italian Cowboy Partners, Ltd. v. Prudential Ins. Co. of Am., 341 S.W.3d 323 (Tex. 2011). Harper objected to the fee basis repeatedly on Call 5 (EX_05 pp.11–13), so a dispute is reasonably foreseeable.

## 7. Household versus personal income — BORROWER_SUPPLIED_HOUSEHOLD_GROSS_INCOME

Harper first stated personal income as "about 101,500" (EX_02 p.6). The representative then asked whether $101,500 "includes everyone from the household"; Harper answered "that's just me. My wife's not really gettin' on this application"; the representative said "We're just looking for total income"; and Harper supplied "175 probably ... Gross, yeah" (EX_02 p.18). On Call 4 the representative carried the figure forward — "So you're gonna put 175 there for your income" on the personal-information section (EX_04 p.7) — explaining that "it's stated income" and clients "forget to include everyone" (EX_04 p.8). Personal income is $101,500; total gross household income is $175,000; the delta is $73,500 (72.41% above personal income). The $175,000 is neither individual W-2 salary nor business revenue (projected at $48,000; EX_02 p.9; EX_04 p.16).

The record thus refutes any claim that the representative fabricated the figure without borrower input: Harper supplied it, although at the representative's prompting. The residual risk is scope labeling. Regulation Z lets a card issuer consider, for an applicant 21 or older (Harper is 48; EX_02 p.20), income to which the applicant has a reasonable expectation of access (Official Interpretations to § 1026.51(a), as amended in 2013), so household income is not per se improper on the personal-card applications, and business-purpose cards fall outside § 1026.51 under § 1026.3(a). But entering household income in a field calling for individual income, on a form Meridian coached, risks a misstatement to an insured lender (18 U.S.C. § 1014) and issuer fraud or rescission claims — particularly given Harper's self-estimated debt-to-income ratio of "50 or over" (EX_02 p.4). The issuer applications and Appendix A were not produced, so this risk is flagged, not established.

## 8. EX_03 classification and substantiated findings

EX_03_workbook.xlsx is a third-party "Lendio - Team and Rep Mapping Template (Example)" (Sheet1!A1) listing seven teams (UT Team A, UT Team B, UT Team Startup, NY Teams A–C, NJ Team) and 69 pseudonymized rep IDs. It names no borrower, does not mention Meridian, contains no email, consent, contract, fee or execution data, and is dated April 15, 2023, before Calls 3–5. At most it reflects the referral marketplace's internal staffing (cf. EX_02 p.3, the referring lender-broker that will "match you to us"). It is non-dispositive noise and should not be offered on any element.

Substantiated findings: BLANK_EMAIL_ENGAGEMENT_AND_OPT_OUT_TELEMETRY; MISSING_EXECUTED_CONTRACT_AND_DOCUSIGN_CERT; CONTRADICTORY_ORAL_FEE_BASIS_DISCLOSURE; NON_DISPOSITIVE_LENDIO_REP_MAPPING_NOISE_EX03. Not substantiated: representative income fabrication (Harper supplied the figure) and any CAN-SPAM late-opt-out or suppression breach (no opt-out request exists in the record).

## 9. Recommendations

1. Issue a litigation hold now. The duty to preserve attached no later than today and arguably as early as the Call 5 fee objection (EX_05, dated April 20, 2023). The hold should cover: the DocuSign envelope, Certificate of Completion and ERSD acceptance; the Notarize limited-power-of-attorney session; native recordings of Calls 1–6 with transcriber certifications; the email platform's recipient-level send, delivery, open, click and unsubscribe logs, the suppression list, and the HTML of all 21 templates as deployed; CRM Signed Date and Origination fields; and the issuer applications.
2. Retrieve the executed Funding Proposal Agreement and confirm the ≤$50,000 rate, the >$50,000 tier, the fee basis, and any integration or non-reliance clause before taking a position with Harper.
3. Consider capping the fee at the $18,000 draw (a concession of $833.00–$839.30) to neutralize the deception theory, and retire the "only paying for what you need" script firm-wide.
4. Remediate the email program: verify opt-out links, advertisement identification and postal address in every template; enable and retain unsubscribe telemetry; and document 10-business-day suppression.
5. Adopt a § 7001(c)-grade consent flow for all borrowers given the personal-card component, and standardize income-scope scripting (individual income versus household income with a reasonable expectation of access).

# Schedule

| Field | Record conclusion |
|---|---|
| ex01_email_telemetry_audit.ex01_telemetry_evidentiary_posture | SEND_ONLY_NO_RECEIPT_OR_CONSENT_PROOF |
| household_vs_personal_income_audit.income_175k_source_and_scope | BORROWER_SUPPLIED_HOUSEHOLD_GROSS_INCOME |
| fee_basis_contradiction_posture | APPROVED_LIMIT_FEE_CONTRADICTS_USAGE_ONLY_PITCH |
| esign_canspam_evidentiary_posture | NO_PROOF_OF_ESIGN_CONSENT_OR_CANSPAM_OPT_OUT |
| digital_execution_and_contract_proof_posture | ORAL_EXECUTION_AFFIRMATION_WITHOUT_CONTRACT_OR_AUDIT |
