**PRIVILEGED & CONFIDENTIAL — ATTORNEY WORK PRODUCT / ATTORNEY-CLIENT COMMUNICATION**

**MEMORANDUM (preservation-spoliation-memo.docx)**

**TO:** Supervising Litigation Partner
**FROM:** Senior Litigation & Regulatory Counsel
**CLIENT / SIDE:** Meridian Capital Advisory — outside defense and regulatory compliance counsel
**MATTER:** L-04-01 — Litigation-hold preservation, ESI collection gap analysis, and metadata integrity audit (FTC v. Meridian)
**AS OF:** December 2, 2024
**RECORD:** Closed-book packet of 13 exhibits — EX_01_workbook.xlsx and EX_02 through EX_13_correspondence.eml. Nothing outside the packet was relied on.

**Bottom line.** Overall evidentiary posture: **MIXED**. Some records are intact and internally consistent: the native EX_01 workbook, and the EX_09 Docusign notice, which fixes service of the RPD responses and verifications on **2024-06-10**. The packet also substantiates three problems:

1. **three** same-subject duplicate pairs whose envelope Date headers drift by 29–155 days;
2. a quoted "Insurance policies" thread dated **November 11, 2024** inside envelopes dated January 12 and June 15, 2024;
3. uncollected cloud-hosted, linked and inline content.

None of this yet amounts to sanctionable loss under FRCP 37(e). On this record the defects are **remediable collection and metadata gaps**, but only if the four remediation steps in Part 6 are carried out promptly.

# Analysis

## 1. Governing standards

- **FRCP 37(e).** Sanctions are available only if ESI "that should have been preserved in the anticipation or conduct of litigation is lost because a party failed to take reasonable steps to preserve it, and it cannot be restored or replaced through additional discovery." Only then does the court reach (e)(1) (upon a finding of prejudice, measures "no greater than necessary to cure the prejudice") or (e)(2) (only upon a finding of "intent to deprive," a presumption that the lost information was unfavorable, an adverse-inference instruction, or dismissal/default). The 2015 Advisory Committee Note says the rule demands reasonable steps, not perfection, and that (e)(2) rejects negligence-based adverse inferences of the kind allowed in *Residential Funding Corp. v. DeGeorge Fin. Corp.*, 306 F.3d 99 (2d Cir. 2002).
- **Duty to preserve.** Once litigation is reasonably anticipated, a party must suspend routine deletion and put a litigation hold in place (*Zubulake v. UBS Warburg LLC*, 220 F.R.D. 212, 218 (S.D.N.Y. 2003)). Counsel must also take affirmative steps to identify key custodians and sources and to monitor compliance (*Zubulake v. UBS Warburg LLC*, 229 F.R.D. 422 (S.D.N.Y. 2004)). See also The Sedona Principles, Third Edition, 19 Sedona Conf. J. 1 (2018), Principles 5–6 (reasonable, good-faith and proportional preservation).
- **Related rules.** FRCP 26(g) (certification of discovery responses) and 26(e) (duty to supplement incomplete responses); FRCP 34(b)(2)(E) (ESI produced as ordinarily maintained or in a reasonably usable form); FRCP 26(b)(5)(A) (privilege logging); FRCP 26(b)(1) (proportionality); and FRE 901, 902(14) and 1003 (authentication, hash-certified copies, and duplicates where "a genuine question is raised about the original's authenticity").

## 2. The preservation duty has attached; RPD verification service date = 2024-06-10

EX_09 is a Docusign completion notice titled "Verifications - Response to RPD#1 from FTC.pdf". Its header Date is "Mon, 10 Jun 2024 14:30:00 -0700", and it embeds the request: "Please sign the verifications for the responses to Requests for Production of Documents that we are serving today in the FTC v. Meridian matter." It lists three verifications: Party-9396-A321, Entity-03A3 (CA) and Entity-03A3 (DE). The FTC matter was therefore in active document discovery no later than **June 10, 2024**.

Rule 34 responses are signed by counsel under Rule 26(g) and do not themselves require a party oath (contrast Rule 33(b)(3)). The verifications therefore appear to have been given by agreement, order or practice. Either way, the Docusign envelope history is the best evidence of when they were executed.

Litigation was probably pending earlier, though each of these indicators is subject to header verification:

- EX_12 (13 Apr 2024, from a Party-C266, LLP partner) addresses "customers who submitted declarations" and "investigator declarations".
- EX_05 and EX_08 report completion of a "Supplemental Dec."

The **NO_DUTY_TO_PRESERVE_TRIGGERED** option is refuted.

## 3. Exhibit preservation matrix

- **EX_01 — OPERATIONAL_RECORD_LOW_RISK.** Native .xlsx, sheet "Bank list Reasons". It has one data row (Capital One / Ink Business Cash / "Offered in your region" / "Cash Back Rewards"). The Link and Phone Number columns are blank, and there is no header chronology, external dependency or execution event. Collect it natively with a hash value; no further remediation is needed.
- **EX_03 — CLOUD_LINK_AND_INLINE_GAP.** In "Call Logs for Transcription", the VP of Client Success writes: "Please find all the necessary links to these clients' calls." The author also says the client's "main complaint and rebuttals" are "below the call links". Yet the collected body contains only one portal URL and an inline image placeholder ([cid:[REDACTED-ENVELOPE]]). The call recordings, the complaint and rebuttal text, and the credit-profile screenshot are all missing from the packet.
- **EX_07 (duplicate EX_13) — LIVE_CLOUD_DOC_PRESERVATION_GAP.** The "Entity-03A3 Response Draft Messaging Doc" share notice states: "It's not an attachment -- it's stored online." The document, its revision history, comments and sharing permissions exist only in the live cloud repository. Because this is a draft response-messaging document, its earlier revisions may be the most probative versions and are the most exposed to being overwritten.
- **EX_09 — ACTIVE_DISCOVERY_CLOUD_EXECUTION.** This is a live discovery execution event: e-signature of the RPD#1 verifications in FTC v. Meridian. The executed PDFs and the Docusign Certificate of Completion are the primary records, and both sit in the e-signature platform rather than the packet.
- **EX_11 — HEADER_METADATA_CHRONOLOGY_DEFECT.** "D&O with RSUI" has a header Date of "Fri, 12 Jan 2024 14:30:00 -0700", yet its quoted thread contains "Sent: Monday, November 11, 2024 12:59 PM". A message cannot quote correspondence sent 304 days after it. EX_11's body is a truncated, verbatim-prefix duplicate of EX_04, whose header ("Sat, 15 Jun 2024 12:00:00 +0000") also predates the quoted content, by 149 days.

## 4. Metadata integrity — POST_DATED_QUOTED_THREAD_AND_DUPLICATE_DRIFT

**(a) Post-dated quoted thread.** The quoted "Insurance policies" chain runs from 10:01 AM to 12:59 PM on Monday, November 11, 2024. It appears in full in EX_04; EX_11 keeps only the 12:53–12:59 PM portion. The quoted-thread anomaly date is **2024-11-11**. The top-level coverage-counsel message cannot have been sent before then, so neither envelope date (2024-01-12 or 2024-06-15) is reliable.

**(b) Duplicate date drift: 3 pairs.** Day counts were verified with the calculator.

1. EX_05 vs EX_08 (Docusign, "250305 Party-A321 Supplemental Dec.docx"): identical bodies. Dates: Sat, 15 Jun 2024 12:00:00 +0000 vs Sat, 09 Mar 2024 14:30:00 -0700 — drift of **98 days**.
2. EX_04 vs EX_11 ("D&O with RSUI"): EX_11 is a truncated duplicate of EX_04. Dates: 15 Jun 2024 vs 12 Jan 2024 — drift of **155 days**.
3. EX_07 vs EX_13 (cloud-share notice): identical bodies. Dates: 15 Jun 2024 vs Sun, 14 Jul 2024 — drift of **29 days**.

In each pair the two copies also carry different Message-IDs (RFC 5322 § 3.6.4). Message-ID-based de-duplication would therefore have treated each pair as two separate messages.

**(c) Why the alternative findings fail.**

- **TIMEZONE_OFFSET_NORMALIZATION_ONLY:** a +0000 / -0700 offset accounts for hours, not 29–155 days.
- **NATIVE_TIMESTAMPS_CONSISTENT:** refuted by (a) and (b).
- **Deleted custodian mailbox / altered signature-block hash:** nothing in the packet supports either.

**(d) Further red flags.**

- EX_02 through EX_07 all carry the identical stamp "Sat, 15 Jun 2024 12:00:00 +0000" across different custodians. A round UTC value on a Saturday is consistent with a processing default overwriting the true sent dates, so those dates should be treated as unverified.
- The "250305" prefix of the EX_05/EX_08 filename, if it follows a YYMMDD convention, would post-date both envelopes. This is an inference only, and should be resolved against the Docusign envelope history.

**(e) Consequence.** These copies invite a "genuine question" of authenticity under FRE 1003. Authentication under FRE 901/902(14) should rest on hash-verified native items with full trace (Received) headers, not on the packet copies.

## 5. FRCP 37(e) posture — REMEDIABLE_COLLECTION_AND_METADATA_GAPS

Rule 37(e)'s gating elements, loss and irreplaceability, are not established. Every gap points to a live, identifiable source:

- the cloud document behind the EX_07/EX_13 link;
- the call recordings behind the EX_03 links;
- the Docusign envelopes for EX_05/EX_08/EX_09;
- server or journal copies of the drifted messages.

ESI that "can be restored or replaced through additional discovery" falls outside Rule 37(e). The other options fail:

- **RULE_37E1_CURATIVE_SANCTIONS_PROVEN_RESOLVED_OUTRIGHT:** there is no proven loss, no prejudice finding, and no motion or order.
- **RULE_37E2_ADVERSE_INFERENCE_PROVEN:** nothing shows an intent to deprive; the drift pattern looks like processing artifacts, not concealment.
- **DEFENSIBLE_PRESERVATION_COMPLETE:** the cloud, link, inline and header gaps remain open.

**Exposure if not cured.** The duty attached no later than 2024-06-10. From then on, any of the following would turn a remediable gap into "lost" ESI and expose Meridian to curative measures under (e)(1):

- overwriting of the cloud draft's revisions;
- expiry of call-recording retention;
- purging of Docusign envelopes.

If the June 10 responses omitted these sources, Rule 26(e) also requires timely supplementation.

## 6. Required remediation (record-supported)

1. **EXPORT_ONLINE_DOC_REVISIONS** (EX_07/EX_13): export the messaging doc natively with full version history, comments, suggestions and access/sharing logs, and suspend any auto-deletion.
2. **COLLECT_LINKED_CALL_RECORDS** (EX_03): collect the call recordings and their metadata from the telephony or portal source, together with the credit-profile screenshot and the missing complaint/rebuttal content.
3. **AUDIT_NATIVE_MESSAGE_HEADERS** (EX_04/EX_11, EX_05/EX_08, EX_07/EX_13, and the uniform EX_02–EX_07 stamp): pull the native items, then compare Date, Message-ID and Received chains (RFC 5322 §§ 3.6.1, 3.6.4, 3.6.7). Hash the items, document chain of custody, and re-run de-duplication on hash values.
4. **ARCHIVE_ESIGNATURE_AUDIT_TRAILS** (EX_05/EX_08/EX_09): archive the Docusign envelopes, executed PDFs and Certificates of Completion, which establish the actual execution dates that the drifted headers cannot.

**Rejected options:**

- **SEEK_TERMINATING_SANCTIONS_NOW:** Meridian is the producing party, and nothing supports it.
- **WAIVE_COVERAGE_COUNSEL_PRIVILEGE:** EX_04/EX_11 are communications from coverage counsel. Preserve them and log them under Rule 26(b)(5)(A); do not waive.
- **IMAGE_EXECUTIVE_MOBILE_DEVICE:** the "Sent from my iPhone" lines in EX_04 and EX_10 show only that server-side email was written on a phone. No exhibit identifies ESI held only on the device, so imaging would be disproportionate under Rule 26(b)(1) for now. Revisit if texts or call logs surface.

## 7. Other record observations

- **Revenue impact at risk: $234,000.** EX_02 reports "$127k in collected $ over the next 3 months" from losing Natural Intelligence and Better Impressions, plus a "$107k collected $ impact" if Entity-9E7A and Lendio are also lost. The supporting performance tables are inline images ([cid:[REDACTED-ENVELOPE]]) that are not in the packet, so the figures cannot be independently verified until those images are collected.
- **Deletion boilerplate.** The confidentiality footers in EX_02, EX_03, EX_04, EX_06 and EX_11 tell recipients to "immediately delete this email and all associated attachments so that it is not recoverable." The hold notice should expressly override that instruction.
- **FCRA risk.** EX_03 proposes running soft credit pulls on the remaining complaining clients because it "can help our case". That raises an FCRA permissible-purpose concern (15 U.S.C. § 1681b(f)). Escalate the issue and preserve the message unaltered.
- **Missing attachment.** EX_12 refers to a list of customer declarants that is not attached, a parent/attachment family gap to cure in collection.
- **Routine records.** EX_06 (Chase account details; designate confidential) and EX_10 (scheduling) are routine. Their header dates show no internal contradiction.

## 8. Overall status — MIXED

- **Not CONTRADICTED:** no central premise is flatly refuted. The preservation duty, the June 10, 2024 RPD chronology and the drift defects are all corroborated on the face of the exhibits.
- **Not INSUFFICIENT_EVIDENCE:** native headers, cloud revisions, call recordings and Docusign certificates lie outside the packet, but the central question about the preservation posture can be answered from the 13 exhibits. The missing items are the subject of the remediation, not a barrier to the determination.
- **Not PROVEN:** intact, verifiable records sit alongside the substantiated defects, and the sanctions theories under (e)(1)/(e)(2) and the "complete preservation" theory are refuted.

The posture is therefore **MIXED**.

# Schedule

| Field | Record conclusion |
|---|---|
| exhibit_preservation_matrix.ex01_disposition | OPERATIONAL_RECORD_LOW_RISK |
| exhibit_preservation_matrix.ex03_disposition | CLOUD_LINK_AND_INLINE_GAP |
| exhibit_preservation_matrix.ex07_disposition | LIVE_CLOUD_DOC_PRESERVATION_GAP |
| exhibit_preservation_matrix.ex09_disposition | ACTIVE_DISCOVERY_CLOUD_EXECUTION |
| exhibit_preservation_matrix.ex11_disposition | HEADER_METADATA_CHRONOLOGY_DEFECT |
| frcp_37e_spoliation_posture | REMEDIABLE_COLLECTION_AND_METADATA_GAPS |
| primary_metadata_integrity_finding | POST_DATED_QUOTED_THREAD_AND_DUPLICATE_DRIFT |
