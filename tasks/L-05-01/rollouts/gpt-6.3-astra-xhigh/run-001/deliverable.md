# Analysis

**Meridian Capital Advisory | L-05-01 | Exchange PST custodian production audit**  
To Senior Litigation & Regulatory Counsel  
From Outside Defense and Regulatory Compliance Counsel  
As of July 6, 2024

**Keep financial-provider discovery open and demand a usable replacement.** The sole exhibit, EX_01_1_exchange.eml (EX_01), establishes a defect in the form of production. It supplies no reviewable custodian messages from which Meridian can assess what any financial provider sent or received, whether any required notice was given, or whether the production covers all responsive communications. The evidence is insufficient to resolve compliance on the merits.

## What the wrapper establishes

EX_01’s Date header reads “Sat, 15 Jun 2024 12:00:00 +0000” (header:Date). Record **2024-06-15** as the envelope transmission date and the production date for this item. Both entries rest on that single wrapper timestamp. It does not independently establish service, receipt, export time or the date of any underlying communication. The From and To fields identify custodian_ce4bbb@meridiancap-example.test and counterparty_dfc008@meridiancap-example.test (EX_01, header:From and header:To). Those addresses identify the wrapper’s endpoints only. Neither establishes participation by a financial provider in an underlying exchange.

The subject is “Exchange Container Disjoint Byte Shard 01” (EX_01, header:Subject). The MIME headers specify `text/plain; charset="utf-8"` and `quoted-printable` (EX_01, header:Content-Type and header:Content-Transfer-Encoding). The exhibit contains a single UTF-8 text part. There is no multipart boundary or separate native PST attachment. The body opens with “[PST Disjoint Byte Shard 0..162,758,707]” and continues with repetitive character strings (EX_01, body, opening line through end). The range is a label. It cannot verify that every indicated byte arrived or that the fragment can be reassembled. The shard as supplied exposes no MAPI folder tree, individual message headers, readable correspondence or linked attachments.

## Rule 34 and evidentiary limits

Absent a stipulation or court order, where the request specifies no form, Fed. R. Civ. P. 34(b)(2)(E)(ii) permits production in a form ordinarily maintained or a reasonably usable form. The packet contains no contrary direction. On that default standard, this fragment fails both alternatives. It preserves no accessible Exchange mailbox structure, and a reviewer cannot search by provider, trace a thread or match an attachment to its parent. Opening the outer email gives access only to the shard. Quoted-printable encoding can carry readable mail. Here, the text it conveys lacks the message structure and content needed for review.

The missing primary records preclude both confirmation and denial of a wire transfer or provider notice. Nothing readable shows privileged advice or its inadvertent disclosure. There is no basis for a waiver finding or clawback under Fed. R. Evid. 502(b). No certification under Fed. R. Evid. 902(14) links this fragment to an accurate copy of the source mailbox. The packet also fails to show that ESI subject to preservation was lost through a failure to take reasonable steps or cannot be restored or replaced through additional discovery. Fed. R. Civ. P. 37(e). It supplies no evidence of intent to deprive under Rule 37(e)(2). Reserve merits and sanctions positions pending correction.

## Corrective demand

Serve a Rule 34 deficiency notice identifying EX_01 by filename, subject and byte-range label. Request preservation of the source mailbox and export logs. Demand one complete, readable native PST or an equivalent set of parsed RFC 5322 messages retaining full headers, bodies, attachments, family links and folder paths. Rule 34(b)(2)(E)(iii) generally excuses producing the same ESI in multiple forms. The demand seeks a single usable production to cure the defect. Seek the custodian and date scope, source and export counts, an exception report and integrity hashes. Reconcile counts, test ingestion and sample message families before accepting completion. If the defect persists, confer in good faith and document the effort before seeking an order compelling production under Rule 37(a)(1) and (a)(3)(B)(iv).

# Schedule

| Field | Record conclusion |
|---|---|
| esi_production_audit_matrix.mime_encoding_classification | TEXT_PLAIN_QUOTED_PRINTABLE |
| esi_production_audit_matrix.frcp34_form_disposition | NON_USABLE_DISJOINT_SHARD |
| evidentiary_sufficiency_ruling | INSUFFICIENT_UNPARSEABLE_SHARD |
| recommended_discovery_remedy | DEMAND_NATIVE_PST_REPRODUCTION |