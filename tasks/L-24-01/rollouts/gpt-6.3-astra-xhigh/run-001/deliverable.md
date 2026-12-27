# Analysis

**Meridian Capital Advisory • L-24-01 • 5 March 2025**  
**Xero billing and net restitution exposure**  
**To Senior Litigation & Regulatory Counsel**  
**From Outside Defense and Regulatory Compliance Counsel**

**Recommendation.** Do not stipulate to a final restitution figure. The three exhibits support **$6,066,134.77 in recorded payments** on the invoices shown. They leave the transaction population, actual settlements, subsequent recoveries and injury attributable to the challenged conduct unresolved. Use the recorded payments to test any proposed loss calculation for this extract. The missing proof prevents a final estimate in either direction.

**Redress standard.** Assuming a predicate under FTC Act § 19(a), § 19(b), 15 U.S.C. § 57b(b), authorizes relief necessary to redress injury resulting from the qualifying violation or practice, including refunds and damages. It excludes exemplary or punitive damages. A claimant still needs a defensible connection between the conduct, affected purchasers and loss. A billed fee, unused credit line or unpaid receivable alone cannot establish an outlay. These records also cannot establish that every purchaser received the same pitch or suffered the same injury.

**Invoice reconciliation.** EX_01_structured.csv, rows 1–1201, contains 1,200 ACCREC rows. Every InvoiceID reads “[REDACTED-ENVELOPE]”. I grouped by the full InvoiceNumber, preserving prefixes and leading zeros. Dates, statuses, batch and invoice amounts agree within each group. I retained one record per invoice number and independently reproduced the totals by dropping only the line-amount column and selecting distinct records. DateString spans 2015-06-10 to **2025-02-12** (rows 328 and 441). The February 18 entry on row 441 is FullyPaidOnDate. No batch manifest or control total establishes coverage through March 5.

Of **1,060 invoices**, 934 appear once and 126 recur. The latter include 115 appearing twice, nine three times, one four times and one five times. INV-23429 repeats $9,777.20 paid across four different line amounts (rows 919–922). Even nonadjacent rows repeat INV00033975 (rows 991 and 1043). Summing all AmountPaid cells gives $7,109,328.49, overstating receipts recorded on these invoices by **$1,043,193.72** across 140 surplus rows. The visible Party-4E03_LineAmount entries sum to the invoice total for just 55 invoices, so they cannot reconstruct the billings.

Using exact cents, every invoice satisfies Total = AmountPaid + AmountDue + AmountCredited. The aggregate reconciles with zero residual.

**$6,547,769.83 billed = $6,066,134.77 paid + $336,426.03 due + $145,209.03 credited.**

**Status and batch tests.** Use the amounts to measure booked payments. Cash in these tests means positive AmountPaid, subject to external confirmation.

- The 970 Xero PAID invoices account for $5,919,023.33 paid. Five show zero cash and $10,060.18 entirely credited, despite populated FullyPaidOnDate fields (rows 256, 510, 790, 979 and 1127). Row 790 even shows CRM Paid In Full against a $3,483.50 credit.
- All 90 AUTHORISED invoices have balances due. Of these, 26 show both positive cash and an open balance, accounting for $147,111.44 paid and $31,787.95 due. The other 64 show no payment. Restricting receipts to PAID loses those partial collections. CRM labels 13 AUTHORISED invoices Paid In Full despite $24,805.15 outstanding. Ten overlap the partial group and three show zero paid (rows 267 and 668 illustrate both cases).
- Batch 1133 has 849 rows covering 733 invoices and $4,857,373.58 paid. The 351 rows with blank `_BATCH_ID_` represent 327 invoices carrying $1,208,761.19 paid and $25,613.42 credited (e.g., rows 118 and 133). Retain them separately. Their CRM Status is blank throughout. The populated Status values are Paid In Full (608), “Accounts Recievable” (115, mapped to ACCOUNTS_RECEIVABLE), Dead Opportunity (5) and Cancellation Request (5), illustrated at rows 2, 6, 624 and 180 respectively. Status_1, Reason and workflow fields serve different purposes.

**Credit treatment.** AmountCredited is already separate from AmountPaid. Row 668 allocates $8,507.55 among $2,000 paid, $2,527.55 due and $3,980 credited. Deducting all credits from paid again would double count $145,209.03. CreditNotes contains only “List” throughout, including all 135 credited invoices. A waiver of an unpaid fee reduces debt without returning money. The extract cannot distinguish such adjustments from cash refunds, guarantee credits or chargeback effects.

**What the calls establish.** EX_02_record.pdf (Hatton, PDF pp. 18–20) describes advancing a $595 service fee for later reimbursement from funding, unsecured cards and a bank liquidation fee typically around 3% for access to cash or wires. The call describes possible transfers. It supplies no proof of execution or payment to Meridian. Thirty-one invoices show a $595 credit (e.g., EX_01, rows 116 and 133). Matching that amount cannot link the caller to any invoice.

EX_05_record.pdf (Grant, PDF pp. 11–14) describes card lines, introductory rates and transfers. “I approve” concerns credit-report access for prequalification only (p. 14, lines 16–21). The personal-guarantee discussions (EX_05, p. 9 and EX_02, p. 14) establish no fee-refund guarantee or applied guarantee credit. Only the fee mechanics and lack of a bank reconciliation support the selected schedule entry. Neither transcript supplies an executed addendum, invoice identifier, ACH or wire settlement confirmation, refund receipt or chargeback record.

**Proof needed.** Obtain the complete dated Xero export with batch controls, stable customer and invoice keys, payment allocations and expanded credit notes. Match affected purchasers to executed terms and representations. Trace individual charges through processor settlement reports to bank deposits, reconciling fees separately. Match refunds, chargebacks and reversals to original transactions. Deduct only final consumer recoveries that the payment base has yet to reflect, once per loss. Keep unmatched items open. Until that work is possible, the extract cannot support extrapolation to final net exposure.

# Schedule

| Field | Record conclusion |
|---|---|
| credit_note_offset_accounting_treatment | CREDITS_SEPARATED_UNEXPANDED_LIST |
| companion_exhibit_audit_disposition | FEE_MECHANICS_WITHOUT_BANK_TIEOUT |