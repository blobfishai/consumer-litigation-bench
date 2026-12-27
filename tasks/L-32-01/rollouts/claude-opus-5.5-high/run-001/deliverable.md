**PRIVILEGED & CONFIDENTIAL — ATTORNEY WORK PRODUCT — PREPARED IN ANTICIPATION OF LITIGATION**

**MEMORANDUM (class-funding-defense-memo.docx)**

**TO:** Supervising Litigation Partner
**FROM:** Senior Litigation & Regulatory Counsel
**CLIENT:** Meridian Capital Advisory (outside defense and regulatory compliance counsel)
**RE:** Matter L-32-01 — Rule 23 numerosity, payment-pattern, and funding-practice defense audit
**RECORD CUTOFF:** As of 2024-06-29. This is a closed-book review of EX_01_structured.csv, EX_02_record.pdf, EX_03_record.pdf, EX_04_record.pdf and EX_05_record.pdf only. PDF pinpoints are to page locators (page:N); each transcript's internal page number is one lower.

**Short answer.** No. The five exhibits contain no class definition, no putative class roster, and no complete file for any applicant, so Rule 23 certification cannot be decided on the merits from this record. **Overall status: INSUFFICIENT_EVIDENCE.**

- **EX_01.** The 221 payment rows carry no payer identifier, so the payer population cannot be counted until each payment is linked to an identity (**IDENTITY_LINKAGE_REQUIRED**).
- **EX_04.** The record shows only an approval the applicants reported second-hand. The amount, term and lender were never fixed (**REPORTED_APPROVAL_UNRESOLVED_TERMS**).
- **Individualized proof.** The record supports four individualized-proof issues: PAYER_ATTRIBUTION, REPRESENTATION_VARIANCE, ACCOUNT_VERIFICATION and CAPITAL_REQUIREMENTS.

**Key computed findings:**

- **EX_01 payment values:**
  - 28 observations beyond the 193 distinct payment values;
  - 25 observations at the four most frequent values, totaling $23,402.00;
  - $813,774.64 outside those four values, with only 7 excess occurrences.
- **EX_02/EX_03 equipment funding:**
  - corroborated registration date 2022-11-08, after a 730-day forward correction;
  - $30,000 equipment price less funds on hand;
  - $15,000 requested funding less that shortfall;
  - $4,000 projected receipts less the minimum service volume.
- **Business registrations:** 342 days between the two applicants' registration dates.
- **EX_04 credit line:** $120,000 original requested principal less the lower recalled credit-line ceiling.
- **EX_05 accounts:** $54,000 business balance less personal balance.

# Analysis

## 1. Governing standards

Class certification is not a pleading exercise. The movant "must affirmatively demonstrate his compliance with the Rule—that is, he must be prepared to prove that there are in fact sufficiently numerous parties, common questions of law or fact, etc." *Wal-Mart Stores, Inc. v. Dukes*, 564 U.S. 338, 350 (2011).

- **Rigorous analysis.** Certification requires a "rigorous analysis" of each Rule 23(a) prerequisite (*Gen. Tel. Co. of Sw. v. Falcon*, 457 U.S. 147, 161 (1982)) and of Rule 23(b)(3) (*Comcast Corp. v. Behrend*, 569 U.S. 27, 33–34 (2013)).
- **Burden and merits overlap.** Factual determinations supporting Rule 23 findings are made by a preponderance of the evidence (*In re Hydrogen Peroxide Antitrust Litig.*, 552 F.3d 305, 307 (3d Cir. 2008)). Merits questions are reached only to the extent they bear on the Rule 23 prerequisites (*Amgen Inc. v. Conn. Ret. Plans & Tr. Funds*, 568 U.S. 455, 465–66 (2013)).
- **Class definition.** Rule 23(c)(1)(B) requires the certification order to "define the class and the class claims, issues, or defenses."
- **Predominance.** Predominance under Rule 23(b)(3) is "far more demanding" than commonality (*Amchem Prods., Inc. v. Windsor*, 521 U.S. 591, 623–24 (1997)). It asks whether the common, aggregation-enabling issues are more prevalent or important than the non-common, aggregation-defeating, individual issues (*Tyson Foods, Inc. v. Bouaphakeo*, 577 U.S. 442, 453 (2016)).
- **Damages and standing.** A damages model must measure only damages attributable to the class liability theory (*Comcast*, 569 U.S. at 35). Every class member must have Article III standing to recover individual damages (*TransUnion LLC v. Ramirez*, 594 U.S. 413, 431 (2021)).
- **Expert and summary proof.** Statistical or summary proof must satisfy FRE 702 (as amended December 1, 2023, the proponent must show admissibility by a preponderance) and FRE 1006 (underlying records must be made available). Foundation is governed by FRE 901(a).

## 2. EX_01 — payment-value recurrence audit and the Rule 23(a)(1) inference

**Structure.** EX_01 has 1,200 data rows. The 221 "Payment" rows (sheet rows 2–222) total **$837,176.64**. Each carries only an Action Date and a Payments_Amount; the other 17 columns are blank in every Payment row. Row 11, for example, reads "Payment | 2023-11-28T04:00:00-08:00 | 495".

The header (row 1) contains no payer, account, applicant or loan identifier. The 979 non-payment rows carry lead-status fields but no amounts and no key back to any payment. They comprise 554 Origination rows (for example, row 223), 253 Initial Contact rows, and assorted transfer and call rows. Across all 1,200 rows, the Lead Application, Conditions and Success Fee, Signed Date, VC Scheduled Date and Funding Proposal Range columns are empty.

**Recurrence findings.** I ran DuckDB queries over the 221 Payment rows and confirmed the results with the calculator.

- **Distinct values.** There are 221 observations against 193 distinct amounts, so **28** observations sit beyond the distinct values. 87.3% of amounts are unique.
- **Top four values.** The four most frequent values are $495 (15 occurrences), $995 (4), $999 (3) and $3,000 (3). The next tier has only two occurrences each, so there is no tie at the cut-off. These four values account for **25** observations and **$23,402.00**: $7,425 + $3,980 + $2,997 + $9,000. That is 11.3% of observations and 2.8% of dollars.
- **Everything else.** The remaining 196 observations, spread across 189 distinct values, total **$813,774.64**. They contain only **7** excess (repeat) occurrences: $6,247.80, $2,213.38, $2,200.00, $2,153.70, $1,948.50, $974.03 and $300.00 each appear twice.

**Rule 23(a)(1) inference — IDENTITY_LINKAGE_REQUIRED.**

- **Value-based estimation is invalid.** Distinct amounts are not distinct people. One payer can make several payments of different amounts, and the fifteen $495 payments could come from fifteen payers or from one.
- **Timestamp deduplication fails.** Every payment timestamp is a date-only stamp at a fixed clock time (05:00 PDT or 04:00 PST, i.e., 12:00 UTC). There are only 197 distinct values, and 21 dates are shared by 45 payments.
- **Origination-based estimation fails.** The 554 Origination rows fall between 2019-04-21 and 2019-06-04, while payments run from 2015-07-10 to 2024-12-06. Only one payment falls inside the origination window, and no key joins a payment to an origination.
- **Event-based membership assumes its conclusion.** A payment event is not a class member, and the record defines no class.

Until plaintiffs produce a payer-identity crosswalk (CRM customer IDs, or processor or merchant records), they cannot "prove … in fact sufficiently numerous parties" under *Dukes*. A numerosity showing built on value or event counts would be speculation.

**Integrity flags.**

1. **Post-cutoff rows.** Eleven payment rows dated 2024-07-09 through 2024-12-06, totaling $22,760.26, post-date the 2024-06-29 as-of date. That raises a provenance problem under FRE 901(a) and FRE 1006.
2. **Pseudonymization.** Tokens ("Party-E84B", "Entity-03A3") overwrite values in Action Status, Client Last Status and Lead Source.
3. **Fee-like amounts.** Plaintiffs may argue the recurring fee-like amounts ($495, $995 and $999, 22 payments in all) show a standardized charge. No fee schedule in the record ties them to any obligation, and the calls describe a $795 application fee instead.

## 3. EX_02/EX_03 — equipment-funding reconciliation (start-up janitorial applicant, Calls 2–3 of 3)

Call 1 of 3 is not in the record.

- **Registration date.** EX_02 records "Uh, November 8th, '22." (page:9). In EX_03 the applicant first says "Uh, November 8th, 2020." and then corrects herself: "No, '22, sorry, my bad." (page:3).
  - The corroborated date is **2022-11-08**. The correction moved the date forward **730** calendar days (2020-11-08 → 2022-11-08).
  - The correction erased the two years of time in business that Meridian's senior manager in EX_04 described as a lender threshold ("need it registered for two years," EX_04 page:11).
- **Equipment funding.** The robot costs "like 75K" (EX_02 page:9), and "We already have 45K ready, but the robot is 75." (EX_03 page:5).
  - Price less funds ready is **$30,000**.
  - Requested funding was "Uh, 45K." (EX_02 page:10), restated as $45,000, "a maximum and minimum" (EX_03 page:2). The request therefore exceeds the arithmetic shortfall by **$15,000**.
  - The applicant's separate statement "I need, um, another 40" (EX_02 page:13) does not reconcile with either figure.
- **Receipts.** The applicant projected "10,000 per month easily" (EX_03 page:7). The stated worst-case floor is "12 services per month" at "a rate of $500 per service" (EX_03 pages 5 and 7), or $6,000. The cushion is **$4,000**. EX_02 reported current revenue of zero and framed $10,000 as a targeted monthly profit (page:9).
- **Liquidity variance.** The applicant reported "45K already there" in the business account (EX_02 page:13), then "about 60K" of cash on hand on the next call (EX_03 page:8).
- **Varying representations.**
  - EX_02 described a line-of-credit route that would "range from 10,000 up to $150,000" (page:14).
  - EX_03 gave a "preapproval … between 20 to $40,000 conservatively" (pages 11 and 13), at 0% for 12–18 months and then 9%–22%.
  - EX_03 quoted fees of $795 plus 11.9% (under $50,000) or 9.9% (over $50,000), and advised borrowing "$50,001" (page:15).
  - A DocuSign "offer" was sent (pages 14 and 18), but no executed agreement was produced.

Capital need, use of proceeds, liquidity, business age, revenue, and the ranges quoted on each call are all specific to this applicant. Proving reliance, causation or damages would require individualized mini-trials.

## 4. EX_04/EX_05 — approval, facility and account evidence (two-principal LLC, Calls 1–2 of 4)

Calls 3 and 4 of 4 are not in the record.

- **Registration.** The applicant states "It was registered t- -- uh, December 1st, 2021." (EX_04 page:3), and EX_05 page:11 reconfirms it; the brand dates to 2017 (EX_04 page:4). The gap from 2021-12-01 to the EX_02/EX_03 registration date of 2022-11-08 is **342** calendar days. The two putative members were also at different stages: about $50,000 of monthly revenue (EX_04 page:5) versus zero (EX_02 page:9).
- **Principal vs. recalled credit line.** "Well, we originally called when seeking two hu- --" / "200." A prior company communication described "between 100 and 200K over a five-year term" (EX_04 page:7). The applicant then recalled a credit line of "either 10 to 100 grand or 10 to 80 grand" (page:8). $200,000 less the lower recalled ceiling of $80,000 is **$120,000**.
- **Approval and facility — REPORTED_APPROVAL_UNRESOLVED_TERMS.** The applicant says only that "he said we were approved" (EX_04 page:2).
  - Meridian's senior manager then recast the outcome as a "prequalification": the applicants needed "an 80,000 minimum," against "somewhere around a 30 to 50,000" funding amount. The manager warned of a possible "dealbreaker" (page:12).
  - The applicant called the offer "very vague" (page:13) and asked what "the term is" (page:14).
  - The terms shifted during the call: 0% for "12 to 24 months" (page:15), a personal guarantee of half "for at least six months" (page:17), and a 9.9% invoice plus a $795 application fee (page:19).
  - The record contains no commitment letter, lender identity, amount, tenor or executed agreement.
  - Committed revolving or term financing is therefore unsupported. Withdrawal is not shown, because the call proceeds toward an offer. No superseding credit agreement exists in the record.
  - The colleague's statement may be admissible against Meridian under FRE 801(d)(2)(D). Even so, it proves only that an approval was reported, not its terms.
- **Account verification.** The representative said "I need to verify the current personal and business accounts" (EX_05 pages 8–9).
  - The personal Chase account holds "$35,000". The business account holds "$89,000", which the applicant confirmed (page:9). Business less personal is **$54,000**.
  - The figures also vary on state of formation (Arizona vs. Delaware, page:10).
  - Stated revenue moves from about $250,000 a year (page:12) to $600,000 extrapolated (page:13) to $52,000 last month (page:14).
  - Household income was stated as $250,000, of which only a W-2 of roughly $81,000 can be documented (pages 14–15). The representative also coached the applicants toward "the more optimistic number" (page:14).
  - Liquidity and existing credit capacity ("we have plenty of credit," EX_04 page:15) bear individually on reliance, materiality, injury and standing (*TransUnion*).

## 5. Commonality exposure — candid assessment

Plaintiffs will point to scripted features that recur across both files:

- the "credit card stacking" structure (EX_04 page:14);
- the $795 application fee and the 9.9%/11.9% success fee (EX_03 page:15; EX_04 page:19);
- 2% minimum payments (EX_03 page:13; EX_05 page:20);
- "soft pull" assurances (EX_02 page:16);
- coaching to inflate income ("Get creative," EX_02 page:19; "always want to be optimistic," EX_02 page:20; "the more optimistic number," EX_05 page:14).

Under *Dukes* a single common question can satisfy Rule 23(a)(2), so the defense should not lead with commonality. Its strength lies in four other points:

- Rule 23(b)(3) predominance;
- the definitional gap under Rule 23(c)(1)(B);
- ascertainability;
- the absence of numerosity proof.

Circuits divide on whether ascertainability requires a separate administrative-feasibility showing. Compare *Carrera v. Bayer Corp.*, 727 F.3d 300 (3d Cir. 2013), with *Mullins v. Direct Digital, LLC*, 795 F.3d 654 (7th Cir. 2015), and *Briseno v. ConAgra Foods, Inc.*, 844 F.3d 1121 (9th Cir. 2017). Under any of these tests, membership must rest on objective criteria tied to existing records, and those records are missing here.

## 6. Individualized-proof issues

**Supported (selected):**

- **PAYER_ATTRIBUTION.** No EX_01 payment can be assigned to a person.
- **REPRESENTATION_VARIANCE.** The quoted ranges differ call to call: $10,000–$150,000; $20,000–$40,000; "10 to 100" or "10 to 80"; $30,000–$50,000; and $100,000–$200,000 over five years in a prior company communication. The 0% periods (12–18 vs. 12–24 months) and the guarantee terms also differ.
- **ACCOUNT_VERIFICATION.** EX_05 walks through account-by-account confirmation, and EX_02/EX_03 contain the $45,000 vs. $60,000 discrepancy.
- **CAPITAL_REQUIREMENTS.** EX_02/EX_03 show a $75,000 robot against $45,000 on hand. EX_04 shows an $80,000 minimum, plus "300 grand or so up front" for a 20–30% down payment (pages 9, 10 and 12).

**Excluded:**

- **ARBITRATION_ASSENT.** No arbitration clause or assent appears in any exhibit; a full-text search returns no hits.
- **DISBURSEMENT_TIMING.** There are no disbursement records, only projected timing.
- **EXECUTED_FEE_VARIANCE.** No executed agreement was produced, including the DocuSign offer and EX_05's "Appendix A". EX_01's fee and Signed Date columns are blank, and the fee schedule described orally is consistent across calls.
- **REFUND_ALLOCATION.** There is no refund evidence.

## 7. Overall status under the ordered precedence

The overall status is **INSUFFICIENT_EVIDENCE**.

- **Not CONTRADICTED.** Nothing in the exhibits flatly refutes the premise; they are simply silent and incomplete.
- **Tier 2 controls.** The central Rule 23 question cannot be answered because the dispositive primary records are missing, redacted or unusable:
  - there is no complaint, class definition or roster;
  - EX_01 has no payer identities;
  - EX_02–EX_05 redact names, firms and lenders;
  - only two applicant files are present, each missing calls;
  - three of the four transcripts stop mid-sentence at transcript page 19 without a transcriber's certificate.
- **Not PROVEN or MIXED.** That gap rules out PROVEN. Because tier 2 takes precedence, MIXED does not apply even though several defense-side subsidiary findings are established.

## 8. Record gaps and recommended next steps

1. Obtain the operative complaint and the proposed class definition and class period.
2. Obtain a CRM and processor crosswalk linking each EX_01 payment to a customer ID. Obtain an explanation of the 11 post-cutoff rows and the pseudonymization keys.
3. Obtain the missing calls (Call 1 of 3; Calls 3–4 of 4), complete transcripts and audio, and unredacted versions under a protective order.
4. Obtain the executed DocuSign agreements, Appendix A, fee invoices, funding and disbursement ledgers, refund records, and any arbitration or class-waiver terms.
5. Establish foundation for the transcripts. EX_03's transcriber's certificate is dated December 3, 2024, after the as-of date.
6. Retain a data expert to document the identity-linkage gap and to rebut any value-based or event-based numerosity model under FRE 702 and *Comcast*.
7. Confirm that preservation covers the CRM, processor, telephony (Five9) and e-signature repositories.

# Schedule

| Field | Record conclusion |
|---|---|
| ex01_rule23a1_payment_population_inference | IDENTITY_LINKAGE_REQUIRED |
| ex04_approval_and_facility_evidence | REPORTED_APPROVAL_UNRESOLVED_TERMS |
