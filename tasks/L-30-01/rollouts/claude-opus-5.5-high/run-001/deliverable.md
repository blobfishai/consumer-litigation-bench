**PRIVILEGED & CONFIDENTIAL — ATTORNEY-CLIENT COMMUNICATION / ATTORNEY WORK PRODUCT**

**MEMORANDUM (gong-systemic-liability-memo.docx)**

**TO:** Supervising Litigation Partner
**FROM:** Senior Litigation & Regulatory Counsel
**CLIENT:** Meridian Capital Advisory (outside defense and regulatory compliance counsel)
**MATTER:** L-30-01 — Sales-call transcript timing, speaker-segment, and compliance-supervision evidentiary audit
**AS OF:** June 30, 2024
**RECORD:** EX_01_structured.csv (transcript-segment extract; 360 data rows; file date 2022-07-21) and EX_02_structured.csv (per-call scorecard; 360 data rows; file date 2024-06-15). Nothing else was reviewed or assumed.

# Analysis

## I. Question Presented and Short Answer

**Question.** Do the two call-transcript CSV exhibits supply complete firm-wide supervision and policy records sufficient to adjudicate systemic deceptive-sales liability under FTC Act § 5 and the Telemarketing Sales Rule (TSR) on the merits?

**Short answer: No — INSUFFICIENT_EVIDENCE.** Neither exhibit is a supervision or policy record. There are no scripts, training materials, QA escalation logs, coaching or disciplinary records, employee roster, or scorecard codebook. EX_01 is a sparse sentence-level excerpt; its call keys are masked on 125 of 360 rows and its employee-attribution fields (userId, userEmailAddress, Full Name) are blank on every row. EX_02 is an undefined scorecard that shares zero call keys with EX_01. The record supports only segment-level review (SEGMENT_LEVEL_INQUIRY) and intracall speaker continuity (LIMITED_SPEAKER_CONTINUITY). The exhibits do not flatly refute the deception theory — several excerpts are concerning (Part VII) — but they establish no prevalence, actor identity, supervisory knowledge, or control failure. The central merits question is therefore unresolved because dispositive primary records are missing or masked, which under the ordered precedence is INSUFFICIENT_EVIDENCE (it displaces MIXED; CONTRADICTED does not apply because nothing affirmatively disproves the theory).

## II. Governing Standards

1. **FTC Act § 5(a), 15 U.S.C. § 45(a)(1).** Deception requires a material representation, omission, or practice likely to mislead a reasonable consumer (FTC Policy Statement on Deception, appended to Cliffdale Assocs., Inc., 103 F.T.C. 110, 174 (1984)), judged by the net impression of the entire communication (FTC v. Cyberspace.com LLC, 453 F.3d 1196, 1200 (9th Cir. 2006)). A sentence fragment stripped of the surrounding minutes of a call cannot supply a net impression.
2. **TSR, 16 C.F.R. Part 310 (15 U.S.C. §§ 6101–6108).** Relevant: § 310.3(a)(2) and (a)(4) (material misrepresentations; false or misleading statements to induce payment); § 310.4(a)(2) (advance fees for credit-repair services); § 310.4(a)(4) (advance fees for arranging credit after representing a high likelihood of success). Section 310.5(a) requires retention of scripts and promotional materials and an employee roster under which each fictitious name used on calls is traceable to one specific employee — exactly the records missing here. The § 310.4(b)(3) safe harbor shows how the Rule measures a compliance program (written procedures, training, monitoring, enforcement); none of that is in the record, so a supervision theory can be neither proven nor rebutted. Coverage is also unresolved: many calls concern business funding, so the business-to-business exemption (§ 310.6(b)(7)) may be implicated for the 2020–2022 processing window (the FTC's 2024 TSR amendments extended the misrepresentation prohibitions to B2B calls prospectively), and nothing shows whether each purchaser was a business or an individual.
3. **Enterprise and control-person liability.** A systemic theory requires proof of a widespread practice and, for individuals, authority to control plus knowledge (FTC v. Amy Travel Serv., Inc., 875 F.2d 564, 573–74 (7th Cir. 1989); FTC v. Publishing Clearing House, Inc., 104 F.3d 1168, 1170–71 (9th Cir. 1997)). After AMG Capital Mgmt., LLC v. FTC, 593 U.S. 67 (2021), monetary relief runs through 15 U.S.C. § 57b, which requires identification of rule violations and injured persons that this record cannot support.
4. **Evidence and aggregation.** Fed. R. Evid. 106 (completeness; reaches oral statements since the December 1, 2023 amendment) entitles Meridian to the remainder of each excerpted call. Fed. R. Evid. 901(a) and (b)(9) require authentication of the transcription and ETL process. Fed. R. Evid. 1002 makes the recordings the originals for proving content. Fed. R. Evid. 1006 conditions summaries on making the underlying originals available. Fed. R. Evid. 803(6) requires a business-records foundation. Fed. R. Evid. 702 (as amended December 1, 2023) requires a preponderance showing that any extrapolation method is reliably applied. In any private class action, commonality requires "significant proof" of a general policy (Wal-Mart Stores, Inc. v. Dukes, 564 U.S. 338, 353 (2011)); representative evidence must be evidence each member could rely on individually (Tyson Foods, Inc. v. Bouaphakeo, 577 U.S. 442, 455–57 (2016)); and the damages model must match the liability theory (Comcast Corp. v. Behrend, 569 U.S. 27, 35 (2013)).

## III. EX_01 Population Integrity Audit (DuckDB queries; exact-decimal arithmetic)

- **Call enumeration.** There are 38 distinct callId values, or 37 excluding the [REDACTED-CARD] marker. The marker replaces the call key on 125 rows, which carry 23 distinct _BATCH_ID_ values and 40 distinct speaker IDs (e.g., row:211, batch 424; row:353, batch 691). At least 23 separate calls are therefore collapsed into one masked key, and 37 is a floor, not a call count (IDENTIFIER_COLLISION).
- **Tagging and attribution.** 161 segments are topic-tagged (Pricing 94; Call Setup 29; Moving Forward 27; Small Talk 11). All 199 untagged segments lack a userEmailAddress; in fact userId, userEmailAddress, and Full Name are blank on all 360 rows, as are Talk Ratio, Longest Monologue, Longest Customer Story, Interactivity, Patience, Question Rate, _BATCH_ID__1, and _BATCH_LAST_RUN__1 (header at row:1). That pattern is consistent with a user/metrics join that returned no matches.
- **Pricing share.** 94 ÷ 161 × 100 = 58.385093% of tagged segments. This is a share of excerpted, topic-tagged sentence rows, not of calls, representatives, or consumers, and has no prevalence meaning.
- **Duration.** Summed end-less-start is 1,065,000 ms = 1,065.000 seconds, tying exactly to Segment Talk Time (ms) with zero row-level mismatches — under 18 minutes of speech drawn from 36 batch runs between 2020-08-29 and 2022-07-21.
- **Run chronology.** The four most frequent _BATCH_LAST_RUN_ values are 2022-07-21 08:07:42 (190 rows), 2021-11-09 05:30:07 (21), 2021-05-09 06:30:02 (20), and 2021-04-28 06:30:09 (15); the fifth has 10, so there is no tie. Earliest (2021-04-28) to latest (2022-07-21) is 449 calendar days. These are processing timestamps, not call dates:
  - call 35544149692447 is split between batch 27 (2020-09-19) and batch 28 (2020-09-20), with the batch-28 segment (373,850–382,400 ms, row:154) nested inside batch-27 offsets;
  - call 96889576891854 spans batches 564 and 565;
  - batch 691 ran at 06:30:08 on 2022-07-21, before batch 1 at 08:07:42 the same day (TEMPORAL_PROVENANCE).
- **Content degradation.** 19 text cells reach an apparent ~160-character cap. Several visibly stop mid-sentence (row:17 ends "foreclosures, accounts"; row:19 ends "depending upon your c"). Eight rows carry in-text redaction tokens and nine carry Party- pseudonyms.

## IV. Speaker-Segment Timing Tests

- **Rows 4–9, row-7 speaker: 388,040 ms.** Row 7's speaker is 8602201083123571186 ("So, how much money do you need for your business?", 361,460–363,740 ms). Within rows 4–9 that speaker holds rows 4, 5, 7, 8, and 9. First start is 122,360 (row 4) and last end is 523,930 (row 9), a span of 401,570 ms. Own segments total 4,110 + 3,540 + 2,280 + 540 + 3,060 = 13,530 ms. Span less own segments = 388,040 ms, so 96.63% of that window is absent from the extract.
- **Rows 15–17 Pricing: 123,500 ms.** First start 230,860 to last end 368,670 is 137,810 ms. Segment durations total 1,260 + 540 + 12,510 = 14,310 ms. Span less segments = 123,500 ms: 89.62% of the "Pricing" window, including any pricing disclosures made in it, is not in the record.
- **Rows 10–11, same speaker in the same call (7087531288871889361 / 3902584083500786090): 51,790 ms.** Row 11 starts at 93,820 and row 10 ends at 42,030, leaving nearly 52 seconds of unrepresented conversation between consecutive excerpt rows.

These gaps are the evidentiary core: EX_01 is a sentence sample, not a transcript. Under Rule 106 and the net-impression test, no excerpt can be adjudicated deceptive without the intervening speech.

## V. EX_01–EX_02 Identifier Reconciliation

- **Call keys.** EX_01 rows 2–18 contain three distinct call keys (4461710588078005298; 7087531288871889361; 9189462534774070016). All 3 are absent from EX_02 rows 2–19, column 1 (Call ID). File-wide, none of EX_01's 37 visible keys appears among EX_02's 360 distinct Call IDs.
- **Window values.** In EX_02 rows 2–19, column 2 (SFA Compliance) and column 17 (JFA Compliance) both equal 1 for 3 keys (rows 2, 9, 19) and both equal an explicit 0 for 4 keys (rows 3, 5, 11, 15). All seven are absent from EX_01 rows 2–18. The other 11 window rows are blank in both columns, and a blank is not a zero.
- **Unmatched pricing time.** Pricing segments in EX_01 rows 2–18 with no EX_02 column-1 match (rows 6, 7, 8, 15, 16, 17, 18) total 18,360 ms = 18.36 seconds.
- **Scorecard quality (EX_02 file-wide).**
  - 214 of 360 rows are blank in all 19 scorecard columns; 11 are populated only in CS Mini VC.
  - SFA Compliance is 0 on 109 rows, non-zero on 26, and blank on 225. JFA Compliance equals SFA Compliance wherever both are populated, so the two cannot be treated as independent measures.
  - Four columns are empty on every row.
  - Value ranges (SFA Multiple Banks up to 105; CS Mini VC up to 44; SFA Compliance up to 3) show these are counts of undefined meaning, not pass/fail flags, and one header is itself redacted (SFA [REDACTED]).
- **Consequences.** With no codebook, scorer, or review date, missing values need separate treatment (NULL_SEMANTICS). An unmatched key is not a clearance either; it shows only that the extracts come from different populations or key spaces (NEGATIVE_SCREEN rejected).

## VI. Representative Attribution Foundation — LIMITED_SPEAKER_CONTINUITY

The only attribution in the record is the opaque transcript_speakerId:

- It is stable within a call (rows 10–11), but none of the 103 distinct speaker IDs appears under more than one callId, and the IDs carry no role (representative versus consumer).
- Every employee field is blank.
- Self-identifications are pseudonymized or first-name only ("Hi, this is Party-0AA2 from Meridian Capital Advisory.", row:186; "This is Haddon calling from Meridian Capital Advisory.", row:203; "This is Gabrielle from Meridian Capital Advisory.", row:324). Under § 310.5(a), such names must be traced through a roster that is not in the record.
- "I'm the senior manager assigned to your file." (row:110) is a sales statement, not supervisory account attribution.

SUPERVISORY_ACCOUNT_LINKAGE, CORROBORATED_ACCOUNT_LINKAGE, CROSS_CALL_IDENTITY, and DIRECT_EMPLOYEE_LINKAGE are therefore unsupported. Employee linkage requires independent corroboration (IDENTITY_MAPPING), such as a Gong user export, an HRIS roster with alias mapping, and dialer/CDR logs.

## VII. Systemic Inference Scope — SEGMENT_LEVEL_INQUIRY

- **POPULATION_RATE fails:** there is no defined call universe, the rows are excerpts, and the keys are masked.
- **CONDITIONAL_RATE fails:** there are no shared join keys, so there is no matched cohort.
- **REPEAT_ACTOR_PATTERN fails:** no speaker recurs across calls.
- **CONTROL_FAILURE_PATTERN fails:** there are no supervision, QA, escalation, coaching, or policy records, and MANAGEMENT_NOTICE is not established.

What remains is segment-level review. If representative and uncured by context, several excerpts could implicate § 5 and the TSR and warrant privileged compliance review:

- row:126 ("zero percent a PR for the first 12 to 18 months and then a rate between nine to 22 percent");
- row:250 (hard inquiries "will not hurt your credit score");
- rows 20 and 279 ("we are in the business of credit repair"), implicating the TSR advance-fee bar (16 C.F.R. § 310.4(a)(2)) and the Credit Repair Organizations Act (15 U.S.C. § 1679b);
- rows 19, 45, and 316 (funding-amount statements).

Their prevalence, context, speaker identity, and supervisory handling are unknown. Under Dukes and Tyson Foods these fragments cannot be "significant proof" of a common policy or a valid representative sample, and any extrapolation would be highly vulnerable under Rule 702.

## VIII. Limitations Set, Overall Status, and Recommendations

**Supported:** IDENTIFIER_COLLISION, IDENTITY_MAPPING, NULL_SEMANTICS, TEMPORAL_PROVENANCE.

**Rejected:**
- CONSENT_DEFECT: recording disclosures appear at rows 28, 131, and 168, and their absence from other excerpts proves nothing.
- DUPLICATE_RECORDS: there are zero exact duplicate rows; repeated tokens such as "Okay." (29 rows, 21 speakers) are ordinary speech.
- NEGATIVE_SCREEN and MANAGEMENT_NOTICE.

**Overall status: INSUFFICIENT_EVIDENCE.**

Recommended steps (no external communication has been made):
1. Issue a litigation hold (Fed. R. Civ. P. 37(e)) covering:
   - native recordings and full transcripts for every call, including the 125 masked rows;
   - Gong user/workspace exports and CDRs;
   - HRIS rosters with alias mapping;
   - scripts and training materials;
   - the EX_02 codebook and scorer logs;
   - supervision and escalation files;
   - complaints.
2. Obtain unmasked call keys under a protective order.
3. Retain a statistician to build a defensible sampling frame before any rate is asserted or rebutted.
4. Invoke Rules 106, 901, and 1006 against any use of EX_01 excerpts as proof of systemic practice.

# Schedule

| Field | Record conclusion |
|---|---|
| ex01_ex02_representative_attribution_foundation | LIMITED_SPEAKER_CONTINUITY |
| ex01_ex02_systemic_inference_scope | SEGMENT_LEVEL_INQUIRY |
