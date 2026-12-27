**PRIVILEGED & CONFIDENTIAL — ATTORNEY WORK PRODUCT / ATTORNEY-CLIENT COMMUNICATION**

**Deliverable:** esign-contract-audit.docx
**TO:** Supervising Litigation Partner
**FROM:** Senior Litigation & Regulatory Counsel
**CLIENT / SIDE:** Meridian Capital Advisory (defense and regulatory compliance counsel)
**MATTER:** L-19-01 — Consumer contract execution, e-signature authentication, and enforceability audit (three document pairs)
**AS OF:** June 27, 2024
**RECORD REVIEWED:** EX_02_record.pdf through EX_07_record.pdf (six exhibits). The workspace contains no docket, mail, registry, or spreadsheet records.

# Analysis

## 1. Short answer

No. The six exhibits do not show uniform authentication and enforceability across the three document pairs, so the premise of the overarching question is **CONTRADICTED**.

- **2016 Addendum A (EX_04 audit report / EX_05 addendum)** and **2016 LLC Order Form (EX_06 audit report / EX_07 form)** are substantively executed. In each, the server-timestamped e-signature date matches the date stamp on the document's face. Party identifiers are redacted, so both are classified `VALID_EXECUTED_REDACTED_PII`.
- **2017 Authorization to Provide and Release Information (EX_02 audit report / EX_03 authorization)** is a test/placeholder execution:
  - every party field reads "N/A";
  - the signatory is "N/A test";
  - the signature block shows an unrendered e-sign text tag, "ig_es_:signer:signature}}".
  
  EX_02 nevertheless reports the record as "Signed" on 2017-03-02. Classification: `INVALID_TEST_PLACEHOLDER`.
- Overall enforceability classification: `MIXED_VALID_AND_DEFECTIVE`.

## 2. Governing standards

**ESIGN and UETA.** ESIGN provides that a signature, contract, or record "may not be denied legal effect, validity, or enforceability solely because it is in electronic form" (15 U.S.C. § 7001(a)(1)–(2)). UETA § 7 says the same. Neither statute supplies the substantive elements of a signature:

- **Definition.** An "electronic signature" is an electronic sound, symbol, or process "attached to or logically associated with" a record and "executed or adopted by a person with the intent to sign the record" (15 U.S.C. § 7006(5); UETA § 2(8)).
- **Attribution.** The signature must be attributable to the person to be bound — it must be "the act of the person," which "may be shown in any manner, including a showing of the efficacy of any security procedure" (UETA § 9(a)).
- **Agreement to transact electronically.** UETA applies only between parties that agreed to transact electronically, which may be inferred from context and conduct (UETA § 5(b)).
- **Admissibility.** UETA § 13 bars excluding a record solely because it is electronic.
- **Retention.** Under ESIGN § 7001(e), an electronic record's legal effect may be denied if it cannot be retained and accurately reproduced. The platform's regeneration of all three audit reports in June 2024 is evidence of retention.

**Choice of law.**

- *New York.* EX_07 lists New York addresses. New York has not enacted UETA; its Electronic Signatures and Records Act (N.Y. State Tech. Law § 301 et seq.) applies instead.
- *California.* EX_05 and EX_07 each end with a "CA" footer, which suggests a California nexus. California's UETA (Cal. Civ. Code § 1633.1 et seq.) contains the same attribution rule at § 1633.9.
- *Federal.* ESIGN applies to transactions in interstate commerce in any event.

**Authentication.** Fed. R. Evid. 901(a) requires "evidence sufficient to support a finding that the item is what the proponent claims it is." For platform-generated records, the usual routes are:

- a witness with knowledge (Rule 901(b)(1));
- distinctive characteristics (Rule 901(b)(4));
- evidence of a process or system that produces an accurate result (Rule 901(b)(9));
- certification under Rules 902(11) or 902(13);
- business-records treatment of the audit log under Rule 803(6).

See *Lorraine v. Markel Am. Ins. Co.*, 241 F.R.D. 534 (D. Md. 2007).

**Case law.** E-signature authentication fails on conclusory foundations — *Ruiz v. Moss Bros. Auto Grp., Inc.*, 232 Cal. App. 4th 836 (2014); *Fabian v. Renovate Am., Inc.*, 42 Cal. App. 5th 1062 (2019). It succeeds when a declarant explains the credentials, timestamps, and process — *Espejo v. S. Cal. Permanente Med. Grp.*, 246 Cal. App. 4th 1047 (2016).

**Takeaway.** A platform's "Status: Signed" proves that a signing process ran. It does not prove that an identifiable consumer adopted the record.

## 3. Pair 1 — 2017 Authorization (EX_02 / EX_03): defective test record

**Audit trail (EX_02).**

- **Status and date:** "Created: 2017-03-02," "Status: Signed," and "Signature Date: 2017-03-02 - 9:42:49 AM - Time Source: server."
- **Timing:** the whole lifecycle took 61 seconds — created 9:41:48 AM, emailed 9:41:51 AM, viewed 9:42:26 AM, signed and completed 9:42:49 AM. Only 23 seconds passed between view and signature.
- **Blank fields:** "By:", the creator, recipient, viewer, and signer names, and the Transaction ID.
- **IP addresses:** the text layer logs three different addresses — creation 203.0.113.50, view 203.0.113.25, signature 203.0.113.77.

**The authorization itself (EX_03).**

- **Party fields:** every one is "N/A" — Business Name, Business Principal Name, "Name of Authorized Representative: N/A N/A," both phone numbers, and the email address.
- **Grant:** "I ,N/A test (Business Principal Name), hereby authorize LLC to release…."
- **Signature block:** "N/A test ig_es_:signer:signature}}." This is a raw e-sign text tag (`{{sig_es_:signer:signature}}` syntax) that was never converted into a signature field, so no signature image or adopted name was ever placed on the record.

**Legal analysis.**

- **No signature, no attribution.** With no identifiable natural person or business, nothing shows "intent to sign" by "a person" (§ 7006(5)), and UETA § 9 attribution is impossible. The log shows only that an anonymous process completed.
- **No operative content.** The instrument names no principal, business, or representative. Its third-party payment-default liability and indemnification clauses bind no one.
- **Lapsed in any event.** By its own terms the authorization expired "5/31/2017." That is exactly 90 days after 03/02/2017, consistent with the AUTHORIZATION PERIOD clause.
- **Authentication.** Under Rule 901, Meridian could authenticate EX_03 only as what it is — a test transaction.

**Alternative classifications rejected.**

- *Unsigned draft:* rejected, because EX_02 records a completed, server-timestamped signing event.
- *Expired-offer execution:* rejected, because the record was signed on its issue date, well before 5/31/2017.

**Conclusion.** `INVALID_TEST_PLACEHOLDER`; **defective_auth_esign_date = 2017-03-02**.

## 4. Pair 2 — 2016 Addendum A (EX_04 / EX_05): valid execution with redacted PII

**Addendum terms (EX_05).**

- **Dates:** "Issue Date: 8/18/2016" and "Offer Valid Until: 08/23/2016."
- **Funding estimate:** $115,000–$145,000 across five unsecured cards at 0%–4.99% introductory APR.
- **Redactions:** client name, signature image, and "Approved by" name.
- **Face date stamp:** "Aug 18, 2016."

**Audit trail (EX_04, Final Audit Report 2024-06-13).**

- created by Underwriting Department at 10:38:38 PM;
- emailed to "J" at 10:42:08 PM;
- viewed by J at 10:45:58 PM;
- "Signature Date: 2016-08-18 - 10:50:41 PM - Time Source: server," with completion at the same second.

The lifecycle took 12 minutes 3 seconds (723 seconds). The view and signature events came from the same IP (198.51.100.107). That device continuity supports attribution under Rule 901(b)(4)/(9) and UETA § 9.

**Timing.** The addendum was signed five days before the 08/23/2016 expiration, so both expired-offer execution and post-expiration signature are refuted. **addendum_offer_expiration_date = 2016-08-23.**

**Fee tiers.** EX_05 sets two consulting-fee tiers:

- **Lower tier:** 9.99% of Total Funding Approved where approval is "above $35,001."
- **High tier:** 11.99% of Total Funding Approved where approval is "below $35,000."

The high-tier fee is **11.99 percentage points**, 2.00 points above the lower tier. On the $115,000–$145,000 estimate, the 9.99% tier implies fees of $11,488.50–$14,485.50. The 11.99% tier yields at most $4,196.50, at a $35,000 approval.

**Drafting risks.** Two ambiguities would be construed against Meridian as drafter (contra proferentem):

1. **Tier gap.** Approvals between $35,000.01 and $35,001.00 fall in neither tier.
2. **Per-card fee risk.** Fees are "due upon successful approval of each individual funding approval." A borrower could argue that each card approved for less than $35,000 carries 11.99%. The tier test is tied to "Total Funding Approved," so invoicing each card at 11.99% would be hard to defend. Invoices should be audited against the total-funding test.

**Conclusion.** `VALID_EXECUTED_REDACTED_PII`. Two caveats:

- The signer appears only as "J," so the produced copies cannot tie the signature to a named client without unredacted native files.
- The "original Funding Estimate Agreement signed by Client" that the addendum modifies is not in the record.

## 5. Pair 3 — 2016 LLC Order Form (EX_06 / EX_07): valid execution with redacted PII

**Audit trail (EX_06).**

- created by Underwriting Department on 2016-01-14 at 9:24:50 PM, from 198.51.100.225 (the same creator IP as in EX_04);
- email viewed at 10:43:42 PM, from 203.0.113.77;
- "Signature Date: 2016-01-15 - 8:19:18 PM - Time Source: server," from 203.0.113.176, with completion at the same second.

From view to signature took 21 h 35 m 36 s; from creation to signature, 22 h 54 m 28 s.

**The form (EX_07).**

- **Completed with entity-specific data rather than placeholders:** "Preferred Name: Entity-PREF-01 construction construction company," a New York shipping address, the business description "Construction," an annual meeting date of "February 4th," and a fiscal year end of 12/31/16.
- **Redacted or blank:** officer and member names, phone, email, EIN, and addresses.
- **Signature page:** e-sign date stamp "(Jan 15, 2016)," matching the audit log.

**No offer-expiration issue.** "LLC Order Form.2015" is a template-version label, not an expiration, and the form states no expiration date.

**Different view and signing IPs.** This is common — for example, a different device the next day — and does not defeat validity, because attribution "may be shown in any manner." It does mean IP continuity cannot serve as the attribution link here.

**Forensic follow-up.** The view IP 203.0.113.77 is also the *signing* IP on the 2017 test record (EX_02). If that address belongs to Meridian, we should expect the question of who opened the client's January 2016 signing email.

**Conclusion.** `VALID_EXECUTED_REDACTED_PII`; **llc_order_esign_date = 2016-01-15**.

## 6. Execution-defect screen

**Substantiated:**

- **`REDACTED_PARTY_IDENTIFIERS`**: blank party fields and Transaction IDs in EX_02, EX_04, and EX_06; the signer shown only as "J" in EX_04; blank client and approver names in EX_05; and redacted names, phone, and email in EX_07.
- **`UNRENDERED_ESIGN_TEMPLATE_TAG`**: the signature block of EX_03.
- **`TEST_PLACEHOLDER_SIGNER_IDENTITY`**: "N/A test" and N/A entity fields on a record EX_02 reports as "Signed."
- **`CROSS_IP_VIEW_AND_SIGN_EVENTS`**: EX_02 (view 203.0.113.25, signature 203.0.113.77) and EX_06 (view 203.0.113.77, signature 203.0.113.176). Not present in EX_04, where both events came from 198.51.100.107.

**Refuted:**

- **`BACKDATED_AUDIT_REPORT_GENERATION`**: the reports are dated 2024-06-09 and 2024-06-13, years after the documents were created (2016-01-14, 2016-08-18, and 2017-03-02).
- **`POST_EXPIRATION_SIGNATURE`**: every signature predates any stated expiration.
- **`MISSING_SERVER_TIME_SOURCE`**: every signature line states "Time Source: server."

**Hidden-text check.** Page-layer inspection shows some text rendered as white or tiny type: the IP values, EX_03's title and its ", 2017)" fragment, and EX_05's table header. This is consistent with the documents' formatting; none of it contradicts the visible text or contains instructions. The IP values should still be confirmed against native audit logs before Meridian relies on them.

## 7. Overall determination

- **Enforceability classification: `MIXED_VALID_AND_DEFECTIVE`.** Two agreements are executed and can be authenticated on a proper foundation; the 2017 authorization is a defective test record.
- **Status: CONTRADICTED.** Under the ordered precedence, CONTRADICTED is tested first, and EX_03 flatly refutes the premise that every executed pair is uniformly authenticated and enforceable.
- **Why not INSUFFICIENT_EVIDENCE.** Each pair includes both its primary instrument and its audit trail. The redactions affect later proof of identity, not the classification itself.
- **Why not PROVEN or MIXED.** PROVEN is unavailable because uniformity is refuted. MIXED ranks below CONTRADICTED; the split outcome is captured in the field-level classification above.

## 8. Gaps and recommended actions

1. **Native records.** Obtain unredacted native PDFs and audit logs, including Transaction IDs, signer emails, and time-zone designators (no timestamp in the record carries one). Support them with a Rule 902(11)/(13) certification and a process declaration as detailed as the one in *Espejo*.
2. **EX_03.** Do not rely on it in any filing. Determine whether a real (non-test) authorization exists for the actual client, and preserve the test-transaction data under a litigation hold.
3. **Missing base agreements.** Locate the base Funding Estimate Agreement and the Verification Questionnaire Agreement. EX_05 and EX_03 refer to them, but neither is in the record.
4. **ESIGN consumer consent (15 U.S.C. § 7001(c)).**
   - The record contains no consumer consent or disclosure record.
   - Under § 7001(c)(3), failing to obtain confirmation of consent does not by itself deny a contract's effectiveness.
   - Section 7001(c) may not apply at all. These appear to be business-purpose transactions (business funding; formation of a construction LLC). Under § 7006(1), a "consumer" is an individual who obtains products or services used primarily for personal, family, or household purposes.
5. **IP ownership and invoicing.** Determine who controls 203.0.113.77, and audit Addendum A invoicing against the total-funding tier test.

# Schedule

| Field | Record conclusion |
|---|---|
| exhibit_pair_audit.pair_2017_auth_status | INVALID_TEST_PLACEHOLDER |
| exhibit_pair_audit.pair_2016_addendum_status | VALID_EXECUTED_REDACTED_PII |
| exhibit_pair_audit.pair_2016_llc_status | VALID_EXECUTED_REDACTED_PII |
| overall_esign_enforceability | MIXED_VALID_AND_DEFECTIVE |
