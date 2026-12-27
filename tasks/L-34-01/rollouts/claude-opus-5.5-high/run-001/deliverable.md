PRIVILEGED AND CONFIDENTIAL. ATTORNEY WORK PRODUCT. PREPARED AT THE DIRECTION OF COUNSEL.

**MEMORANDUM (affiliate-fault-allocation-memo.docx)**

- **To:** Supervising Litigation Partner
- **From:** Senior Litigation & Regulatory Counsel
- **Client / side:** Meridian Capital Advisory (outside defense and regulatory compliance counsel)
- **Matter:** L-34-01. Affiliate CAKE attribution, marginal population bounds (rows 2-18 observed), and third-party fault audit
- **As of:** 2025-02-14
- **Record reviewed (closed book):** EX_01_document.docx, EX_02_workbook.xlsx, EX_03_structured.csv, EX_04_ocr_exhibit.pdf, EX_06_document.docx, EX_07_workbook.xlsx. The packet numbering skips EX_05. No such exhibit was produced and none is assumed.

# Analysis

## 1. Question presented and bottom line

**Question.** Do the six exhibits supply complete row-level source attribution, beyond the observed EX_03 rows 2-18, sufficient to allocate third-party affiliate fault under FTC Act § 5 on the merits?

**Bottom line: No. Overall status is INSUFFICIENT_EVIDENCE.**

EX_03 is the only record that tracks affiliates at all, and it supports only transfer-level correlation:

- **What it does show.** 359 of 360 transfers carry a CAKE ID.
- **What it does not show.** The Lead Source, Channel and Qualified Lead Status cells are blank for all six signed ("Retained") transfers in rows 2-18.
- **Bounds.** Under the prescribed marginal-bounds convention, signed-and-sourced transfers are identified only within the interval 0 to 113. That is at most 31.388889 percentage points of the 360 transfers, with a floor of zero.
- **Chronology.** The conversion chronology is impossible on its face. In every signed row, conversion comes before origination: by 790 to 1,123 days in rows 2-18.

None of the other exhibits has a source, affiliate or CAKE field that could close the gap:

- the workflow SOPs (EX_01, EX_06);
- the pipeline workbooks (EX_02, EX_07); and
- the OCR'd test addendum (EX_04).

The central allocation question therefore stays unresolved because the dispositive primary records are missing: the CAKE platform data, the CAKE-ID-to-affiliate mapping, and the affiliate agreements. Under the ordered test, that requires INSUFFICIENT_EVIDENCE rather than MIXED or PROVEN. The record does not affirmatively refute affiliate involvement, so CONTRADICTED is also unwarranted.

## 2. The record and its evidentiary limits

**EX_03: transfer ledger (file metadata date 2022-01-21)**

- 360 data rows (rows 2-361). Every row is flagged "Transferred to Credit Repair."
- 119 rows are signed ("Retained" and "Signed Credit Repair" = 1).
- 241 rows are unsigned: 206 "No Signup," 33 "Saved Signup" and 2 "Pending."
- Field coverage:
  - Cake ID is populated on 359 rows.
  - Lead Source is populated on 241 rows.
  - Qualified Lead Status reads "Qualified" on 177 rows and "Not Qualified" on 64.
- The 241 populated sources span 22 named values. Not all are third-party affiliates. They include first-party "Meridian Organic" (SEO) and paid platforms (Google Ads/PPC, Facebook). A populated Lead Source is therefore a generous proxy for an identifiable affiliate.

**EX_07: April-July 2024 SFA trackers**

- The July Tracker lists 118 PAs dated 2024-07-01 08:48:12 through 2024-07-13 16:31:18 (cell C117).
- Each PA carries Sign/LPOA/PMV flags:
  - 98 complete;
  - 15 signed without an LPOA;
  - 5 with an LPOA but no PMV.
- There is no source, affiliate or CAKE field.
- I scanned all four tabs (April, May, June, July) in full and validated the scan against control IDs. None of EX_03's 119 signed Lead IDs appears. There is no cross-exhibit join key.

**EX_02: SFA pipeline scorecards ("SFA Name" plus seven Rep tabs)**

- Stage flags only: PA, Pitched, Scheduled, OTT, Re-Distro, Notes, Offer Sent, Sign, LPOA, PMV.
- The "Score" formula at C6 ("=C6/C5") refers to itself and returns #VALUE! on every tab. EX_07's April and May tabs have the same defect.
- These scorecards are not reliable performance metrics.

**EX_01 and EX_06: internal workflow SOPs**

- These are the Sales Operations Specialist role description and the SFA Pipeline Process.
- They govern Meridian's own handling of files after distribution. They say nothing about lead provenance.

**EX_04: OCR'd addendum**

- It is an "Addendum to Funding Estimate Agreement Signed by Client" for "Business Name: Test DRC Business Test."
- Vendor and bank names are missing from the OCR text.
- The OCR text is corrupted in places (e.g., "shsil," "Package 2felooking").
- The page has no hidden or white text and no images.
- It is a test specimen, not an executed consumer contract, and it is silent on attribution.

## 3. EX_03 attribution population bounds (prescribed methodology)

**Method.** Per the assignment, every `*_given_rows_2_to_18` bound uses only two inputs:

- the column totals; and
- the observed pairings in rows 2-18.

Pairings in rows 19-361 are treated as unobserved.

**Notation and formula.** Call the observed rows 2-18 "block O" (17 rows) and rows 19-361 "block U" (343 rows). Write a_U and b_U for the counts of characteristics A and B left in block U. The joint count n(A and B) then has:

- a floor of: observed joint count + max(0, a_U + b_U − 343); and
- a ceiling of: observed joint count + min(a_U, b_U).

These are Fréchet-Hoeffding bounds, a standard partial-identification method that imputes nothing.

**Observed in rows 2-18 (block O):**

- 6 signed rows (rows 2, 6, 8, 9, 13 and 18). Every one has a CAKE ID and a blank Lead Source.
- 11 unsigned rows. All are sourced. 10 are qualified, and all 10 carry a CAKE ID.

**Left in rows 19-361 (block U):**

- signed: 113
- CAKE ID: 342
- source: 230
- unsigned and qualified: 167

**Results:**

- **Minimum signed with CAKE: 118.**
  - Conditioning on rows 2-18 gives 6 + max(0, 113 + 342 − 343) = 118.
  - This equals the unconditional floor of 119 + 359 − 360.
- **Maximum signed with source, given rows 2-18: 113.**
  - Ceiling: 0 + min(113, 230) = 113.
  - Matching floor: 0 + max(0, 113 + 230 − 343) = 0.
- **Upper-bound share of transfers that are signed and sourced: 31.388889 percentage points** (113 / 360). Equivalently, at most 113 of the 119 signed transfers.
- **Minimum unsigned-qualified with CAKE, given rows 2-18: 176** (10 + max(0, 167 + 342 − 343)).
- **Excess of dated conversions over distinct conversion timestamps: 18.**
  - There are 119 dated conversions but only 101 distinct timestamps.
  - 2022-06-23 03:02:00 repeats eight times, 2022-11-26 04:58:00 four times, and 2022-02-04 06:16:00 three times. Six other timestamps appear twice each.

**Why this matters.** The bounds isolate the dispositive gap. A floor of zero means the record is consistent with no signed conversion being attributable to any identifiable source.

A full-file look (outside the bounds convention) confirms the gap is real, not an artifact of the method:

- Lead Source is blank on all 119 signed rows.
- The only row without a CAKE ID is itself a signed transfer (row 226, SFID-74E60A).
- In all 119 signed rows, the "Signed Credit Conversion Date" is identical to the Party-F21D Law transfer timestamp. That points to a copied field, not an independent conversion postback.

## 4. Conversion chronology (EX_03 rows 2-18 and EX_07)

**Signed rows in 2-18:**

- **Latest conversion: 2022-11-26** (row 18). The conversion dates run from 2022-01-21 to 2022-11-26.
- **Earliest origination: 2025-01-24** (row 18, SFID-3613FB). The origination dates run to 2025-02-17 (row 2), which falls after the matter's 2025-02-14 as-of date.
- **Origination minus conversion:** 1,123, 874, 986, 1,102, 1,094 and 790 days. **The minimum is 790 days** (row 18).
- **All six** have a CAKE ID, a blank source, and a conversion dated before origination. The count is therefore 6.

**Link to EX_07.** From the last July PA in EX_07 (2024-07-13) to the earliest signed origination in rows 2-18 (2025-01-24) is **195 calendar days**.

**Full file.** Every signed conversion (2021-11-18 to 2023-03-31) predates its origination (2024-08-28 to 2025-02-17).

**Consequence.** A sale cannot close before its lead originates. So "Origination Date" is not a lead-creation date: the field is mislabeled, was overwritten by a re-sync, or is otherwise corrupted. Any attribution window anchored to it would be unreliable, whether a click-to-conversion lookback, first-touch or last-touch.

## 5. FTC Act § 5 third-party liability and the supported scope of attribution

**Governing standards**

- Section 5(a) declares unlawful "unfair or deceptive acts or practices in or affecting commerce" (15 U.S.C. § 45(a)(1)). Unfairness is defined at § 45(n).
- Deception requires a representation, omission or practice that is likely to mislead consumers acting reasonably, and that is material. Sources:
  - FTC Policy Statement on Deception, appended to Cliffdale Assocs., Inc., 103 F.T.C. 110, 174 (1984);
  - FTC v. Cyberspace.com LLC, 453 F.3d 1196, 1199-1200 (9th Cir. 2006).
- The net impression controls; truthful fine print does not necessarily cure it.
- Intent is not required: FTC v. Freecom Commc'ns, Inc., 401 F.3d 1192, 1202 (10th Cir. 2005).

**Liability for affiliate-driven marketing**

- A party may be directly liable for deceptive affiliate marketing where it took part directly in the practice, or had authority to control it, and had the required knowledge. See:
  - FTC v. LeadClick Media, LLC, 838 F.3d 158 (2d Cir. 2016);
  - the individual-liability analog, FTC v. Amy Travel Serv., Inc., 875 F.2d 564, 573-74 (7th Cir. 1989).
- Entities under common control may be held jointly liable as a common enterprise: Delaware Watch Co. v. FTC, 332 F.2d 745, 746 (2d Cir. 1964).

**Consequence for fault allocation**

- A defense that shifts responsibility to third-party affiliates must tie the challenged signed conversions to specific affiliates and to specific affiliate conduct.
- After AMG Capital Mgmt., LLC v. FTC, 593 U.S. 67 (2021), monetary redress runs through § 19 (15 U.S.C. § 57b) rather than § 13(b). That raises the importance of causation proof at the transaction level.

**The five scope options**

- **TRANSFER_LEVEL_CORRELATION (selected).** The only inference the record supports is that transfers can be correlated to CAKE tracking events (359 of 360).
- **SOURCE_SPECIFIC_AGENCY (rejected).** It would need two things the record lacks:
  - source fields on the signed population; and
  - affiliate agreements showing assent and control (Restatement (Third) of Agency § 1.01).
- **SHARED_TRANSACTION_CONTROL (rejected).** Nothing shows affiliates sharing control of transactions, and there are no common-enterprise indicia. EX_01 and EX_06 instead show Meridian's own SFAs, REM and CS controlling every step after distribution:
  - pitch, FEA, signature, LPOA and Mini VC;
  - ReDistro/OTT decisions; and
  - REM bucket reviews at 9AM, 12PM and 4PM.
- **INDEPENDENT_INTERVENING_CAUSE (rejected).** The same Meridian-controlled conversion pipeline defeats any showing that affiliate conduct was an independent, superseding cause of the signed outcomes (Restatement (Second) of Torts §§ 440-442).
- **DOWNSTREAM_RATIFICATION (rejected).** Ratification requires knowing affirmance (Restatement (Third) of Agency §§ 4.01, 4.06). Nothing in the record shows knowledge of affiliate misconduct.

## 6. Proof and admissibility constraints

**Rule 702 (as amended Dec. 1, 2023).**

- The proponent must show by a preponderance that the opinion rests on sufficient facts or data and reflects a reliable application of the method. See Daubert v. Merrell Dow Pharms., Inc., 509 U.S. 579 (1993).
- Two kinds of expert opinion would face exclusion for an "analytical gap" (Gen. Elec. Co. v. Joiner, 522 U.S. 136, 146 (1997)):
  - one that imputes sources to the blank-source signed rows; and
  - one that relies on the inverted origination timestamps.
- The bounds are defensible precisely because they impute nothing.

**Rule 803(6)(E).** Three features support a trustworthiness challenge to EX_03 as a business record:

- the impossible chronology;
- the duplicated timestamps; and
- the mismatch between the file date and its contents.

**Rule 1006.** Any summary would require production of the underlying CAKE data.

**Rule 23.** An aggregate or class damages model must measure only the harm attributable to the liability theory (Comcast Corp. v. Behrend, 569 U.S. 27, 35 (2013)). A source-level affiliate allocation model cannot be built on this record.

**Rule 37(e).** The CAKE logs and the Salesforce field history are ESI that must be preserved.

**Separate first-party exposure.** EX_03 tracks a credit-repair line. Evaluate separately whether any individual-consumer sales implicate:

- the advance-fee bar in the Credit Repair Organizations Act (15 U.S.C. § 1679b(b)); or
- the Telemarketing Sales Rule's ban on advance fees for credit repair (16 C.F.R. § 310.4(a)(2)).

Those are Meridian's own exposures, and affiliate attribution would not shift them.

## 7. Offer-stage routing rule (EX_01 and EX_06)

**The general rule (EX_01).** At each stage — offer not sent, sign not followed by LPOA, LPOA not followed by Mini VC — EX_01 prescribes a disjunctive "ReDistro or OTT."

**The specific rule (EX_06, Offer Sent to Sign).**

- The SFA must hard schedule a follow-up within 72 hours (paragraph 18).
- "If after 72 hours the file is not signed and the SFA does not have a hard scheduled appointment the file is to be immediately ReDistrod" (paragraph 20).

**Conclusion: MANDATORY_REASSIGNMENT.**

- EX_06's Redistribution Policy defines redistribution as removal to "a new Senior funding Advisor."
- Under the specific-over-general canon, the post-deadline rule displaces EX_01's general discretion. It requires immediate reassignment to a new advisor.
- The "immediately OTTd" instruction for files with no hard schedule (paragraph 19) addresses a failure on the original call. It does not create discretion after the deadline.

**Rejected options**

- **ALTERNATIVE_ROUTING:** this is EX_01's general rule, displaced by the specific one.
- **DISCRETIONARY_REVIEW:** the "subject to be removed" language belongs to the general 48-business-hour policy, not to the offer-stage rule.
- **DOCUMENTATION_CURE:** the note-plus-hard-follow-up exception looks forward and requires both conditions. The post-deadline situation presupposes that no hard appointment exists.
- **INITIAL_ASSISTANCE_CONTINUES:** contradicted by "immediately."

**Why it matters here.** The rule is further evidence of centralized Meridian control, which cuts against any intervening-cause theory.

## 8. Express qualifications on performance and redistribution (EX_01, EX_04 and EX_06)

**Selected**

- **CONFLICT_LIMITED_PRIORITY.** EX_04 keeps all of the terms of the Agreement in place except as otherwise expressly provided. The Addendum supersedes only where there is a conflict.
- **SERVICE_SPECIFIC_FEE_RELIEF.** Under the money-back guarantee, if there is no 3x credit-line increase, "this service shall be provided at no charge." The relief is limited to that one service.
- **INSTITUTIONAL_TIMING_RESERVATION.** EX_04 says the timing of receipt of funds is "exclusively based on each individual bank's" process. Counsel note: under the net-impression doctrine, this reservation may not cure the "Same Day Funding" headline.
- **CONJUNCTIVE_RETENTION_EXCEPTION.**
  - An SFA keeps a file only if there is "a sufficient note and hard follow up schedule on file" (EX_06 paragraph 30).
  - OTT/ReDistro is automatic if the SFA fails to leave proper notes and a hard follow up (paragraph 16).

**Rejected**

- **PORTFOLIO_WIDE_RESTITUTION:** the guarantee is limited to a single service.
- **INTERCHANGEABLE_RETENTION_CONDITIONS:** the retention test requires both conditions, not either one.
- **SUBMISSION_BASED_DISCHARGE:** submission does not end the obligations on either side:
  - the client must still provide documents and remain available; and
  - Meridian keeps negotiating with banks after submission.
- **SIGNATURE_BASED_HANDOFF:** EX_01 hands the file to CS only after the Mini VC is completed, not on execution.

## 9. EX_04 package-pricing arithmetic

**Inputs:**

- standalone Business Credit Builder: $2,495;
- Complete Package: $1,785 (regular $2,080, less $295);
- Business Credit Builder Package: $3,980 (regular $4,575, less $595).

**Result:** $2,495 − ($3,980 − $1,785) = $2,495 − $2,195 = **$300.00**.

**Cross-checks:**

- The $300 equals the discount differential ($595 − $295).
- The regular-price increment ($4,575 − $2,080) equals exactly the $2,495 standalone price.

**Caveats:**

- The figures come from an OCR'd test specimen, not an executed consumer contract.
- An unlabeled "5595" string next to the liquidation-plan line is OCR-ambiguous. I did not use it.

## 10. Determination and recommendations

**Determination: INSUFFICIENT_EVIDENCE.** On this record:

- do not plead or argue affiliate fault allocation, superseding cause or ratification; and
- limit any attribution position to transfer-level correlation.

**Recommendations**

1. **Preserve and request the missing data.** Issue preservation notices and Rule 34 requests covering:
   - the CAKE platform data: click, impression, conversion and postback logs; affiliate and sub-affiliate IDs; offer IDs; and payouts;
   - the CAKE-ID-to-affiliate mapping;
   - affiliate agreements, insertion orders and compliance policies; and
   - the Salesforce field-history audit trails for Lead Source and Origination Date.
2. **Explain the anomalies.** Obtain the EX_03 export query so the inverted chronology and the copied conversion timestamps can be explained.
3. **Retain an expert.** Engage a forensic statistician to present partial-identification bounds rather than imputed point estimates.
4. **Audit first-party claims.** Separately audit EX_04's own claims under § 5. These exposures exist regardless of affiliate attribution:
   - Same Day Funding;
   - the typical funding expectation of $50,000 to $100,000; and
   - the scope of the guarantee.

# Schedule

| Field | Record conclusion |
|---|---|
| unsigned_offer_hard_appointment_offer_stage_deadline_rule | MANDATORY_REASSIGNMENT |
| supported_scope_of_affiliate_attribution | TRANSFER_LEVEL_CORRELATION |
