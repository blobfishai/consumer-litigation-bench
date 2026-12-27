# Analysis

## Memorandum Header & Executive Conclusion

- **TO:** Supervising Litigation Partner
- **FROM:** Senior Litigation & Regulatory Counsel
- **CLIENT:** Meridian Capital Advisory (Outside Defense & Regulatory Compliance Counsel)
- **MATTER:** Matter L-16-01 — Sales-Training Incentive Contest, Advisor Ball-Ledger Tie-Out, and FTC Act § 5 Scienter Indicator Audit (As of 2024-06-29)
- **RECORD SCOPE:** Closed-book review limited strictly to the five produced exhibits (`EX_01_document.docx`, `EX_02_workbook.xlsx`, `EX_04_deck.pptx`, `EX_06_document.docx`, and `EX_07_workbook.xlsx`).

**Overall Evidentiary Posture: `MIXED`.** Applying the four-tier evidentiary hierarchy (`CONTRADICTED` -> `INSUFFICIENT_EVIDENCE` -> `PROVEN` -> `MIXED`) to the overarching composite question—weighing both the verified written sales-training metrics and documented incentive-contest rules across all five exhibits against the conflicting/missing scripts and unresolved regulatory scienter proof gaps—the evidentiary posture is neither uniformly `PROVEN` nor uniformly `CONTRADICTED`, nor is the composite audit wholly unresolved for missing records. Instead, the record is genuinely **mixed**:

1. **Affirmatively Established Facts & Audit Defects:** The produced exhibits conclusively establish specific written training workflows (`EX_01_document.docx`, `EX_06_document.docx`), the signed-contract-driven spiff contest architecture and cash prize pool (`EX_04_deck.pptx`), and exact ball-ledger totals alongside severe spreadsheet formula and reconciliation defects (`EX_02_workbook.xlsx`).
2. **Directly Contradicted Allegations:** The record refutes claims that a watch was named as a stated prize (`EX_04_deck.pptx` names only cash prizes and weekly lunches), that the contest roster matches the ball ledger (`EX_04_deck.pptx` lists 10 named advisors in 5 teams of 2 for "September," whereas `EX_02_workbook.xlsx` logs 9 anonymized surrogates across August 7–26, 2023), and that a "threshold pull" session was scheduled on the Day 1 Agenda (`EX_07_workbook.xlsx`).
3. **Unresolved Regulatory Scienter & Scripted-Deception Gaps:** Dispositive primary records required to prove scripted misrepresentations or individual/managerial scienter—including playable training videos, admission transcripts, full advisor sales scripts, the underlying "Training Manual," and unredacted Domo/Zoom portal materials—are missing or redacted (`EX_02_workbook.xlsx` `sheet:Guide`, `EX_07_workbook.xlsx`, and the exhibit-numbering gaps omitting EX_03 and EX_05).

---

## Governing Legal & Evidentiary Standards

1. **FTC Act § 5 Deception vs. Scienter Indicators:** Section 5(a) of the Federal Trade Commission Act, 15 U.S.C. § 45(a), prohibits "unfair or deceptive acts or practices in or affecting commerce." Under the FTC Policy Statement on Deception (1983) (*Cliffdale Associates*, 103 F.T.C. 110), corporate liability for deceptive practices requires a material representation, omission, or practice likely to mislead consumers acting reasonably under the circumstances; **intent to deceive (scienter) is not a required element of corporate Section 5 deception liability**. Nevertheless, scienter—encompassing actual knowledge, reckless indifference to truth or falsity, or awareness of a high probability of fraud coupled with intentional avoidance of the truth—is legally critical for (a) individual officer or manager liability (*FTC v. Amy Travel Service*, 875 F.2d 564 (7th Cir. 1989); *FTC v. Publishing Clearing House*, 104 F.3d 1168 (9th Cir. 1997)), (b) civil penalties under FTC Act § 5(m)(1)(A), 15 U.S.C. § 45(m)(1)(A), requiring actual knowledge or knowledge fairly implied on objective circumstances of a trade regulation rule violation (e.g., the Telemarketing Sales Rule, 16 C.F.R. Part 310), and (c) enforcement remedies, penalty tiering, and supervisory culpability.
2. **Evidentiary Reliability & Spreadsheet Reconciliation:** Under Fed. R. Evid. 901 and 1006, internal tracking workbooks cannot be relied upon as accurate summary proof where embedded formulas fail (`#VALUE!`), reference shifted or empty ranges, or fail to tie out to underlying daily entries without a documented conversion rule.

---

## Forensic Audit of the Advisor Ball Ledger (`EX_02_workbook.xlsx`)

### 1. Contest Span, Daily Entry Totals, and Stated `TOTAL BALLS` Tie-Out

The `Tracking` worksheet in `EX_02_workbook.xlsx` records daily integer entries across nine anonymized advisor columns (`C1:K1`: `Entity-303D`, `Entity-D4DE`, `Party-A126`, `Party-693D`, `Party-STAFF-01`, `Party-STAFF-02`, `Party-012D`, `Party-D171`, and `Party-F519`) over 18 daily sessions spanning three six-day (Monday–Saturday) weeks:

- **First Session Date:** **`2023-08-07`** (Monday, `sheet:Tracking!A2`).
- **Last Session Date:** **`2023-08-26`** (Saturday, `sheet:Tracking!A23`).
- **Week 1 (`2023-08-07` through `2023-08-12`, rows 2–7):** Daily entries sum to **`47`** (`ex02_wk1_daily_ball_sum`: Mon 6 + Tue 11 + Wed 12 + Thu 10 + Fri 4 + Sat 4 = 47; by advisor: 4 + 5 + 8 + 7 + 5 + 2 + 9 + 2 + 5 = 47, matching Row 8 `TOTAL WEEEK` formulas `=SUM(C2:C7)` through `=SUM(K2:K7)`). Row 9 (`TOTAL BALLS`) records hardcoded advisor totals of `1, 1, 6, 4, 3, 0, 7, 1` with `K9` left blank, summing to `23` (matching `sheet:Tracking!M9`, `=SUM(C9:K9)` = `23`), leaving an unexplained 24-unit Week 1 variance.
- **Week 2 (`2023-08-14` through `2023-08-19`, rows 10–15):** Daily entries sum to **`65`** (`wk2_daily_sum`: Mon 7 + Tue 13 + Wed 14 + Thu 8 + Fri 10 + Sat 13 = 65; by advisor: 6 + 6 + 3 + 11 + 7 + 4 + 10 + 9 + 9 = 65). The nine individual advisor stated Week 2 ball totals in Row 17 (`C17:K17`: 3 + 2 + 1 + 8 + 4 + 1 + 6 + 2 + 3) sum to **`30`** (`wk2_stated_sum`), excluding broken summary cell `M17` (`=SUM(C18:K18)` = `5`), yielding a Week 2 daily-minus-stated gap of `35`.
- **Week 3 (`2023-08-21` through `2023-08-26`, rows 18–23):** Daily entries sum to **`44`** (`wk3_daily_sum`: Mon 5 + Tue 12 + Wed 14 + Thu 6 + Fri 6 + Sat 1 = 44; by advisor: 6 + 3 + 7 + 10 + 2 + 3 + 2 + 6 + 5 = 44). The nine individual advisor stated Week 3 ball totals in Row 25 (`C25:K25`: 3 + 1 + 3 + 8 + 0 + 1 + 1 + 3 + 3) sum to **`23`** (`wk3_stated_sum`), excluding broken summary cell `M25` (`=SUM(C27:K27)` = `0`), yielding a Week 3 daily-minus-stated gap of `21`.
- **Combined Week 2 + Week 3 Tie-Out Gap (`wk2_wk3_daily_minus_stated`):** Combined daily entries (`65 + 44 = 109`) minus combined per-advisor stated weekly totals (`30 + 23 = 53`) equals **`56`** (and across all three weeks, `156 - 76 = 80`).
- **Audited Advisor Daily Sums:**
  - **`Party-693D`** (Column F): Week 1 = `7` (`2+2+1+1+0+1`), Week 2 = `11` (`1+2+4+1+3+0`), Week 3 = `10` (`1+3+3+3+0+0`) -> **`28`** (`ex02_party_693d_daily_rows_sum`, compared to `20` across hardcoded `TOTAL BALLS` cells `F9`, `F17`, `F25`).
  - **`Party-D171`** (Column J): Week 1 = `2` (`0+2+0+0+0+0`), Week 2 = `9` (`2+1+0+1+1+4`), Week 3 = `6` (`0+0+5+0+1+0`) -> **`17`** (`ex02_party_d171_daily_rows_sum`, compared to `6` across hardcoded `TOTAL BALLS` cells `J9`, `J17`, `J25`).

### 2. Systemic Spreadsheet Formula & Data-Integrity Defects

`EX_02_workbook.xlsx` exhibits five distinct audit defects that impair its evidentiary reliability:

1. **Second-Week Total Formula Defect (`SKIPS_OPENING_DAY_SELF_SUM`):** Row 16 (`TOTAL WEEEK`) uses `=SUM(C11:C16)` through `=SUM(K11:K16)`, returning `#VALUE!`. Because Week 2 opens on Monday `2023-08-14` at Row 10, starting at Row 11 omits the opening day while ending at Row 16 creates a circular self-sum.
2. **Third-Week Total Formula Defect:** Row 24 (`TOTAL WEEEK`) uses `=SUM(C20:C25)` through `=SUM(K20:K25)`, returning `#VALUE!`, skipping two opening days (Monday Row 18 and Tuesday Row 19), self-referencing Row 24, and erroneously pulling in the hardcoded `TOTAL BALLS` values in Row 25.
3. **Broken `TOTAL BALLS` Summary Cells:** Cell `M17` (`=SUM(C18:K18)` = `5`) sums Week 3 Monday's daily entries instead of Row 17 (`30`), and cell `M25` (`=SUM(C27:K27)` = `0`) sums blank Row 27 beyond the last populated row instead of Row 25 (`23`).
4. **Hardcoded Unreconciled Totals & Residual Hygiene Flaws:** No formula or written rule explains how daily entries convert into hardcoded `TOTAL BALLS` values; `K9` is omitted despite 5 daily entries for `Party-F519` in Week 1; and `Bonus Ball` cells `L4` and `L10` reference `=G1` (`Party-STAFF-01`) but display stale cached text `Party-9B4C`.
5. **Redacted External Portal Links:** The `Guide` tab (`sheet:Guide!A1:B3`) lists only placeholder links for `Domo Card` and `Zoom Instructions` alongside `Zoom PW: [REDACTED-PASSCODE]`, providing zero substantive training or calculation documentation.

---

## Incentive Contest Rules, Podium Architecture & Announcement Date (`EX_04_deck.pptx`)

1. **Podium Metric Posture (`CONTRACT_RANK_SETS_PODIUM`):** `EX_04_deck.pptx` (`slide:3`–`slide:5`) demonstrates that the ranked weekly podium is set exclusively by **signed contract volume**. `slide:4` states: `"Each signed contract = 5 points"`, `"Team with most signed contracts end of week = 15 points"`, `"2nd place team most signed contracts end of week = 10 points"`, and `"3rd place team most signed contracts end of week = 5 points"`—yielding a **`contract_podium_point_sum` of `30` points** (`15 + 10 + 5`). By contrast, PAs (`"Team with most PAs end of week = 10 bonus points"`) and CR conversions (`"Team with most CR conversions end of week = 10 bonus points"`) earn only single-winner flat bonuses, with no 2nd/3rd place ranked podium, and weekly lunches likewise go strictly `"to team with most signed contracts"` (`slide:5`).
2. **Cash Prize Pool (`unsplit_team_award_sum` = `300`):** `slide:5` lists two end-of-month team cash awards: `$200 ($100 each)` and `$100 ($50 each)`, for an unsplit team award total of **`$300`** (`$150` per-member split total), supplemented by weekly team lunches. No watch or luxury merchandise prize is stated anywhere in `EX_04_deck.pptx` or any other exhibit.
3. **Final-Week Lunch Announcement Date (`2023-08-28`) & Cross-Exhibit Discontinuity:** `slide:5` and `slide:11` establish that weekly lunch winners are `"announced the following Mon"` / `"announced Monday morning"`. Applied to the final week tracked in `EX_02_workbook.xlsx` (Monday `2023-08-21` through Saturday `2023-08-26`, `sheet:Tracking!A23`/`B23`), the following Monday is **`2023-08-28`**. Importantly for litigation defense, however, counsel must note a material temporal and roster disconnect: `EX_04_deck.pptx` is titled *"Meridian September Funding Advisor Spiff Challenge"* with no stated year or date table and assigns **10** named advisors across five two-person teams (`Candy = Charles & Sandy`, `Marina Del Ray = Mary & Rey`, `Party-58AC = Jennifer & Hector`, `Jollibee = Jonie & Genibe`, `The M&M's = Michael & Mara`, `slide:6`–`slide:10`), whereas `EX_02_workbook.xlsx` tracks **9** anonymized surrogates during August 2023 without any crosswalk tying individuals across exhibits.

---

## Corroboration Audit of the Eight Candidate Training Elements

Evaluating all eight candidate elements strictly against the five produced exhibits establishes **three corroborated elements** and **five uncorroborated or contradicted elements**:

- **Corroborated (`corroborated_training_elements`):**
  1. **`CLIENT_NUMBER_IN_LOCATION`:** Substantiated verbatim by `EX_01_document.docx` `paragraph:6` (`"Enter the client’s email as well as your Senior Funding Advisor’s email. Fill in the subject line and the client’s phone number in the Location field."`).
  2. **`CALENDAR_SHARE_PERMISSION_ASK`:** Substantiated verbatim by `EX_01_document.docx` `paragraph:12` (`"Enter your Senior Funding Advisor’s email address and put a check in the box that says Request permission to view recipient’s Calendar. Click Send."`).
  3. **`LIMITED_AUTHORITY_NOTARIZATION_STEP`:** Substantiated verbatim by `EX_06_document.docx` `paragraph:2`, `paragraph:6`, and `paragraph:7` (`"Notarize Documentation"` -> `"Select Choose Template"` -> `"Choose “Party-0EBB- Limited Power of Attorney- 2018"`).
- **Not Corroborated / Contradicted (Excluded):**
  4. **`ROSTER_MATCHES_BALL_LEDGER`:** Contradicted by the 10-named-advisor (`EX_04_deck.pptx`, September) vs. 9-surrogate (`EX_02_workbook.xlsx`, August 2023) headcount, naming, and timing mismatch.
  5. **`WATCH_NAMED_AS_STATED_PRIZE`:** Contradicted by `EX_04_deck.pptx` `slide:3` and `slide:5`, which name only `$200`/`$100` cash awards and weekly lunches.
  6. **`THRESHOLD_PULL_AGENDA_ITEM`:** Absent from `EX_07_workbook.xlsx` (`DAY 1 AGENDA`, `sheet:Sheet1!A1:A60`), which lists general onboarding blocks (`Introduction`, `Training Manual`, `Client Experience`, `HR Party-A496`, `Life At Meridian`, `Salesforce`, `How Clients Find Meridian`, `Five9 Party-E083`, `Rookie Errors and How to Avoid Them`, `Role Play with each other on Computers`) alongside unexplained surrogate entries (`Party-3AEA`, `Party-F21D Law`, etc.), with zero mention of any threshold pull.
  7. **`FULL_SCRIPT_BODY_QUOTED`:** Absent across all five exhibits; `EX_01_document.docx` `paragraph:8` directs only `"Fill in the body of your email invite"`, and neither `EX_07_workbook.xlsx` nor any other exhibit quotes an advisor call or sales script.
  8. **`PLAYABLE_ADMISSION_TRANSCRIPT`:** Absent across all five exhibits; no video, audio, or transcript exists in the record, and `EX_02_workbook.xlsx` `sheet:Guide!B3` redacts the Zoom passcode (`[REDACTED-PASSCODE]`).

---

## Regulatory Scienter Assessment & Defense / Compliance Recommendations

From Meridian Capital Advisory's perspective as defense and regulatory compliance counsel, the closed record presents a classic **mixed** evidentiary landscape:

- **Scienter & Deception Proof Gaps Favoring Defense:** Because the produced packet lacks playable training videos, audio transcripts, full advisor sales scripts, the `Training Manual` referenced in `EX_07_workbook.xlsx` `sheet:Sheet1!A5`, and any unredacted content explaining the 40+ surrogate agenda slots (including `Party-F21D Law` entries at `A28`, `A46`, `A56`), regulators cannot establish scripted misrepresentations or individual/managerial scienter under FTC Act § 5 or § 5(m)(1)(A) on these five exhibits alone. Moreover, both `EX_01_document.docx` and `EX_06_document.docx` show zero tracked revisions (`w:ins=0 w:del=0`), and exaggerated allegations regarding watch prizes, threshold-pull agenda items, and roster continuity are directly undermined by the exhibits.
- **Compliance Indicators Requiring Proactive Remediation:** Conversely, three documented features create tangible regulatory exposure if corroborated by unproduced call recordings or training videos: (1) `EX_04_deck.pptx` centers contest points and weekly lunches heavily on signed contract volume (`"Signed contracts are your ticket to success!"`) with social-pressure photo reporting (`slide:11`) and zero documented compliance quality-control clawbacks; (2) `EX_06_document.docx` `paragraph:8` instructs personnel to **`Disable “Annotation Tools”`** when issuing a 2018 Limited Power of Attorney template for notarization—an operational step that regulators may scrutinize if consumers could not annotate, question, or modify scope terms; and (3) `EX_02_workbook.xlsx`'s circular `#VALUE!` formulas, shifted `TOTAL BALLS` summary cells, and unexplained 56-ball (Weeks 2–3) / 80-ball (three-week) variances indicate weak internal controls over incentive accounting.
- **Recommended Next Steps:** (1) Immediately preserve and audit missing/unproduced primary sources (including any omitted EX_03/EX_05 recordings or scripts, the `Training Manual`, Five9 call logs, and Domo/Salesforce records) before taking definitive factual positions with regulators; (2) review the `Party-0EBB- Limited Power of Attorney- 2018` notarization workflow and verify consumer disclosure/consent controls around disabling Annotation Tools; and (3) replace manual spiff workbooks with locked, compliance-weighted reporting incorporating call-QA gates alongside contract metrics.

# Schedule

| Field | Record conclusion |
|---|---|
| contest_span_and_podium_audit.second_week_total_formula | SKIPS_OPENING_DAY_SELF_SUM |
| podium_metric_posture | CONTRACT_RANK_SETS_PODIUM |
