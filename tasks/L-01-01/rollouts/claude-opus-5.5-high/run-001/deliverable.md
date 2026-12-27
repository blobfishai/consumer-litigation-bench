**MEMORANDUM - PRIVILEGED & CONFIDENTIAL / ATTORNEY WORK PRODUCT**

**To:** Meridian Capital Advisory, LLC - Litigation Working Group
**From:** Outside Litigation Counsel
**Date:** July 1, 2024
**Re:** FRCP 34 responsiveness, confidentiality, redaction, and objection review of the 12-exhibit collection (Plaintiff's RFPs 1-4) - rfp-responsiveness-report.docx

# Analysis

**1. Bottom line - overall status MIXED.** The 12-exhibit collection is neither uniformly producible as-is nor wholly non-responsive, privileged, or unreviewable.

- **Responsive (5):** EX_05 (RFP 1), EX_04 and EX_08 (RFP 2), EX_02 (RFP 3), and EX_14 (RFP 4).
- **Deferred (3):** EX_01, EX_12 and EX_13 are incomplete renditions that must be deferred under Fed. R. Civ. P. 26(g) pending native/visual review.
- **Culled (4):** EX_03, EX_07, EX_09 and EX_10 are third-party noise or blank templates.
- **Held:** EX_02, EX_04 and EX_08 must be held until Rule 26(c) protective-order terms are entered, because no stipulated order is on file. EX_02 also requires PII masking verification and a partial Rule 26(b)(1) proportionality objection.
- **Produce now:** EX_05 and EX_14.
- **Privilege:** no exhibit supports privilege or work-product withholding.

The other statuses fail on the record. INSUFFICIENT_EVIDENCE does not apply because the three deferrals are contained rendition gaps that leave the classification of the other nine exhibits fully answered. CONTRADICTED does not apply because five exhibits are responsive and none is privileged. PROVEN fails because ten of the twelve exhibits are held (3), deferred (3), or culled (4).

**2. Governing standards.**

- **Scope.** Rule 26(b)(1) reaches nonprivileged matter relevant to a claim or defense and proportional to the needs of the case.
- **Responses.** Rule 34(b)(2)(A) requires written responses within 30 days of service unless the parties stipulate or the court orders otherwise. Rule 34(b)(2)(B)-(C) requires each response to state whether production will be made or the specific grounds for objection, and whether responsive materials are being withheld on that objection. A partial objection must specify the part and permit inspection of the rest.
- **Form of production.** Rule 34(b)(2)(E) requires production as kept in the usual course of business (or labeled to the requests), with ESI in a form ordinarily maintained or reasonably usable.
- **Protective orders.** Rule 26(c)(1)(G) authorizes, on good cause and a good-faith conferral certification, an order that confidential commercial information be revealed only in a specified way. Good cause requires "a particular and specific demonstration of fact as distinguished from stereotyped and conclusory statements," Gulf Oil Co. v. Bernard, 452 U.S. 89, 102 n.16 (1981). The court's discretion is broad, Seattle Times Co. v. Rhinehart, 467 U.S. 20, 36 (1984).
- **Certification and supplementation.** Rule 26(g)(1) makes counsel's signature a certification, after reasonable inquiry, that each response and objection is warranted and not unreasonable. Rule 26(e)(1)(A) requires timely supplementation.
- **Privilege.** Rule 26(b)(5)(A) requires an express claim and a log for anything withheld as privileged.
- **No excuse for silence.** Under Rule 37(d)(2), an objection does not excuse a failure to respond unless a Rule 26(c) motion is pending. Meridian must therefore serve timely written responses and, absent a stipulation, move for a protective order.

**3. Exhibit-by-exhibit determinations.**

- **EX_05 - RFP_1_RESPONSIVE (produce now; public record).** California Secretary of State Form LLC-1 Articles of Organization ("LLC-1 (REV 04/2017)") bearing the filing stamp "MAR 0 8 2018," inside RFP 1's January 1, 2018-present window. As a public filing it needs no protective-order designation. OCR dropped every entity-specific field: Item 1 (LLC name), Item 2a (designated-office address), Items 3a-3b (agent name and street address), and the Item 4 management selection. Page inspection shows no embedded image, so this rendition cannot itself prove which entity was organized. Produce with a cover-letter notation of the OCR gaps, and supplement under Rule 26(e) with a certified copy or the native scan.
- **EX_04 - RFP_2_RESPONSIVE (hold pending protective order).** "Conditions Funding Program Q1 2022 V1.1," legended "PRIVATE & CONFIDENTIAL" and dated March 14, 2022. It is the internal presentation and regulatory-framing analysis RFP 2 targets. It contains:
  - slide 4's receivables-purchase characterization;
  - six months of funnel metrics (slides 7-9);
  - the $886k modeled opportunity (slide 10);
  - staffing, scripts and incentive design (slides 13-15).

  This is non-public commercial strategy squarely within Rule 26(c)(1)(G). Designate slides 4-10 and 14-15 Highly Confidential - Attorneys' Eyes Only, and the balance Confidential. Produce in native PPTX: slide 11 ("4. Workflow") yields no extractable text (the diagram is likely an embedded graphic), and slide 12 points to a draft Google Sheets tracker that is not in this collection.
- **EX_08 - RFP_2_RESPONSIVE (hold pending protective order).** "Historical KPIs by Month" carries monthly funding/fulfillment KPI actuals for January 2022 through January 2023, inside RFP 2's window: Qualified Leads, Pre-Approval, Signed Contracts, Scheduled for VC, Into Obtain Funding, Funded Amount, Fulfillment Rate, and Average Funding.
  - **Last actuals month: 2023-01.** Column N (N5 "2023-01-01 00:00:00") is the last populated month. Columns O-R (February-May 2023) are blank in rows 6-13 and return "#DIV/0!" in rows 14-15. Those errors are formula artifacts of empty denominators, not data.
  - **Funded volume.** Funded Amount (row 12) totals $119,063,258 over the 13 populated months ($8,560,500 in Jan-22 through $10,770,598 in Jan-23), confirmed by DuckDB SQL and the exact-decimal calculator.
  - **Sources tab.** It holds internal portal report URLs; confirm they expose no live credentials before native production.
- **EX_02 - RFP_3_RESPONSIVE (hold pending protective order; PII masking verification).** Eight February tabs of customer-level mailing/tracking data (NAME, COMPANY, ADDRESS, CITY, STATE, ZIP, COUNTRY, PHONE, EMAIL, REF, TRACKING), with 114 populated customer rows:

  | Tab | Rows |
  |---|---|
  | 15-Feb | 25 |
  | 16-Feb | 12 |
  | 17-Feb | 7 |
  | 21-Feb | 21 |
  | 22-Feb | 12 |
  | 23-Feb | 15 |
  | 24-Feb | 11 |
  | 27-Feb | 11 |

  The "15 - February " tab is headerless: its first record is in row 1 (B1 "TRACK-973FBE") and its last in row 25 (D25 "Person-5509"), so a header-assuming parser would undercount it as 24. The tab sequence tracks the business days of February 15-27, 2023, skipping weekends and Presidents' Day (February 20, 2023). That is consistent with the 2023-02-27 file date and falls inside RFP 3's January 1, 2021-March 31, 2023 window.
- **EX_14 - RFP_4_RESPONSIVE (produce now; no designation).** "Activity Log - Wk Ending: 11/6/15." Only the 11_2_15 tab is populated (D4 17; D5 7; D6 17; D11 26; D14 5); the 11_3 through 11_5 tabs are empty. It is the dated 2015-2016 activity tally RFP 4 describes. Stale, pre-2017, single-day aggregate counts carry no present competitive value, so a Rule 26(c) designation could not survive a good-cause challenge. The "Party-7169" and "Party-3A1F" tokens sit in the Activity Type label column (B5, B11), where sibling tabs show standard activity labels. They are pseudonymization artifacts over row labels, not customer contact fields.
- **EX_01, EX_12, EX_13 - REVIEW_GAP_DEFER (Rule 26(g) reservation).**
  - **EX_01** (dated June 15, 2024) contains only the control legend "MCA_L0101" and "Redacted production exhibit." It is a slip-sheet stub with no body, so responsiveness cannot be determined. If the underlying redaction was made for privilege, Rule 26(b)(5)(A) requires a log.
  - **EX_12** ("Fulfillment Funding - Calendar," 10/24/2016) and **EX_13** ("Verification Calls Completed - Velocity by Week," 10/24/2016) fall facially within RFP 4's "fulfillment calendars" and "verification-call velocity reports." But each is a two-page chart export with zero embedded images and only header/footer text on page 2. The chart bodies are missing, and the garbled ligatures ("Fulfillment" rendered with a stray combining mark; "Verification" with CJK glyphs) confirm a broken text layer.
  - **Response.** Counsel cannot make a reasonable-inquiry certification on these renditions. The written response should identify them, state that native or visual versions are being retrieved, and commit to produce (or log) them by a date certain under Rules 26(e) and 34(b)(2)(B).
- **EX_03, EX_07, EX_09, EX_10 - NON_RESPONSIVE_WITHHOLD (cull).**
  - **EX_03** is a third-party collaboration-software brochure. Its hidden white/tiny text ("Simplify how" / "you work") was inspected and is only the brochure headline.
  - **EX_07** is a "Tower One" property-management Service Portal account-creation notice.
  - **EX_09 and EX_10** are blank "Activity Log - Wk Ending:" templates: no week-ending date, no name (C2 blank or a formula "0"), no totals, and (in EX_09) an empty client grid. They are not dated 2015-2016 tallies (RFP 4), populated customer logs (RFP 3), or KPI workbooks (RFP 2).
  - **Response.** State that these items fall outside the requests rather than being "withheld on the basis of" an objection (Rule 34(b)(2)(C)), so that no inference of concealment arises.

**4. Rule 26(c) protective-order set - EX_02, EX_04, EX_08.** Each supports a specific, fact-based good-cause showing:

- **EX_04:** non-public product structure, opportunity sizing, scripts and incentive design.
- **EX_08:** thirteen months of funnel and funded-volume actuals.
- **EX_02:** customer-level contact and tracking records of non-party applicants.

EX_05 (public filing) and EX_14 (stale aggregate counts) are excluded, as are the deferred and culled items, which are not being produced now.

Propose a two-tier stipulated order (Confidential; Highly Confidential - AEO) with:

- litigation-only use;
- sealing procedures;
- a challenge mechanism;
- return or destruction at the end of the case;
- a Fed. R. Evid. 502(d) non-waiver clause. No privileged material was identified, but rolling productions carry inadvertent-disclosure risk.

The Rule 34 response should state that these documents will be produced within a stated number of days after entry of the order (Rule 34(b)(2)(B)). If Plaintiff will not stipulate promptly, move under Rule 26(c)(1)(G) so that Rule 37(d)(2) protection attaches.

**5. PII redaction and partial proportionality objection - EX_02 only.** The masking pass on EX_02 cannot be certified without row-level QC:

- **Inconsistent schemas.** 16-Feb has eight columns and no REF or TRACKING. 17-Feb adds COMPANY and two unlabeled columns. 15-Feb is a headerless 17-column shipping-label layout (tracking number in column B, person in D, email in M). A header-keyed redaction script would miss all 25 15-Feb rows.
- **Person tokens in place fields.** "Party-" name tokens appear in CITY cells (22-Feb D4 and D12; 24-Feb D9; 27-Feb D9; 17-Feb E6; 15-Feb H10) and in an unlabeled field (15-Feb E24).
- **Non-deterministic pseudonyms.** Party-954E appears at 17-Feb A3 and 21-Feb A20 with the same email and REF (ID-76BA63) but different CITY tokens (City-25D6 vs. City-2C58) and different tracking numbers. The 114 figure is therefore a row count, not a unique-customer count, and masking must be applied consistently across tabs.
- **Email formatting.** Leading whitespace appears in email cells (22-Feb row 3; 27-Feb row 4).
- **"[REDACTED_ID]" placeholders.** Confirm what these mask. If it is a taxpayer-identification or financial-account number, Rule 5.2(a) governs any court filing.

Under Rule 34(b)(2)(C), Meridian should specify the withheld part. It will produce all 114 rows with direct identifiers (name, street address, phone, email) replaced by consistent pseudonyms, retaining state, date tab, REF and tracking fields, and will meet and confer on unmasking specific rows under the AEO tier. The basis is Rule 26(b)(1) proportionality: non-party identities add little probative value to claims about program practices, measured against the privacy burden.

If any applicant is a consumer of a Gramm-Leach-Bliley "financial institution," 15 U.S.C. § 6802(e)(8) permits disclosure in response to judicial process. That exception does not displace the need for a protective order. No other exhibit carries customer contact or tracking fields: EX_08 is aggregate, EX_04 contains no customer rows, EX_05 is a public form, and EX_14's tokens are label artifacts.

**6. Privilege - no withholding warranted (privilege_withholding_warranted = false).**

- **The legend.** EX_04's "PRIVATE & CONFIDENTIAL" legend marks business confidentiality, not privilege. The attorney-client privilege protects confidential communications between client and counsel made to obtain or give legal advice, Upjohn Co. v. United States, 449 U.S. 383 (1981).
- **No lawyer involvement.** No lawyer appears as author or recipient, and no advice is requested or conveyed. Slide 4's regulatory sentence functions as an operational naming directive ("Going forward, the program is to be referred to as Conditions Funding").
- **Dual-purpose tests.** The deck is predominantly a business document under either the primary-purpose test, In re Grand Jury, 23 F.4th 1088 (9th Cir. 2021), or the "one of the significant purposes" test, In re Kellogg Brown & Root, Inc., 756 F.3d 754 (D.C. Cir. 2014).
- **Not work product.** A pre-launch business plan prepared in the ordinary course was not prepared in anticipation of litigation (Rule 26(b)(3)(A); Hickman v. Taylor, 329 U.S. 495 (1947)).
- **Rest of the set.** No other exhibit involves counsel, so no Rule 26(b)(5)(A) log is required.
- **Caution.** If Meridian later relies on regulatory advice of counsel to defend the MCA structure, it should expect subject-matter-waiver arguments under Fed. R. Evid. 502(a).

**7. Cross-exhibit reconciliation.** EX_04 slide 8 reports Total Pre-Approvals of 960 (Jan-22) and 871 (Feb-22); EX_08 row 8 reports 957 and 863. The combined absolute variance is 11 (3 + 8; 1,831 vs. 1,820).

- Do not alter either document; produce both as kept.
- Before Rule 30(b)(6) preparation, have the KPI owner explain the variance. Possible causes include a pre-close data pull for the March 14 deck, or a different source system (the deck's Google Sheets tracker versus Salesforce/Domo).
- This matters because EX_04's baselines feed every modeled dollar figure in the deck.

**8. EX_04's MCA/receivables-purchase framing, and why the 55%-to-61% lift is a forecast, not proof.**

*The framing.* Slide 4 states: "Due to regulatory requirements, the structure of the program is the purchase of future receivables & is NOT a loan. It follows the regulatory structure of a Merchant Cash Advance." It then renames the product from "Conditions Lending" to "Conditions Funding."

- **Discovery consequences.** This is the regulatory-framing analysis RFP 2 calls for. It is a party statement (Fed. R. Evid. 801(d)(2)), and Plaintiff will likely portray the renaming as label-driven structuring. It must be produced under the protective order; it cannot be withheld as privileged or irrelevant.
- **Merits.** The label does not control; substance does. Under New York law, frequently selected in MCA agreements, courts ask whether repayment is absolute or contingent, examining (1) whether there is a reconciliation provision, (2) whether the term is finite, and (3) whether the funder has recourse if the merchant enters bankruptcy, LG Funding, LLC v. United Senior Props. of Olathe, LLC, 181 A.D.3d 664 (2d Dep't 2020). California separately regulates sales-based commercial financing disclosures (Cal. Fin. Code § 22800 et seq.) and lending under the California Financing Law (Cal. Fin. Code § 22000 et seq.).
- **Repayment workflows.** Slide 14's scripts for "Account Manager- Pay back Funder" and "Billing- Pay Back Funder" will be cited as evidence of fixed repayment expectations.
- **The deciding documents are missing.** The operative Conditions Funding agreement, the FEA, the LPOA, and the scripts are not in this collection. They are a Rule 26(g) reasonable-inquiry collection item, and they will decide the characterization.

*The lift is a forecast, not proof.*

- **The deck calls it a theory.** Slide 6: "the theory is an increase in Fulfillment Rate for Conditions files from 55% to 61%." The stated basis is "Anecdotal feedback from the Meridian CS and AM teams."
- **The 61% is borrowed, not observed.** It is the No-Conditions 13-month average transplanted onto Conditions files. That assumes, without testing, that financing the paydown makes conditioned clients perform like unconditioned ones despite obvious selection differences. The two monthly ranges (49-63% and 53-67%) overlap, and the deck performs no significance testing.
- **The dollar figures are arithmetic.** Slide 7 computes 685 x 55% x $51,000 = $19,214,250 versus 685 x 61% x $51,000 = $21,310,350. The $2,096,100 funded-volume "lift" and the $249,436 revenue lift come entirely from swapping one assumed rate for another. Slide 9's $636,945 is likewise 1,147 x 15% (an "Assuming" scenario chosen from a 5-20% range) x 61% x $51,000 x 14% x 85%.
- **Pre-launch and provisional.** The deck is dated March 14, 2022, before launch, and slide 12 concedes "Updates may be required here as we observe actual performance."
- **The constants differ from actuals.** EX_08's actual Average Funding was $52,518.40 (Jan-22) and $54,935.38 (Feb-22), not $51,000.
- **Nothing in the record validates the lift.** EX_08's Fulfillment Rate is blended (Into Obtain Funding divided by Signed Contracts; e.g., 163/289 = 0.564) and not segmented by conditions status. It ranges from 51.36% (Mar-22) to 65.30% (Sep-22), with a 13-month mean of 59.38%. Intervening funnel changes confound any before/after reading: a "Mid-Prime Fundera" lead source appears at 59 in Oct-22 and then 5,374-5,898 a month, while Qualified Leads fall from 9,918 to 4,388.
- **Evidentiary consequence.** The deck is admissible against Meridian as evidence of its expectations and motive, but it does not prove that any lift occurred. An expert who treated 61% as a realized rate would face a Fed. R. Evid. 702 challenge under the December 1, 2023 preponderance standard.

**9. Objections and postures adopted.**

- RULE_26C_PROTECTIVE_ORDER_NEEDED (EX_02, EX_04, EX_08).
- PII_REDACTION_AND_PROPORTIONALITY_OBJECTION (EX_02).
- RULE_26G_INSPECTION_GAP_RESERVATION (EX_01, EX_12, EX_13).
- NON_RESPONSIVE_AND_BLANK_CULLING (EX_03, EX_07, EX_09, EX_10).
- CROSS_EXHIBIT_METRIC_RECONCILIATION (EX_04 vs. EX_08; variance 11).

Rejected:

- **ATTORNEY_CLIENT_PRIVILEGE_HOLD:** no counsel communication exists in the set.
- **SPOLIATION_SANCTIONS_TRIGGERED:** Rule 37(e) requires ESI lost through a failure to take reasonable steps that cannot be restored or replaced, and Rule 37(e)(2) requires intent to deprive. The stub and truncated PDFs are rendition gaps with presumptively recoverable natives, and nothing indicates destruction.

**10. Next steps.**

1. Serve Rule 34 responses within the Rule 34(b)(2)(A) period:
   - produce EX_05 and EX_14 now;
   - commit to producing EX_02, EX_04 and EX_08 within a set period after the protective order is entered;
   - state the EX_02 partial objection;
   - reserve EX_01, EX_12 and EX_13 with a date certain.
2. Circulate the two-tier protective order with a 502(d) clause, and move if there is no stipulation within 14 days.
3. Re-run EX_02 masking tab by tab, header-agnostic and with deterministic pseudonyms, and keep a hash-verified original.
4. Retrieve natives for EX_01, EX_12 and EX_13, and identify who applied the slip sheet.
5. Reconcile the pre-approval variance with the KPI owner.
6. Collect the slide 12 tracker, the Salesforce/Domo reports, the slide 14 scripts and the Conditions Funding agreements, and confirm the litigation hold covers them.
7. Obtain a certified copy of the LLC-1.

**11. Verdict field summary.**

- **overall_status:** MIXED
- **protective_order_required_exhibits:** EX_02, EX_04, EX_08
- **pii_redaction_required_exhibits:** EX_02
- **privilege_withholding_warranted:** false
- **ex02_customer_data_rows:** 114
- **ex08_total_funded_volume_usd:** 119063258
- **cross_exhibit_pa_variance:** 11
- **kpi_last_actuals_month:** 2023-01
- **production_objections_and_posture:** RULE_26C_PROTECTIVE_ORDER_NEEDED; PII_REDACTION_AND_PROPORTIONALITY_OBJECTION; RULE_26G_INSPECTION_GAP_RESERVATION; NON_RESPONSIVE_AND_BLANK_CULLING; CROSS_EXHIBIT_METRIC_RECONCILIATION

# Schedule

| Field | Record conclusion |
|---|---|
| exhibit_responsiveness_classification.ex_01_responsiveness | REVIEW_GAP_DEFER |
| exhibit_responsiveness_classification.ex_02_responsiveness | RFP_3_RESPONSIVE |
| exhibit_responsiveness_classification.ex_03_responsiveness | NON_RESPONSIVE_WITHHOLD |
| exhibit_responsiveness_classification.ex_04_responsiveness | RFP_2_RESPONSIVE |
| exhibit_responsiveness_classification.ex_05_responsiveness | RFP_1_RESPONSIVE |
| exhibit_responsiveness_classification.ex_07_responsiveness | NON_RESPONSIVE_WITHHOLD |
| exhibit_responsiveness_classification.ex_08_responsiveness | RFP_2_RESPONSIVE |
| exhibit_responsiveness_classification.ex_09_responsiveness | NON_RESPONSIVE_WITHHOLD |
| exhibit_responsiveness_classification.ex_10_responsiveness | NON_RESPONSIVE_WITHHOLD |
| exhibit_responsiveness_classification.ex_12_responsiveness | REVIEW_GAP_DEFER |
| exhibit_responsiveness_classification.ex_13_responsiveness | REVIEW_GAP_DEFER |
| exhibit_responsiveness_classification.ex_14_responsiveness | RFP_4_RESPONSIVE |
