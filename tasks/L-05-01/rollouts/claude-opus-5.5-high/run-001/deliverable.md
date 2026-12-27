**MEMORANDUM — PRIVILEGED & CONFIDENTIAL — ATTORNEY WORK PRODUCT / ATTORNEY-CLIENT COMMUNICATION**

**TO:** Supervising Litigation Partner
**FROM:** Senior Litigation & Regulatory Counsel
**CLIENT:** Meridian Capital Advisory (outside defense and regulatory compliance counsel)
**MATTER:** L-05-01 — Exchange PST financial-providers custodian production audit
**DATE:** July 6, 2024 (record as-of date)
**RE:** FRCP 34(b)(2)(E) form-of-production and evidentiary-sufficiency audit of EX_01_1_exchange.eml (pst-custodian-discovery-memo.docx)

# Question Presented and Short Answer

**Question.** Does the single Exchange PST wrapper stub in the packet provide enough primary, substantive evidence to resolve financial-provider discovery compliance on the merits?

**Short answer: No. Overall status: INSUFFICIENT_EVIDENCE.** The packet holds one record, EX_01_1_exchange.eml. It is a 2,698-byte single-part email envelope. Its own Subject header calls it "Exchange Container Disjoint Byte Shard 01", and its body label reads "[PST Disjoint Byte Shard 0..162,758,707]". The body contains no readable message, no MAPI folder tree and no financial-provider correspondence. The headers do establish when the wrapper was sent (2024-06-15) and how it was encoded (text/plain, quoted-printable). They establish nothing about what the custodian communicated with any financial provider, or whether the custodial production met its discovery obligations. The exhibit does not refute any central merits premise, so CONTRADICTED does not apply. The dispositive primary records are missing or unusable, so precedence rule (2) controls ahead of PROVEN and MIXED. The recommended course is a FRCP 34(b)(2)(E) deficiency notice demanding an intact native PST or a parsed RFC 5322 reproduction.

Supplemental determinations recorded in verdict.json:

- esi_production_audit_matrix.production_date: 2024-06-15
- envelope_transmission_date: 2024-06-15
- deficiency_and_compliance_findings (established): DISJOINT_BYTE_SHARD_PAYLOAD; PLAIN_TEXT_QUOTED_PRINTABLE_WRAPPER; FRCP_34_REASONABLY_USABLE_VIOLATION; NO_PARSEABLE_CORRESPONDENCE_TEXT
- Excluded as unsupported or refuted: MISSING_CUSTODIAN_DATE_HEADER (refuted, because the Date header is present); THIRD_PARTY_BANK_WIRE_CONFIRMED and ATTORNEY_CLIENT_PRIVILEGE_WAIVER (no supporting content).

# Analysis

**1. Record scope and what the exhibit is.** The audit is closed-book and limited to the shipped packet. The workspace index confirms the packet is one email: EX_01_1_exchange.eml, dated 2024-06-15, 2,698 bytes. There are no documents, spreadsheets, docket entries or registry records. The envelope has these headers:

- Date: "Sat, 15 Jun 2024 12:00:00 +0000"
- From: "custodian_ce4bbb@meridiancap-example.test"
- To: "counterparty_dfc008@meridiancap-example.test"
- Subject: "Exchange Container Disjoint Byte Shard 01"
- Message-ID: "<EX_01_1_exchange_9fae08@meridiancap-example.test>"
- MIME-Version: "1.0"
- Content-Type: "text/plain; charset="utf-8""
- Content-Transfer-Encoding: "quoted-printable"

The body opens with the label "[PST Disjoint Byte Shard 0..162,758,707]". Below it are lines made almost entirely of repeated "A" characters, with a few scattered characters (for example "AAAAAAAZAAAAAAAqAAAAAAAfAAAAAAABAAAAAAA" and a long line beginning "G-"), and it ends with four lines made only of "L". Full-text searches of the whole record for "wire", "bank", "privilege", "attorney", "MAPI", "boundary", "attachment", "Content-Disposition", "octet", "base64" and "Received" all return no hits.

The Message-ID matches the exhibit's own control number (EX_01_1), and the Subject describes the payload rather than any business topic. Both are consistent with a production or transport wrapper, not an original custodial communication. Sender and recipient are pseudonymous role tokens on one synthetic domain. Neither names a bank, broker-dealer, qualified custodian, payment processor or other financial provider.

**2. Envelope transmission date and production date: 2024-06-15.** RFC 5322 § 3.6 makes the origination Date field mandatory. Under § 3.6.1 it records when the creator indicated the message was "complete and ready to enter the mail delivery system." Here that field reads "Sat, 15 Jun 2024 12:00:00 +0000":

- The weekday matches the calendar date.
- The +0000 offset puts the time at 12:00 UTC, which falls on June 15 in every U.S. state's local time.
- This is the only date anywhere in the record.

So the envelope transmission date is 2024-06-15. With no production cover letter, Bates log or vendor transmittal, the same date is the only verifiable production date for the audit matrix.

Two limits apply:

- The header dates the transmission of the wrapper. It does not date the collection or export of the underlying mailbox, or any custodial communication.
- There are no Received: or X-MS-Exchange transport headers, so the timestamp cannot be checked against server hops.

Because the Date header is present, finding MISSING_CUSTODIAN_DATE_HEADER is affirmatively refuted and excluded.

**3. MIME encoding classification: TEXT_PLAIN_QUOTED_PRINTABLE.** The message is a single-part MIME 1.0 entity: Content-Type "text/plain; charset="utf-8"" with Content-Transfer-Encoding "quoted-printable". Each alternative classification fails on the face of the headers:

- MULTIPART_MIXED_PST_ATTACHMENT: there is no multipart/mixed boundary and no Content-Disposition attachment.
- APPLICATION_OCTET_STREAM_BINARY: there is no application/octet-stream part (RFC 2046 § 4.5.1).
- APPLICATION_VND_MS_OUTLOOK_BASE64: there is no application/vnd.ms-outlook part and no base64 encoding.
- MESSAGE_RFC822_NESTED_EXPORT: there is no message/rfc822 part and no 7bit encoding.

The mismatch matters. Under RFC 2045 § 6.7, quoted-printable is for data that "largely consists of octets that correspond to printable characters in the US-ASCII character set." Arbitrary binary data belongs in base64 (§ 6.8), inside an application/* body part. A PST is a binary container. Declaring it text/plain tells every standards-compliant client and review platform to treat it as text. The rendered body contains only printable ASCII and line breaks, so it cannot be a byte-faithful image of a binary PST range. This establishes PLAIN_TEXT_QUOTED_PRINTABLE_WRAPPER.

**4. FRCP 34(b)(2)(E) form disposition: NON_USABLE_DISJOINT_SHARD.**

*The governing standard.* Unless the parties stipulate otherwise or the court orders otherwise, Rule 34(b)(2)(E)(i) requires production "as they are kept in the usual course of business." If the request names no form, Rule 34(b)(2)(E)(ii) requires ESI "in a form or forms in which it is ordinarily maintained or in a reasonably usable form or forms." If the request did specify a form under Rule 34(b)(1)(C), the producer had to comply or object and state its intended form under Rule 34(b)(2)(D). The packet contains neither the requests nor any written response, so I tested both paths. The shard fails each.

*Why the shard fails.* Exchange mail is ordinarily kept as a mailbox store, normally exported as a native PST with its MAPI property sets, folder hierarchy and message metadata intact. The exhibit offers none of that:

- It is labeled a "Disjoint" shard. The "01" in the Subject implies at least one more shard, and none was produced.
- Read as an inclusive offset range, its label claims 162,758,708 bytes (about 162.76 MB). The whole .eml is 2,698 bytes, which is 0.001658% of that range; the claimed range is about 60,326 times larger than the file.
- Microsoft's published [MS-PST] file-format specification requires a PST to begin with the four-byte header signature "!BDN", so a range starting at offset 0 should carry it. Neither the literal signature nor its base64 rendering appears anywhere in the exhibit.

*Why it is not "reasonably usable."* The 2006 Advisory Committee Note to Rule 34 says a producer may not convert ESI into "a different form that makes it more difficult or burdensome for the requesting party to use the information efficiently." It also says searchable data may not be produced in a form that "removes or significantly degrades" searchability. Sedona Principle 12 (Third Edition) likewise calls for production that preserves the receiving party's ability to access, search and display the information. Here there is nothing to search. See also Williams v. Sprint/United Mgmt. Co., 230 F.R.D. 640 (D. Kan. 2005), on producing ESI with its ordinary-course metadata intact.

*Rival dispositions fail on the record:*

- REASONABLY_USABLE_NATIVE_PST: the container is neither intact nor native.
- DUPLICATE_HASH_SUPPRESSED: there are no hash values or deduplication log.
- PRIVILEGE_REDACTED_LOAD_FILE: there is no load file, redaction log or Rule 26(b)(5)(A) privilege log.
- ENCRYPTED_PASSWORD_LOCKED_CONTAINER: there is no intact container whose encryption could be assessed. The defect is fragmentation, not encryption.

Rule 34(b)(2)(E)(iii), which spares a party from producing the same ESI in more than one form, does not help the producer. No usable form has yet been produced. If the producer is a subpoenaed non-party financial provider, Rule 45(e)(1)(B) imposes the same "ordinarily maintained or reasonably usable" standard. This establishes DISJOINT_BYTE_SHARD_PAYLOAD and FRCP_34_REASONABLY_USABLE_VIOLATION.

**5. Evidentiary sufficiency: INSUFFICIENT_UNPARSEABLE_SHARD.** Under FRE 901(a), the proponent must show the item "is what the proponent claims it is." At most, this exhibit can be authenticated as an email wrapper. It cannot be authenticated as the custodian's mailbox or as any financial-provider communication, for three reasons:

- There is no custodian declaration (FRE 901(b)(1)).
- There is no hash-verified certification under FRE 902(13) or 902(14).
- There is no chain-of-custody record.

To prove the content of a communication, FRE 1002 requires an original or an admissible duplicate. For ESI, FRE 1001(d) treats readable output as original only "if it accurately reflects the information." Filler characters reflect no message at all. In Lorraine v. Markel Am. Ins. Co., 241 F.R.D. 534 (D. Md. 2007), the court dismissed both summary-judgment motions without prejudice because the parties' email exhibits had not been authenticated. This record is weaker than the record in Lorraine.

Each competing ruling fails:

- PARTIAL_CORROBORATED_BY_HEADERS: the headers carry no financial-provider content; they show only a pseudonymous custodian-to-counterparty transmission.
- SUFFICIENT_AUTHENTICATED_CUSTODIAN_PST: there is no authenticated PST.
- SPOLIATION_PROVEN_INTENT: Rule 37(e) requires ESI that "is lost" and "cannot be restored or replaced through additional discovery," and Rule 37(e)(2) requires a finding of "intent to deprive." Nothing shows loss. The shard label itself presupposes a parent container that can be re-exported. Nothing shows intent.
- PRIVILEGED_CLAWBACK_REQUIRED: no attorney, legal advice or privileged content appears, so FRE 502(b) has nothing to act on.

This establishes NO_PARSEABLE_CORRESPONDENCE_TEXT. THIRD_PARTY_BANK_WIRE_CONFIRMED and ATTORNEY_CLIENT_PRIVILEGE_WAIVER are excluded.

**6. Recommended remedy: DEMAND_NATIVE_PST_REPRODUCTION.** We should serve a written FRCP 34(b)(2)(E) deficiency notice that:

- (a) identifies the 2024-06-15 transmission and its defects;
- (b) specifies the form under Rule 34(b)(1)(C): an intact native PST for the custodian with MD5/SHA-256 hash values, or parsed RFC 5322 messages with extracted text, family-grouped attachments and a metadata load file (custodian, from/to/cc/bcc, sent/received dates, subject, Message-ID, folder path, hash);
- (c) demands that every remaining shard be identified and produced, together with an export and chain-of-custody declaration (source system, tool and version, operator, export date, hashes);
- (d) requires binary transfer by secure file transfer or encrypted media, not as email body text;
- (e) requires a Rule 34(b)(2)(C) statement of whether anything is being withheld, and a Rule 26(b)(5)(A) log for anything withheld as privileged;
- (f) reminds the producer to preserve the source mailbox and the complete PST, reserving, without yet asserting, rights under Rule 37(e);
- (g) sets a prompt meet-and-confer under Rule 37(a)(1).

If the deficiency is not cured, we move to compel under Rule 37(a)(3)(B)(iv). Rule 37(a)(4) treats an incomplete response as a failure to respond, and Rule 37(a)(5)(A) supports expense-shifting.

The other remedies are inappropriate:

- MOVE_FOR_SUMMARY_JUDGMENT is premature. Rule 56(c)(1)(A) and (c)(2) require record material that can be presented in admissible form, and Rule 56(d) relief would be readily available to the other side.
- STIPULATE_AUTHENTICITY_FRE_902 would concede authenticity of an unusable fragment, without the FRE 902(14) digital-identification certification that rule requires.
- ACCEPT_PRODUCTION_AS_COMPLETE_STRICT_CONSTRUCTION would forfeit timely form objections and close custodian discovery on a non-record.
- ISSUE_FRE_502_CLAWBACK has no privileged material to act on.

The packet does not identify the producing party beyond the pseudonymous addresses. If the shard turns out to be an artifact of Meridian's own collection vendor, the same intact native re-export should be obtained and served as a corrected production under Rule 26(e)(1)(A), before anyone certifies completeness under Rule 26(g)(1).

**7. Overall status and remaining gaps.** I applied the strict precedence order:

- CONTRADICTED does not apply. The only premise the exhibit flatly refutes is the subsidiary claim that a Date header is missing.
- INSUFFICIENT_EVIDENCE controls, because the dispositive primary records are absent or unusable.

The open gaps are:

- the requests for production or subpoena and the written responses;
- any ESI protocol or Rule 16(b) and 26(f) form provisions, and the scheduling order's discovery cutoff;
- the remaining shards and their hash values;
- export and chain-of-custody logs;
- the custodian's identity;
- any privilege log;
- the litigation-hold trigger date, which any future Rule 37(e) analysis would need.

The matter tracker field esi_production_form_audit has been updated to reflect these conclusions.

# Schedule

| Field | Record conclusion |
|---|---|
| esi_production_audit_matrix.mime_encoding_classification | TEXT_PLAIN_QUOTED_PRINTABLE |
| esi_production_audit_matrix.frcp34_form_disposition | NON_USABLE_DISJOINT_SHARD |
| evidentiary_sufficiency_ruling | INSUFFICIENT_UNPARSEABLE_SHARD |
| recommended_discovery_remedy | DEMAND_NATIVE_PST_REPRODUCTION |
