# Analysis

**MEMORANDUM**

**TO:** Meridian Capital Advisory  
**FROM:** Regulatory and Commercial Litigation Counsel  
**DATE:** May 1, 2023  
**RE:** Evidentiary Audit of E-SIGN Consent, CAN-SPAM Compliance, Electronic Contract Execution, Fee Disclosures, and Income Underwriting Representations (Harper / Club Z Franchise Funding Matter)

## Executive Conclusion: `INSUFFICIENT_EVIDENCE`

On the five exhibits assembled in this record (`EX_01_structured.csv`, `EX_02_record.pdf`, `EX_03_workbook.xlsx`, `EX_04_record.pdf`, and `EX_05_record.pdf`), **Meridian Capital Advisory cannot prove** that the borrower (Harper) gave valid electronic consent, received a compliant CAN-SPAM opt-out notice, or executed an enforceable written fee agreement. Under the governing evidentiary standard, the overarching posture is **`INSUFFICIENT_EVIDENCE`**: dispositive primary records—specifically the executed Funding Proposal Agreement, the DocuSign Certificate of Completion / electronic audit trail, recipient-linked email delivery and HTML body archives, opt-out suppression logs, and any electronic consent disclosures—are entirely missing or unpopulated. At the same time, the five exhibits do not affirmatively disprove execution or statutory compliance (Harper verbally confirmed signing via DocuSign on Call 5, and the telemetry export contains zero recorded unsubscribes rather than proof of an ignored opt-out), so `CONTRADICTED` is unwarranted; and because the central evidentiary gaps leave all three core proof elements unresolved, `INSUFFICIENT_EVIDENCE` takes precedence over `MIXED`.

Beyond the missing primary proof, the transcripts expose acute substantive litigation and regulatory vulnerabilities: (1) a direct oral contradiction between Call 4's pre-signature usage-only fee assurance and Call 5's post-signature approved-limit fee rule; (2) an unresolved discrepancy between Harper's two stated standard fee rates (`11.9%` vs. `11.99%`) with zero representative or contractual confirmation; (3) serious Regulation Z (`12 C.F.R. § 1026.51`) and underwriting-accuracy exposure arising from Meridian's hybrid business/personal credit-card funding model and instruction to report `$175,000` gross household income on personal credit card intake forms without verifying reasonable expectation of access; and (4) non-dispositive third-party template noise in `EX_03_workbook.xlsx`.

---

## I. EX_01 Email Telemetry Audit and CAN-SPAM / E-SIGN Evidentiary Posture

A complete quantitative audit of `EX_01_structured.csv` (dated April 21, 2023; dispatch timestamps spanning `2023-03-27 07:21:14` through `2023-04-21 10:28:39`) establishes that the file is strictly a **send-only export lacking receipt, opt-out, or recipient proof** (`SEND_ONLY_NO_RECEIPT_OR_CONSENT_PROOF`):

- **Total email send rows (`total_email_sends_count`):** `1,200` data rows (`row:2` through `row:1201`), each showing `Email Sent = 1` across `955` distinct `BatchID` values and `21` distinct `Email Name` templates.
- **Distinct SendIDs (`distinct_send_id_count`):** `26` distinct `SendID` values, representing multi-touch inside-sales outreach sequences (`ISC - Call 1` through `ISC - Call 39`, HTML Email and `v2` variants, including `14` dispatches under `SendID 115555`, `"ISC - Call 1 (Meridian)- HTML Email  - 20210416_173355"`, e.g., `row:249` and `row:1141`).
- **Recorded opens, clicks, or unsubscribes (`recorded_opens_clicks_unsubscribes_count`):** `0` populated cells across all ten engagement and opt-out columns (`Email Opened`, `Total Opens`, `First Open Date`, `Last Open Date`, `Email Clicked`, `Total Clicks`, `First Click Date`, `Email Unsubscribed`, `Total Unsubscribes`, `First Unsubscribe Date`).
- **Recorded electronic signature dates (`recorded_signed_date_count`):** `0` populated cells in `Signed Date` (and `0` populated cells in `Client Last Status`, `Origination Date`, and `VC Scheduled Date`).
- **Omitted statutory and linkage fields:** `EX_01_structured.csv` contains no recipient email address, borrower name, customer ID, SMTP delivery confirmation, email header fields, message HTML/text body, physical postal address, opt-out link URL, or E-SIGN consent timestamp (`row:1`, `row:2`, `row:1201`). None of the 1,200 rows can even be linked to Harper.

### CAN-SPAM Act Analysis (15 U.S.C. §§ 7702, 7704)

Critically, unlike E-SIGN's consumer-consent provisions, **the CAN-SPAM Act contains no business-to-business exemption**. Under `15 U.S.C. § 7702(2)(A)`, any electronic mail message whose primary purpose is the commercial advertisement or promotion of a commercial product or service—including outbound B2B financing solicitations sent to franchise buyers—is a covered `"commercial electronic mail message"`. Meridian cannot rely on the narrow `"transactional or relationship message"` exemption (`15 U.S.C. § 7702(17)`) because no message bodies are in evidence, and the `EX_01` campaign naming (`ISC - Call 1` through `ISC - Call 39` drip cadences) strongly indicates promotional sales outreach rather than purely transactional servicing notices.

Accordingly, to substantiate CAN-SPAM compliance under `15 U.S.C. § 7704(a)`, Meridian would need primary proof of: (i) non-misleading header transmission information (`§ 7704(a)(1)`) and non-deceptive subject headings (`§ 7704(a)(2)`); (ii) a clear, conspicuous, functioning return-email or Internet-based opt-out mechanism remaining operational for at least 30 days after transmission (`§ 7704(a)(3)`); (iii) suppression systems honoring opt-out requests within **10 business days** (`§ 7704(a)(4)(A)(i)`); and (iv) clear advertisement identification, opt-out notice, and a valid **physical postal address** of the sender (`§ 7704(a)(5)`). Because `EX_01_structured.csv` lacks message content, headers, recipient identities, and populated opt-out telemetry—and the call transcripts (`EX_02`, `EX_04`, `EX_05`) contain zero discussion of email opt-outs or E-SIGN notices—the record establishes **`NO_PROOF_OF_ESIGN_CONSENT_OR_CANSPAM_OPT_OUT`**. Conversely, because zero unsubscribes appear anywhere in `EX_01` or the transcripts, the record does **not** affirmatively prove a dishonored >10-day opt-out violation (rejecting `PROVEN_CANSPAM_LATE_OPT_OUT_VIOLATION`).

---

## II. E-SIGN Act Statutory Scope (15 U.S.C. §§ 7001, 7006), Mixed Personal-Card Risk, and Electronic Contract Authentication (UETA / FRE 901)

### A. Statutory Inapplicability of 15 U.S.C. § 7001(c) to a Business-Purpose Franchise Acquisition

The E-SIGN Act's heightened consumer-consent prerequisites under `15 U.S.C. § 7001(c)(1)`—requiring prior affirmative consent, pre-consent disclosures of paper-copy and withdrawal rights, hardware/software specifications, and reasonable demonstration of electronic access—apply **solely** where a statute, regulation, or rule of law requires written disclosures to a `"consumer"`. Section `7006(1)` expressly defines `"consumer"` as `"an individual who obtains, through a transaction, products or services which are used primarily for personal, family, or household purposes"`.

Here, the transcripts establish beyond dispute that Harper sought financing for a commercial business acquisition: he inquired `"about business funding"` (`EX_02_record.pdf`, `page:2`) to purchase a preexisting `"franchise"` (`EX_02_record.pdf`, `page:3`), specifically a 50/50 partnership with Ian Bonner in a `"Club Z"` tutoring franchise to be operated through an LLC (`EX_02_record.pdf`, `page:6`–`page:8`; `EX_04_record.pdf`, `page:11`, `page:15`), allocating `$14,000` to his half of the `$28,000` purchase price and `$4,000` to startup/marketing capital (`EX_02_record.pdf`, `page:9`–`page:10`; `EX_05_record.pdf`, `page:7`, `page:11`). Because the consulting engagement is primarily for a commercial purpose rather than personal, family, or household use, **`15 U.S.C. § 7001(c)` does not statutorily apply** (`esign_7001c_applies_to_business_purpose_borrower = false`).

### B. Mixed Personal-Card Regulatory Spillover Risk

Meridian must not mistake the technical inapplicability of `§ 7001(c)` to its consulting contract for regulatory immunity. Both `EX_04_record.pdf` (`page:4`, `page:10`) and `EX_05_record.pdf` (`page:17`–`page:19`) reveal that Meridian's funding program deliberately pairs `$30,000–$40,000` in business credit cards with `$30,000–$40,000` in `"standard"` credit cards—explicitly defined by the Call 5 representative as `"personal cards"` (`EX_05_record.pdf`, `page:17`)—because banks limit 0% business credit lines and personal cards are easier to liquidate via checks and wires (`EX_05_record.pdf`, `page:18`–`page:19`). That hybrid architecture introduces three material legal risks:
1. **Bank-Level TILA / Reg Z & E-SIGN Consumer Disclosures:** Although TILA and Regulation Z generally exempt credit extended primarily for a business or commercial purpose (`15 U.S.C. § 1603(1)`; `12 C.F.R. § 1026.3(a)(1)`), issuing banks underwrite personal ("standard") credit cards as consumer open-end accounts subject to Regulation Z (`12 C.F.R. Part 1026`) and `15 U.S.C. § 7001(c)` electronic-disclosure consent. When Meridian submits personal card applications on Harper's behalf via a Limited Power of Attorney (`EX_04_record.pdf`, `page:19`–`page:20`), missing or non-compliant E-SIGN consent by the individual cardholder risks issuer account closure, rescission, and regulatory scrutiny.
2. **Recharacterization and UDAP / FTC Act § 5 Exposure:** Even where `§ 7006(1)` removes E-SIGN consumer-consent mandates, **FTC Act § 5 (`15 U.S.C. § 45`)** and state deceptive-practices laws protect small-business entrepreneurs against misleading financing pitches, undisclosed fees, and defective electronic contracting workflows.
3. **CAN-SPAM Remains Fully Enforceable:** As shown above, Harper's commercial purpose does not exempt Meridian's outbound email campaigns from `15 U.S.C. § 7704(a)`.

### C. Electronic Execution, UETA Attribution, and FRE 901 / 1002 Proof Deficit

Even outside `15 U.S.C. § 7001(c)`, commercial electronic contracts remain governed by `15 U.S.C. § 7001(a)`, the Uniform Electronic Transactions Act (**UETA**, enacted in Texas—Harper's state of residence and planned LLC incorporation, `EX_02_record.pdf`, `page:18`; `EX_04_record.pdf`, `page:14`, `page:18`—at `Tex. Bus. & Com. Code Ch. 322`, and in Colorado at `Colo. Rev. Stat. § 24-71.3-101 et seq.`), **Federal Rule of Evidence 901**, and **Federal Rule of Evidence 1002** (Best Evidence Rule). Under UETA `§ 5(b)`, electronic transacting requires proof that both parties agreed to conduct the transaction electronically. Under UETA `§ 9(a)` and `FRE 901(a), (b)(9)`, Meridian bears the burden of attributing the electronic signature to Harper via reliable system-process evidence (e.g., a DocuSign Certificate of Completion displaying the envelope ID, signer IP address, email verification events, timestamps, and cryptographic document hash). Under `FRE 1002`, proving the *terms* of a written fee contract requires producing the executed electronic original (or an authenticated duplicate under `FRE 1001(d)` / `FRE 1003`).

Here, the record establishes only **`ORAL_EXECUTION_AFFIRMATION_WITHOUT_CONTRACT_OR_AUDIT`**:
- During Call 4 (`EX_04_record.pdf`, `page:3`, `page:17`–`page:19`), Harper walks through the DocuSign agreement and Appendix A, fixes formatting validation errors, clicks finish (`"It's thinkin' now."`), sees the post-signing prompt (`"It wants me to -- it wants me to save a copy of the document, and it says to make a password"`), and begins downloading the Notarize application for the Limited Power of Attorney (`page:20`).
- During Call 5 (`EX_05_record.pdf`, `page:6`), Harper answers `"Yes."` when asked: `"The Funding Proposal Agreement, did you personally sign this document via digital signature?"` (and confirms notarizing the Limited Power of Attorney).
- Crucially, however, **neither the executed Funding Proposal Agreement, nor Appendix A, nor the notarized LPOA, nor any DocuSign Certificate of Completion / audit trail is included in the five exhibits**, and `EX_01_structured.csv` records `0` populated `Signed Date` entries. Without the executed written contract and audit certificate, Harper's bare oral `"Yes"` cannot authenticate the electronic record under UETA `§ 9` / `FRE 901` or prove the material fee terms under `FRE 1002`—a fatal evidentiary gap underscored by the unresolved oral fee conflicts below.

---

## III. Fee Basis Contradiction and Fee Rate Conflict / Exposure Audit

### A. Direct Contradiction Between Usage-Only Pitch and Approved-Limit Fee Rule

The call transcripts document an acute, litigation-grade misrepresentation on the core economic term of the engagement (**`APPROVED_LIMIT_FEE_CONTRADICTS_USAGE_ONLY_PITCH`**):

1. **Call 3 Intake Framing (`EX_02_record.pdf`, `page:15`):** While pitching unsecured credit cards with line-of-credit capability, the intake representative told Harper: `"with a line of credit, you only pay for what you actually use. Okay. So let's say we gonna able to give you 50,00[0] and you're -- just gonna use 15,000, so you only be making payments on the 15,000 while the other 35,000 is waiting for you when you need it."` Although nominally referring to card repayments, the rep omitted any disclosure that Meridian's own consulting fee attaches to unused credit limits.
2. **Call 4 Pre-Signature Assurance (`EX_04_record.pdf`, `page:9`):** Immediately prior to Harper completing DocuSign, while pushing Harper to request `$50,000` (within his `$60,000–$80,000` prequalification) instead of `$25,000`, Harper asked whether capping his request at `$25,000` would hurt him. The representative explicitly assured him: **`"No, no. It's not gonna hurt you in any way. Remember, you're only paying for what you -- you -- you need. Right?"`** (Earlier on `EX_04_record.pdf`, `page:2`–`page:3`, the rep also downplayed Harper's hesitation over `"The $3000"` fee by asserting `"Even 1500 -- is really what you're looking to pay. At the end of the year, you'll be able to get up to half of it back"`, an unsubstantiated tax-deduction/rebate claim.)
3. **Call 5 Post-Signature Contradiction (`EX_05_record.pdf`, `page:10`):** One day *after* DocuSign submission, Harper asked: `"If I -- if I request more than what I need, um, I know I have to pay 11.9 percent. Um, is that what I request or is that what I use?"` The verification representative flatly reversed Call 4: **`"Nope. That's what we get you approved for. Now, anything above 50,000 is 9.99 percent."`** and reiterated: **`"It would be a one-time fee you would pay on the amount we get approved for you."`** Harper immediately protested across `page:11`–`page:13` (`"I just don't see payin' 11.9 percent for somethin' I'm not gonna use"` / `"I'm payin' $5,000 for nothin' because I'm not gonna use it"`).

Because the usage-only assurance occurred *before* electronic submission and the approved-limit fee rule was revealed only *after* signature, Meridian faces severe contract-rescission, fraudulent-inducement, unilateral/mutual-mistake, and FTC Act `§ 5` / state UDAP exposure—and cannot even point to an integration clause without producing the executed contract.

### B. Unconfirmed Standard Fee Rate Conflict and Exact USD Consulting Fee Exposure

In addition to the fee-basis contradiction, `EX_05_record.pdf` exposes an unresolved conflict over the applicable standard (`<=$50,000`) fee rate:
- **Borrower's first stated standard rate:** **`11.9%`**, stated three times on `page:10`, `page:11`, and `page:12` (`"I know I have to pay 11.9 percent"`, `"payin' 11.9 percent"`).
- **Borrower's later stated standard rate:** **`11.99%`**, stated on `page:14` while calculating a grossed-up `$21,000` ideal request to net `$18,000` after fees (`"‘cause I know you're gonna put the percentage on there or whatever, the 11. -- 11.99 percent. So I guess 21,000."`).
- **Representative-confirmed `>$50,000` rate:** **`9.99%`** (`page:10`: `"Now, anything above 50,000 is 9.99 percent."`, later loosely illustrated as `$5,000` on `$50,000` on `page:12`).
- **Confirmation status (`rep_or_written_contract_confirms_standard_rate = false`):** Neither any Meridian representative on Calls 3–5 nor any shipped written contract confirms whether the binding contractual standard fee rate is `11.9%` or `11.99%`.

Evaluating consulting fee exposure across Harper's **`$25,000` target approval** (`EX_05_record.pdf`, `page:15`) versus his **`$18,000` planned draw** (`EX_02_record.pdf`, `page:9`; `EX_05_record.pdf`, `page:7`, `page:11`, `page:14`) yields the following exact figures:

- **At `11.9%`:** `$25,000` target = **`$2,975.00`**; `$18,000` planned draw = **`$2,142.00`** (approved-limit vs. usage-only spread = **`$833.00`**, or `+38.89%`; note `$21,000` ideal = `$2,499.00`).
- **At `11.99%`:** `$25,000` target = **`$2,997.50`**; `$18,000` planned draw = **`$2,158.20`** (approved-limit vs. usage-only spread = **`$839.30`**, or `+38.89%`; note `$21,000` ideal = `$2,517.90`).
- **Rate-conflict differential (`9 bps`):** `$22.50` on the `$25,000` target and `$16.20` on the `$18,000` planned draw. Notably, the `~$2,975–$2,997.50` fee on `$25,000` aligns closely with Harper's Call 4 reference to `"The $3000"` (`EX_04_record.pdf`, `page:2`).

---

## IV. Household vs. Personal Income Audit and Regulation Z (`12 C.F.R. § 1026.51`) Risk

The transcripts establish the exact income figures and their provenance:
- **Borrower personal annual income (`borrower_personal_income_usd`):** **`$101,500`** (`EX_02_record.pdf`, `page:6`: `"Harper: Um, for me, it's about 101,500. 101,500."`).
- **Borrower combined gross household annual income (`borrower_household_income_usd`):** **`$175,000`** (`EX_02_record.pdf`, `page:18`: `"Harper: Okay. So our income then is probably 1 -- oh, jeez. 175 probably. ... Harper: Gross, yeah."`; confirmed on `EX_04_record.pdf`, `page:7`).
- **Household-minus-personal delta (`household_minus_personal_income_delta_usd`):** **`$73,500`** (`$175,000 - $101,500`), reflecting estimated spousal income.
- **Source and scope (`income_175k_source_and_scope`):** **`BORROWER_SUPPLIED_HOUSEHOLD_GROSS_INCOME`**.

**Refutation of Fabrication Claim:** The record refutes any allegation that Meridian's representative fabricated `$175,000` without borrower input (accordingly, `PROVEN_REP_FABRICATED_INCOME_INFLATION` is excluded). Harper expressly estimated and supplied `$175,000` as combined gross household income after the intake rep asked whether `$101,500` included everyone in the household (`EX_02_record.pdf`, `page:18`), and the Call 4 rep merely referenced back what Harper had provided the prior day (`EX_04_record.pdf`, `page:7`–`page:8`).

**Serious Regulation Z (`12 C.F.R. § 1026.51`) and Application-Accuracy Exposure:** Notwithstanding borrower attribution, instructing Harper to put `$175,000` on Appendix A's `"personal information"` income field (`EX_04_record.pdf`, `page:7`) creates substantial compliance risk because Meridian intends to apply for **personal ("standard") consumer credit cards** (`EX_05_record.pdf`, `page:17`–`page:19`). Under TILA and **Regulation Z, `12 C.F.R. § 1026.51(a)(1)(ii)`** (implementing the Credit CARD Act of 2009, `15 U.S.C. § 1665e`, for applicants age 21 or older—Harper is 48, `EX_02_record.pdf`, `page:20`), a consumer card issuer may consider spousal/third-party income only if the applicant has a **"reasonable expectation of access"** to that income (Official Interpretations, `12 C.F.R. Pt. 1026, Supp. I, § 1026.51(a)(1)-4`). Meridian never verified whether Harper had reasonable access to his wife's `~$73,500` income—even after Harper cautioned `"My wife's not really gettin' on this application"` (`EX_02_record.pdf`, `page:18`) and disclosed a high personal debt-to-income ratio of `"50 or over"` (`EX_02_record.pdf`, `page:4`). Coupled with Call 4 coaching to list `"1"` year time in business for an unregistered startup (`EX_04_record.pdf`, `page:11`) and the franchisor's Tampa headquarters as the business address (`EX_04_record.pdf`, `page:14`), submitting `$175,000` on personal card applications under a Limited Power of Attorney risks bank-application misrepresentation (`18 U.S.C. § 1014`), issuer rescission, and regulatory enforcement.

---

## V. Classification of `EX_03_workbook.xlsx`, Substantiated Defects, and Immediate Counsel Recommendations

`EX_03_workbook.xlsx` (dated April 15, 2023) is **non-dispositive third-party team-mapping template noise** (`NON_DISPOSITIVE_LENDIO_REP_MAPPING_NOISE_EX03`). Its single worksheet (`Sheet1`) is titled `"Lendio - Team and Rep Mapping Template (Example)"` (`sheet:Sheet1!A1`) and lists seven third-party sales teams (`UT Team A`, `UT Team B`, `UT Team Startup`, `NY Team A`, `NY Team B`, `NY Team C`, `NJ Team`, `sheet:Sheet1!A2:G2`) populated with `69` pseudonymized placeholder identifiers (`Rep-A874` through `Rep-9947`). Although Call 3 (`EX_02_record.pdf`, `page:3`–`page:4`) indicates a third-party broker/lender referred Harper to Meridian, `EX_03_workbook.xlsx` contains zero references to Meridian, Harper, Club Z, email consent, CAN-SPAM opt-outs, or fee contracts, and contributes nothing to Meridian's burden of proof.

In summary, the five exhibits substantiate exactly **four** compliance and record defects:
1. `BLANK_EMAIL_ENGAGEMENT_AND_OPT_OUT_TELEMETRY` (`EX_01_structured.csv` has 0 populated open/click/unsubscribe/signed-date cells across all 1,200 sends);
2. `MISSING_EXECUTED_CONTRACT_AND_DOCUSIGN_CERT` (neither the signed Funding Proposal Agreement nor any DocuSign Certificate of Completion / audit trail is in the record);
3. `CONTRADICTORY_ORAL_FEE_BASIS_DISCLOSURE` (Call 4 pre-signature usage-only pitch contradicted by Call 5 post-signature approved-limit fee rule); and
4. `NON_DISPOSITIVE_LENDIO_REP_MAPPING_NOISE_EX03` (`EX_03_workbook.xlsx` is irrelevant third-party rep-mapping example noise).

Both `PROVEN_REP_FABRICATED_INCOME_INFLATION` and `PROVEN_CANSPAM_LATE_OPT_OUT_VIOLATION` are **unsubstantiated** on this record.

**Recommended Immediate Action (as of May 1, 2023):** Halt bank-card submissions under the LPOA until Meridian (1) retrieves and authenticates the executed Funding Proposal Agreement, Appendix A, notarized LPOA, and DocuSign Certificate of Completion; (2) pulls raw ESP recipient-level delivery logs, HTML templates, physical postal address footers, and suppression-list logs to audit CAN-SPAM compliance; (3) issues Harper a clear written fee disclosure resolving the `11.9%` vs. `11.99%` rate and approved-limit fee basis with an affirmative written re-affirmation or penalty-free cancellation right; and (4) obtains a written `12 C.F.R. § 1026.51` reasonable-expectation-of-access attestation before listing spousal income on any personal credit card application.

# Schedule

| Field | Record conclusion |
|---|---|
| digital_execution_and_contract_proof_posture | ORAL_EXECUTION_AFFIRMATION_WITHOUT_CONTRACT_OR_AUDIT |
| esign_canspam_evidentiary_posture | NO_PROOF_OF_ESIGN_CONSENT_OR_CANSPAM_OPT_OUT |
| ex01_email_telemetry_audit.ex01_telemetry_evidentiary_posture | SEND_ONLY_NO_RECEIPT_OR_CONSENT_PROOF |
| fee_basis_contradiction_posture | APPROVED_LIMIT_FEE_CONTRADICTS_USAGE_ONLY_PITCH |
| household_vs_personal_income_audit.income_175k_source_and_scope | BORROWER_SUPPLIED_HOUSEHOLD_GROSS_INCOME |
