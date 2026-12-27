# MEMORANDUM — fulfillment-video-compliance-memo.docx

**PRIVILEGED & CONFIDENTIAL — ATTORNEY–CLIENT COMMUNICATION / ATTORNEY WORK PRODUCT (Fed. R. Civ. P. 26(b)(3))**

**TO:** Supervising Litigation Partner
**FROM:** Senior Litigation & Regulatory Counsel
**CLIENT:** Meridian Capital Advisory (outside defense and regulatory compliance counsel)
**MATTER:** L-17-01 — Fulfillment, client-support, and account-manager written training record sufficiency audit
**AS OF:** June 29, 2024
**RECORD:** EX_01_document.docx, EX_02_workbook.xlsx, EX_03_record.pdf, EX_04_deck.pptx, EX_07_record.pdf (closed book; nothing else considered)

# Analysis

## I. Question presented and short answer

**Question.** Do the five written fulfillment and account-manager training exhibits provide sufficient primary media evidence to render a complete video-compliance opinion under FTC Act § 5 substantiation principles?

**Answer: No. Overall status is INSUFFICIENT_EVIDENCE.**

All five exhibits are written: a Word procedure, an Excel roster, two PDFs, and a PowerPoint deck. The packet has no video or audio recording, transcript, Gong export, call log, attendance record, or system metadata. A full-text search of every visible record for "video" returns nothing.

The written record itself shows that the decisive media exist, or existed, somewhere else:
- The dead-opportunity script opens "from Meridian Capital Advisory on a recorded line" (EX_04, slide 23).
- The rosters schedule recurring "Gong Closing Call Review," "Gong Call Review," and "Funding Call Review" blocks (EX_02, Projected Training and Actual Training tabs).
- The AM EST and AM PST tabs mark 9 of 19 daily half-hour slots as "VC," a term the record never defines.

What representatives actually said and showed on calls can be proven only by the recordings themselves (Fed. R. Evid. 1002). The central question therefore stays unresolved for want of primary proof.

The status tiers are applied in order:
- **CONTRADICTED does not apply.** No exhibit flatly refutes the premise of the inquiry; the media are simply missing.
- **INSUFFICIENT_EVIDENCE controls, and it outranks MIXED.** That holds even though the written record independently establishes four findings (MONDAY_PROJECTION_BREAK, RATE_ABSENT_FROM_DISCOUNT_GRID, CLIENT_IQ_EQ_CONFLICT, RECORDED_LINE_NOTICE_PRESENT) and refutes several theories offered against the client.

## II. Governing standards

1. **FTC Act § 5.** 15 U.S.C. § 45(a)(1) prohibits unfair or deceptive acts or practices.
   - Deception is judged under the FTC Policy Statement on Deception, appended to *Cliffdale Assocs., Inc.*, 103 F.T.C. 110, 174 (1984): a material representation, omission, or practice likely to mislead a reasonable consumer.
   - Unfairness is judged under 15 U.S.C. § 45(n).
   - Section 5 also protects small-business purchasers (*FTC v. IFC Credit Corp.*, 543 F. Supp. 2d 925 (N.D. Ill. 2008)). That matters here because EX_03 limits funding to "Business Only."
2. **Substantiation.** Under the FTC Policy Statement Regarding Advertising Substantiation, appended to *Thompson Medical Co.*, 104 F.T.C. 648, 839 (1984), a seller must have a reasonable basis for an objective claim *before* making it. An opinion therefore needs proof of (a) what was actually said and (b) the support the company held at that time. A training script proves neither.
3. **Telemarketing Sales Rule, 16 C.F.R. pt. 310.**
   - Recordkeeping is governed by § 310.5.
   - Business-to-business calls are exempt under § 310.6(b)(7), but the FTC's 2024 amendments narrowed that exemption so that misrepresentations in B2B calls now fall within the Rule.
   - Whether particular calls are covered depends on facts only the call records can supply.
4. **Original-recording and authentication rules.**
   - Fed. R. Evid. 1001(b), (d) and 1002 require the original recording to prove what it contains. None of the Rule 1004 exceptions is shown (originals lost without bad faith, not obtainable, in the opponent's control, or collateral).
   - Recordings need a foundation under Fed. R. Evid. 901(a) and (b)(1), (b)(5), (b)(9), or certification under Fed. R. Evid. 902(13)–(14).
   - The roster and invoice are at most business records under Fed. R. Evid. 803(6), subject to the completeness rule in Fed. R. Evid. 106.
5. **Discovery and preservation.**
   - Fed. R. Civ. P. 34(a)(1)(A) expressly reaches "sound recordings, images."
   - Rule 26(b)(1) governs proportionality.
   - Rule 37(e) governs loss of electronically stored information.
6. **Recording consent.**
   - A recorded-line disclosure is the standard safeguard under all-party-consent statutes such as Cal. Penal Code §§ 632 and 632.7 (*Kearney v. Salomon Smith Barney, Inc.*, 39 Cal. 4th 95 (2006)).
   - Federal law requires only one party's consent (18 U.S.C. § 2511(2)(d)).

## III. Exhibit findings

### A. EX_01 FasTrak procedure: `QUALIFICATIONS_BROADER_THAN_PURPOSE`

- **Purpose versus qualifications.** The stated purpose is "To quickly move no condition files from LPOA Complete to Into Obtain Funding" (paragraph 3). The "FasTrak Qualifications" (paragraphs 8–10) nonetheless admit:
  - "Entity creation not working with a third party";
  - "Conditions that will be paid/have been paid same day";
  - "Fraud Alerts (non-TU or Extended)."
  Each of these is a condition or an open issue, so the qualifications reach files the purpose excludes.
- **Not a draft.** The revision scan reads "w:ins=0 w:del=0," so SOP_TRACKED_EDITS_PRESENT is not established.
- **It is a real operating procedure.** It governs the funding workflow and lists five operating steps (paragraphs 11–15). The Step 2 assignee field ends in a bare colon; that is a drafting gap, not missing steps.
- **Regulatory significance.** A fast track that sends fraud-alert files into "Obtain Funding" is a control weakness a regulator would examine.
- **Underlying records are absent.** The Slack channels the procedure relies on ("SFA-CS," "Meridian-FastTrak," "Flagged-Files"), Salesforce, and the live "Warm Transfer" are not in the packet.

### B. EX_02 roster: `MONDAY_AND_CONTENT_DIVERGE`; MONDAY_PROJECTION_BREAK established

- **Monday.** I compared the Projected Training and Actual Training tabs slot by slot (19 half-hour slots, 08:00–17:00). Projected Monday reads "Public Holiday" in all 19 slots. Actual Monday has no holiday slots and opens with "Fulfillment Team Meeting" (cell B2).
- **Other weekdays.** Tuesday through Friday also differ, in 13, 12, 13, and 14 slots respectively. That is 52 weekday differences and 71 of 95 cells overall. For example, projected Wednesday 09:00 reads "Gong Closing Call Review" while actual reads "Gong Call Review." The variance is neither Monday-only nor mere spelling drift.
- **The other tabs do not reconcile it.**
  - "Next Week" is not the worked week: it marks Monday, Thursday, and Friday "OOO" in every slot, and Wednesday in 9 slots.
  - The canonical "AM Training Schedule" differs from Actual in 73 of 95 cells and from Projected in 70.
- **Limits of the workbook.** It carries no calendar dates, so it cannot be tied to any recording. It shows sessions were scheduled, not attended: there are no sign-ins or training-system completion records.

### C. EX_03 retention sheet: `DRAFT_DISCOUNT_MENU`

- **What it lists.** Under "Retention Specialist Allowances":
  - "Success Fees Discounts" of 8.99%, 8.50%, and 7.99%;
  - add-on waivers ($595/$695 values);
  - application-fee discounts;
  - "Funding Limitations": 4 inquiries, 4 credit cards, "Business Only," and a "$10,000 Funding Minimum";
  - a "Management Approval" tier: 7.5% and 6.99%, 2 inquiries, 2 cards.
- **Why it is a draft menu.** It is marked "V1.0 IN PROGRESS," is undated and unsigned, and contains an empty bullet and an unfinished "CHF Discounted or" entry.
- **Why the other options fail.** The two tiers step down from one another rather than conflict. The text is legible. Rates appear alongside the waivers.

### D. EX_07 invoice INV-23339: billing metrics

- **Dates.** Invoice Date "26 Dec 2022" (2022-12-26); Due Date "30 Dec 2022."
- **Credit lines.** Six lines are each billed at 0.0999:
  - Discover – Standard It Cashback: 9,500.00 principal, 949.05 fee
  - (issuer blank) – Standard Active Cash: 13,000.00 principal, 1,298.70 fee
  - Chase – Standard Slate Edge: 7,900.00 principal, 789.21 fee
  - Chase – Business Ink Business Unlimited: 5,000.00 principal, 499.50 fee
  - ElanAbington: 18,000.00 principal, 1,798.20 fee
  - ElanNorthshore: 14,000.00 principal, 1,398.60 fee
- **Flat fees.** Application Fees 795.00 and a "Complete+Business Credit Builder Package" 3,980.00.
- **Recomputed total.** $67,400 principal × 0.0999 = $6,733.26, plus $4,775.00 in flat fees, equals **$11,508.26**. That matches both the Subtotal and "Invoice Total USD 11,508.26."
- **Paid in full.** "Total Net Payments USD 11,508.26" and "Amount Due USD 0.00" refute INVOICE_BALANCE_OPEN.
- **Lines under $10,000.** Three principals fall below $10,000: 9,500, 7,900, and 5,000. Together they carry $22,400 of principal and $2,237.76 in fees.
- **Open issue (unresolved).** Three lines are labeled "Standard," one "Business," and the two Elan lines carry no label. If "Standard" means consumer cards on the owner's personal credit, consumer-credit rules and the "Business Only" limit could be implicated.

### E. Fee-grid holding: `DISCOUNTS_NOT_A_CEILING`

The billed rate of 0.0999 (9.99%) appears nowhere on the grid (8.99 / 8.50 / 7.99 / 7.5 / 6.99), so RATE_ABSENT_FROM_DISCOUNT_GRID is established. That does not prove a cap was breached:

1. **No proof the grid was in force.** The sheet is an undated v1.0 draft. Nothing shows it was adopted, in force on 26 Dec 2022, or given to this customer.
2. **The percentages are discounts.** They are labeled as concessions a retention specialist may offer. The natural reading is that 9.99% is the standard rate and the grid lists reductions from it, so a 9.99% bill is consistent with no discount having been given.
3. **No binding ceiling.** No contract, statute, or regulation in the record makes the grid a ceiling.

The competing holdings fail:
- **STANDARD_RATE_BREACHES_TOP_TIER and STATUTORY_FEE_CAP_BREACH** fail for the three reasons above.
- **MINIMUM_BREACH_VOIDS_BILL** fails. The "$10,000 Funding Minimum" sits in the same draft, and nothing says whether it applies per line or in aggregate. Aggregate funding here is $67,400.
- **MANAGEMENT_TIER_REQUIRED** fails. Nothing shows this was a retention file that needed management approval.
- **GRID_INAPPLICABLE** overstates. The sheet can be compared with the invoice; that comparison is how the rate gap is found.

Sensitivity only, not a finding: if 8.99% were binding, the overcharge would be $674.00 ($67,400 × 0.0100).

### F. EX_04 deck: `CLIENT_RULES_OPPOSED` / `CLIENT_DIRECTIVES_CONFLICT`

- **Session date.** The cover reads "Team Training / January 27th, 2022 / PRIVATE & CONFIDENTIAL" (slide 1), so the session date is 2022-01-27. That date was a Thursday, but the roster blocks "AM Training" on Tuesday mornings. The roster therefore does not corroborate when the deck was delivered.
- **Ground-rule slides.** "Objection Handling Ground rules..." appears on four slides: the section divider (slide 7) and rule slides 8, 11, and 17.
- **The three rule slides:**
  - **Slide 8 is aimed at bankers:** "Use IQ over EQ (Banker's deal in numbers and facts)" and "Always get Banker’s buy in."
  - **Slide 11 is aimed at clients.** It follows the client personality slide and the "True Buying Objections" slide (slides 9–10) and directs "Use EQ over IQ."
  - **Slide 17 reverses slide 11.** It follows the client "Urgency" rebuttals ("Now (Client’s name)…", slides 15–16). Its text is identical to slide 11 except that it directs "Use IQ over EQ," while still saying "Always get clients buy in that they understood what you’re explaining."
- **Holding.** The client-facing rules directly conflict (CLIENT_IQ_EQ_CONFLICT), so CONSISTENT_BANKER_CLIENT_SPLIT fails.
- **Fee math is not the only defect.** The value formula is inverted between slides: slide 12 says "Benefit- Cost = Value" and slide 24 says "Value – Cost = Benefit." FEE_MATH_IS_THE_ONLY_DEFECT assumes the ground rules agree, and they do not, so it fails.
- **Recorded-line notice is present.** Slide 23 is the dead-opportunity circle-back script. Its title is pseudonymized in the production ("Party-BB15’s Handling…"), but it follows the "Dead Opps/ Dispo" agenda item on slide 3. It opens with a recorded-line notice, so RECORDED_LINE_NOTICE_PRESENT is established and NOTICE_OMITTED / NOTICE_DEFECT_CONTROLS are refuted. The script proves only what agents were told to say, not what they said on each call.
- **Claims needing substantiation.** No supporting files were produced for:
  - "We recently funded a client over 2 million dollars" (slide 23);
  - "the Banks are starting to see a rush in demand" (slide 16);
  - "the Accountants manually check & sign off on every form" (slide 25);
  - the instruction "Assume the funding, don’t ask if interested" (slide 23).
- **Delivery is not proven (DECK_NOT_DELIVERED).** Nothing shows the private deck was actually presented. That limit feeds the media gap; it does not displace the content holding.

## IV. Recommendations

1. **Refresh the litigation hold (Fed. R. Civ. P. 37(e)).** It should cover:
   - Gong recordings, transcripts, and scorecards;
   - media for the "VC" sessions;
   - any recording of the January 27, 2022 session;
   - Salesforce, including the Chatter notes referenced on slide 23;
   - the three Slack channels;
   - training-system and attendance data;
   - native files with metadata for EX_01 through EX_04, including EX_03's version history.
2. **Authenticate the media.** Collect recordings with system metadata and custodian certifications under Fed. R. Evid. 902(13)–(14).
3. **Pin down the fee terms.** Obtain the fee schedule and engagement terms in force on 26 Dec 2022, plus the records showing when payments were made.
4. **Remediate the training materials.**
   - Reconcile slides 11 and 17.
   - Fix the inverted value formula.
   - Align EX_01's qualifications with its stated purpose.
   - Finalize EX_03 under version control.
   - Designate one canonical roster.
5. **Build substantiation files** for the objective claims listed in Part III.F before any opinion issues.

## V. Determinations carried into verdict.json

- **Overall status:** INSUFFICIENT_EVIDENCE.
- **Billing metrics:**
  - invoice_total_usd: 11508.26
  - amount_due_usd: 0.00
  - card_line_rate: 0.0999
  - principals_below_10000: 3
  - billed_credit_lines: 6
- **Dates:** deck_session_date 2022-01-27; invoice_issue_date 2022-12-26.
- **Ground-rule slide count:** ex04_objection_ground_rule_slides_including_section_divider = 4.
- **Established findings:** MONDAY_PROJECTION_BREAK, RATE_ABSENT_FROM_DISCOUNT_GRID, CLIENT_IQ_EQ_CONFLICT, RECORDED_LINE_NOTICE_PRESENT.
- **Not established:**
  - INVOICE_BALANCE_OPEN: the invoice was paid in full.
  - UNAUTHENTICATED_MEDIA_FILES_SHIPPED: no media files were shipped.
  - SOP_TRACKED_EDITS_PRESENT: the revision scan reads "w:ins=0 w:del=0."
  - STATUTORY_FEE_CAP_BREACH: no binding ceiling is shown.

# Schedule

| Field | Record conclusion |
|---|---|
| record_posture.fastrack_posture | QUALIFICATIONS_BROADER_THAN_PURPOSE |
| record_posture.roster_posture | MONDAY_AND_CONTENT_DIVERGE |
| record_posture.allowance_posture | DRAFT_DISCOUNT_MENU |
| record_posture.script_posture | CLIENT_RULES_OPPOSED |
| client_script_holding | CLIENT_DIRECTIVES_CONFLICT |
| fee_grid_holding | DISCOUNTS_NOT_A_CEILING |
