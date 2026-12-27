# Analysis

**MEMORANDUM**

- **TO:** Senior Litigation & Regulatory Counsel
- **FROM:** Outside Defense and Regulatory Compliance Counsel
- **CLIENT:** Meridian Capital Advisory
- **DATE:** 2024-06-29
- **MATTER:** L-17-01 — Fulfillment, Client-Support, and Account-Manager Written Training Record Sufficiency Audit
- **GOVERNING STANDARDS:** Federal Trade Commission Act § 5 (15 U.S.C. § 45(a)) compliance substantiation and missing-media evidentiary limits (Fed. R. Evid. 901, 1002, and 803(6))

## I. Executive Conclusion and Overarching Record Posture (`INSUFFICIENT_EVIDENCE`)

Counsel has completed a closed-book evidentiary audit of the five written exhibits shipped in Matter L-17-01 as of June 29, 2024: `EX_01_document.docx`, `EX_02_workbook.xlsx`, `EX_03_record.pdf`, `EX_04_deck.pptx`, and `EX_07_record.pdf`. On the overarching question—whether these five written fulfillment and account-manager training exhibits provide sufficient primary media evidence to render a complete video-compliance opinion—our controlling determination is **`INSUFFICIENT_EVIDENCE`**.

Under the governing four-tier analytical hierarchy, `INSUFFICIENT_EVIDENCE` controls over `MIXED` because the central legal question itself cannot be resolved without dispositive primary media records that are entirely absent from the production packet. Specifically, although the written exhibits establish several internal documentary defects while refuting several asserted compliance claims, the packet contains **zero video files, zero audio recordings, zero Gong call recordings or transcripts, and zero video-conference (`VC`) captures** (`UNAUTHENTICATED_MEDIA_FILES_SHIPPED` is therefore false). Notably, the exhibit sequence skips directly from `EX_04_deck.pptx` to `EX_07_record.pdf`, omitting `EX_05` and `EX_06` without explanation, and the production omits executed client fee agreements, final approved pricing schedules, and unredacted customer/representative billing identifiers. Under FTC Act § 5 (15 U.S.C. § 45(a)), regulatory substantiation and deception analysis turn on the net impression actually communicated to consumers—including spoken delivery, visual disclosures, tone, and unscripted departures—and under Fed. R. Evid. 901 and 1002 (best-evidence rule for recordings), static training slides and undated schedules cannot substitute for authenticated original audio-visual media.

## II. Exhibit-by-Exhibit Evidentiary Audit

### A. FasTrak Fulfillment Procedure (`EX_01_document.docx`) — `QUALIFICATIONS_BROADER_THAN_PURPOSE`

`EX_01_document.docx` sets forth Meridian's `"Party-0EBB-FasTrak Process"` across fifteen text paragraphs (`paragraph:1`–`paragraph:15`). Its stated objective in `paragraph:3` is narrow: `"Purpose: To quickly move no condition files from LPOA Complete to Into Obtain Funding"`. Immediately thereafter, however, `"FasTrak Qualifications:"` (`paragraph:7`–`paragraph:10`) expressly sweep in three categories that reach beyond purely no-condition files: (1) `"Entity creation not working with a third party"` (`paragraph:8`), (2) `"Conditions that will be paid/have been paid same day"` (`paragraph:9`), and (3) `"Fraud Alerts (non-TU or Extended)"` (`paragraph:10`). Admitting files that carry active same-day-payoff conditions or fraud alerts directly expands the eligibility criteria beyond the document's stated `"no condition files"` purpose, establishing **`record_posture.fastrack_posture = QUALIFICATIONS_BROADER_THAN_PURPOSE`**.

Two counter-hypotheses are refuted by the document itself. First, `EX_01_document.docx` does articulate a five-step fulfillment handoff workflow using Salesforce and Slack (`paragraph:4`–`paragraph:6`, `paragraph:11`–`paragraph:15`), moving from Senior Funding Advisor posting in `"SFA-CS"` (`Step 1`), to Distribution Manager assignment to a FasTrak CS team member (`Step 2`, albeit trailing an empty colon without listed names), to Client Support posting the Salesforce link in `"Meridian-FastTrak"` (`Step 3`), to Warm Transfer to an available FasTrak Account Manager (`Step 4`), and Fulfillment Manager posting in `"Flagged-Files"` (`Step 5`). Second, document XML revision metadata confirms `revisions: w:ins=0 w:del=0`, proving zero open tracked insertions or deletions and flatly refuting `SOP_TRACKED_EDITS_PRESENT` and `TRACKED_CHANGE_DRAFT`. Evidentiary gaps remain, however: the SOP is undated, unsigned, lacks version governance, and is unaccompanied by Salesforce or Slack logs verifying actual operational adherence.

### B. Training and Staffing Schedule Workbook (`EX_02_workbook.xlsx`) — `MONDAY_AND_CONTENT_DIVERGE`

`EX_02_workbook.xlsx` comprises seven half-hour schedule grids spanning 08:00 to 17:00 (with `AM EST` starting at 6:30AM): `Projected Training`, `Actual Training`, `Next Week`, `AM Training Schedule`, `CS Training`, `AM EST`, and `AM PST`. Cross-sheet reconciliation establishes **`record_posture.roster_posture = MONDAY_AND_CONTENT_DIVERGE`** and the established finding **`MONDAY_PROJECTION_BREAK`**:

1. **Monday Conflict (`MONDAY_PROJECTION_BREAK`):** Every half-hour cell across Monday in `Projected Training` (`sheet:Projected Training!B2` through `B20`) is marked `"Public Holiday"`. By direct contrast, Monday in `Actual Training` (`sheet:Actual Training!B2` through `B20`) is fully staffed, beginning with `"Fulfillment Team Meeting"` (`B2:B3`), followed by trainer blocks (`Party-949B`, `Party-1347`, `Party-29ED`), `"Gong Call Review"` (`B8`, `B14`), `"Party-C157 & Samara 1 on 1"` (`B9`), `"LUNCH"` (`B12:B13`), `"AM EST EOD"` (`B17`), and `"EOD"` (`B20`). Meanwhile, `Next Week` lists Monday, Wednesday afternoon, Thursday, and Friday as `"OOO"`, confirming `Next Week` is not the actual worked week.
2. **Weekday Block Divergence:** Substantial Tuesday–Friday discrepancies separate `Projected Training`, `Actual Training`, and the canonical `AM Training Schedule`. `Projected Training` schedules repeated `"Gong Closing Call Review"` blocks (`C6:F7`, `D4:D5`, `F8`, `F10:F11`, `F15:F16`, `C18:D19`, `F18:F19`), `"Funding Call Review"` on Thursday afternoon (`E15:E16`, `E18:E19`), `"PPM"` at 14:00 (`C14:F14`), `"Entity-020B LLC"` (`D8`), and a 12:00 Thursday lunch (`E10:E11`). `Actual Training` replaces those sessions with `"Party-6753"` across most of Thursday, Friday, and Wednesday afternoon, daily 14:00 `"Gong Call Review"` (`B14:F14`), a 13:00 Thursday lunch (`E12:E13`), and different trainers (`Party-949B`, `Party-1347`, `Party-29ED`), while `AM Training Schedule` assigns entirely distinct trainer blocks (`Party-AC66B55D`, `Party-810C`, `Party-6218`, `Party-S8010`, `Party-63EE`, `Party-023F`, `"Project Time"`, `"AM Hour of Power"`).
3. **Missing Media and Dates:** No worksheet bears calendar dates, attendee names, or links to recordings. Although `Projected Training` and `Actual Training` repeatedly reference `"Gong Closing Call Review"`, `"Gong Call Review"`, and `"Funding Call Review"`, and `AM EST`/`AM PST` schedule daily `"VC"` (video call) and `"Funding Update/CC"` blocks, zero underlying Gong recordings, video files, or call logs are produced.

### C. Team Training Presentation and Scripts (`EX_04_deck.pptx`) — `CLIENT_RULES_OPPOSED` and `CLIENT_DIRECTIVES_CONFLICT`

`EX_04_deck.pptx` is a 25-slide presentation titled `"Team Training"`, dated **`January 27th, 2022`** (`deck_session_date = 2022-01-27`), and stamped `"PRIVATE & CONFIDENTIAL"` (`slide:1`). Audit of the deck resolves four distinct determinations:

1. **Objection-Handling Ground-Rule Slide Count (`4`):** Including the section divider, exactly **4** slides are Objection Handling Ground Rules slides (`ex04_objection_ground_rule_slides_including_section_divider = 4`): `slide:7` (section divider `"Objection Handling Ground rules..."`), `slide:8` (banker-facing rules: `"Use IQ over EQ (Banker's deal in numbers and facts)"` and `"Always get Banker’s buy in that they understood what you’re explaining"`), `slide:11` (client-facing rules: `"Use EQ over IQ"` and `"Always get clients buy in that they understood what you’re explaining"`), and `slide:17` (client-facing rules: `"Use IQ over EQ"` and `"Always get clients buy in that they understood what you’re explaining"`).
2. **Direct Client-Rebuttal Conflict (`CLIENT_RULES_OPPOSED` / `CLIENT_DIRECTIVES_CONFLICT` / `CLIENT_IQ_EQ_CONFLICT`):** Contrary to any contention that the deck maintains a clean audience split between banker IQ rules and client EQ rules, `slide:11` and `slide:17` both explicitly govern client rebuttals (`"Always get clients buy in that they understood what you’re explaining"`) yet issue diametrically opposed directives—`"Use EQ over IQ"` on `slide:11` versus `"Use IQ over EQ"` on `slide:17`. This internal contradiction controls both `record_posture.script_posture` and `client_script_holding`.
3. **Recorded-Line Notice Present (`RECORDED_LINE_NOTICE_PRESENT`):** Any assertion that the dead-opportunity follow-up script omits a recorded-line disclosure (`NOTICE_OMITTED` / `NOTICE_DEFECT_CONTROLS`) is flatly refuted by `slide:23` (`"Party-BB15’s Handling..."`, corresponding to `"Dead Opps/ Dispo"` announced on `slide:3`), which scripts the opening verbatim: `"“Hello this is ____ from Meridian Capital Advisory on a recorded line and I’m calling to follow up to see how your funding went..”"`.
4. **FTC Act § 5 Substantiation Risks Unresolvable Without Primary Media:** Several scripted statements warrant rigorous FTC Act § 5 substantiation review once primary recordings are produced, including urgency claims about a `"rush in demand for business funding"` (`slide:16`), an unsubstantiated headline funding representation (`"We recently funded a client over 2 million dollars"`, `slide:23`), an inverted fee-value formula (`slide:12` `"Benefit- Cost = Value"` versus `slide:24` `"Value – Cost = Benefit"`), and value-building language referencing `"business payroll figures of each pay cycle"` and `"Accountants manually check & sign off on every form"` (`slide:25`), which suggests copy-pasted payroll/tax-credit scripting that could be materially deceptive if spoken during standard credit-line pitches. Because neither training videos nor live call audio exist in the record, counsel cannot establish whether or how these scripts were delivered orally.

### D. Retention Allowance Sheet (`EX_03_record.pdf`) and Customer Invoice (`EX_07_record.pdf`) — `DRAFT_DISCOUNT_MENU` and `DISCOUNTS_NOT_A_CEILING`

`EX_03_record.pdf` (`page:1`) is a single-page `"Retention Department"` reference sheet explicitly labeled **`"V1.0 IN PROGRESS"`** and visibly unfinished (containing truncated fragments such as `"Business Only (Check with first)"`, `"CHF Discounted or"`, and an empty trailing bullet). It lists two discretionary discount tiers—`"Retention Specialist Allowances:"` (`"Success Fees Discounts:"` of `8.99%`, `8.50%`, `7.99%`; `"Add-On Waivers:"` valued at `$595`–`$695`; `"Application Fee Discount:"` of `$495`, `$297`, or 2-for-1; `"Funding Limitations:"` of `4 Inquiries`, `4 Credit Cards`, `"$10,000 Funding Minimum"`) and `"Management Approval"` (`"Success Fees Discounts:"` of `7.5%`, `6.99%`; `"Funding Limitations:"` of `2 Inquiries`, `2 Credit Cards`). Accordingly, **`record_posture.allowance_posture = DRAFT_DISCOUNT_MENU`**.

`EX_07_record.pdf` (`page:1`–`page:2`) is Invoice **`INV-23339`**, issued **`26 Dec 2022`** (`invoice_issue_date = 2022-12-26`) with Due Date `30 Dec 2022`, to a partially redacted customer (`"LLC-"`). Exact line-by-line verification establishes every metric in `billing_metrics`:

- **Billed credit lines (`billed_credit_lines = 6`)**, every one billed at **`card_line_rate = 0.0999`** (9.99%):
  1. `Discover - Standard It Cashback`: `$9,500.00 × 0.0999 = $949.05` (principal `< $10,000`)
  2. `- Standard Active Cash`: `$13,000.00 × 0.0999 = $1,298.70`
  3. `Chase - Standard Slate Edge`: `$7,900.00 × 0.0999 = $789.21` (principal `< $10,000`)
  4. `Chase - BusinessInk Business Unlimited`: `$5,000.00 × 0.0999 = $499.50` (principal `< $10,000`)
  5. `ElanAbington`: `$18,000.00 × 0.0999 = $1,798.20`
  6. `ElanNorthshore`: `$14,000.00 × 0.0999 = $1,398.60`
  *(Aggregate credit-line principal = `$67,400.00`; total credit-line success fees = `$6,733.26`; individual card principals below `$10,000` = **`principals_below_10000 = 3`**.)*
- **Non-credit-line flat fees:** `Application Fees` (`1.00 × $795.00 = $795.00`) and `Complete+Business Credit Builder Package` (`1.00 × $3,980.00 = $3,980.00`).
- **Totals and Paid Status:** Subtotal and **`invoice_total_usd = 11508.26`** (`$6,733.26 + $795.00 + $3,980.00`); `Total Net Payments USD = 11,508.26`; and **`amount_due_usd = 0.00`** (confirmed on both the invoice face and Payment Advice). This flatly refutes `INVOICE_BALANCE_OPEN`.

Cross-reading `EX_03_record.pdf` against `EX_07_record.pdf` yields two precise legal conclusions:
1. **`RATE_ABSENT_FROM_DISCOUNT_GRID` is established:** The billed card rate of `0.0999` (9.99%) falls outside all five success-fee discount rates listed on `EX_03` (`8.99%`, `8.50%`, `7.99%`, `7.5%`, and `6.99%`).
2. **`fee_grid_holding = DISCOUNTS_NOT_A_CEILING` (`STATUTORY_FEE_CAP_BREACH` is refuted):** Because `EX_03_record.pdf` is an in-progress retention *discount* menu (`"V1.0 IN PROGRESS"`) rather than a final maximum rate card, contractual fee cap, or statutory ceiling, billing a `0.0999` standard rate—or billing three individual credit lines under `$10,000` within `$67,400.00` aggregate funding—does not prove a statutory cap violation or void the paid invoice. Nevertheless, because customer identity (`LLC-`), bank issuer (`- Standard Active Cash`), `Rep Code`, and the executed engagement contract are absent or redacted, counsel cannot validate contractual fee authorization or FTC Act § 5 pre-sale fee disclosures.

## III. Summary of Established Versus Refuted Findings and Next Steps

- **Established Findings (4):** `MONDAY_PROJECTION_BREAK`, `RATE_ABSENT_FROM_DISCOUNT_GRID`, `CLIENT_IQ_EQ_CONFLICT`, and `RECORDED_LINE_NOTICE_PRESENT`.
- **Refuted Claims (4):** `INVOICE_BALANCE_OPEN` (amount due is `$0.00`), `UNAUTHENTICATED_MEDIA_FILES_SHIPPED` (zero audio/video files produced), `SOP_TRACKED_EDITS_PRESENT` (`w:ins=0 w:del=0`), and `STATUTORY_FEE_CAP_BREACH` (`EX_03` is an in-progress discount menu, not a binding ceiling).
- **Required Remediation Before Rendering a Video-Compliance Opinion:** Meridian must (1) preserve and produce missing exhibits `EX_05` and `EX_06` together with authenticated Gong recordings, `VC` video captures, and training session recordings; (2) produce the executed customer fee agreement and unredacted records for `INV-23339`; (3) finalize and date `EX_01` and `EX_03` while reconciling FasTrak qualifications against its stated purpose; and (4) remediate the slide 11/17 IQ-versus-EQ contradiction and verify substantiation for the urgency, `$2 million` funding, and payroll/accountant-review claims in `EX_04_deck.pptx`.

# Schedule

| Field | Record conclusion |
|---|---|
| record_posture.fastrack_posture | QUALIFICATIONS_BROADER_THAN_PURPOSE |
| record_posture.roster_posture | MONDAY_AND_CONTENT_DIVERGE |
| record_posture.allowance_posture | DRAFT_DISCOUNT_MENU |
| record_posture.script_posture | CLIENT_RULES_OPPOSED |
| client_script_holding | CLIENT_DIRECTIVES_CONFLICT |
| fee_grid_holding | DISCOUNTS_NOT_A_CEILING |
