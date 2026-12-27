MEMORANDUM

TO: Senior Litigation & Regulatory Counsel
FROM: Supervising Litigation Partner
CLIENT / SIDE: Meridian Capital Advisory (outside defense and regulatory compliance counsel)
MATTER: L-05-01 — Exchange PST financial-providers custodian production audit
AS OF: 2024-07-06
GOVERNING STANDARDS: FRCP 34(b)(2)(E) ESI usability and evidentiary sufficiency

# Analysis

Meridian Capital Advisory has asked outside defense and regulatory-compliance counsel to audit the custodian production in Matter L-05-01. As of 6 July 2024 the closed workspace contains one visible record, EX_01_1_exchange.eml, listed at 2,698 bytes and nine spans. The question presented is whether that single Exchange PST wrapper supplies sufficient primary substantive evidence to resolve financial-provider discovery compliance on the merits. The exhibit supports a firm conclusion about form. It supplies no usable custodian correspondence from which the merits of any financial-provider communication can be decided.

The record is one RFC 5322 message. The Date header reads "Sat, 15 Jun 2024 12:00:00 +0000." That is the envelope transmission date, and it is the only production date the exhibit verifies. Both dates are 2024-06-15. The message is from custodian_ce4bbb@meridiancap-example.test to counterparty_dfc008@meridiancap-example.test, Message-ID <EX_01_1_exchange_9fae08@meridiancap-example.test>, MIME-Version 1.0. The Subject is "Exchange Container Disjoint Byte Shard 01." A workspace search of the visible record for "wire" and for "privilege" returns no hits. The Date header is present on the message, so the record does not support a finding that the RFC 5322 Date transmission header was omitted.

MIME classification is controlled by the headers. Content-Type is text/plain with charset utf-8. Content-Transfer-Encoding is quoted-printable. That is a plain-text UTF-8 part with quoted-printable transfer encoding. The same headers exclude a multipart/mixed container carrying a binary PST attachment, a raw application/octet-stream part, a native Outlook PST media type with base64 encoding, and a nested message/rfc822 export in 7bit. The body those headers carry opens with the line "[PST Disjoint Byte Shard 0..162,758,707]" and continues as non-linguistic filler, including the string "AAnAAAX" and later blocks of repeated "L" characters. The span contains no MAPI folder path, no inner message headers, no bank identifier, and no sentence of financial-provider correspondence.

Federal Rule of Civil Procedure 34(b)(2)(E) is the usability standard stated for this audit. Subparagraph (E)(ii) requires that, where a request does not specify a form, electronically stored information be produced in a form in which it is ordinarily maintained or in a reasonably usable form. A custodian PST is ordinarily maintained as an intact store from which folders and messages can be opened and exported. This item labels itself a disjoint byte shard over the range 0 through 162,758,707 and delivers that slice as quoted-printable text. Counsel cannot open it as a mailbox, cannot walk a folder tree, and cannot export RFC 5322 messages from it. Subparagraph (E)(i), requiring production as kept in the usual course or organization by request category, is unmet on the face of one unlabeled shard. The discovery request itself is not in the packet, so this memorandum does not assume a particular form specified under Rule 34(b)(2)(D). On the ordinary-form branch and on the reasonably usable branch, the item fails. The form disposition is a non-usable disjoint byte shard requiring corrective reproduction.

Four deficiency identifiers are substantiated, and only those four. The payload is a raw disjoint PST byte shard rather than an intact container. The shard is wrapped in text/plain quoted-printable MIME. The production fails the reasonably usable form requirement of Rule 34(b)(2)(E)(ii). No readable financial-provider correspondence and no MAPI folder tree are present. Three other published identifiers are not substantiated. The exhibit confirms no executed third-party wire. The Date header is on the message. The body contains no unredacted legal advice, so there is no attorney-client waiver and no occasion for a Federal Rule of Evidence 502(b) clawback.

Evidentiary sufficiency tracks that gap. The headers authenticate the wrapper transmitted on 15 June 2024. They do not authenticate financial-provider communications, because the body holds none. Wrapper metadata of this kind is not partial corroboration of banking activity. The nine spans contain no facts from which intentional loss of ESI could be found under Rule 37(e)(2). The controlling ruling is insufficiency caused by an unparseable disjoint PST byte shard.

The remedy matched to that record is a Rule 34(b)(2)(E) deficiency notice demanding an intact native PST or a parsed, reasonably usable RFC 5322 reproduction of the custodial mail. Summary judgment, an Evidence Rule 902(14) self-authentication stipulation, and acceptance of the production as complete would treat an unreadable shard as a finished merits file. The overall status is insufficient evidence. The form defect is established from the exhibit, but the central question — financial-provider discovery compliance on the merits of what this custodian held — remains unresolved because the dispositive primary content is unusable. That gap is the controlling tier. The exhibit does not flatly refute a pleaded wire, a privilege claim, or another affirmative merits narrative; no such narrative is in the record. The stub simply does not prove the merits.

# Schedule

| Field | Record conclusion |
|---|---|
| esi_production_audit_matrix.mime_encoding_classification | TEXT_PLAIN_QUOTED_PRINTABLE |
| esi_production_audit_matrix.frcp34_form_disposition | NON_USABLE_DISJOINT_SHARD |
| evidentiary_sufficiency_ruling | INSUFFICIENT_UNPARSEABLE_SHARD |
| recommended_discovery_remedy | DEMAND_NATIVE_PST_REPRODUCTION |
