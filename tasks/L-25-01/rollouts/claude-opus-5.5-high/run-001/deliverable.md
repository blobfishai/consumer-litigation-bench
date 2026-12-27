**PRIVILEGED & CONFIDENTIAL — ATTORNEY-CLIENT COMMUNICATION / ATTORNEY WORK PRODUCT**

**MEMORANDUM — etf-enforceability-memo.docx**

**TO:** Supervising Litigation Partner
**FROM:** Senior Litigation & Regulatory Counsel
**CLIENT:** Meridian Capital Advisory
**MATTER:** L-25-01 — Post-termination fee recovery, duplicate-invoice suppression, and billing-reconciliation audit
**RECORD AS OF:** 2024-06-29
**RECORD REVIEWED (closed book):** EX_01_document.docx (Collections Process Manual, 199 paragraphs); EX_02_workbook.xlsx (billing ledger, Sheet1, A1:R241); EX_04_record.pdf (16-page "Liquidation Plan Overview" dated April 16th, 2020); EX_05_deck.pptx (13-slide Capital One check instructions). No other source was used.

# Analysis

## 1. Question and short answer

**Question.** Do the four billing and fee-scenario exhibits contain the executed termination agreement and payment proof required to enforce post-termination fee recovery on the merits?

**Short answer: No.** None of the four exhibits is, or attaches, an executed client agreement, and none contains a termination, cancellation, minimum-fee, or liquidated-damages covenant. The ledger (EX_02) carries "Collected" flags and balances, but no transaction-level proof of payment, credit, waiver, or release. Because the dispositive primary records are missing, the merits cannot be resolved. **Overall status: INSUFFICIENT_EVIDENCE. Contractual basis: UNESTABLISHED_TERMINATION_COVENANT. Collection/discharge posture: ACCOUNT_ADJUSTMENT_UNVERIFIED.** The figures below can all be computed from the exhibits. I report them to size exposure and to strip duplicates out before any demand goes out; they do not stand in for the missing contract or payment proof.

## 2. Contractual basis for termination recovery — UNESTABLISHED_TERMINATION_COVENANT

1. The only reference to a contract is the refusal-to-pay script at EX_01 ¶155: "As you know, we have a signed agreement, which states that our company is to provide funding services and in exchange you as the Client are to provide payment for said services." That sentence paraphrases the agreement inside an internal manual; it is not the agreement. Under Fed. R. Evid. 1002 the agreement's content must be proved by the writing itself, and no exhibit reproduces it.
2. The fee "reservations" at EX_01 ¶52–53 ("Meridian reserves the right to collect fees even if minimum amount is not met"; fees "up to and including 20% above the higher number of the range") are one-sided internal statements. Nothing shows they were sent to, or accepted by, any client.
3. "Cancellation" in this record is an internal invoice disposition ("Completed- Invoice Cancelled (Decision was made to cancel invoice completely ...)", ¶130, ¶185). It is not a contractual termination right or a termination-fee schedule.
4. Each competing characterization assumes a clause the record does not contain. AGREED_BREACH_VALUATION and ALTERNATIVE_PERFORMANCE_ELECTION need an agreed sum or a priced right to withdraw (Restatement (Second) of Contracts § 356(1); cf. U.C.C. § 2-718(1)). PENAL_REMEDY_INVALIDITY needs a stipulated sum that can be tested against anticipated or actual loss and the difficulty of proving it. ACCRUED_COMPENSATION_SURVIVAL_UNDER_CONTROLLING_RULE needs proof of the compensation term and that the fee accrued before termination. On this record each is premature, and the covenant remains unproven.
5. Nothing in the record supports the script's warning that a non-paying client "will also be responsible for our legal fees" (¶155). Under the American Rule (Alyeska Pipeline Serv. Co. v. Wilderness Soc'y, 421 U.S. 240 (1975)), legal fees shift only by contract or statute. Collectors should stop making that statement until the agreement is found and reviewed. The relevant exposure is FTC Act § 5 (15 U.S.C. § 45), plus 15 U.S.C. § 1692f(1) for any consumer-purpose account placed with a third-party agency, since that provision bars collecting amounts not expressly authorized by the agreement creating the debt.

## 3. Collection status and discharge proof — ACCOUNT_ADJUSTMENT_UNVERIFIED

**Row-mapping control.** EX_02 has 240 data rows (Excel rows 2–241), but the SQL loader silently drops 20 fully blank spacer rows, so loader positions stop matching Excel row numbers after row 26. I tied every figure to its true Excel row with cell-level reads:
- Blank spacer rows sit at rows 27, 41, 51, 57, 64, 73, 83 and 90. Each comes just before a numeric group-count row (e.g., "15" at A28).
- A105 is the last Business-AFBC line (O105 "250", P105 "250", R105 "No").
- Rows 2–105 therefore hold 96 populated rows, including nine group-count rows and one stub row with no amounts (Business-17DF, row 18).
- Counting by loader position instead would pull in rows 110 (MAD Hatter Entity-2687 LLC) and 113 (Entity-5630 Inc) and overstate the shortfall in (b) by $2,080.00.
- Data hygiene: P8/Q8 contain an embedded line break ("\n6180.5"), and the Entity-46EC state field has a trailing space ("NC ").

**(a) Collected = "No", positive due, zero paid (rows 2–105).**
- **Qualifying rows: 16.** These are rows 4–7 (Entity-46EC LLC (Coll)), 19–20 (Entity-426E LLC (Coll)), 70–71 (Business-1F35), 92–95 (Business-A8B7), and 101 and 103–105 (Business-AFBC). Together they are every "No" flag in the workbook.
- **Gross recorded due: $36,300.84**, against $36,504.84 invoiced, so **invoiced less recorded due is $204.00**.
- **Sum of absolute row balance variances (|invoiced − paid − due|): $9,801.64.** The drivers are:
  - row 6: $795.00 (due 2,413.65 v. invoiced 1,618.65);
  - rows 94–95: $3,812.82 and $4,003.82 (Business-A8B7 due and invoice amounts are misaligned);
  - rows 101 and 104: $595.00 each (due 595 v. invoiced 1,190).
- The $204.00 net figure hides $9,801.64 of row-level errors that offset each other.
- **Exact A-through-R duplicate suppression removes five rows and $11,013.55 of due:**
  - row 7 (= row 5, $250.00)
  - row 20 (= row 19, $4,152.20)
  - row 71 (= row 70, $5,766.35)
  - row 104 (= row 101, $595.00)
  - row 105 (= row 103, $250.00)
- Rows 4 and 6 are not duplicates (invoiced 2,413.65 v. 1,618.65), and none of rows 92–95 duplicates another.
- After removing duplicates, open due is $25,287.29. Even that figure is unverified, because the invoice amounts on rows 6, 94–95 and 101 disagree with the due column.

**(b) Collected = "Yes", zero due, positive payment below invoice (rows 2–105).**
- Eleven rows show a gross shortfall of $12,884.96.
- Row 48 is an exact A–R duplicate of row 46 (Business-5FCC, invoiced 2,723.63, paid 1,238.63). With it removed, the **aggregate shortfall is $11,399.96** across ten unique rows: 13, 17, 46, 59, 61, 62, 72, 81, 85 and 87.
- Row 13 (Business-E04C) is typical: Amount Invoiced 5965.43, Amount Paid 5370.43, Amount Due 0, Collected "Yes".

**(c) Legal consequence.**
- Every shortfall row was zeroed and marked collected even though less was received than was invoiced.
- EX_01 provides ways this could have happened legitimately:
  - rate drops of 30% or 50% (¶158–159; the 50% drop needs manager approval);
  - "Adjust Rate" re-invoicing (¶125);
  - cancellation approved by the team (¶185).
- EX_01 also requires Xero and the CRM to be updated whenever amounts change (¶107, ¶192).
- Xero is the payment system of record ("Once the customer makes a payment ONLINE, this Invoice will auto-update as PAID," ¶93). Yet the record contains no Xero history, credit memo, approval note, or bank record.
- Most shortfalls are whole-dollar amounts ($595.00, $795.00, $1,200.00, $1,485.00), which looks more like concessions than partial card payments. The exhibits do not say which.
- Payment, release, waiver, and accord and satisfaction are affirmative defenses, and the party asserting them must prove them (Fed. R. Civ. P. 8(c)(1); Restatement (Second) of Contracts §§ 281, 284).
- A "Collected" flag in a summary spreadsheet is not a receipt. Relying on EX_02 under Fed. R. Evid. 803(6) or 1006 would require a foundation witness and production of the underlying Xero records, and the inconsistencies above go to trustworthiness under Rule 803(6)(E).
- Discharge therefore cannot be shown without reconciling the underlying transactions.
- The other options are excluded:
  - NEGOTIATED_RELEASE_ESTABLISHED and CREDITOR_WAIVER_ESTABLISHED: no release, waiver, or settlement exists.
  - PAYMENT_ALLOCATION_ESTABLISHED: receipts fall short on ten unique rows.
  - RESIDUAL_DEBT_ESTABLISHED: differences that may reflect authorized concessions cannot prove arrears.

## 4. Plan-date invoice and scripted-fee scenarios (EX_04 with EX_01)

- **Invoice due date.** I treated the EX_04 plan date, "April 16th, 2020" (p. 1), as the invoice date. It falls on a Thursday, which matches EX_01 ¶63's Thursday-morning invoicing. Xero's "Net 7 from date of Invoice" (¶67) gives an **ordinary due date of 2020-04-23**.
- **Payment-terms cap.** If payment terms start on the invoice date, the rule that "Payment terms cannot exceed 3 weeks without manager approval" (¶160) makes **2020-05-07** the latest payment date without manager approval. At least 25% would still be due on the day of the call.
- **Funding-base ceiling.** EX_04 p. 5 states "Approval Range $20,000- $40,000". The ¶53 reservation of fees on up to 20% above the higher number gives a **funding-base ceiling of $48,000.00**.
- **Fee increment.** At the scripted 9.9% rate (¶138), the fee at that ceiling is $4,752.00, against $3,405.60 on the page-five Total Funding of $34,400. The difference, **$1,346.40**, is a charge on $13,600 of funding that was never obtained.
- **Risk of demanding the increment.** It rests only on an internal reservation, which leaves it open to three attacks:
  - as a charge the client never agreed to;
  - as a disproportionate penalty if recast as a measure of damages (Restatement § 356(1));
  - as inconsistent with the script's promise of "no upfront fees", with fees due only on lender approval (¶138). That promise should be reviewed under FTC Act § 5 and the Telemarketing Sales Rule's restrictions on fees for credit-arrangement services (16 C.F.R. § 310.4(a)(4)).

## 5. Page-five liquidation waterfall

Starting from the page-five Total Funding of $34,400 (EX_04 p. 5), subtract:
- the Truck Deposit of $22,000 (p. 5; paid by "Combined Check", p. 6);
- the detailed check principals of $6,300 (p. 8) and $3,700 (p. 9);
- the one-time 3% bank fees of $189 and $111 (pp. 8–9);
- the 9.9% scripted success fee on page-five funding, $3,405.60.

**Result: −$1,305.60.**

- The detailed checks re-split the page-five Gas Supplier and Wages lines ($6,000 and $4,000) but add up to the same $10,000.
- Once the bank fees and Meridian's own fee are added, the plan comes up $1,305.60 short. A client could use that to argue that Meridian "didn’t perform duties in full", which is what triggers EX_01's 30% and 50% rate drops (¶158–159).
- EX_05 contains only navigation prompts (e.g., "Enter Amount Here:", slide 10), with no amount, payee, or confirmation. It does not show that any check was issued or any fee paid.

## 6. Supported procedural controls (EX_01, corroborated by EX_02)

**Supported:**
- **RECONCILE_BEFORE_TRANSFER:** ¶61 states, "Any discrepancies need to be reviewed prior to moving a file from Funding to Invoicing."
- **SYNCHRONIZE_REVISED_BILLING:** ¶107, ¶125 and ¶192. The due/invoice mismatches in EX_02 at rows 6, 94–95, 101 and 104 show this control failing.
- **REFER_FUNDING_DISPUTES:** under ¶174, questions about the funding amount or funding process "must be returned to the assigned Sales Rep".
- **REQUIRE_CANCELLATION_REVIEW:** under ¶130 and ¶185, proposals to cancel an invoice go to the weekly meeting "for team approval".

**Not supported:**
- **ENFORCE_FUNDING_FLOOR:** contradicted by ¶52.
- **COLLECT_RESIDUAL_AUTOMATICALLY:** the manual authorizes concessions and cancellations.
- **TREAT_CLOSURE_AS_SATISFACTION:** Complete status covers Paid In Full, External Collections and Invoice Cancelled alike (¶183–185).
- **REQUIRE_EXHAUSTED_FOLLOWUP:** refusals go "directly to external collections" (¶129, ¶184).

The "(Coll)" labels in EX_02 (e.g., A4 "Entity-46EC LLC (Coll)") mark accounts that were referred, with no recorded follow-up history or team-meeting review.

## 7. Overall status and recommended next steps

CONTRADICTED does not apply, because nothing in the record shows that an agreement does not exist or that it forbids recovery. The dispositive primary records, however — the executed agreement and transaction-level payment proof — are missing, so the central merits question stays unresolved. That makes the status INSUFFICIENT_EVIDENCE, which takes precedence over MIXED.

Recommended steps:
1. Retrieve the executed client agreements for the 16 open rows and the 10 shortfall accounts. Review their termination, cancellation, rate, fee-shifting and minimum-funding terms.
2. Export Xero invoice histories, credit memos, payment and bank-deposit records, and CRM disposition notes. Reconcile them to EX_02 before any demand or collections referral.
3. Remove the five duplicate open-due rows ($11,013.55) and the duplicate shortfall row ($1,485.00) from any demand.
4. Suspend fee-shifting statements and fee claims above the approval range until the contracts are reviewed.
5. Issue preservation notices covering Xero, the CRM ULOC invoicing queue, the invoicing mailbox and collection-agency files (Fed. R. Civ. P. 37(e)).
6. Keep SSN and EIN fields masked in any production or filing (Fed. R. Civ. P. 5.2(a)).

# Schedule

| Field | Record conclusion |
|---|---|
| contractual_basis_for_termination_recovery | UNESTABLISHED_TERMINATION_COVENANT |
| collection_status_and_discharge_proof | ACCOUNT_ADJUSTMENT_UNVERIFIED |
