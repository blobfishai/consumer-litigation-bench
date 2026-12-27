**PRIVILEGED & CONFIDENTIAL — ATTORNEY-CLIENT COMMUNICATION / ATTORNEY WORK PRODUCT**

**MEMORANDUM — financial-disclosure-audit.docx**

**TO:** Supervising Litigation Partner
**FROM:** Senior Litigation & Regulatory Counsel
**CLIENT / SIDE:** Meridian Capital Advisory (outside defense and regulatory compliance counsel)
**MATTER:** L-26-01 — FTC financial disclosure, e-notice/claim reconciliation, and security-origination asset audit
**RECORD AS OF:** July 21, 2025
**RECORD REVIEWED (closed book):** EX_01_workbook.xlsx; EX_02_correspondence.eml; EX_03_record.pdf; EX_05_record.pdf; EX_06_record.pdf; EX_07_record.pdf. No EX_04 was produced. The numbering gap is itself a record gap, and I draw no inference about what EX_04 contains.

**Short answer — overall status: INSUFFICIENT_EVIDENCE.** The six exhibits are:

- a creditor-notice workbook (EX_01);
- a family-loan reminder email (EX_02);
- an outbound wire confirmation (EX_03);
- a private second-mortgage agreement (EX_05);
- a recorded Notice of Default on a senior deed of trust (EX_06);
- an unsigned creditor-list declaration (EX_07).

None of them is a financial disclosure statement. The only creditor schedule (EX_01) has no claim-amount field, even though EX_07 represents under penalty of perjury that the attached list states "the anticipated claim for each creditor." The FTC asset audit cannot be concluded on the merits on this record. The discrete timing, arithmetic, and contract-construction questions can be answered precisely; they are set out below and in the Schedule.

# Analysis

## 1. Governing standards and method

An FTC asset audit tests whether a respondent's sworn financial disclosures are complete and tie to primary records. Those disclosures cover assets, liabilities, encumbrances, and transfers. In FTC enforcement under Sections 13(b) and 19 of the FTC Act (15 U.S.C. §§ 53(b), 57b), stipulated monetary judgments are customarily suspended only on condition that the defendant's sworn financial statements are truthful, accurate, and complete. The suspension may be lifted if a material asset was omitted, misvalued, or transferred.

A merits conclusion therefore requires three things:

1. the sworn financial statement itself;
2. a liabilities/creditor schedule with amounts;
3. primary instruments that tie each disclosed asset, lien, and transfer.

Declarations are tested against the penalty-of-perjury standard: 28 U.S.C. § 1746 federally, and Cal. Code Civ. Proc. (CCP) § 1802(c) in the state assignment proceeding that EX_07 invokes. Lien questions are governed by California recording and priority law (Civ. Code §§ 1214, 2897, 2922) and nonjudicial-foreclosure law (Civ. Code §§ 2924, 2924c, 2924k).

Method: every exhibit was read in full, and page-level text was inspected for hidden content. Workbook counts were run in SQL. I tied all 989 workbook spans to cells in the three tabs, so no hidden amount column exists. Dates and dollar figures were computed with exact-decimal arithmetic. I applied the contract's strict precedence: CONTRADICTED, then INSUFFICIENT_EVIDENCE, then PROVEN, then MIXED.

## 2. EX_01 / EX_07 — creditor notice list and claim reconciliation

**The declaration (EX_07).** EX_07 is an "Interested Party Declaration" for the "Assignment Estate" of a Delaware LLC. It is made "Pursuant to California Code, Code of Civil Procedure - CCP § 1802" and is dated **April 4, 2025 (2025-04-04)**. It represents that the attached list "includes names, addresses, cities, states, zip codes, together with the anticipated claim for each creditor of the Assignment Estate."

That recital tracks CCP § 1802(c). Under that subsection, the assignor's list, signed under penalty of perjury, must state each creditor's name and address "together with the amount of that person's anticipated claim." The list also drives the assignee's § 1802(a) notice and the § 1802(b) claims bar date.

The produced copy is unexecuted: the "By:" line is blank and the "Name:" field is empty. An unsigned declaration has no testimonial weight and is treated as an evidentiary gap.

**The list (EX_01).** EX_01 has three tabs. None contains a claim, balance, or valuation column.

- **Enotice List** (columns A–H: Name 1, Name 2, Address, City, State, Zip Code, Country, Email):
  - 36 data rows, none of which has any postal address; 10 rows have no name at all (rows 28–37).
  - Three entries wrap the address in a display name: row 31 "Party-3DCA <party_729bb1@…>", row 32 "Party-A49E <…>", and row 36 "Party-545F <…>".
  - After extracting the bare address and normalizing case, there are **35 distinct e-notice mailboxes**.
  - The only collision is party_db1d23@meridiancap-example.test. It serves two differently named parties at rows 6 and 7, so one mailbox is the notice channel for two creditors.
- **Physical Mail List** (Name 1, Name 2, Address, City, State, Zip Code, Country, "RTS No Forwarding Address"):
  - 106 rows, 21 of which carry an entry in the returned-to-sender column.
  - Effective § 1802(a) notice to those 21 parties is not established.
- **Directory** (COMPANY, ATTENTION, ADDRESS, CITY, STATE, ZIP CODE, COUNTRY, FEIN):
  - 42 vendors. The FEIN column is empty in every row, and 5 rows have no street address.

**Determination — AMOUNT_COLUMN_ABSENT.** Without a valuation field, no claim can be reconciled to EX_07, whether individually, selectively, or in aggregate. No "competing" valuations exist, because there are no valuations at all. For FTC purposes the liabilities side of the balance sheet cannot be quantified.

EX_07's sworn statement that the list includes claim amounts is unsupported by the list actually produced. Counsel should not certify any creditor total, or the completeness of the creditor universe, on this record.

## 3. EX_03 / EX_05 / EX_06 — origination reconciliation

**Chronology.**

- **Senior deed of trust (EX_06):** dated 09/21/2018, "in favor of Silicon Valley Bank as beneficiary." Recorded **09/26/2018** as Instrument No. 2018-REC-0001. It secures "ONE NOTE FOR THE ORIGINAL sum of $560,000.00."
- **Wire (EX_03):** Value Date **2018-10-11**, Payment Amount **USD 351,700.00**, applicant message "LOAN."
  - Ordering Customer Bank: ANZ.
  - Beneficiary Bank: SILICON VALLEY BANK.
  - Correspondent: JPMorgan Chase Bank, N.A.
- **Mortgage Loan Agreement (EX_05):** "made as of November 15, 2018." The mortgagor "acknowledges receipt of a loan in the amount of … ($351,675 USD)."

**Intervals.**

- Deed recording to wire: **15 calendar days**.
- Wire to EX_05 agreement: **35 calendar days**.

**Amounts.**

- **Wire less acknowledged principal: $25.00.** The size is consistent with intermediary or correspondent deductions, but no fee advice, MT103, or beneficiary credit advice is in the record. The variance is unexplained, not reconciled.
- **Senior note less EX_05 principal: $208,325.00.** This is not a reconciling item. The instruments are different obligations in different lien positions. Nothing in the record shows that the EX_03 funds paid toward, or funded, the EX_06 note.

**Shared bank — RECEIVING_BANK_THEN_BENEFICIARY.** Silicon Valley Bank is the beneficiary (receiving) bank on the EX_03 wire and the original beneficiary of the EX_06 deed of trust. It is not:

- the ordering bank (that is ANZ);
- the correspondent (JPMorgan Chase);
- the trustee (National Default Servicing Corporation);
- the servicer. EX_06 names "First Citizens Bank Trust Co." as mortgage servicer, and the trustee acts for First Citizens as present beneficiary.

**Gaps that block a merits tie-out.**

- **EX_03:**
  - The beneficiary name and account fields are blank.
  - The applicant is identified only as "PTY LTD."
  - The payment reference "WIRE-REF-0001" appears only as hidden (white or tiny) text. It should not be relied on without bank confirmation.
- **EX_05:**
  - Party names are redacted.
  - The signature blocks are illegible ("Name: Q").
  - The property is described only as "1746S ST 00000."
- **EX_06:**
  - The APN, county, and trustor names are blank.
  - No recorded assignment from SVB to First Citizens is produced.
- **Deed of trust and note:** known only through the NOD's recitals. Under FRE 1002 and Cal. Evid. Code § 1521, certified recorded copies and the original note should be obtained before we rely on their terms.

## 4. Interest accrual and the EX_02 reminder

**Interest terms (EX_05).**

- § 2.1.1 provides 0% interest for the first five years.
- § 2.1.2 provides: "Beginning on November 15", 2023, interest will accrue at an annual rate of 8% … compounded annually."
- § 2.2.1 requires no payments during the first five years.
- § 2.2.1.1 makes the whole loan and accrued interest due "no later than November 15", 2038."
- The 8% rate is below the 10% minimum ceiling of Cal. Const. art. XV, § 1, whichever prong applies.
- Compounding is expressly agreed in writing (cf. Civ. Code § 1916-2), subject to proof that EX_05 was actually executed.

**Elapsed time.** EX_02 is dated "Sat, 15 Jun 2024." That is **213 calendar days** after interest began; the count includes 29 February 2024.

**Accrual.** Under annual compounding, no compounding event had occurred by the reminder date. At the first accrual anniversary (November 15, 2024), assuming no payments:

- balance: **$351,675 × 1.08 = $379,809.00**;
- interest component: $28,134.00.

For context, again assuming no payments, the balance would be $410,193.72 at the second anniversary and $1,115,572.57 at the 2038 maturity.

These figures cannot be verified as actual balances, for two reasons:

- EX_05 specifies no day-count convention, so intra-year accruals are indeterminate.
- EX_02 asks the borrower to "continue with the repayments," which implies payments were made, but no payment ledger was produced.

**Effect of the reminder — REQUEST_WITHOUT_PROVEN_AMENDMENT.** EX_02 is a unilateral email: "As per our chat this is to remind you to continue with the repayments as dad needs the money for the building of his home." It does not change the repayment terms, for these reasons:

- **No amendment.**
  - EX_05 § 6.3 requires any amendment to be in writing and signed by both parties.
  - § 6.2 is an integration clause.
  - Civ. Code § 2922 allows a mortgage to be "renewed, or extended" only by a writing executed with the formalities of a grant.
  - Neither Civ. Code § 1698 nor the Uniform Electronic Transactions Act (Civ. Code § 1633.1 et seq.) turns an unsigned, one-sided reminder of an unrecorded "chat" into a bilateral modification.
- **No acceleration.** The email does not declare a default or invoke the optional acceleration right in § 4.2.1.
- **No matured-balance demand.** Maturity is 2038, and the email demands no balance.
- **No installment covenant.** EX_05 contains no installment schedule, and the email cannot create one.

The sender's signature block (Entity-09726AE3 Ltd, NSW 2210) matches the mortgagee locality in EX_05 ("2210, NSW, Australia"). That suggests, but does not authenticate under FRE 901, a lender-side author.

## 5. Express security and enforcement provisions (EX_05 / EX_06)

**Established by the exhibits:**

- **JUNIOR_PRIORITY_STIPULATED.** EX_05 § 3.1 grants a second mortgage that "shall be subordinate to any first mortgage on the Property."
- **PARTIAL_PREPAYMENT_PERMITTED.** EX_05 § 2.3 permits prepayment "in full or in part at any time without penalty."
- **SALE_ELECTION_DECLARED.** In EX_06, the present beneficiary "executed and delivered to duly appointed Trustee a written Declaration of Default and Demand for Sale." It "has declared … all sums … immediately due and payable and has elected and does hereby elect to cause the trust property to be sold."
- **WRITTEN_CURE_EXTENSION_AVAILABLE.** EX_06 states that borrower and beneficiary "may mutually agree in writing prior to the time the notice of sale is posted" to provide additional time to cure, a payment schedule, or both. This is the statutory form under Civ. Code § 2924c.

**Refuted and excluded:**

- **RECORDATION_MANDATED.** EX_05 § 3.2 gives the mortgagee "the right, but not the obligation," to record.
- **ACCELERATION_AUTOMATIC_ON_BREACH.** Under EX_05 § 4.2 the mortgagee "may" accelerate, and EX_06 reflects an affirmative election rather than automatic acceleration.
- **JUDICIAL_SALE_REQUIRED.** EX_06 states that the property "MAY BE SOLD WITHOUT ANY COURT ACTION."
- **REINSTATEMENT_REQUIRES_FULL_BALANCE.** EX_06 states: "You may not have to pay the entire unpaid portion of your account … but you must pay all amounts in default" (Civ. Code § 2924c).

Separately, EX_05 contains no express power of sale. Enforcing the junior lien would therefore likely be judicial (CCP § 726; Civ. Code § 2932). That is a legal inference, not an express term.

**Priority and valuation risk.**

- The senior deed of trust is in default from the 12/01/2024 installment.
- The NOD was recorded **07/11/2025 at 08:00 AM**, with $66,051.29 needed to reinstate as of 07/07/2025.
- The EX_07 declaration precedes that recordation by **98 calendar days**. The first missed installment precedes it by 222 days.
- A trustee's sale under the senior lien would extinguish the junior EX_05 lien and leave only a surplus claim (Civ. Code § 2924k).
- EX_05 recordation was optional and no recorded instrument is produced. The junior lien's perfection against third parties is therefore unproven (Civ. Code §§ 1214, 2897).
- The NOD bars setting a sale date until about 90 days after recordation (≈ October 9, 2025). Civ. Code § 2924 also bars notice of sale until three months after recordation.

The EX_05 receivable should be carried, if at all, as an impaired, unperfected junior interest pending title confirmation.

## 6. Overall status

**INSUFFICIENT_EVIDENCE**, under precedence tier 2.

- **Not CONTRADICTED.** The exhibits do not flatly refute the existence of a disclosure statement or claim schedule elsewhere; they simply do not contain one.
- **The central merits question is unresolved for missing proof.** The dispositive records are absent, redacted, or unexecuted:
  - the sworn FTC financial statement;
  - a creditor schedule with amounts;
  - an executed EX_07;
  - the deed of trust and the $560,000 note;
  - any recorded copy of EX_05 and a legibly executed EX_05;
  - the post-2023 payment ledger;
  - the wire credit advice;
  - EX_04.
- **Why not MIXED or PROVEN.** Tier 2 overrides MIXED even though several discrete findings are proven, and PROVEN is unavailable.

## 7. Recommended next steps

1. Demand the executed CCP § 1802(c) list with anticipated claim amounts, and an executed EX_07. Confirm the § 1802(b) bar date, which cannot be computed because no notice date is in the record.
2. Obtain the sworn FTC financial statements and their supporting schedules, and reconcile them to the creditor universe in EX_01.
3. Obtain the MT103 and credit advice for WIRE-REF-0001 from ANZ, JPMorgan Chase, and First Citizens (by subpoena if needed). That will identify the SVB account holder and explain the $25.00 variance.
4. Order a title report, certified copies of Instrument No. 2018-REC-0001 and any SVB-to-First Citizens assignment, and the $560,000 note.
5. Obtain a fully executed EX_05, the post-November 15, 2023 payment history, and records of the "chat" referenced in EX_02.
6. Calendar the senior-lien notice-of-sale window. Evaluate a junior-lienholder cure or surplus strategy, and preserve all related ESI.

# Schedule

| Field | Record conclusion |
|---|---|
| ex01_ex07_notice_and_claim_reconciliation.ex01_ex07_creditor_claim_amount_reconciliation | AMOUNT_COLUMN_ABSENT |
| ex03_ex05_ex06_origination_reconciliation.ex03_ex06_shared_bank_respective_roles | RECEIVING_BANK_THEN_BENEFICIARY |
| ex02_ex05_effect_of_reminder_on_contractual_repayment_terms | REQUEST_WITHOUT_PROVEN_AMENDMENT |