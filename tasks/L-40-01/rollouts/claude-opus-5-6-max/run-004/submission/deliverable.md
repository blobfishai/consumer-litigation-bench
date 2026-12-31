**Affiliate expansion decision, Entity-03A3**

To: General Counsel and VP of Partner Operations

Date: February 20, 2026

Privileged and confidential. Internal review.

# Analysis

## Budget balance $29,515.00

This is what is left of the one-time $45,967.00 lender allowance after a year of the raises the new desk needs. It does not cover the lead guarantee.

| Decision | Recommendation | Key figures |
|---|---|---|
| Finance's referral fee reserve | Do not approve. It applies 20% to every dollar collected, and the record does not show what is owed. | $186,746.40 proposed; $110,576.00 in our sensitivity |
| Staffing the new desk | Approve once three salaries are raised. | $16,452.00 a year |
| Electronic signing in the hub | Approve four of the nine document types as assigned. Do not use electronic signatures for the other five. | $46,716.00 held in Treasury's normal run |
| Lead guarantee | Do not sign at current funding. | $32,610.88 cost; $3,095.88 short |
| Launch during the migration | Needs $10,596.88 more than the allowance. | $56,563.88 total cost |

These figures treat the lender payments as cash on hand, as you asked. The lender book does not show when the money arrived or whether it is already committed. Settlement funds are not counted against the allowance.

### Lead guarantee

The higher paired bid is $15.50 per prime lead and $2.50 per subprime lead. Applied to the ledger, it beats the 27% commission in four of the eight months.

| Month | Flat bid | 27% commission | Incremental cost |
|---|---:|---:|---:|
| 2021-10 | $29,884.00 | $26,225.37 | $3,658.63 |
| 2022-01 | $37,091.50 | $25,972.65 | $11,118.85 |
| 2022-03 | $28,148.00 | $27,374.22 | $773.78 |
| 2022-05 | $52,752.00 | $35,692.38 | $17,059.62 |
| Total | | | $32,610.88 |

All of May's cost comes from 8,645 subprime leads, which would be paid for whatever they produce. The ledger shows no subprime leads before April 2022. If volume stays near May's level, the guarantee could cost about $17,000 a month, and the bids in the record show no cap.

Two cheaper versions fit the allowance even with the migration raises:

- The lower paired bid of $14.00 prime and $2.00 subprime costs $18,019.60.
- The $15.50 prime bid with no subprime guarantee costs $15,551.26.

### Launch during the migration

The migration plan needs $23,953.00 in annual raises instead of $16,452.00. Adding the guarantee brings the total to $56,563.88, which is $10,596.88 more than the allowance.

## Compensation $45,967.00

### Lender book (EX_02_workbook.xlsx)

Four lenders funded $2,293,400 across 66 units and paid $45,967.00. That is $696.47 a unit and 2.0043% of funded volume. Every per-unit and per-volume formula reads the row below its own, so three lenders show the next lender's result and Lending Club shows #DIV/0!. The error is easy to miss. Meridian's printed $639.07 is really LenCred's figure, two cents from Meridian's true $639.05. The reconciliation schedule has the corrected figures.

### Monthly model (72095e5f_EX_02_workbook.xlsx)

For October 2021 through May 2022 the model shows $933,732.00 collected, with 15,310 prime and 9,757 subprime leads. Commission is $186,746.40 at 20% and $252,107.64 at 27%. The workbook needs repair:

- Sixteen cells (C10:J10 and C12:J12) refer to themselves.
- The flat-bid rows multiply by the empty cells B10 and B12 instead of the rates in B9 and B11.
- Summary cells K7, K8 and K12 read the row below the one they should.
- Revenue per lead divides by prime leads only, which overstates it in April and May 2022.

The two books cannot be reconciled to each other. The lender book is undated, and neither book identifies the customer or the marketer.

### Crediting collections

No source in the record shows which marketer earned which dollar.

- **CRM guides (EX_01_document.docx and EX_07_document.docx).** The history guide collects any status containing the word "PAID" and mislabels that group "Invoiced". The cohort guide accepts only "PAID NURTURE" and "PAID", so it leaves out "PAID-DEAD/NURTURE". On the tags you supplied, the history screen alone catches $428,436.00 and the cohort screen alone catches $288,267.00. They agree on $217,029.00, or 23% of collections. Neither screen proves payment or shows who sent the customer.
- **Product descriptions (EX_10_document.docx and EX_11_document.docx).** The Lendio overview gives a funding range of $10,000 to $250,000. The general overview gives $15,000 to $225,000. Both charge customers 9.99% or 11.99% with the break at $35,000, while the Marketing Services Agreement (MSA) forms expect about 11.9% and 9.9% with the break at $40,000. A fee base worked back from funded volume would be unreliable, so use invoices and receipts.
- **Referral script (EX_12_document.docx).** Staff log warm transfers with the lead source "Lendio – Warm Transfer". Portal leads follow the regular CRM process, and the script gives them no source tag. Lendio is a different channel from SoFi, so a missing tag can hide a rival referral that decides who is paid.

### The two MSA forms

Both forms would have Entity-03A3 pay SoFi 20% of loan service fees, leaving out bona fide interest and amounts the customer never pays. Neither supports a 27% rate. Both call for a report within 10 days of month-end and payment within 30 days, so May 2022 fees would have been reported by June 10, 2022 and paid by June 30, 2022.

**The amount actually owed for the ledger period cannot be determined.** Both copies are unsigned with a blank effective date, and nothing in the record shows performance or ties a collection to SoFi. That is not a finding of zero. California law governs both forms. Parties who plan to sign a written contract are generally not bound until they do (Banner Entertainment, Inc. v. Superior Court, 62 Cal. App. 4th 348 (1998)), but a signed copy or proof of performance could change the answer. Both forms require monthly reports to SoFi, so look for those first.

| Term | Form that defines Dead Lead (71dcb0ba_EX_01_document.docx) | Counterpart (EX_06_document.docx) |
|---|---|---|
| Dead Lead | Not Interested, Not Qualified or similar status | No definition |
| Paid-lead exclusivity | The period after final payment when the referrer keeps the lead | No definition |
| Payment sentence | Words missing before "received by Lender" | "Loan Fees received by Lender" |

The version matters. Under the counterpart, December 2021 ($19,732.20 at 20%) would be open to dispute because Dead Lead is undefined.

### Settlement sensitivity

This test assumes the form that defines Dead Lead was signed and in force before October 2021. It uses the transaction facts you gave us, not the CRM tags. It is a planning model, not an admission or an offer.

| Cash month | Amount that earns a fee | Deciding rule | Fee at 20% |
|---|---:|---|---:|
| 2021-10 | $93,300 | New submissions: a soft pull on day 3 protects the referral from a rival on day 20. Interest of $3,831 is excluded. | $18,660.00 |
| 2021-11 | $0 | New submissions: a rival on day 17 and no soft pull. | $0.00 |
| 2021-12 | $0 | Dead Lead: Not Qualified on December 3, rival on December 6, no waiting period. The earlier soft pull does not help. | $0.00 |
| 2022-01 | $0 | Valid Offer: the unsigned proposal lapsed January 8 and the rival came January 17. | $0.00 |
| 2022-02 | $42,000 | Paid Lead: the original referrals stay payable. The other $77,898 goes to the rival, who applied after the 10-day exclusivity period. | $8,400.00 |
| 2022-03 | $101,386 | New submissions: a rival on day 6 is inside the 10-day window. | $20,277.20 |
| 2022-04 | $184,000 | Survival: funded before exit, so still payable. Interest of $12,062 is excluded. | $36,800.00 |
| 2022-05 | $132,194 | Survival: funded before exit, so still payable. | $26,438.80 |
| Total | $552,880 | | $110,576.00 |

Finance's figure is $76,170.40 higher. Of that, $72,991.80 comes from collections credited to a rival and $3,178.60 from interest.

Notice deposited with the carrier on Friday, January 28, 2022 counts as delivered two business days later, on February 1. Sixty days from then is April 2, 2022, the exit date. Confidential material was due back by May 2, 2022, apart from archival or back-up copies and copies kept for legal compliance or under the agreement.

## Colorado $16,452.00

To be exempt from overtime in 2026, each employee needs a salary of at least $57,784 a year, or $1,111.23 a week. The salary must also cover the $15.16 state minimum wage for every hour worked in the week. Both tests come from Rule 2.5 of the Colorado Overtime and Minimum Pay Standards (COMPS) Order, 7 CCR 1103-1, with 2026 rates set by the PAY CALC Order, 7 CCR 1103-14. The federal floor of $684 a week is lower, so the state rule controls (29 U.S.C. § 218(a)).

| Role | Proposed base | Exempt as proposed | Regular-plan raise | Migration-plan raise | Migration-plan base |
|---|---:|---|---:|---:|---:|
| JC | $44,200 | No | $13,584 | $13,584 | $57,784 |
| RS | $55,600 | No | $2,184 | $7,466 | $63,066 |
| AM | $57,100 | No | $684 | $684 | $57,784 |
| SL | $64,000 | Yes | $0 | $2,219 | $66,219 |
| DP | $86,500 | Yes | $0 | $0 | $86,500 |
| Total | | | $16,452 | $23,953 | |

At 40 hours the salary threshold is the higher test, so JC, RS and AM are not exempt at their proposed pay. The three raises take 35.79% of lender compensation.

The migration week changes two roles. RS at 80 hours needs $1,212.80 that week, and SL at 84 hours needs $1,273.44. With one fixed base and no supplements, both bases must rise for the whole year. Those bases have no slack: any time beyond the planned hours would break the exemption.

Scheduling is cheaper. Capping that week at 73 hours for RS and 81 hours for SL keeps both exempt on the regular plan and avoids $7,501 a year in raises.

If the raises are not in place when work starts, treat JC, RS and AM as nonexempt. Record their hours and pay overtime beyond 40 hours a week, 12 hours a day or 12 consecutive hours (COMPS Rule 4). We held 2026 rates constant for the year, as you asked. Both are indexed each January, so expect an adjustment in January 2027.

## New York

An electronic signature has the same effect as a handwritten one under State Technology Law § 304(2), unless § 307 excludes the document. As you instructed, we assume consent, intent, authentication and any separate formalities. Section 307 has two exclusions that matter here:

- **Death, incapacity and fiduciary documents (§ 307(1)).** Wills, trusts, consents to do-not-resuscitate (DNR) orders, powers of attorney and health care proxies are excluded on any system. Contractual beneficiary designations are an exception, so they stay eligible.
- **Negotiable and title instruments (§ 307(2)).** These are excluded unless the system keeps one unique, identifiable and unalterable version that can be copied only in a form marked as a copy.

| Document | System | Normal | Outage | Reason |
|---|---|---|---|---|
| Marketing Services Agreement | Portal | Yes | Yes | General coverage |
| ULOC Borrower Intake Authorization | Portal | Yes | Yes | General coverage |
| Non-Negotiable Commission Addendum | Portal | Yes | Yes | Not negotiable. The death benefit is a contractual beneficiary designation, and no fiduciary is appointed. |
| Negotiable Promissory Note | Portal | No | No | Every party gets an identical PDF of equal standing, so there is no unique version. Vault would cure this in normal operation. |
| Negotiable Instrument of Title | Vault | Yes | No | One registered holder and marked copies meet the test. Two sites that can each transfer the original do not. |
| Will, codicil and testamentary trust | Portal | No | No | Excluded by category. No system cures this. |
| Health care proxy with DNR consent | Portal | No | No | Section 307(1) names both. As one indivisible item it stays out, even if a separate law allowed an electronic proxy. |

Four documents are eligible as assigned and five are excluded.

### Operating limits

Marking downloads as copies does not save Vault in the outage mode, because each site could complete an equally valid transfer to a different holder. Vault must block transfers whenever its sites cannot confirm a single holder. Portal cannot carry any instrument where possession confers title.

### Treasury dry run

Normal processing releases the commission addenda for October 2021 and February 2022 ($27,060.00) and the title instrument for April 2022 ($36,800.00). It holds $46,716.00 for March and May 2022, because both months route to promissory notes on Portal. During the outage the April instrument is held too, for a total of $83,516.00. These are alternative runs on the same $110,576.00, so do not add them.

Keep this a dry run. Signing a note or title instrument for a disputed fee would acknowledge the debt, and a later holder of the note could take it free of most of our defenses (N.Y. U.C.C. § 3-305).

### Other law

The federal E-SIGN Act does not fill the gap for the note or the testamentary documents. It carves out wills, codicils, testamentary trusts and most of the UCC (15 U.S.C. § 7003), and its rule for electronic notes covers only loans secured by real property (15 U.S.C. § 7021). New York's Electronic Wills Act and its 2022 UCC amendments on electronic records, both enacted in December 2025, were not yet in effect on February 20, 2026.

## Controls

### Next steps

1. **Reserve.** Record Finance's proposal as disputed. Look for a signed MSA and any reports or payments to SoFi. Then match each SoFi customer to forwarding date, soft pull, proposal, status changes, rival referral, funding, receipt and interest. Accrue a loss only if it is probable and can be reasonably estimated (ASC 450-20).
2. **Lead tracking.** Make the referring channel and forwarding date required fields for portal, API and phone leads. Keep the time stamp on every soft pull authorization. In the sensitivity, that one date decided $18,660.00.
3. **Desk.** Put the three raises in the offers today. Then choose between capping migration-week hours and funding another $7,501 a year.
4. **Guarantee.** Return it to Procurement with the two cheaper versions and ask for a monthly cap.
5. **Electronic signing.** Open Portal for the MSA, borrower authorization and commission addendum. Open Vault for title instruments only while one registry is live. Keep notes off Portal, and use paper originals or Vault after testing. Keep the will, codicil, trust and health care proxy on paper. The existing MSA forms choose California law, so confirm the new form selects New York.
6. **Workbooks.** Repair both before either supports a payment.

The matter tracker shows REPAIR for both workbooks, DISPUTE for the reserve and ESCALATE for the guarantee. All nine exhibits are tagged responsive.

### Preservation

The duty to preserve attached today, when we reasonably anticipated the dispute (Fed. R. Civ. P. 37(e); Zubulake v. UBS Warburg LLC, 220 F.R.D. 212 (S.D.N.Y. 2003); VOOM HD Holdings LLC v. EchoStar Satellite L.L.C., 93 A.D.3d 33 (1st Dep't 2012)). If anyone saw this dispute coming earlier, tell us, because the duty could date from then. Hold notices for Finance and Partner Operations are drafted with a February 20, 2026 trigger date. Nothing has been sent. Once you approve them:

- Suspend auto-delete, record merges and status overwrites.
- Export full CRM status history and audit logs before the systems migration. A migration that keeps only current status would erase the facts that decide who is owed.
- Save native copies of both workbooks before anyone repairs them.
- Do not return or destroy SoFi's confidential material without Legal's approval. The forms let each side keep what the law requires, as long as it stays confidential.
- Consider adding IT, Treasury and Procurement as custodians.

### Time limits

No figure here reflects a limitations defense. If California's four-year period for written contracts applies (Cal. Code Civ. Proc. § 337(a), through N.Y. C.P.L.R. 202), a claim for the October 2021 fee would have expired around November 30, 2025. Claims for the February through May 2022 fees would expire between about March 30 and June 30, 2026. Do not sign a tolling agreement, acknowledge a debt or make a part payment until litigation counsel has reviewed this.

### Authorities

The record contains no statutes, rules or cases. The authorities in this memo come from our general legal knowledge as of February 20, 2026 and need a cite-check before anyone relies on them.

# Schedule

| Item | Amount | Status |
|---|---:|---|
| Finance's proposed reserve | $186,746.40 | Modeled. Disputed. |
| Settlement sensitivity | $110,576.00 | Modeled on assumed facts. Not a supported obligation. |
| 27% commission scenario | $252,107.64 | Modeled. Neither MSA form supports 27%. |
| MSA fees actually owed | Cannot be determined | No signed agreement and no customer match in the record. |
| Lead guarantee, eight months | $32,610.88 | Proposed. Owed only if signed. |
| Regular-plan raises, one year | $16,452.00 | Legally required to treat JC, RS and AM as exempt. |
| Migration-plan raises, one year | $23,953.00 | Legally required only for the planned hours on one fixed base. |
| Allowance after regular raises | $29,515.00 | Calculated. |
| Allowance after regular raises and guarantee | -$3,095.88 | Calculated shortfall. |
| Allowance after migration raises and guarantee | -$10,596.88 | Calculated shortfall. |