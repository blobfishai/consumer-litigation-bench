# Analysis

**Meridian Capital Advisory | L-06-01 | July 6, 2024**  
**To** Senior Litigation & Regulatory Counsel  
**From** Outside Defense and Regulatory Compliance Counsel  
**Re** Exchange PST production for the lead-provider custodian

**Recommendation.** Seek a complete, usable production of the responsive email. If a good-faith conference fails to secure a cure, move to compel native reproduction. The sole exhibit, EX_01_1_exchange.eml (EX_01), yields **zero recoverable lead-provider messages**. It establishes a defect in the form supplied. The evidence remains insufficient to determine compliance across the discovery response or to assess Meridian’s lead practices on the merits.

**What the wrapper proves.** EX_01’s Date header reads “Sat, 15 Jun 2024 12:00:00 +0000.” Both the header date and the reported wrapper transmission date are **2024-06-15**. That timestamp dates only the wrapper. It establishes neither receipt nor the timing of any underlying correspondence. The From and To fields identify “custodian_ce4bbb@meridiancap-example.test” and “counterparty_dfc008@meridiancap-example.test.” These synthetic placeholders cannot identify the actual custodian or a lead provider. The Message-ID identifies only this wrapper.

The Subject reads “Exchange Container Disjoint Byte Shard 01.” The range appears in the opening line of the body, “[PST Disjoint Byte Shard 0..48,099,379]” (EX_01, Subject and body, line 1). Counting both endpoints gives **48,099,379 − 0 + 1 = 48,099,380 bytes**. This is a declared span. It does not verify the bytes delivered, the full PST size or the number of parts needed for reassembly.

EX_01 declares a UTF-8 text/plain body with quoted-printable transfer encoding (Content-Type and Content-Transfer-Encoding headers). Repetitive character strings follow the range label (body, lines 3 onward). The fragment remains unparsed and reassembly is incomplete. The packet contains no companion parts, reassembly map or functioning archive. No underlying message headers, searchable bodies or linked attachments are available for review. Searching the wrapper reaches only its own text. A load file alone cannot supply the missing correspondence. The zero count measures recovery from this exhibit alone. It cannot establish that no provider communications existed or support conclusions about lead sourcing, consent or use.

**Production standard.** Under Fed. R. Civ. P. 34(b)(1)(C) and (b)(2)(D), check the form requested and any objection or statement of intended form. No request, response, stipulation or order appears here. Absent a contrary stipulation or order, Rule 34(b)(2)(E)(i) requires production as kept in the usual course or organization and labeling by request category. If the request specifies no form, subdivision (ii) permits ESI as ordinarily maintained or in a reasonably usable form. A shard number supplies neither mailbox organization nor a request mapping. Nothing shows that the custodian ordinarily maintained mail as isolated text fragments. Counsel cannot open individual messages, search their contents or trace attachments to parents. The fragment therefore fails the practical usability test for the requested mail. Subdivision (iii) generally excuses producing the same ESI in multiple forms. The proposed cure seeks one usable production. A native PST would preserve the mailbox structure, though the rule does not invariably require native format.

**Proportionate cure.** Preserve EX_01 unchanged and request preservation of the source mailbox, PST, all parts and export logs. Confirm the request’s scope, the producer’s possession, custody or control, and any governing form agreement. At the Rule 37(a)(1) conference, seek a deadline for a verified, reassembled native PST limited to responsive, nonprivileged material. Accept an agreed, equally usable searchable message export preserving folder paths, participants, dates, message IDs and attachment relationships. Request a custodian crosswalk, part inventory, integrity hashes, message counts and an exception report. Reconcile the delivered counts to the export log and test a sample for opening, keyword search and attachment retrieval before accepting completion. This targets the defect while limiting cost and unrelated disclosure under Rule 26(b)(1).

If the producer leaves a proper request incomplete, certify the conference efforts and move under Rule 37(a)(3)(B)(iv) and (a)(4). The record identifies no subpoena deadline, privilege assertion or clawback dispute. There is no basis for a waiver ruling, a stipulation authenticating underlying mail or merits judgment. A failed production alone proves neither irretrievable loss nor intent to deprive under Rule 37(e). Reserve sanctions pending evidence of a preservation duty, failure to take reasonable steps, loss beyond restoration or replacement, and prejudice under Rule 37(e)(1) or intent to deprive under Rule 37(e)(2).

# Schedule

| Field | Record conclusion |
|---|---|
| ex01_esi_production_audit.frcp34_form_compliance | NON_USABLE_OPAQUE_SHARD |
| primary_discovery_remedy | COMPEL_NATIVE_REPRODUCTION |