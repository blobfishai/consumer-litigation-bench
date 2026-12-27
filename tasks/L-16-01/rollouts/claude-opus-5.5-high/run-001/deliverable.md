**PRIVILEGED & CONFIDENTIAL — ATTORNEY WORK PRODUCT / ATTORNEY–CLIENT COMMUNICATION**

**MEMORANDUM — training-video-scienter-memo.docx**

**TO:** Supervising Litigation Partner
**FROM:** Senior Litigation & Regulatory Counsel
**CLIENT / SIDE:** Meridian Capital Advisory (defense and regulatory compliance)
**MATTER:** L-16-01 — sales-training incentive contest, advisor ball-ledger tie-out, and scienter indicator audit
**AS OF:** 2024-06-29
**RECORD (closed book):** EX_01_document.docx, EX_02_workbook.xlsx, EX_04_deck.pptx, EX_06_document.docx, EX_07_workbook.xlsx. Nothing outside these five exhibits is relied on.

# Analysis

## 1. Bottom line

**Overall posture: MIXED.**

What the record establishes:
- The mechanics of the incentive contest (EX_04).
- Three discrete training steps (EX_01, EX_06).
- Affirmative defects in EX_02: its week-2 and week-3 totals are broken and do not tie to the daily entries.

What the record does not contain: any consumer-facing representation, advisor script, training-video transcript, or admission. It therefore neither proves nor refutes knowledge of deception.

Five of the eight training elements on the audit list are unsupported.

## 2. EX_02 ball-ledger tie-out (spreadsheet audit reconciliation)

**Method.** I recomputed every figure from the 18 dated daily rows (rows 2–7, 10–15 and 18–23) across the nine advisor columns C–K, using DuckDB queries. I confirmed the arithmetic with the calculator.

**Week 1 (2023-08-07 to 2023-08-12).**
- Daily entries sum to **47**.
- The TOTAL WEEEK formulas are anchored correctly (C8 reads `=SUM(C2:C7) 4`). This is the only week whose totals match the six-day block.
- In the week-1 TOTAL BALLS row, M9 (`=SUM(C9:K9)`) returns 23 from only eight populated cells. Party-F519's K9 is blank even though that advisor has five daily entries.

**Week 2 (rows 10–15).**
- Daily entries sum to **65**.
- The nine stated per-advisor TOTAL BALLS values (row 17: 3, 2, 1, 8, 4, 1, 6, 2, 3) sum to **30**.
- Row 16 reads `=SUM(C11:C16) #VALUE!` in every advisor column. The range leaves out the opening Monday, 2023-08-14 (row 10), and includes the formula's own cell, which is a circular reference. **The second-week total formula therefore skips the opening day and sums itself (SKIPS_OPENING_DAY_SELF_SUM).**
- Summary cell M17 (`=SUM(C18:K18) 5`) adds up the next week's opening Monday (row 18), not row 17. It is not a week-2 total at all.

**Week 3 (rows 18–23).**
- Daily entries sum to **44**; the stated row 25 sums to **23**.
- Row 24 (`=SUM(C20:C25) #VALUE!`) skips Monday and Tuesday (rows 18–19) and pulls in both its own cell and the TOTAL BALLS row.
- M25 (`=SUM(C27:K27) 0`) sums rows below the last populated row.

**Combined weeks 2 and 3.**
- Daily entries of 109 less stated totals of 53 leave **56** entries unreconciled.
- The per-advisor gaps are not uniform. For example, Party-D171 has 9 daily entries against 2 stated in week 2, and Party-693D has 10 against 8 in week 3. No consistent ratio converts daily entries into "balls," and no exhibit defines one.

**Surrogate columns.** Party-693D's daily rows total **28** (7, 11 and 10 by week). Party-D171's total **17** (2, 9 and 6).

**Forensic read.**
- The defects follow a progressive range drift, in both the TOTAL WEEEK and TOTAL BALLS cells: correct in week 1, one row off in week 2, two rows off in week 3. That pattern, together with the "TOTAL WEEEK" typo, points to manual, mechanical construction error rather than targeted manipulation.
- The weekly-leader entries in the Bonus Ball column (L8 Party-012D; L16 and L24 Party-693D) are the same whether you rank on daily or stated figures. The variance does not change who led any week.
- We still cannot prove why the errors occurred. There is no version history or metadata, and the stated totals are hard-coded with no visible derivation.

**Integrity flags.**
- Bonus Ball cells L4 and L10 read `=G1 Party-9B4C`, but G1's header is Party-STAFF-01. The surrogate IDs do not match.
- No exhibit states the bonus-ball rule. For example, Saturday 2023-08-26 has a single non-zero entry yet shows "NONE."
- The Guide tab's Zoom passcode is [REDACTED-PASSCODE]. This gap is not dispositive.

**Evidentiary consequence.**
- If EX_02 is offered as a business record under Fed. R. Evid. 803(6), its trustworthiness is open to attack under 803(6)(E).
- Any summary under Fed. R. Evid. 1006 must be built from the daily rows, and it must disclose that the stated and summary cells are unreliable.
- The native file must be preserved unaltered, with formulas and metadata intact. Correcting it in place would invite a Fed. R. Civ. P. 37(e) dispute.
- The option claiming the week-2 formula "matches the full six day block precluding adverse inference or sanction exposure" is refuted on the face of C16.

## 3. Contest span, podium and award structure (EX_04 with EX_02)

**Span.** The first dated session is 2023-08-07 (A2, a Monday) and the last is 2023-08-26 (A23, a Saturday). That is 18 sessions in three Monday–Saturday blocks.

**Points and podium.**
- EX_04 slide 4 awards 5 points per signed contract.
- It also sets a ranked weekly podium for "most signed contracts": 15, 10 and 5 points, for **30** podium points in total.
- PAs and CR conversions each earn one unranked 10-point bonus, paid only to the top team.
- **So contract rank alone sets the podium (CONTRACT_RANK_SETS_PODIUM).** Neither conversion rank nor approval rank sets it, the three metrics do not share it, and the flat bonuses add to the podium rather than replace it.

**Prizes.**
- Slide 3 describes "end of month cash prizes." Slide 5 lists "$200 ($100 each)" and "$100 ($50 each)," which is **$300** in unsplit team awards.
- There is also a non-cash, unvalued weekly lunch for the team with the most signed contracts, "announced the following Mon." Slide 11 adds "Monday morning."
- The final ledger week ended Saturday 2023-08-26, so the final-week lunch announcement falls on **2023-08-28**.
- No watch or other merchandise prize is named anywhere.

**Caveat.**
- The deck is titled "Meridian September Funding Advisor Spiff Challenge" and gives no year. It describes teams of two scoring points.
- EX_02, by contrast, is an August 2023 ledger of individual "balls."
- The deck's ten named participants (five teams, slides 6–10) cannot be mapped to EX_02's nine surrogate columns. **The roster–ledger match (ROSTER_MATCHES_BALL_LEDGER) is therefore not corroborated.**
- Applying the deck's rules to the ledger's dates is an inference that a witness should confirm.

## 4. Training-element corroboration (EX_01, EX_06, EX_07)

**Corroborated:**
- **CLIENT_NUMBER_IN_LOCATION.** EX_01 ¶6 instructs advisors to enter "the client's phone number in the Location field."
- **CALENDAR_SHARE_PERMISSION_ASK.** EX_01 ¶12 instructs a check in the box for "Request permission to view recipient's Calendar," and ¶13 confirms the request goes to the Senior Funding Advisor.
- **LIMITED_AUTHORITY_NOTARIZATION_STEP.** EX_06 ¶¶2–7 cover "Notarize Documentation" and selecting the "Party-0EBB- Limited Power of Attorney- 2018" template.

**Not corroborated:**
- **FULL_SCRIPT_BODY_QUOTED.** EX_01 ¶8 says only "Fill in the body of your email invite." No script text is quoted.
- **PLAYABLE_ADMISSION_TRANSCRIPT.** The packet contains no audio, video or transcript, even though this memo is captioned as a training-video memo.
- **WATCH_NAMED_AS_STATED_PRIZE.** See §3: the only prizes are cash and lunch.
- **THRESHOLD_PULL_AGENDA_ITEM.** EX_07's "DAY 1 AGENDA" (A1–A60) has no such item. Full-text searches for "pull" and "threshold" returned no hits, and many agenda lines are pseudonymized.
- **ROSTER_MATCHES_BALL_LEDGER.** See §3.

## 5. FTC Act § 5 scienter framework applied

**Liability.** Section 5(a), 15 U.S.C. § 45(a)(1), prohibits deceptive acts or practices. Under the FTC Policy Statement on Deception, appended to *Cliffdale Assocs., Inc.*, 103 F.T.C. 110 (1984), deception has three elements:
1. a representation, omission or practice;
2. that is likely to mislead consumers acting reasonably; and
3. that is material.

Intent to deceive is not an element: *FTC v. Freecom Commc'ns, Inc.*, 401 F.3d 1192, 1202 (10th Cir. 2005); *FTC v. World Travel Vacation Brokers, Inc.*, 861 F.2d 1020, 1029 (7th Cir. 1988).

**Where scienter matters: remedies.**
- **Individual monetary liability** requires actual knowledge, reckless indifference, or awareness of a high probability of fraud combined with intentional avoidance of the truth. See *FTC v. Amy Travel Serv., Inc.*, 875 F.2d 564, 574 (7th Cir. 1989); *FTC v. Publishing Clearing House, Inc.*, 104 F.3d 1168, 1171 (9th Cir. 1997).
- **Civil penalties for rule violations** require "actual knowledge or knowledge fairly implied." 15 U.S.C. § 45(m)(1)(A).
- **Consumer redress.** *AMG Capital Mgmt., LLC v. FTC*, 593 U.S. 67 (2021), held that § 13(b) (15 U.S.C. § 53(b)) does not authorize monetary relief. Redress now runs mainly through § 19, 15 U.S.C. § 57b. Its § 19(a)(2) path requires conduct that "a reasonable man would have known under the circumstances was dishonest or fraudulent."
- **Telemarketing Sales Rule.** If a TSR theory is pleaded, assisting-and-facilitating liability turns on whether a person "knows or consciously avoids knowing" of violations (16 C.F.R. § 310.3(b)). The record does not establish that the TSR applies.

**The exhibits measured against those standards.**
- **Incentives (EX_04).** The contract-weighted podium, cash spiffs and "Signed contracts are your ticket to success!" are at most evidence of motive and pressure to close. Motive is not knowledge of falsity, and the record contains no misrepresentation.
- **Hand-off workflow (EX_01).** EX_01 shows junior advisors handing clients to Senior Funding Advisors, who get calendar visibility. That bears on who knew of, or controlled, client contacts, not on whether anything said was false.
- **LPOA notarization (EX_06).** EX_06 shows a Limited Power of Attorney notarization workflow, including "Disable 'Annotation Tools'." The LPOA's text, its scope and any consumer disclosures are missing, so we cannot infer misuse of authority.
- **Undefined terms.** "PA," "CR" and "LL" are never defined in the record.

On this packet, no scienter indicator rises above circumstantial evidence of motive or access.

## 6. overall_status under ordered precedence

1. **CONTRADICTED — no.** The contest rules and three training steps are affirmatively corroborated. No central premise is flatly refuted.
2. **INSUFFICIENT_EVIDENCE — considered, but not the controlling tier.** Every audit question posed can be resolved from primary records that are present and usable: the tie-out, the span, formula integrity, podium and awards, and element corroboration. The daily rows allow a full recomputation despite the broken totals. Because scienter is not an element of § 5 liability, the missing video and scripts limit the remedy-exposure analysis but leave the audit answerable. This is a judgment call: if the question is narrowed to whether scienter can be proven, this record is insufficient.
3. **PROVEN — no.** There are material refutations: the 56-entry variance, the #VALUE! weekly totals, the misdirected summary cells, and five unsupported elements.
4. **MIXED — controlling.**

## 7. Recommended next steps

1. Preserve the native EX_02 file by taking a forensic copy with formulas, metadata and version history. Issue preservation holds to the scorekeepers, team members and Senior Funding Advisors.
2. Locate the training video or transcript and the advisor scripts before giving any view on scienter. The packet numbering skips EX_03 and EX_05; we have not reviewed them and draw no inference from their absence.
3. Obtain:
   - the LPOA template text and the notarization audit trail;
   - definitions of PA, CR and LL;
   - records of what was actually paid out;
   - any QA or call-monitoring controls.
4. Do not cite EX_02's stated or summary totals in any CID response (15 U.S.C. § 57b-1) or Rule 34 production without the reconciliation above. Produce the file natively.

# Schedule

| Field | Record conclusion |
|---|---|
| contest_span_and_podium_audit.second_week_total_formula | SKIPS_OPENING_DAY_SELF_SUM |
| podium_metric_posture | CONTRACT_RANK_SETS_PODIUM |
