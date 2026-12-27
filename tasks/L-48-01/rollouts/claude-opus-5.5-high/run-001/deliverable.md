**PRIVILEGED & CONFIDENTIAL — ATTORNEY-CLIENT COMMUNICATION AND ATTORNEY WORK PRODUCT**

**MEMORANDUM (termination-litigation-risk-memo.docx)**

**To:** General Counsel and Chief Financial Officer, Entity-03A3, LLC dba Meridian Capital Advisory ("Meridian")
**From:** Senior California Employment Litigation and Fidelity-Coverage Counsel
**Date:** April 15, 2019
**Re:** Former Director of Banking (Party-19D6): LASC civil fraud action, Continental Casualty Company Employee Dishonesty claim, five-ledger refund reconciliation, and retaliation/spoliation exposure

# Analysis

## 1. Bottom line (overall status: MIXED)

Meridian can prove misconduct. On this 13-exhibit record it cannot prove the full $79,818.82 customer-refund loss, cannot recover it from Continental, and does not hold an enforceable money judgment.

- **Misconduct: established.** The prove-up declaration of Meridian's VP of Finance and Operations (EX_06 ¶¶12–20) describes an IT investigation that began shortly after the May 4, 2017 termination. It found that the former director:
  - invented a bank representative named "Ko";
  - ran a fake Outlook account and LinkedIn profile in that name on company computers; and
  - used the persona to support bogus commission and meals-and-entertainment expense claims.

  The bank confirmed that no one named Ko ever worked there (EX_06 ¶19). This is the strongest part of Meridian's case. It supports compensation-based damages of $66,566.64 paid during employment, or $73,400.23 including employer contributions (EX_06 ¶21).
- **Refund loss: not established in full.** The typed State Farm (column J) and Cathay Bank (column K) credit/refund entries in the five produced ledgers total **$47,155.73**. That leaves **$32,663.09** (40.92%) of the $79,818.82 figure presented to Continental (EX_03) unsupported.
- **Fidelity recovery: denied.** Continental's March 27, 2019 letter (EX_03) denies Employee Dishonesty coverage on two grounds:
  - no qualifying "manifest intent" financial benefit to the employee; and
  - the False Pretense exclusion.
- **Civil recovery: not final.**
  - The docket shows only a clerk's entry of default on May 30, 2018 (EX_12; request at EX_11).
  - The default followed the voiding of the former director's Answer and Counterclaim under Gov. Code § 68634(g) (EX_04).
  - No money judgment appears. The $149,860.00 declaration of July 12, 2018 (EX_06) is only a request for court judgment under CCP § 585, so prove-up and vacatur risks remain.
- **Retaliation and spoliation: manageable but live.** The preservation notice (EX_01) correctly requires native-format ESI. However, it is dated June 9, 2017, 36 days after the termination, and its "To:" custodian line is blank.

## 2. Five-ledger loss reconciliation (EX_05, EX_07, EX_08, EX_09, EX_10)

**Method.** I summed the absolute value of every explicitly typed number in column J (State Farm) and column K (Cathay) on the transaction rows (Credit Memo, Refund, Check) of each ledger. Three kinds of cells were left out:

- **Eight off-by-one formula cells.** Each pulls the next row's Amount instead of its own:
  - June (EX_05): K7 `=I8`, J25 `=I26`, K26 `=I27`, J34 `=I35`, J68 `=I69`, J69 `=I70`, J87 `=I88`.
  - September (EX_07): K62 `=I63`.
- **Circular summary rows.** These return `#VALUE!` because each formula includes its own cell. Examples are EX_05 J44 `=SUM(J7:J44)`, EX_05 J90 `=J90+J45`, and EX_07 J58 `=SUM(J7:J58)`.
- **Hard-coded summary rows in EX_08 to EX_10** ("Total for…", "Subtotal", "Total"). These only restate the transaction entries, so counting them would double-count.

Results by month:

- **May 2017 (EX_10):** State Farm $1,456.96 + Cathay $7,052.98 = $8,509.94. This ties to the ledger's own typed Total in J41.
- **June 2017 (EX_05):** State Farm $25,685.28 + Cathay $3,811.70 = $29,496.98. Seven formula cells were excluded; their cached values total $12,626.66.
- **July 2017 (EX_08):** State Farm $4,779.84; Cathay $0.
- **August 2017:** no ledger was produced.
- **September 2017 (EX_07):** State Farm $869.23; Cathay $0. K62 was excluded (cached value $1,557.00).
- **October 2017 (EX_09):** State Farm $3,499.74; Cathay $0.
- **Total: $47,155.73.**
  - By bank: State Farm $36,291.05 and Cathay $10,864.68.
  - By account: $17,069.21 is account 4003 "Credits" (credit memos booked against Accounts Receivable, i.e., fees not collected). $30,086.52 is account 4005 "Refunds" (actual Stripe, First Republic and check payouts).
- **Gap: $79,818.82 − $47,155.73 = $32,663.09.**

Even if the corrupted formula values ($14,183.66) were counted, support rises only to $61,339.39, and $18,479.43 is still unreconciled.

**Integrity defects.** Opposing counsel and the court will see:
- the missing August ledger;
- `-` text placeholders in EX_05 rows 83 and 84, which are two $1,848.15 refunds to the same payee, one by Stripe and one by First Republic, and may be a duplicate;
- J/K figures that differ from the row Amount (EX_05 row 74 shows Amount −539.55 but State Farm −359.70);
- an unexplained 6,030.19 in EX_10 cell G42; and
- the EX_07 row 62 formula, which puts $1,557.00 in the Cathay column for a payee (Party-CE8B) that EX_02 lists as a State Farm client.

**The State Farm/Cathay columns are a manual overlay.** The five ledgers record $192,210.93 of credits and refunds across all clients. No source documents (client demands, lender cancellation notices) tie any of these refunds to the former director.

**Meridian has used three different refund figures:**
- $79,818.82 in the claim to Continental;
- about $76,459.77 implied by the prove-up ($149,860.00 less $73,400.23; the redacted ¶23 needs to be confirmed); and
- $47,155.73 actually supported by typed ledger entries.

EX_06 ¶21 is also internally inconsistent, giving both $66,566.50 and $66,566.64.

## 3. Fidelity coverage under the Continental policy (EX_03)

**Claim history.**
- Continental received notice of a claim dated May 5, 2018, about one year after the termination.
- A proof of loss followed on July 26 (the year is cut off in the scan).
- The claim was for about $79,818.82 in client refunds and credits. Meridian's theory was that the former director gave lenders false information that led to cancelled loans.

**Policy language.**
- The insuring agreement pays for "loss of or damage to Meridian Capital Advisory Personal Property resulting directly from 'Employee Dishonesty.'"
- "Employee Dishonesty" requires dishonest acts committed "with the manifest intent to" (a) cause Meridian a loss and (b) obtain a financial benefit for the employee or an intended recipient.
- A financial benefit does not include salaries, commissions and similar benefits earned in the normal course of employment.

**Continental's controlling grounds.**
1. The refunds and credits went to clients, and the former director did not receive "any financial benefit from these actions."
2. The False Pretense exclusion applies to the funds Meridian voluntarily paid out on the fabricated accounts. The exclusion covers "Voluntary parting with any property by you or anyone else to whom you have entrusted the property if induced to do so by any fraudulent scheme, trick, device or false pretense."

The letter gives the notice required by Cal. Code Regs., tit. 10, § 2695.7(b)(3). It reserves all other defenses, including late notice and proof-of-loss conditions. California's notice-prejudice rule would require Continental to show actual prejudice on those defenses.

**Assessment.**
- **Refund component: weak.**
  - The refunds were voluntary business decisions benefiting third-party clients.
  - The 4003 credits are reduced receivables, not lost "property."
  - The only causation evidence is EX_06 ¶22's "belief," which does not show loss "resulting directly from" employee dishonesty.
- **Compensation component: stronger, but not yet the lead theory.** About $66,566.64 to $73,400.23 in bogus commissions and expense reimbursements is arguably a financial benefit not "earned in the normal course of employment." The obstacle is the False Pretense exclusion. Coverage counsel should get the full policy and check whether that exclusion is overridden by, or even applies to, the Employee Dishonesty coverage form.
- **Bad-faith exposure for Continental: low.** The denial quotes the policy and gives reasons, which supports a genuine-dispute defense. Ins. Code § 790.03(h) gives no private right of action (Moradi-Shalal v. Fireman's Fund Ins. Cos. (1988) 46 Cal.3d 287).
- **Deadline.** Calendar the policy's suit-limitation clause immediately. Under Prudential-LMI Com. Ins. v. Superior Court (1990) 51 Cal.3d 674, the period may be equitably tolled from notice (May 5, 2018) to denial (March 27, 2019), about 326 days. The clock is now running again, so get a written tolling agreement.
- **No defense has been assumed.** Employee Dishonesty is first-party coverage with no duty to defend, and EX_03 is a denial, not a reservation-of-rights defense.

## 4. Default and civil recovery posture (EX_04, EX_06, EX_11, EX_12, EX_13; CCP §§ 585, 473(b); Gov. Code § 68634(g))

**Chronology.**
- **July 27, 2017:** Complaint filed (fraud, unjust enrichment, conversion, breach of employment agreement).
- **Oct. 6, 2017:** Notice-Stay filed.
- **Nov. 17, 2017:** Notice of Termination of the automatic stay filed (**42 days** after the stay notice).
- **Dec. 22, 2017:** Order for service by publication.
- **Feb. 7 and 13, 2018:** Proofs of publication filed.
- **Mar. 14 and Apr. 16, 2018:** The pro per defendant files Answers. A Counterclaim is also filed on Apr. 16, 2018.
- **May 1, 2018:** Fee waiver denied without prejudice after hearing.
- **May 16, 2018:** Meridian answers the counterclaim.
- **May 23, 2018:** "Fees" entry by the defendant.
- **May 24, 2018:** Clerk's Notice of Voiding of Filing voids the Answer and Counterclaim under Gov. Code § 68634(g) (EX_04).
- **May 29, 2018:** CIV-100 request for entry of default signed (EX_11).
- **May 30, 2018:** Default entered (**6 days** after the voiding).
- **July 12, 2018:** Declaration for court judgment executed (EX_06).
- **July 23, 2018:** Docket shows "Status: Pending," with a Final Status Conference and Jury Trial still on calendar and no judgment.
- **Aug. 14, 2018:** Fee waiver denied.
- **Sept. 6, 2018:** The former director's post-default Motion is voided (**23 days** after the denial; EX_13).

**Requirements for a judgment.**
- This is a tort action for unliquidated damages, and the defendant was served by publication. A clerk's judgment under CCP § 585(a) is therefore not available.
- Meridian needs a court judgment under § 585(b) and (c), based on evidence.
- Declarations may be used only if the facts are "within the personal knowledge of the affiant" and "set forth with particularity" (§ 585(d); Evid. Code § 702).
- Recovery is capped at the amount demanded in the complaint (§ 580(a)).
- Cal. Rules of Court, rule 3.1800 must be satisfied. That includes dismissing DOES 1–20 or applying for a separate judgment under § 579. No such dismissal appears on the docket.

**Weaknesses in EX_06.**
- The declarant has been VP of Finance and Operations only since February 2017 and admits not being employed when the former director was hired (¶8).
- ¶22 rests refund causation on "belief" and on the timing of customer demands.
- The caption calls Meridian a Delaware LLC, while ¶1 says California.
- The compensation damages are well supported. The refund component may be cut back at prove-up.

**Vacatur risk.**
- The six-month window under CCP § 473(b) ran from May 30, 2018 and closed around November 30, 2018. The mandatory attorney-fault prong is not available to a pro per.
- Courts can still grant equitable relief for extrinsic mistake. Rappleyea v. Campbell (1994) 8 Cal.4th 975 shows strong sympathy for pro per defendants whose answers failed over filing-fee problems.
- Relief under § 473(d) is possible if the voiding itself was defective. The May 23, 2018 "Fees" entry, one day before the voiding, needs to be examined.
- The September 6, 2018 voiding was not a ruling on the merits, so the Motion can be refiled.
- § 473.5 is weak for the defendant, who had actual notice.

**Bankruptcy diligence.**
- The October 2017 stay notice means the former director filed a bankruptcy petition.
- If that case ended in a discharge and Meridian did not file a timely nondischargeability complaint under 11 U.S.C. § 523(a)(2), (4) or (6), the pre-petition fraud debt may be discharged. The deadline is set by Fed. R. Bankr. P. 4007(c): 60 days after the first date set for the § 341 meeting.
- The 42-day stay period points to dismissal or stay relief rather than discharge. Confirm on PACER before spending more on prove-up.
- Collection is doubtful in any event, given the former director's repeated fee-waiver applications and the bankruptcy filing.

## 5. Litigation hold and spoliation (EX_01; CCP § 2023.030)

**Timing.** EX_01 is dated June 9, 2017, 36 days after the May 4, 2017 termination. It recites that the former director "has made a claim related to his employment." The duty to preserve attached no later than when litigation was reasonably anticipated:
- the post-termination IT investigation (EX_06 ¶12);
- the former director's claim; and
- Meridian's own lawsuit, filed July 27, 2017.

**What the notice does well.** It suspends deletion and requires native-format preservation: "it is not sufficient to make a hard copy of electronic communication." A "paper-only" criticism would be unfounded.

**Defects.**
- The "To:" line is blank. There is no custodian list, no proof of distribution, and no acknowledgments.
- The scope is built around the former director's employment claim. It does not name:
  - the native accounting/QuickBooks data;
  - Stripe and First Republic refund records;
  - client refund demands;
  - lender communications;
  - the "Ko" Outlook and LinkedIn artifacts; or
  - the IT forensic images.

  These items are the evidence for Meridian's own fraud and damages case.

**Legal exposure.**
- CCP § 2023.030 allows monetary, issue, evidence and terminating sanctions for misuse of discovery, including spoliation (Williams v. Russ (2008) 167 Cal.App.4th 1215).
- The ESI safe harbor in § 2023.030(f) covers only "routine, good faith operation" of an electronic system and does not change the duty to preserve. Any auto-deletion between May 4 and June 9, 2017 is therefore open to challenge.
- A jury could draw an adverse inference (Evid. Code § 413; CACI No. 204).
- There is no separate tort for first-party spoliation (Cedars-Sinai Medical Center v. Superior Court (1998) 18 Cal.4th 1).

The exposure is dormant while the former director is in default. It becomes serious if the default is vacated, if the prove-up is contested, or if the former director brings a separate retaliation suit.

## 6. EX_02 application pipeline: probative value

**Contents.**
- 240 rows, all State Farm. There are no Cathay rows.
- Application dates run from October 3, 2016 to April 19, 2017. Every application predates the termination and the May–October 2017 refund period.
- There are 13 distinct "Closer" values and 5 "Employee" values. None of them is Party-19D6.
- "Ko" does not appear. Submission Type reads "Bank Rep" in 229 rows without naming the representative.
- Approvals total $1,643,800. There is no refund or credit data.

**Link to the ledgers.** Only three of the 240 clients appear as ledger payees, with $1,173.04 of entries between them. One of those three (Party-CE8B) is put in the Cathay column by EX_07's shifted formula even though EX_02 shows a State Farm application.

**Conclusion.** EX_02 is background on the State Farm pipeline only. It proves neither the Cathay refunds, refund causation, nor any involvement by the former director.

## 7. Retaliation and employment-claim exposure

**The counterclaim is not finished.** It was voided for unpaid fees, not decided on the merits, so it has no preclusive effect. Because the Answer was also voided, the former director can argue that the compulsory cross-complaint bar does not apply (CCP § 426.30(b)(2): the person "did not file an answer").

**Limitations periods.**
- **Wrongful termination in violation of public policy (Tameny):** two years under CCP § 335.1, which runs on or about **May 4, 2019**, 19 days from now.
- **Lab. Code § 1102.5 and § 98.6 retaliation:** generally three years under CCP § 338(a), to about May 4, 2020.
- **FEHA retaliation (Gov. Code § 12940(h)):** appears lapsed. The then-applicable one-year deadline to file with the DFEH (Gov. Code § 12960) passed around May 4, 2018, and no DFEH complaint is in the record.

**The reason for the termination.** The fraud was discovered after the termination (EX_06 ¶12), so it cannot be the reason for the termination. Meridian must document the actual reason as of May 4, 2017. After-acquired evidence limits the former director's remedies but is not a complete defense (Salas v. Sierra Chemical Co. (2014) 59 Cal.4th 407).

**Protection for Meridian's lawsuit.** Claims attacking the lawsuit itself are covered by the anti-SLAPP statute (CCP § 425.16) and the litigation privilege (Civ. Code § 47(b)). Malicious-prosecution risk is low given the documented fictitious-banker evidence.

**Severance.** Locate any severance agreement or release. EX_06 ¶21 seeks to recover "unearned severance," which is in tension with relying on a release.

## 8. Exposure findings

**Verified:**
- FIDELITY_COVERAGE_DENIED_UNDER_EXCLUSION (EX_03)
- COUNTERCLAIM_AND_ANSWER_VOIDED_GOV_68634G (EX_04; EX_12)
- POST_DEFAULT_MOTION_VOIDED_GOV_68634G (EX_13)
- LEDGER_CIRCULAR_FORMULAS_AND_MISSING_AUGUST (EX_05, EX_07; no August ledger)
- EX06_SPECULATIVE_REFUND_CAUSATION_DECLARATION (EX_06 ¶22)

**Rejected:**
- FINAL_MONEY_DEFAULT_JUDGMENT_ENTERED: no judgment appears on EX_12, and the $149,860.00 is only a request.
- CARRIER_DEFENDED_UNDER_RESERVATION: EX_03 is a denial.
- EX04_IS_UNEXECUTED_FIDELITY_BOND: EX_04 is LASC court form LACIV 176.
- LITIGATION_HOLD_PERMITS_PAPER_ONLY_COPIES: EX_01 expressly forbids substituting hard copies.

## 9. Recommended actions

1. Pull the current LASC docket, the complaint's damages demand, and the PACER bankruptcy file. Do not tell the court, the carrier, or the auditors that a final judgment exists.
2. Rebuild the prove-up:
   - file a new CIV-100 for a court judgment;
   - get personal-knowledge declarations from the IT examiner, the CEO, and the VP of Sales Operations who dealt with "Ko";
   - get the bank's confirmation into admissible form;
   - lay a business-records foundation (Evid. Code § 1271);
   - dismiss the DOES; and
   - lead with the $73,400.23 in compensation damages, and either document refund causation client by client or drop it.
3. Get the August 2017 ledger and native QuickBooks data, repair the formulas, and re-base the refund claim on documents (currently $47,155.73 is supported).
4. On coverage:
   - get the complete policy and claim file;
   - ask for reconsideration focused on the commission and expense component;
   - keep the option of a complaint to the California Department of Insurance; and
   - secure a tolling agreement.
5. Issue a supplemental hold to named custodians, collect acknowledgments, suspend IT auto-deletion, and document any data lost between May 4 and June 9, 2017.
6. Prepare for a separate employment suit before May 4, 2019: assemble the termination-rationale file, review any severance agreement and release, and plan an anti-SLAPP response.

**Record limitations.** The record has no docket entries after July 23, 2018, apart from EX_13. It does not include the policy, the proof of loss, the complaint, client refund demands, the August ledger, or the bankruptcy file. EX_03 and EX_06 have redaction and OCR gaps. These gaps affect the amount and enforceability of any recovery, not the core misconduct finding.

# Schedule

| Field | Record conclusion |
|---|---|
| primary_insurance_coverage_denial_ground | NO_MANIFEST_INTENT_AND_FALSE_PRETENSE |
| default_judgment_and_recovery_posture | CLERK_DEFAULT_ONLY_WITH_PROVE_UP_AND_VACATUR_RISK |
| litigation_hold_spoliation_assessment | DELAYED_36_DAYS_WITH_BLANK_CUSTODIAN_RECIPIENTS |
| ex02_application_pipeline_probative_value | STATE_FARM_ONLY_NO_CATHAY_OR_DIRECTOR_LINK |
| five_ledger_typed_bank_credits_and_refunds_abs_usd | 47155.73 |
| unreconciled_five_ledger_loss_gap_usd | 32663.09 |
| procedural_timeline_metrics.ex04_voiding_notice_to_ex12_default_entry_days | 6 |
| procedural_timeline_metrics.ex12_stay_notice_to_stay_termination_notice_days | 42 |
| procedural_timeline_metrics.ex13_fee_denial_to_motion_voiding_days | 23 |
| verified_litigation_and_evidentiary_exposures | FIDELITY_COVERAGE_DENIED_UNDER_EXCLUSION, COUNTERCLAIM_AND_ANSWER_VOIDED_GOV_68634G, POST_DEFAULT_MOTION_VOIDED_GOV_68634G, LEDGER_CIRCULAR_FORMULAS_AND_MISSING_AUGUST, EX06_SPECULATIVE_REFUND_CAUSATION_DECLARATION |
