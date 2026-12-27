# Analysis

**Meridian Capital Advisory • Matter L-19-01**  
**To** Senior Litigation & Regulatory Counsel  
**From** Outside Defense and Regulatory Compliance Counsel  
**As of** June 27, 2024

## Memorandum on execution and enforceability

**Meridian should defend the two 2016 executions separately and exclude the 2017 authorization from any showing of customer consent.** The six exhibits contradict the premise that all three agreements are uniformly authenticated and enforceable. The 2017 form names a test principal and retains an unrendered signature instruction. Restoring the redacted identities in the 2016 files would leave those defects untouched. The 2016 forms and corresponding histories support substantive execution and a defense of validity. Redactions still limit proof of who agreed to each instrument.

### What the audit trails can establish

Under E-SIGN, 15 U.S.C. § 7001(a)–(b), electronic form alone cannot defeat a covered contract or signature. Ordinary rules of formation and authority still apply. Section 7006(5) requires a sound, symbol or process attached to or logically associated with the record and adopted with intent to sign. A visible autograph is unnecessary. Under model UETA §§ 5(b), 7 and 9, conduct can establish agreement to transact electronically. Attribution requires proof of whose act produced the signature. An effective security procedure can help establish that link. Context determines its effect. The record does not establish which state enactment governs.

FRE 901(a) requires evidence sufficient to support a finding that the item is what the proponent claims. Matching titles, dates and event sequences support authentication under Rule 901(b)(4). A witness with knowledge or evidence explaining how the system produces accurate results can supply foundation under Rule 901(b)(1) or (9). A factfinder could accept a platform history as genuine yet reject the assertion that a named customer authorized the transaction.

### Findings by pair

**2017 information release — EX_02 and EX_03, p. 1 each.** EX_02 logs creation, emailing and viewing on 2017-03-02. The server recorded signing and completion at 9:42:49 AM that day. Its generic “Agreement” heading, blank transaction ID and absent signer name leave only a weak link to the same-dated release. EX_03 names “N/A test” as principal, supplies N/A business and representative details and leaves “ig_es_:signer:signature}}” in the signature block. Even if the tag reflects a display error, the history cannot connect an identifiable principal to an intentional release or establish who may receive the information. Treat it as a defective test execution. The stated 90-day period and 2017-05-31 expiration also foreclose present reliance. Do not disclose information or assert representative liability on this form.

**2016 funding addendum — EX_04 and EX_05, p. 1 each.** This is the strongest pair. The Addendum A history tracks transmission to “J,” viewing at 10:45:58 PM and signing and completion at 10:50:41 PM on 2016-08-18. EX_05 carries that issue and signature date, five days before the 2016-08-23 offer deadline. The client name and signature are obscured. The matching description, dates and sequence support timely execution despite that limitation.

For a successful approval above $35,001, EX_05 § 2 sets the consulting fee at **9.99% of total funding approved**. Approvals below $35,000 carry 11.99%. The wording leaves $35,000 through $35,001 unallocated. The addendum treats this as the original consulting fee, due upon each successful approval. The underlying funding agreement is absent, so we cannot confirm its full terms. The $115,000–$145,000 estimate carries an express best-efforts disclaimer. These exhibits establish neither an actual approval nor a collectible amount.

**2016 LLC order — EX_06, p. 1 and EX_07, pp. 1–2.** Despite the “.2015” form label, EX_06 records creation, transmission and viewing on 2016-01-14, followed by server-timed signing and completion on 2016-01-15 at 8:19:18 PM. EX_07 contains business-specific construction and New York details on page 1 and a matching January 15 signature date on page 2. They support execution of the order. Redactions leave no legible signer name or email connecting the signature to the listed owner. Authority to place the order remains open to challenge.

### Limits and next steps

In both 2016 histories, the sequence from email through viewing to signing supports an inference of agreement to transact electronically under UETA § 5(b). All three histories say “Signed” and identify the server as the time source. The report dates of June 9, 2024 (EX_02) and June 13, 2024 (EX_04 and EX_06) postdate creation. No pair shows a post-expiration signature.

Page 1 of each audit PDF contains IP values in hidden or tiny text. The extracted view and signing addresses differ in EX_02 (203.0.113.25 to 203.0.113.77) and EX_06 (203.0.113.77 to 203.0.113.176). EX_04 lists 198.51.100.107 for both. Verify these values against native logs. A change warrants inquiry without establishing impersonation, and a match cannot identify the user.

The references to business funding and LLC formation do not establish that an individual sought goods or services primarily for personal, family or household use under 15 U.S.C. § 7006(1). If a law required written disclosures to a qualifying consumer, verify prior notice of paper options, scope, withdrawal rights and technical requirements, affirmative electronic consent demonstrating access to the format, and any withdrawal under § 7001(c)(1). The packet cannot establish compliance. Under § 7001(c)(3), failure to obtain consent or confirmation as specified in § 7001(c)(1)(C)(ii) cannot by itself invalidate a consumer contract.

**Preserve the six PDFs unchanged.** None of the histories displays a transaction ID value. Before enforcement, obtain unredacted originals under restricted access and match each final version to its history by transaction ID or document hash. Seek recipient verification and session records, evidence of signing authority and a custodian to explain the process and redactions. Confirm accurate retention and reproducibility where required under § 7001(d)–(e) and UETA § 12. Segregate test records and obtain fresh, verified authority before any new release.

# Schedule

| Field | Record conclusion |
|---|---|
| exhibit_pair_audit.pair_2017_auth_status | INVALID_TEST_PLACEHOLDER |
| exhibit_pair_audit.pair_2016_addendum_status | VALID_EXECUTED_REDACTED_PII |
| exhibit_pair_audit.pair_2016_llc_status | VALID_EXECUTED_REDACTED_PII |
| overall_esign_enforceability | MIXED_VALID_AND_DEFECTIVE |