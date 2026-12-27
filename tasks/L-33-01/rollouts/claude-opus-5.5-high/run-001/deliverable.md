**PRIVILEGED & CONFIDENTIAL — ATTORNEY WORK PRODUCT / ATTORNEY-CLIENT COMMUNICATION**

**MEMORANDUM — invoiced-injury-esi-audit.docx**

- **TO:** Supervising Litigation Partner
- **FROM:** Senior Litigation & Regulatory Counsel
- **CLIENT:** Meridian Capital Advisory (outside defense and regulatory compliance counsel)
- **MATTER:** L-33-01 — lead-disposition, invoice-population, and consumer-injury ESI audit
- **DATE / RECORD CUTOFF:** June 29, 2024 (as-of 2024-06-29)
- **RECORD REVIEWED (closed book):** EX_01_structured.csv; EX_02_document.docx; EX_03_document.docx; EX_04_record.pdf; EX_05_record.pdf. Every PDF page was inspected for hidden or white text; none was found.

**Question presented.** Do the five lead-disposition and invoice exhibits supply complete, end-to-end consumer payment and attribution records sufficient to prove invoiced consumer injury on the merits under Section 19 of the FTC Act?

**Short answer — INSUFFICIENT_EVIDENCE.** No. None of the five exhibits is an invoice, payment ledger, remittance, refund or chargeback record, and none ties a consumer to a charge:
- The two pricing addenda (EX_02/EX_03) are unexecuted, internally inconsistent drafts, and their master agreement is not in the record.
- The lead export (EX_01) omits the fields needed to show a lead was billable. It carries only payment-related status labels (e.g., "C-AR-Paid in Full") with no amounts.
- The two call transcripts (EX_04/EX_05) are de-identified and cannot be matched to any EX_01 row.

The central injury question is therefore unresolved because primary proof is missing. It is not affirmatively refuted, and it is not established.

# Analysis

## 1. Governing standard and why the gap is dispositive

**Route to monetary relief.** After *AMG Capital Management, LLC v. FTC*, 593 U.S. 67 (2021), the Commission cannot obtain monetary relief under FTC Act § 13(b). Consumer redress must proceed under § 19, 15 U.S.C. § 57b, which offers two routes:
- **§ 19(a)(1):** a violation of a trade-regulation rule. Here the candidate is the Telemarketing Sales Rule, 16 C.F.R. pt. 310, including the advance-fee bans for credit repair and loans at § 310.4(a)(2) and (a)(4).
- **§ 19(a)(2):** a final cease-and-desist order, plus proof that a reasonable person would have known the practice was "dishonest or fraudulent."

**Scope and measure of relief.** Section 19(b) relief is limited to what is "necessary to redress injury to consumers or other persons, partnerships, and corporations." That covers rescission, refunds and damages, but not exemplary damages.
- Courts measure redress by what injured purchasers actually paid, crediting refunds, rather than by the defendant's profit: *FTC v. Figgie Int'l, Inc.*, 994 F.2d 595 (9th Cir. 1993) (a § 19 case); *FTC v. Febre*, 128 F.3d 530 (7th Cir. 1997).
- The Commission's first-step burden is a reasonable approximation grounded in the defendant's actual receipts, not gross flows through intermediaries: *FTC v. Verity Int'l, Ltd.*, 443 F.3d 48 (2d Cir. 2006); *FTC v. Commerce Planet, Inc.*, 815 F.3d 593 (9th Cir. 2016). Both were decided under § 13(b) before *AMG*, but they remain instructive on how to measure relief.
- Every one of these frameworks presupposes a population of consumer payments.

**Procedural and evidentiary rules.**
- Fed. R. Civ. P. 26(a)(1)(A)(iii) requires the claimant to disclose a damages computation and the documents behind it.
- Under Fed. R. Evid. 1002 and 1006, the content of invoices must be proved by the invoices themselves, or by a summary whose underlying data are produced.
- Any expert extrapolation from status labels would have to meet the preponderance showing required by amended Fed. R. Evid. 702 (effective Dec. 1, 2023).

**Limitations defense.** Section 19(d) imposes a three-year limitations period. Every EX_01 origination (2019-04-21 through 2019-06-10) is more than three years before the as-of date. Conduct tied to those leads is therefore presumptively time-barred unless later acts, such as fee collection, are proved. That is another reason the missing payment dates matter.

## 2. EX_02/EX_03 — compensation terms and execution

**Dates.** Both versions recite that the Addendum is "dated March 4th, 2021." Both also state that the "Parties have agreed to an updated compensation (the “Marketing Fee”) structure with an effective date of June 1st, 2022" (¶¶ 4–5, 33–34).
- The common compensation effective date is therefore **2022-06-01**.
- That is **454** calendar days after the recited Addendum date.
- This is an internal anomaly: a document "dated" in 2021 prices a period that begins 15 months later. Only an execution record could explain it.

**Prices.** Appendix B prices Prime leads at "$15.50 per lead" (¶ 30). Appendix C prices Sub-Prime leads at "$2.50 per lead" (¶ 59). The spread is **$13.00** and the ratio is **6.2** to 1.

**Execution.** In both versions, every By, Name, Title and Date line is blank for both SoFi Lending Corp and Entity-03A3, LLC (¶¶ 60–65). That makes **0** of the 4 party signature lines completed across the two versions.

**Tier boundary.** The Prime credit threshold is redacted ("Self-reported [REDACTED-CONSUMER-METRIC]+", ¶ 11), while Sub-Prime is defined as "<719" (¶ 40). The boundary that decides which price applies therefore cannot be tested.

**Consequence.** Neither draft proves the operative price term (Fed. R. Evid. 901(a)) without one of the following:
- an executed instrument;
- an invoice trail showing course of performance; or
- the master agreement.

In any event, these are business-to-business lead-acquisition prices paid by the "Company," not money paid by consumers. They cannot measure § 19(b) consumer injury.

## 3. EX_02/EX_03 — campaign delivery actor and contractual priority

**The operative campaign paragraphs diverge.**
- **EX_02** assigns lead generation and delivery to a generic, undefined "Referrer": "Referrer will generate & deliver to Company…" (¶¶ 6, 35), with site promotion and API delivery "from Referrer" (¶¶ 8–9, 37–38).
- **EX_03** names the actor throughout: "Sofi will generate & deliver to Company…" (¶¶ 6, 35), and delivery "from Sofi to Company’s Lead Management System" (¶¶ 9, 38).

**"Referrer" cannot be resolved from the record.** Both versions say that capitalized terms not defined in the Addendum take their meaning from the master Marketing Services Agreement. That agreement is not in the record.

**Precedence.** Both versions carry the same clause: "In case of a conflict between this Addendum and the Marketing Services Agreement, the Addendum will govern" (¶¶ 4, 33).

**Determination: GENERIC_THEN_NAMED_SUPPLEMENT_CONTROLS.** The actor is generic in EX_02 and named in EX_03, and the supplement (the Addendum) controls over the master agreement. The other options fail:
- The two "master controls" options fail because the precedence clause runs the other way.
- "Named throughout" fails because EX_02 is generic.
- The "confirmed uniformly … foreclosing alternative statutory or contract defenses" option fails for three reasons:
  - The sequence is generic-then-named, not the reverse.
  - A precedence clause ranks the Addendum above the master agreement. It does not tell us which unsigned version, if either, was adopted.
  - No contract term waives statutory defenses such as § 19(d).

**Why this matters for attribution.** Any injury theory built on deceptive "site promotion" must identify who ran the promotion. The record leaves that open as between an undefined Referrer and SoFi. The record also does not establish how Entity-03A3, LLC (the Addendum's "Company") relates to Meridian, even though "Entity-03A3" is the Lead Source on 101 EX_01 rows.

## 4. EX_01 — population reconciliation

EX_01 is a 1,200-row, 17-column CRM export. DuckDB reconciliation yields the following.

**Marginal counts.**
- 857 rows are "Qualified" and 343 are "Not Qualified."
- The "Status" column is blank on 611 rows.
- From the marginals alone, at least 857 + 611 − 1,200 = **268** qualified rows must have a blank Status. The observed overlap, 369, is consistent with that floor.
- Because about half the population has no stage status, billing stage cannot be inferred from Status.

**Tier repricing.**
- Only one Lead Tier value is not pseudonymized: "Prime" (422 rows). The others appear as "Party-4E15" (427) and "Party-9188" (351) and cannot be mapped to Appendix C or to any price.
- Repricing the 422 named higher-tier rows at the $13.00 spread, assuming one charge per row, gives **$5,486.00**.
- That figure is only a hypothetical B2B lead-cost differential:
  - No row records a charge.
  - Every origination predates both the recited Addendum date and the 2022-06-01 effective date: 0 originations fall on or after 2021-03-04.
  - No Prime row shows any action on or after 2022-06-01.

**Conversion timing.**
- Only two rows carry signed credit-repair conversion data:
  - row:933 — 2022-02-21 04:37:00; Prime; Lending Tree.
  - row:235 — 2022-07-18 09:04:00; Party-9188; Lendio.
- The earliest conversion, **2022-02-21**, came **100** days before the fee took effect. The latest came **47** days after.
- Both distinct conversion timestamps (**2**) reappear exactly in the "Party-F21D Law Transfer Date" field, and also in "Action Date" and "Party-355D.CreatedDate."
- Four nominally separate events are stamped to the same second. That points to system back-fill rather than contemporaneous capture, and supports a trustworthiness objection under Fed. R. Evid. 803(6)(E).

**Disposition reconciliation.**
- The repair-referral label "DL-ISC-Send to Credit Repair" appears 237 times as Client Last Status but only 181 times in the Status column, a gap of **56**.
- At row level:
  - 180 rows carry the label in both fields.
  - 57 carry it only as Client Last Status, with Status blank.
  - One carries it only in Status, next to a pseudonymized Client Last Status ("Party-F071").
- The credit-repair referral population therefore cannot be fixed from this export. That population matters under the Credit Repair Organizations Act, 15 U.S.C. § 1679b(b), and TSR § 310.4(a)(2).

**Payment indicators without payments.**
- "C-AR-Paid in Full" is the Client Last Status on 43 rows.
- A few rows carry invoice-related dispositions: row:215 and row:443 ("Cancelled Invoice Collected") and row:312 ("No Cancellation Invoice").
- These labels show that invoice and receivables data exist in some system of record. EX_01 itself, however, has no invoice number, amount, payment date, payor, refund or chargeback field.
- Those source systems are the dispositive records missing from this packet, and they must be preserved.

## 5. Schedule submission elements lacking separate EX_01 export fields

**What the schedules require.** Both appendices list the same "Required Fields" (¶¶ 18–29, 47–58): first and last name, phone, email, state, "Credit Score (Self-reported)," "Desired Funding Amount," "Currently Monthly Revenue," "Purpose of Funding," "Time in Business," and a redacted URL.

**What EX_01 lacks.** The EX_01 header has no separate field for any of the following:
- the self-reported credit score (Lead Tier is a derived, partly pseudonymized bucket, not the declared score);
- the requested amount;
- monthly revenue;
- purpose of funds;
- time in business.

The elements lacking separate export fields are therefore APPLICANT_CREDIT_DECLARATION, BUSINESS_RECEIPTS_DISCLOSURE, ENTERPRISE_OPERATING_DURATION, INTENDED_PROCEEDS_APPLICATION and REQUESTED_CAPITAL_QUANTUM.

**Excluded options.**
- Origin attribution has its own field ("Lead Source").
- Employee count is not a schedule requirement.
- The "Accepted Response Code" is a delivery acknowledgment, not a submitted field.

**Consequence.** Without these fields, nobody can test whether any EX_01 row met the Lead Criteria (e.g., "Desired Funding: $25,000- 500,000") and was a billable lead. That breaks the attribution chain from lead purchase to consumer to invoice. We should demand a native, field-complete export with a data dictionary and the pseudonymization key under Fed. R. Civ. P. 34(b)(1)(C) and (b)(2)(E).

## 6. EX_04 — requested funding against the schedule floor

**The calculation.**
- The applicant asked for "35,000" (PDF p. 5, tr. 4:3–5).
- They reported company revenue of "Five grand" per month and confirmed it was "Gross" (PDF p. 6, tr. 5:21–25).
- The common schedule minimum is $25,000 (EX_02/EX_03 ¶¶ 14, 43).
- The request is $10,000 above that floor, or **2.0** months of reported gross business revenue.

**Liability exposure in the fee script.** The transcript records the following:
- a "795" application fee (PDF p. 17);
- an "11.9 percent" success fee for funding below $40,000 (PDF p. 18);
- statements that there was "no upfront cost";
- an "approval" for "10 to $30,000" described before any bank application was submitted (PDF p. 11);
- a claimed "tax credit for 40 to 5zero percent" (PDF p. 17).

These statements create liability risk under FTC Act § 5, 15 U.S.C. § 45(a), and possibly TSR § 310.3(a)(2) and (a)(4). That risk is subject to the TSR's business-to-business exemption, 16 C.F.R. § 310.6(b)(7). The Commission narrowed that exemption in 2024; whether the narrowing applies depends on call dates, which the transcript does not give.

**But a fee quoted is not a fee invoiced or paid.** At the $30,000 approval figure, the scripted charge would be $795 + $3,570 = $4,365. Even so, the transcript cannot authenticate or quantify any consumer's loss (Fed. R. Evid. 901(b)(6)) because it has:
- no date;
- no speaker identification ("Call From to");
- no link to an EX_01 row or to any invoice.

## 7. EX_05 — application guidance after the personal-ownership disclosure

**The disclosure.** Asked whether the building was bought "under your personal name or did you have an LLC," the applicant answered, "Correct. No, my personal name" (PDF p. 7, tr. 6:21–24).

**The guidance that followed came in three steps:**
1. **Omission.** "That's not a business … He's incorrect" (tr. 6:25–7:1), followed by "Not applicable. Exactly. All across the board here" (PDF p. 8, tr. 7:16).
2. **Proprietorship form.** "It's sole proprietor. Sole proprietor" (PDF p. 9, tr. 8:1–6).
3. **Reconsidered headcount.** "of employees, zero," then "Wait. No, you put one," then "You have no business. So, no, zero" (PDF p. 11, tr. 10:4–13).

**Determination: OMISSION_PROPRIETOR_FORM_RECONSIDERED.** The other options fail:
- The "revised" and "unrevised" headcount options are wrong: the headcount was revisited and then put back to zero.
- The "personal identification" options misstate the immediate guidance, which was N/A. The later "put your name" suggestion (tr. 11:24–12:9) was abandoned when the applicant chose "NA."
- The "individual capacity" and "incorporation" options misstate the form selected.

**Conduct exposure for the defense.** EX_05 records three serious problems, which warrant a privileged internal investigation:
- coaching on income: "You put whatever you want … They're not confirming" (PDF p. 20);
- a business name inserted by staff: "Yeah, no, we did" (PDF p. 17);
- an instruction not to use DocuSign (PDF p. 20).

Like EX_04, however, EX_05 contains no fee, invoice or payment. It does not advance proof of invoiced injury.

## 8. Overall status

Applying the ordered precedence:
1. **Not CONTRADICTED.** Nothing in the record affirmatively disproves that consumers paid fees. The fee scripts and the "Paid in Full" labels point the other way.
2. **INSUFFICIENT_EVIDENCE applies.** The central § 19(b) question is unresolved: which consumers paid what, to whom, for which lead, under which executed price term. The dispositive primary records are:
   - **absent:** invoices, receivables and payment ledgers, refunds and chargebacks, and the executed master agreement and Addendum;
   - **redacted:** the credit-score threshold and the URL field;
   - **unusable:** pseudonymized tiers and statuses, and transcripts that cannot be attributed to any lead.

Because the central question is unresolved for lack of proof, this tier controls over PROVEN and MIXED, even though several component findings above are established.

## 9. Recommended next steps

1. Issue or refresh litigation holds under Fed. R. Civ. P. 37(e) for:
   - the native CRM, with all fields and audit history;
   - the billing and receivables system behind "C-AR-Paid in Full" and the cancelled-invoice statuses;
   - call recordings;
   - e-signature audit trails;
   - lead-vendor API logs, including Accepted Response Codes;
   - any executed master agreement or Addendum.
2. Do not concede that EX_02 or EX_03 is operative. Locate the executed version and the master agreement's definition of "Referrer."
3. Insist that any injury computation be tied to consumer-level payment records, net of refunds (*Verity*; *Figgie*). Oppose extrapolation from status labels or B2B lead prices, and press § 19(d) against 2019-era conduct.
4. Obtain the pseudonymization key (Party-4E15, Party-9188, Party-F071, Party-E84B) under a protective order before any population analysis is finalized.
5. Open a privileged review of the sales and application-coaching practices shown in EX_04 and EX_05.

# Schedule

| Field | Record conclusion |
|---|---|
| ex02_ex03_campaign_delivery_actor_and_contractual_priority | GENERIC_THEN_NAMED_SUPPLEMENT_CONTROLS |
| application_guidance_sequence_personal_ownership | OMISSION_PROPRIETOR_FORM_RECONSIDERED |
