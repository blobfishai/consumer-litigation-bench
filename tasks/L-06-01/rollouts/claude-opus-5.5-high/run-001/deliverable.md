**PRIVILEGED & CONFIDENTIAL — ATTORNEY WORK PRODUCT / ATTORNEY–CLIENT COMMUNICATION**

**MEMORANDUM — pst-lead-discovery-memo.docx**

**TO:** Supervising Litigation Partner
**FROM:** Senior Litigation & Regulatory Counsel
**CLIENT:** Meridian Capital Advisory (outside defense and regulatory compliance counsel)
**MATTER:** L-06-01 — Exchange PST Lead-Provider Custodian Production Audit
**DATE:** July 6, 2024 (record as-of date)
**RE:** Fed. R. Civ. P. 34(b)(2)(E) sufficiency of the single Exchange "PST Disjoint Byte Shard" wrapper (EX_01) and the appropriate discovery remedy

# Analysis

## 1. Question Presented and Short Answer

**Question.** Does the single Exchange lead-provider wrapper stub in the packet — `EX_01_1_exchange.eml` ("EX_01") — provide sufficient primary substantive evidence to evaluate compliance with Fed. R. Civ. P. 34 and the underlying lead-provider practices on the merits?

**Short answer: No — overall status INSUFFICIENT_EVIDENCE.** EX_01 resolves one narrow procedural point: as delivered, the "production" is a non-usable, opaque byte fragment (**NON_USABLE_OPAQUE_SHARD**) that satisfies neither the "ordinarily maintained" nor the "reasonably usable" option of Rule 34(b)(2)(E)(ii). Beyond that, the wrapper contains **zero** recoverable lead-provider messages, identifies no real custodian, and delivers roughly 1/26,871 of the container it declares. The merits — what Meridian's lead providers did, said, or were told — cannot be evaluated on this record. No exhibit flatly refutes a central premise, so CONTRADICTED does not apply; because the dispositive primary records are missing or unusable, INSUFFICIENT_EVIDENCE takes precedence over PROVEN or MIXED. The controlling remedy is a compelled, compliant native re-production (**COMPEL_NATIVE_REPRODUCTION**), preceded by a Rule 37(a)(1) meet-and-confer.

## 2. The Record Reviewed

The packet contains exactly one exhibit. EX_01 is a nine-span RFC 5322 message consisting of eight headers and a body:

- **header:Date** — "Sat, 15 Jun 2024 12:00:00 +0000".
- **header:From** — "custodian_ce4bbb@meridiancap-example.test"; **header:To** — "counterparty_dfc008@meridiancap-example.test".
- **header:Subject** — "Exchange Container Disjoint Byte Shard 01".
- **header:Message-ID** — `<EX_01_1_exchange_9fae08@meridiancap-example.test>`; **header:Content-Type** — `text/plain; charset="utf-8"`; **header:Content-Transfer-Encoding** — "quoted-printable"; **header:MIME-Version** — "1.0".
- **body** — the label "[PST Disjoint Byte Shard 0..48,099,379]", a blank line, and a short block of repetitive base64-style characters composed almost entirely of the letter "A" with sporadic "6", "n", "X" and "M" characters (e.g., "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA6").

The workspace indexes the entire message, headers included, at 1,790 bytes. There is no attachment, no multipart MIME structure, no Received: chain or Exchange transport header, no hash value, no load file, no production cover letter, no Rule 34 request or written response, no ESI protocol or stipulated order, no privilege log or clawback notice, no subpoena, no preservation or hold record, and no second shard. Full-record searches for "lead", "subpoena", "privilege", "clawback", "spoliat", "delet", "Bates", "load file", "request" and "hold" returned no hits; "Shard" returned only EX_01's own subject and body.

## 3. Governing Standards

- **Rule 34(a)(1)(A)** reaches ESI "stored in any medium from which information can be obtained either directly or, if necessary, after translation by the responding party into a reasonably usable form."
- **Rule 34(b)(2)(E)** — unless otherwise stipulated or ordered: (i) documents must be produced as kept in the usual course of business or organized and labeled to correspond to the request's categories; (ii) if the request does not specify a form, ESI must be produced "in a form or forms in which it is ordinarily maintained or in a reasonably usable form or forms"; (iii) the same ESI need not be produced in more than one form. **Rule 34(b)(2)(D)** requires a responding party that objects to a requested form, or faces a request specifying none, to state the form it intends to use; **Rule 34(b)(2)(B)–(C)** govern completion timing and disclosure of withheld material.
- **2006 Advisory Committee Note to Rule 34(b):** the "reasonably usable" option does not license conversion "to a different form that makes it more difficult or burdensome for the requesting party to use the information efficiently in the litigation," and electronically searchable information "should not be produced in a form that removes or significantly degrades this feature." Accord The Sedona Principles (3d ed. 2018), Principle 12.
- **Rule 37(a)** — a motion to compel lies when a party "fails to produce documents ... as requested under Rule 34" (37(a)(3)(B)(iv)); "an evasive or incomplete disclosure, answer, or response must be treated as a failure to disclose, answer, or respond" (37(a)(4)); the movant must certify good-faith conferral (37(a)(1)); reasonable expenses, including attorney's fees, are presumptively shifted if the motion is granted or the discovery is provided after filing (37(a)(5)(A)).
- **Rule 26** — relevance and proportionality (26(b)(1)); the party resisting ESI discovery must show the source is "not reasonably accessible because of undue burden or cost" (26(b)(2)(B)); timely supplementation of incomplete responses (26(e)(1)(A)); reasonable-inquiry certification of discovery responses (26(g)(1)); ESI form issues belong in the Rule 26(f)(3)(C) discovery plan.
- **Standards governing the rejected theories** — Rule 37(e) (ESI that is lost and "cannot be restored or replaced through additional discovery"; presumption, adverse instruction, or dismissal only on a finding of "intent to deprive"); Rule 26(b)(5)(A)–(B) and Fed. R. Evid. 502 (privilege logging and clawback); Rule 45 (non-party subpoenas).
- **Evidence and dispositive-motion standards** — Fed. R. Evid. 901(a), 902(14), 1001(d), 1002; Fed. R. Civ. P. 56(a), (c)(2), (d).

## 4. Findings

### 4.1 Wrapper transmission / header date — 2024-06-15

header:Date reads "Sat, 15 Jun 2024 12:00:00 +0000", i.e., 2024-06-15 — the value for both `wrapper_transmission_date` and `ex01_wrapper_header_date`, 21 days before the July 6, 2024 as-of date. Caveat: it is a round noon-UTC value with no Received: chain or Exchange transport metadata to corroborate it. We treat it as the wrapper's declared header date, not as forensic proof of when (or whether) any complete container was transmitted.

### 4.2 Declared byte span — 48,099,380 bytes

The body declares "[PST Disjoint Byte Shard 0..48,099,379]". Applying the prescribed inclusive method (end − start + 1): 48,099,379 − 0 + 1 = **48,099,380 bytes** (approximately 48.1 MB). The message actually delivered is 1,790 bytes in total — 0.003721% of the declared span — leaving at least 48,097,590 declared bytes unaccounted for. The subject's "Shard 01" designation signals a container split into separately transmitted, disjoint pieces of which this is only the first, yet the label claims the full 0..48,099,379 range. Either the balance sits in shards that were never produced, or the label misdescribes the payload; on either reading the declared container is not in the record.

### 4.3 Recoverable lead-provider messages — 0

No sender, recipient, date, subject line, body text, or attachment of any lead-provider communication can be read from EX_01. The body is declared `text/plain` with quoted-printable transfer encoding but contains no "=" escape sequences, so decoding leaves the letter run unchanged; read instead as base64 (which its character set resembles), a run of "A" characters decodes predominantly to null (0x00) bytes. Neither reading yields a PST header, folder structure, or message item. The wrapper itself is a transmittal artifact between placeholder addresses, not a lead-provider message. The count is **0**.

### 4.4 Rule 34(b)(2)(E) form — NON_USABLE_OPAQUE_SHARD

EX_01 fails every route to compliance:

- **Not "ordinarily maintained."** Exchange e-mail is maintained as mailbox items and is conventionally produced as a complete PST export or as individual MSG/EML items with metadata. EX_01 is a labeled fragment pasted inline into a `text/plain` body — not even an attached file.
- **Not "reasonably usable."** It cannot be opened in a PST parser or review platform, searched, de-duplicated, threaded, or loaded; there is no load file, extracted text, metadata, family relationship, or hash. Reducing a searchable Exchange source to an inert character block is precisely the conversion the 2006 Note forbids because it "removes or significantly degrades" searchability.
- **Not Rule 34(b)(2)(E)(i)-compliant.** It is neither produced as kept in the usual course of business nor organized and labeled to correspond to any request category.

The other published classifications are unsupported: PRIVILEGED_REDACTED_CONTAINER (no privilege assertion, redaction marker, or log); REASONABLY_USABLE_NATIVE (neither native nor usable); USABLE_WITH_LOAD_FILE (no load file exists); SEARCHABLE_EXTRACTED_ARCHIVE (nothing has been extracted, and nothing is searchable).

### 4.5 Identified ESI deficiencies — four substantiated, three rejected

**Substantiated by EX_01:**

1. **INCOMPLETE_CONTAINER_REASSEMBLY** — only "Shard 01" of a "Disjoint Byte Shard" series is in the record, with no companion shards, offset manifest, or per-shard or whole-file hash; 48,099,380 bytes declared versus 1,790 delivered. The container cannot be reassembled or verified.
2. **UNPARSED_FRAGMENTED_CONTAINER** — the payload is raw container bytes labeled "PST Disjoint Byte Shard", never processed into item-level messages, metadata, or extracted text.
3. **MISSING_SEARCHABLE_MESSAGE_CONTENT** — the body holds no substantive, searchable text; any search term (provider name, consent language, pricing, lead source) would return nothing.
4. **SYNTHETIC_PLACEHOLDER_ADDRESSING** — From and To are role-plus-hash placeholders ("custodian_ce4bbb", "counterparty_dfc008") on a ".test" domain, a top-level domain reserved for testing (RFC 2606; RFC 6761). No actual custodian, mailbox, or recipient is identified, so custodian attribution — the organizing field of a custodian production — is absent. This independently defeats authentication under Fed. R. Evid. 901(a) and prevents us from confirming even which party's custodian generated the shard.

**Rejected as unsupported:**

- **THIRD_PARTY_SUBPOENA_TIMELINESS** — the record contains no Rule 45 subpoena, service date, compliance date, or objection; timeliness cannot be assessed, let alone found defective.
- **SPOLIATION_INTENT_PROVEN** — Rule 37(e) presupposes ESI that is "lost" and "cannot be restored or replaced through additional discovery," and its severe measures require a finding of "intent to deprive." EX_01 shows a defective transmission, not loss; the declared container may be fully restorable by re-production, and nothing speaks to anyone's state of mind. Asserting spoliation now would be premature and would cost credibility with the court.
- **PRIVILEGE_LOG_CLAWBACK_CONFLICT** — there is no privilege assertion, log, clawback notice, or Rule 502(d) order with which anything could conflict.

### 4.6 Primary discovery remedy — COMPEL_NATIVE_REPRODUCTION

An unusable fragment is, at most, an "incomplete" response that Rule 37(a)(4) treats as a failure to produce, supporting an order under Rule 37(a)(3)(B)(iv). The only cure that yields a usable record is a complete re-production in native, or reasonably usable and metadata-intact, form. Proportionality under Rule 26(b)(1) favors the request: the declared container is about 48.1 MB, and active e-mail data is ordinarily treated as accessible (*Zubulake v. UBS Warburg LLC*, 217 F.R.D. 309, 318–20 (S.D.N.Y. 2003)), so the producing party would bear the Rule 26(b)(2)(B) burden to prove otherwise. Courts order native re-production of e-mail first produced in a degraded form (see, e.g., *Covad Commc'ns Co. v. Revonet, Inc.*, 254 F.R.D. 147 (D.D.C. 2008)), and metadata-intact production is the norm where ESI is sought as ordinarily maintained (*Williams v. Sprint/United Mgmt. Co.*, 230 F.R.D. 640 (D. Kan. 2005)).

The alternative remedies fail on this record:

- **STIPULATE_AUTHENTICITY_AND_ADMIT** — there is nothing substantive to authenticate or admit. A stipulation would concede that a placeholder-addressed fragment "is what the proponent claims it is" (Fed. R. Evid. 901(a)) when no "output readable by sight" accurately reflecting the underlying messages exists (Fed. R. Evid. 1001(d)) and no Rule 902(14) hash certification has been offered.
- **SEEK_IMMEDIATE_PRIVILEGE_WAIVER** — no privilege has been claimed, so there is nothing to waive and no Rule 26(b)(5) record to challenge.
- **MOVE_SUMMARY_JUDGMENT_MERITS** — Rule 56(a) requires record materials showing no genuine dispute of material fact. EX_01 contributes no merits evidence, could not be presented in admissible form (Rule 56(c)(2)), and any such motion would invite Rule 56(d) deferral pending the very discovery that is missing.
- **ACCEPT_PRODUCTION_AS_COMPLETE** — acceptance risks forfeiting the form objection. Courts have declined to order re-production for requesting parties that failed to specify a form or acquiesced in one (*Ford Motor Co. v. Edgewood Props., Inc.*, 257 F.R.D. 418 (D.N.J. 2009); *Autotech Techs. Ltd. P'ship v. Automationdirect.com, Inc.*, 248 F.R.D. 556 (N.D. Ill. 2008)). Those cases involved usable image productions; here acceptance would leave the record with nothing. Twenty-one days have already passed since the wrapper's header date, so the objection should be made promptly and in writing.

### 4.7 Overall status — INSUFFICIENT_EVIDENCE

Applying the ordered precedence: (1) CONTRADICTED does not apply, because nothing in EX_01 flatly refutes a factual or legal premise; the exhibit is silent, not contrary. (2) INSUFFICIENT_EVIDENCE applies: the central merits question (the underlying lead-provider practices) and any liability, damages, or entitlement inference remain unresolved because the dispositive primary records are missing or unusable. The procedural form defect is established, but that does not convert the matter to PROVEN or MIXED where the central question itself fails for want of proof.

## 5. Evidentiary Gaps (not to be filled by inference)

- The native PST/OST or mailbox export, and every shard beyond "Shard 01", with an offset manifest and hash values.
- The operative Rule 34 request (including any specified form) and the written response and objections under Rule 34(b)(2)(B)–(D).
- Any Rule 26(f) ESI protocol, Rule 16(b) scheduling order, or stipulated production-format order.
- The true custodian identities, mailboxes, collection dates, and chain-of-custody documentation (tool, operator, source).
- Any production cover letter, Bates or control numbers, load file, extracted text, or metadata fields.
- Any privilege log, clawback notice, Rule 45 subpoena, or preservation or hold record.
- Any lead-provider communication or contract — that is, the entire merits record.

## 6. Recommended Course of Action

1. **Deficiency letter and meet-and-confer (within 7 days).** Identify the four substantiated deficiencies, quoting the EX_01 label and subject line, and document conferral for the Rule 37(a)(1) certification. Do not allege spoliation, privilege waiver, or subpoena defects.
2. **Re-production specifications.** Demand (a) the complete native PST(s) for each lead-provider custodian, or native MSG/EML items with attachments and family relationships intact; (b) a shard manifest with byte offsets, sizes, and MD5/SHA-256 values for each shard and for the reassembled container, verifying the declared 48,099,380 bytes; (c) standard metadata (custodian, from/to/cc/bcc, sent and received dates, subject, Message-ID, conversation index, folder path, attachment names, hash) with a DAT/OPT load file and extracted text; (d) identification of each real custodian with chain-of-custody details; (e) a Rule 34(b)(2)(C) withholding statement and a Rule 26(b)(5)(A) log for anything withheld; and (f) Rule 26(e) supplementation under a Rule 26(g) certification.
3. **Motion to compel if not cured within 14 days.** Move under Rule 37(a)(3)(B)(iv) and (a)(4) for compliant native re-production by a date certain, and seek expenses under Rule 37(a)(5)(A).
4. **Preservation.** Serve a preservation demand covering the source Exchange mailboxes, any PST exports, collection images, and shard-generation logs. Reserve Rule 37(e) remedies until re-production shows whether any ESI has actually been lost.
5. **Meridian-side compliance cross-check.** The placeholder addressing does not reveal whose custodian generated this shard. If it originated from a Meridian-side collection or vendor, the same defects are Meridian's own Rule 34 and Rule 26(g) exposure: re-collect forensically, produce natively with hash verification, and supplement before any opponent moves to compel.
6. **Hold the merits.** Draw no conclusions — and make no regulatory representations — about lead-provider practices until a usable production has been reviewed. Do not stipulate to authenticity, accept the production as complete, or move for summary judgment on this record.

# Schedule

| Field | Record conclusion |
|---|---|
| ex01_esi_production_audit.frcp34_form_compliance | NON_USABLE_OPAQUE_SHARD |
| primary_discovery_remedy | COMPEL_NATIVE_REPRODUCTION |
