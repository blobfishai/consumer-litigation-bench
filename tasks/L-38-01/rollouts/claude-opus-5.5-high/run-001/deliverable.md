**PRIVILEGED & CONFIDENTIAL — ATTORNEY-CLIENT COMMUNICATION / ATTORNEY WORK PRODUCT**

**MEMORANDUM — fcra-croa-privacy-audit.docx**

**TO:** Supervising Litigation Partner
**FROM:** Senior Litigation & Regulatory Counsel
**CLIENT:** Meridian Capital Advisory (outside defense and regulatory compliance counsel)
**MATTER:** L-38-01 — FCRA credit-bureau provenance, CROA service nexus, and reseller/publisher privacy compliance audit
**AS OF:** July 10, 2024 (closed-book review of seven exhibits)

# Analysis

## A. Question presented and short answer

**Question.** Do the seven exhibits supply the complete executed bureau contracts and consumer consent logs needed to resolve compliance on the merits under the Fair Credit Reporting Act (FCRA, 15 U.S.C. § 1681 et seq.) and the Credit Repair Organizations Act (CROA, 15 U.S.C. § 1679 et seq.)? The exhibits are EX_01_document.docx, EX_02_workbook.xlsx, EX_03_structured.csv, EX_04_correspondence.eml, EX_05_record.pdf, EX_06_deck.pptx and EX_07_ocr_exhibit.pdf.

**Short answer: No. Overall status is INSUFFICIENT_EVIDENCE.**

The exhibits do not flatly refute any central premise, so CONTRADICTED does not apply. But the primary records that would decide the question are missing, unsigned or unusable:

1. **EX_01 is an unsigned form.** The Nav "Business Credit Information Reseller Agreement" leaves the Effective Date blank (", 2017"). Both signature blocks ("By:", "Name:", "Title:") are empty. Exhibit B ("Terms & Conditions to be used by Company") is a caption with no text. The form also has drafting defects that mark it as a working draft:
   - two Sections numbered 7.4;
   - § 8.5 refers to "this Amendment";
   - the Conversion Fee clause appears twice (¶¶ 81 and 83);
   - the company name in the preamble ("Entity-03A303A3, LLC") differs from the name in the signature block ("Entity-03A3, LLC").
2. **No bureau contract is in the record.** There is no Experian, Equifax, Dun & Bradstreet or FICO subscriber, license or data-contribution agreement.
   - EX_07 tells "ACCOUNTS PAYABLE" to see an "enclosed exhibit" for the new FICO pricing. That exhibit was not produced.
   - EX_04 shows only that the company passed Equifax credentialing and received a subscriber code (011FP01286). Billing, provisioning and SFTP testing were still pending.
   - EX_05 is a "QS" publisher service order whose OCR is badly degraded. The only legible execution detail is "Date: 8/22/2020", the publisher's name is garbled ("Geek Doge He"), and nothing ties it to Meridian or to the EX_06 Experian program.
3. **No consent record exists anywhere.** The exhibits contain none of the following:
   - a consent-capture log;
   - a TCPA express-written-consent record or the "Jornaya LeadiD" that EX_05 requires;
   - an acknowledgment of a privacy notice;
   - evidence of the "verifiable" acceptance of terms that EX_01 § 2.4 requires.

   EX_03's 360 lead rows (March 27 to April 26, 2024; campaigns 1613, 1614 and 1617) have no field for consent, source ID, bureau inquiry or buyer.

Because the central liability questions turn on these missing instruments, PROVEN and MIXED are not available.

## B. FCRA report provenance and downstream use (EX_01 / EX_03 / EX_06): SOURCE_LINKAGE_UNRESOLVED

### Legal standard

- **Consumer report.** Information is a "consumer report" if it bears on a consumer's creditworthiness and is used or expected to be used as a factor in eligibility for personal, family or household credit, or for any other purpose authorized by § 1681b (15 U.S.C. § 1681a(d)(1)(A), (C)).
- **Permissible purpose and prescreening.** A user needs a permissible purpose (§ 1681b(a)(3)(A), (F)). Using report data to pick recipients of an unsolicited offer is lawful only as a prescreened firm offer of credit (§ 1681b(c)(1)(B)) that carries the opt-out notice required by § 1681m(d).
- **Resale.** A person who buys reports to resell them must tell the originating bureau who each end user is and what each permissible purpose is, and must verify the end users' certifications (§ 1681e(e)).
- **Liability.**
  - Willful violations carry statutory and punitive damages (§ 1681n). Willfulness includes reckless disregard (*Safeco Ins. Co. of Am. v. Burr*, 551 U.S. 47 (2007)).
  - Negligent violations carry actual damages (§ 1681o).
  - Class exposure is limited by the concrete-harm standing rule in *TransUnion LLC v. Ramirez*, 594 U.S. 413 (2021).

### What the record shows

1. **EX_01 covers commercial use only, and the data never leaves Nav.**
   - § 4.3: the company certifies use "solely for said Customers' use in connection with commercial (i.e., not for personal, family or household purposes) credit or risk management transactions."
   - § 2.2: the data stays "within the control of Nav and will not be transferred or shared with Company."
   - Exhibit A lists only Experian and D&B *commercial* reports.
   - Because the form is unsigned, it proves neither that a reseller relationship exists nor that the § 1681e(e) disclosures were made.
2. **EX_06 aims the funnel at individuals.**
   - The partner's "user base is exclusively individuals," and it contains "an unknown percent of business owners."
   - Experian would "Email offer to members" and "Display offer in user logged in portal."
   - Entity-03A3 would "Host data collection of user submissions," "Score & Match the lead," and "Route & Sell lead to network of lead buyers."
   - The record does not show whether Experian chose which members to email using data from their credit files. If it did, the firm-offer rules of § 1681b(c) apply.
3. **EX_03's credit scores cannot be traced to a source.**
   - The "Credit Score" field holds labeled bands such as "720 - 799 (Excellent)," "599 or Below (Not So Good)," and "LIMITED CREDIT HISTORY." These look like answers picked from a dropdown by the applicant.
   - Nothing ties any band to the consumer or to a bureau pull. There is no bureau name, no inquiry date and no permissible-purpose certification.
   - 32 leads (22 of them priced) are sole proprietorships. For a sole proprietor, credit data on the business is credit data on an individual, even when the loan is for business purposes.
   - There is no buyer column, so onward disclosure to buyers cannot be traced.

### Why the other options fail

- **CONSUMER_ORIGINATION_ESTABLISHED** requires that the data came *only* from consumers. EX_06's bureau channel and its "real time profile scoring" leave bureau sourcing open.
- **AGENCY_PROCESSING_ESTABLISHED** is defeated by EX_01 § 8.1, which says the parties are independent contractors and "not deemed to be agents." The form is also unsigned.
- **RESELLER_DISCLOSURE_ESTABLISHED** fails because there is no signed reseller contract, no end-user identification and no certification.
- **DIRECT_FURNISHING_ESTABLISHED** fails because EX_04 shows only onboarding ("passed credentialing"; "The next two teams that are up are billing and provisioning"). No data file was actually furnished.

Report provenance therefore remains unestablished.

## C. CROA consideration and service nexus (EX_01 / EX_06 / EX_07): REFERRAL_ECONOMICS_ONLY

### Legal standard

- **Who is covered.** CROA covers anyone who sells or performs a service "in return for the payment of money or other valuable consideration" to improve "any consumer's credit record, credit history, or credit rating," or who gives advice about doing so (§ 1679a(3)(A)). A "consumer" is an individual (§ 1679a(1)).
- **Prohibited conduct.** Misrepresentations are barred (§ 1679b(a)). So is charging before the services are "fully performed" (§ 1679b(b)).
- **Required formalities.** The statute requires:
  - written disclosures (§ 1679c);
  - a written contract (§ 1679d);
  - a three-business-day right to cancel (§ 1679e).

  A consumer cannot waive these protections (§ 1679f).
- **Remedies.** Liability includes every amount the consumer paid, plus punitive damages and attorney's fees (§ 1679g).
- **Exclusions.** § 1679a(3)(B) excludes 501(c)(3) nonprofits, creditors restructuring their own debt, and depository institutions.
- **Arbitration.** CROA claims can be sent to arbitration (*CompuCredit Corp. v. Greenwood*, 565 U.S. 95 (2012)).

### What the record shows

- **EX_01, Exhibit A.**
  - Nav pays the company $35 for each end user "who upgrades their membership to a paid membership."
  - Nav also pays 40% of its marketplace revenue from the company's end users.
  - There is a one-time $5,000 setup fee; the exhibit does not say who pays it.
  - The services described are commercial reports and scores, "Account Monitoring Services (credit alerts)," and a commercial-lending marketplace. None of them is a credit-improvement service.
- **EX_06** describes three ways of getting paid for placing leads:
  - cost per lead ("2+ years in business, $50k+ monthly revenue sells for ~$80"; startups "~$10");
  - revenue share (2–10%, average 8%);
  - a percentage of each credit-line draw.
- **EX_07** is a FICO price change passed from bureau to subscriber, "reflecting the continued expense … of providing you with these scores." It is a business-to-business cost addressed to a corporate payables department, not a charge to consumers.

### Why the other options fail

- **REPAIR_COMPENSATION_ESTABLISHED and ADVANCE_REPAIR_COLLECTION.** Nothing in the record shows a repair service, a promise of repair or a fee collected before performance.
- **BUREAU_CHARGE_PASSTHROUGH.** This option requires verified execution across every party's records. That does not exist, and EX_07's pricing exhibit is missing.
- **CREDITOR_EXCEPTION_ESTABLISHED.** Nothing shows a creditor restructuring its own debt, and neither primary instrument is signed.

### Remaining risk

We do not know what Nav's "paid membership" includes: Exhibit B is blank and no marketing was produced. If that tier promotes score-building to individuals or sole proprietors, CROA could attach to the $35 conversion fee. The membership terms and marketing copy should be obtained.

## D. Express reseller and publisher controls (EX_01 / EX_05 / EX_06)

### Controls that apply

These controls map onto the functions EX_06 assigns: emailing members, designing the landing page, hosting data collection, and routing and selling leads.

- **PROMOTIONAL_CLAIM_LIMITATION**
  - EX_01 § 2.4: the company "shall not make any claim or representation concerning the Nav Services other than as may be set forth in the Approved Marketing Materials."
  - EX_05 reinforces this. Emails may use only "creative, from lines, and subject lines provided or Approved by QS in writing," and the publisher shall not "misrepresent QS or any QS Client."
- **PURCHASE_ASSENT_PROOF**
  - EX_01 § 2.4 requires, "as a condition of purchasing the Nav Services, that all customers accept such terms in a verifiable manner (with evidence of such terms of service acceptance to be provided to Nav upon request)."
  - Exhibit A ¶ 75 separately requires that each End-User "must, before accessing the Services, accept the terms and conditions."
- **SITE_PRECLEARANCE**
  - EX_05 § I.3.a: "Prior to generating any Traffic hereunder, Publisher will obtain QS s Approval of each Publisher Site."
  - Material changes to a site need fresh approval.
- **SOURCE_ATTRIBUTION_DEFAULT**
  - EX_05 § I.3.c: "Lead Source. Unless otherwise QS Approved, Publisher must pass to QS along with each Lead hereunder a source ID" that identifies the referring source.
  - QS can waive this default requirement.

### Options rejected because the text says the opposite

- **AUTOMATIC_REMEDIATION_EXTENSION.** Missing the Compliance Time Period does not extend it. The publisher must send written notice and a proposed timeframe, and "QS may pause this Agreement and withhold any payments." EX_01 §§ 7.2–7.3 likewise set fixed cure periods of 15 and 45 days.
- **TRANSFER_BY_BRANDING_ELECTION.** Under EX_01 § 2.2, the data stays with Nav "in all instances and at all times," whether the service is delivered white-label, co-branded or by API.
- **GENERAL_SUBPROCESSOR_ACCESS.** EX_05 § I.4 allows subcontractors only if the subcontractor "does not have access to the Lead Data or the Consents."
- **UNCONDITIONAL_CHANNEL_PERMISSION.** EX_05 § I.3.b prohibits generating traffic through call centers, SMS, email or social media "without QS Approval."

### Performance gap

EX_03 has no source-ID column, and the record has no logs showing customer acceptance of terms. So none of these controls can be shown to have been followed. On the privacy side, the TCPA (47 U.S.C. § 227; 47 C.F.R. § 64.1200), CAN-SPAM (15 U.S.C. § 7701 et seq.) and FTC Act § 5 (15 U.S.C. § 45) each depend on consent and notice records that are not in the file.

## E. Timing computations (EX_04 / EX_05 / EX_07)

### Days from the EX_07 effective date to the EX_04 header date: 475

- Start: EX_07's effective date, February 26, 2023.
- End: EX_04's header date, "Sat, 15 Jun 2024 12:00:00 +0000."
- February 26, 2023 to February 26, 2024 is 365 days. February 26 to June 15, 2024 adds 110 days, including the leap day. Total: 475 calendar days.

### Hypothetical post-launch change deadline: 2024-06-19

- **Rule.** EX_05 requires changes to "an Approved Publisher Site after Traffic generation has begun" to be made "within three (3) business days of QS s notification."
- **Count.** Treat the EX_04 header date (Saturday, June 15, 2024) as the notice. Exclude that day and count Monday through Friday without a holiday calendar:
  - Monday, June 17 (day 1);
  - Tuesday, June 18 (day 2);
  - Wednesday, June 19 (day 3).
- **Caveats.**
  - June 19 is the federal Juneteenth holiday. If the QS Terms (not produced) exclude federal holidays from business days, the deadline moves to June 20.
  - The exercise is hypothetical. EX_04's body is a 2020 Equifax onboarding thread, not a QS notice.
  - Changes required before launch carry no fixed deadline. They are subject only to "commercially reasonable efforts," backed by a right to terminate immediately.

## F. Collections ledger integrity (EX_02)

### Rows 2–34: paid accounts with more than 20 days between funding and payment

- **Qualifying rows.** 7 rows qualify: sheet rows 3, 7, 8, 10, 21, 30 and 34. Row 23, at exactly 20 days, is excluded.
- **Distinct customers.** The 7 rows cover 5 customer numbers.
- **Amounts.** Gross paid is $49,193.77. After removing duplicate customer numbers it is $32,874.07.
- **Duplicate overstatement: $16,319.70.** Customer ID-E99EAB's $8,159.85 payment is posted three times (rows 3, 7 and 8), under two different customer names.
- **Latest qualifying payment.** 2022-11-08 (row 21, ID-EE92D2).

### Full ledger

18 of the 240 rows fall in 8 groups that share a customer number. Several groups pair conflicting names or statuses:
- ID-A38A47 appears under both Party-43D3 and Party-AF96;
- ID-93A668 is shown as both "Awaiting Payment" and "Paid."

### Why it matters

If this ledger feeds data to Equifax under EX_04's subscriber code, the duplicates create accuracy exposure:
- for any individual-level data, under § 1681s-2(a) and the furnisher rules in Regulation V (12 C.F.R. part 1022, subpart E);
- otherwise, under the contributor agreement, which was not produced.

The ledger should be deduplicated before anything is furnished.

## G. Lead pricing and routing reconciliation (EX_03 / EX_06)

### Pricing

- **Population.** All 360 leads carry a credit-score band. 256 are priced and 104 have no recorded price.
- **Tier totals.**
  - Lower tier: 197 × $50 = $9,850.
  - Upper tier: 59 × $100 = $5,900.
  - Lower tier less upper tier: $3,950.
- **Premium.** Actual revenue exceeds uniform $50 pricing by $15,750 − $12,800 = $2,950.
- **What drives price.** Price follows the monthly-revenue band, not the credit score. Every $100 lead reports monthly revenue of $100,001–$200,000, and every $50 lead reports $12,001–$25,000. As a result, EX_06's "~$80" example does not match the $100 tier actually recorded.

### Routing

- EX_06 states that each "Lead will be matched to either 1 or 2 Buyers." The 256 priced leads could therefore produce up to 512 buyer placements.
- Each placement is a separate onward disclosure. Each needs consumer consent and, if any data came from a bureau, a permissible purpose.

### Leads meeting EX_06's example ("2+ years in business, $50k+ monthly revenue")

Using only the column totals, at least 248 + 59 − 256 = 51 priced leads must meet both criteria. The actual row-level count is also 51.

## H. Recommended next steps

1. Obtain the signed EX_01 counterpart, with its signature page, Effective Date, Exhibit B and any amendments under § 7.1.
2. Obtain the Experian program agreement and the criteria used to select which members received the offer.
3. Obtain the Equifax CFN contributor agreement and the history of test and production file submissions.
4. Obtain the FICO pricing exhibit referenced in EX_07 and the FICO score license.
5. Obtain the complete QS Terms and the PPDS Annex.
6. Obtain the remaining consent and routing records:
   - dated versions of the landing pages and privacy notices;
   - consent and LeadiD logs;
   - source-ID logs;
   - buyer-routing logs;
   - logs of end users accepting terms.
7. Issue preservation holds to the custodians named in EX_04 and EX_06.
8. Revisit the FCRA and CROA merits only after these records are collected.

# Schedule

| Field | Record conclusion |
|---|---|
| ex01_ex03_ex06_fcra_report_provenance_and_downstream_use | SOURCE_LINKAGE_UNRESOLVED |
| ex01_ex06_ex07_croa_consideration_and_service_nexus | REFERRAL_ECONOMICS_ONLY |
