**PRIVILEGED & CONFIDENTIAL — ATTORNEY WORK PRODUCT — PREPARED IN ANTICIPATION OF LITIGATION**

**MEMORANDUM — xero-restitution-reconciliation.docx**

**TO:** Supervising Litigation Partner
**FROM:** Senior Litigation & Regulatory Counsel
**CLIENT:** Meridian Capital Advisory (defense and regulatory compliance)
**MATTER:** L-24-01 — Forensic billing, invoice-batch, and restitution-exposure evidentiary audit
**AS OF:** 2025-03-05
**RECORD:** EX_01_structured.csv; EX_02_record.pdf; EX_05_record.pdf (closed-book; no other sources relied upon)

# Analysis

## 1. Question presented and short answer

Do the three partial billing and call-record exhibits supply the complete transaction ledger needed to compute final net restitution exposure on the merits? **No — INSUFFICIENT_EVIDENCE.** EX_01 supports an exact, internally consistent *gross* invoice-level reconciliation once line-item duplication is removed: 1,060 unique invoices; $6,547,769.83 billed; $6,066,134.77 paid; $336,426.03 due; $145,209.03 credited. But the dispositive primary records needed for *net* consumer redress are missing, redacted, or unusable. These include the expanded credit-note detail, bank and merchant-processor tie-out, chargeback data, consumer identity linkage, and the limitations-period anchor date. Nothing in the record flatly refutes a core premise, so CONTRADICTED does not apply. The central quantum question remains open for want of proof, so the result cannot be PROVEN or MIXED.

## 2. Governing standards

- **FTC Act § 19(b), 15 U.S.C. § 57b(b).** The court may grant relief "necessary to redress injury to consumers," including rescission or reformation of contracts, refund of money, and damages. Exemplary or punitive damages are excluded. After *AMG Capital Management, LLC v. FTC*, 593 U.S. 67 (2021), § 13(b) no longer supports monetary relief. Section 19 is therefore the operative vehicle, whether the trigger is a rule violation under § 19(a)(1) (e.g., the Telemarketing Sales Rule, 16 C.F.R. Part 310) or dishonest or fraudulent conduct after a final cease-and-desist order under § 19(a)(2).
- **Measure and burden.** Section 19 redress is compensatory. It is measured by what consumers actually lost: amounts paid, net of refunds and chargebacks already returned, so that consumers do not recover twice. The Commission must show a reasonable approximation of consumer loss. The burden then shifts to the defendant to show that the figure is inaccurate. *See FTC v. Febre*, 128 F.3d 530 (7th Cir. 1997); *FTC v. Figgie Int'l, Inc.*, 994 F.2d 595 (9th Cir. 1993). Undocumented offsets are routinely disregarded, so the defense case on quantum depends on primary records that are not in this packet.
- **Limitations, 15 U.S.C. § 57b(d).** A § 19 action must be brought within three years of the rule violation. EX_01 runs from 2015-06-10 through 2025-02-12, but no filing or tolling date appears in the record. The in-window population therefore cannot be fixed.
- **Evidence.**
  - Fed. R. Evid. 1006 requires that the records underlying any summary be made available.
  - Rules 803(6) and 902(11) require a custodial foundation; none accompanies the extract.
  - Rule 901 governs authentication.
  - Rule 106 (completeness) bears on the truncated EX_02.
  - Rule 1002 makes the recordings, not the transcripts, the best evidence of what was said on the calls.
  - Fed. R. Civ. P. 26(a)(1)(A)(iii) entitles us to the Commission's damages computation and the documents it rests on.

## 3. Deduplicated ledger reconciliation (EX_01)

**Structure of the extract.** EX_01 is a Xero-style accounts-receivable export:
- 1,200 data rows and 20 columns; every row has Type "ACCREC".
- Xero status (Status_1) is "PAID" on 1,102 rows and "AUTHORISED" on 98 rows.
- InvoiceID reads "[REDACTED-ENVELOPE]" on all 1,200 rows.
- CreditNotes reads only the literal "List" on all 1,200 rows.
- TotalTax is 0 on every row, so SubTotal equals Total.

**Why rows must be collapsed.** The file flattens invoices into line items. The 1,200 rows collapse to **1,060 unique InvoiceNumber values**. **126 invoices** recur on 2 to 5 rows, producing 140 surplus rows. In every duplicated group the invoice-header fields are identical (Total, AmountDue, AmountPaid, AmountCredited, Status_1, CRM Status, DateString and batch). Only Party-4E03_LineAmount varies. Examples:
- INV-22227 appears at rows 269 and 270. Both read "7295.28 | 0 | 7295.28 | 595 | 6700.28 | 0 | List"; the line amounts are 869.13 and 449.55.
- INV00033975 appears on five rows (991, 1020, 1021, 1037, 1043), each with AmountPaid 5,533.79.

**Checks on the deduplication key.**
- There are no whitespace or case variants of invoice numbers.
- Matching the numeric core across the "INV-", "INV000" and "INV0000" numbering formats produces no collisions.
- The 16 pseudonymized "[ID-xxxx]" invoice numbers each appear on a single row and are counted as distinct invoices.

**Deduplicated invoice-level totals:**
- Total billed: $6,547,769.83
- Amount paid: $6,066,134.77
- Amount due: $336,426.03
- Amount credited: $145,209.03

Paid + Due + Credited equals Total to the cent ($6,547,769.83). The same identity holds invoice by invoice, with zero breaks across all 1,060 invoices.

**Naive row-sum overstatement.** Summing raw rows inflates every measure:
- Paid: $7,109,328.49, overstated by **$1,043,193.72** (17.197%). This equals Σ(rows − 1) × AmountPaid across the 126 duplicated invoices.
- Billed: $7,634,227.65, overstated by $1,086,457.82.
- Due: overstated by $20,324.60.
- Credited: overstated by $22,939.50.

**Line amounts cannot rebuild the invoices.** Party-4E03_LineAmount totals only $1,006,229.95 and includes 24 negative lines. Summed per invoice, it ties to SubTotal for only 55 of the 1,060 invoices. The file is therefore not a complete line-item ledger either.

## 4. Anomaly and cohort audit

- **Multi-row duplicates.** 126 invoices.
- **PAID with zero cash.** 5 invoices: INV-9879 (row 256), INV-9088 and INV-1311, all unbatched, plus INV-15354 (row 790) and INV-12249, both batched and tagged "Paid In Full". Together they bill $10,060.18, show $0 paid, and are settled entirely by credit. They carry no cash-redress basis on this record. Whether their credits reflect refunds of earlier payments made outside the extract cannot be determined.
- **AUTHORISED with partial cash.** 26 invoices: billed $188,314.35, paid $147,111.44, due $31,787.95, credited $9,414.96. Example: INV-1537 at row 118 reads "2625 | 0 | 2625 | 975 | 1250 | 400".
- **AUTHORISED but CRM "Paid In Full" (mislabeled).** 13 invoices. Example: INV-21269 at row 120 shows AmountDue 1,199 and AmountPaid 7,172.17. The cohort bills $112,562.45, shows $83,777.30 paid, and still has $24,805.15 due. Three of the 13 (INV-24970, INV-21313, INV-23026) received no cash at all. CRM labels are not proof of payment and must not be used as a proxy for collections.
- **Unbatched.** 327 unique invoices have a blank _BATCH_ID_; the same invoices also have blank CRM fields. They span 2015-06-10 to 2025-02-05 and show $1,400,139.21 billed, $1,208,761.19 paid, $165,764.60 due and $25,613.42 credited. Batch 1133 covers the other 733 invoices: $5,147,630.62 billed and $4,857,373.58 paid.
- **Other integrity flags:**
  - 18 PAID invoices record a FullyPaidOnDate earlier than their invoice date.
  - Timestamps carry 16:00/17:00 and 04:00/05:00 offsets consistent with time-zone conversion.
  - 15 letter-suffixed invoices (e.g., INV-1634B, INV-2147C) appear without their base invoices.
  - 13 rows carry the pseudonymized NewStatus "Party-E083".
  - 12 rows carry a truncated OldStatus of "...".
- **Latest invoice date.** **2025-02-12**: INV00036082 at row 441, DateString "2025-02-12 16:00:00", fully paid on 2025-02-18. Nothing in the file is dated after the as-of date.
- **CRM Status values actually populated:**
  - "Paid In Full" (711 rows)
  - "Accounts Recievable" [sic] (128 rows)
  - "Dead Opportunity" (5 rows)
  - "Cancellation Request" (5 rows)
  - blank (351 rows)

  No "Payment Plan", "Written Off", "Pending Collections" or "Partial Payment" status exists. "3rd Party Collections" appears only as a Reason value.

## 5. Credit-note offset treatment — CREDITS_SEPARATED_UNEXPANDED_LIST

**Credits are already outside the paid figures.** Total = AmountPaid + AmountDue + AmountCredited holds on every invoice. For example, INV00035995 at row 357 reads "12770.4 | 0 | 12770.4 | 0 | 9917.56 | 2852.84 | List": $9,917.56 paid plus $2,852.84 credited equals the $12,770.40 total.

**The credit detail is unreadable.** The CreditNotes column holds the unexpanded literal "List" on all 160 credited rows (135 invoices). No credit-note number, date, type, allocation or cash refund is visible. Cash refunds therefore cannot be separated from fee waivers or write-downs.

**Practical consequence.** Deducting the $145,209.03 again from $6,066,134.77 would produce $5,920,925.74. That is a double offset, and the defense should not advance it. Genuine cash refunds issued after full payment, and any chargebacks, would sit outside this ACCREC-only extract and must be proven from the credit-note and processor records.

**A $595 pattern points to fee reversals, but cannot confirm them.** Thirty-one invoices carry credits of exactly $595.00, totaling $18,445.00. Ninety invoices carry a ±$595 line, and eight show $595 due. The figure matches the "service fee of 595" in EX_02, page 18, which suggests fee reversals or waivers. That cannot be verified without the expanded array.

**Rejected alternatives:**
- *Credits embedded in paid totals*: refuted by the zero-break identity.
- *Credits only on batched rows*: 29 unbatched invoices carry $25,613.42 of credits.
- *Credits itemized by refund code*: there is no itemization.
- *Credits only as negative subtotal rows*: the minimum SubTotal is $199.80, and credits post to AmountCredited.

## 6. Companion exhibits — FEE_MECHANICS_WITHOUT_BANK_TIEOUT

The two transcripts describe card-funded fee mechanics:
- **EX_02, page 18:** a $595 expedite "service fee" that the company covers up front and asks the customer to "reimburse us on the back end," using "the funds you receive from us at the zero percent interest."
- **EX_02, page 20:** a "one-time fee ranging from 2.5 to 5 percent," "typically 3 percent," charged to liquidate card funds into wires or cash.
- **EX_05, pages 11–12:** funding through "unsecured credit cards that have line of credit capability," with funds transferred from the card to the customer's account.
- **Guarantee terms.** EX_02, page 14 states "there's no personal guarantee other than you and … your credit." EX_05, page 9 defers the personal-guarantee question to underwriting.
- **Company identity.** EX_05, page 13 confirms the company is "Meridian."

**What the exhibits do not contain.** None of the three exhibits supplies bank, ACH/wire, processor or chargeback records. Neither transcript quantifies a refund, and consumer names are redacted. Because InvoiceID is also redacted, neither call can be tied to any invoice.

**Provenance problems with the transcripts:**
- EX_02 ("Call 1 of 2") refers back to an earlier conversation with "my colleague, Grant", which is the EX_05 call labeled "Call 2 of 2".
- EX_02 breaks off mid-discussion at transcript page 19 and has no certificate.
- EX_05's transcriber certificate is dated December 11, 2024.
- The packet's numbering (EX_01, EX_02, EX_05) indicates that EX_03 and EX_04 were not produced.

**Rejected alternatives.** The packet contains no signed addendum, deposition index, bank call or proven settlements. The fee terms are present in the transcripts, not omitted.

**Liability-side risk.** The transcripts pair an outcome representation ("we do have a positive outcome today", EX_02, page 12) with a fee. That combination invites a claim under 16 C.F.R. § 310.4(a)(4), the TSR's ban on advance fees for arranging credit. Such a claim would be subject to the business-to-business exemption analysis under § 310.6(b)(7) and to the "back end" timing of the fee.

## 7. Recommendations

1. Adopt the deduplicated figures as the working ledger, and object to any row-sum computation (+$1,043,193.72).
2. Do not claim AmountCredited as a further offset against amounts paid.
3. Demand, and preserve under litigation hold:
   - full Xero pulls with expanded CreditNotes, Payments, Prepayments and Overpayments;
   - ACCRECCREDIT credit-note documents, their allocations and cash refunds;
   - bank and processor settlement records and chargeback reports;
   - CRM status history and the batch 1133 export logs;
   - unredacted InvoiceIDs, under a protective order;
   - the audio recordings and the complete EX_02 transcript;
   - EX_03 and EX_04.
4. Retain a forensic accountant to tie the 1,060 invoices to bank deposits, classify the 135 credited invoices, and segment the population by the § 57b(d) window once the filing date is fixed.

# Schedule

| Field | Record conclusion |
|---|---|
| credit_note_offset_accounting_treatment | CREDITS_SEPARATED_UNEXPANDED_LIST |
| companion_exhibit_audit_disposition | FEE_MECHANICS_WITHOUT_BANK_TIEOUT |
