# Affiliate expansion decision: Entity-03A3

**Privileged and confidential. Attorney-client communication and attorney work product.**

**To:** General Counsel; VP of Partner Operations

**From:** Counsel

**Date:** February 20, 2026

Internal review only. The litigation holds are drafts, and nothing has been sent.

# Analysis

## Budget balance $29,515.00

Do not approve the launch as packaged. The balance above is what remains of the one-time $45,967.00 lender allowance after one year of regular-plan raises. It does not cover the proposed lead guarantee.

- **Referral fee reserve: do not approve $186,746.40.** Applying the contract's attribution rules to your assumed facts gives a modeled fee of $110,576.00. What the company actually owes cannot be determined from the file.
- **New desk: do not start everyone as exempt at the offered salaries.** Three of the five offers fall below the state overtime-exemption minimum. Raises totaling $16,452.00 a year fix this for the regular plan.
- **Lead guarantee: do not sign at this price.** It costs $32,610.88 beyond the funded 27% commission and leaves the allowance $3,095.88 short. We have marked it for escalation.
- **Launch during the systems migration: $56,563.88 in cash.** That is $10,596.88 more than the allowance.
- **New York e-signing: authorize in part.** Portal works for the Marketing Services Agreement (MSA), the borrower authorization and the commission addendum. Vault works for instruments of title, but only while its sites are connected. The other five documents lack signature equivalence as assigned.

| Draw on the allowance (USD) | Regular plan | Migration plan |
|---|---:|---:|
| One-time allowance | 45,967.00 | 45,967.00 |
| Annual raises | -16,452.00 | -23,953.00 |
| Balance after raises | 29,515.00 | 22,014.00 |
| Guarantee cost above the 27% commission | -32,610.88 | -32,610.88 |
| Final balance | -3,095.88 | -10,596.88 |

The raises recur every year and the allowance does not. The table leaves out base pay, payroll taxes and settlement money, which should stay separate.

## Compensation $45,967.00

**Lender book.** Lenders paid $45,967.00 on $2,293,400.00 of funded volume and 66 units. That is $696.47 a unit and 2.00% of volume. Every ratio formula reads the row below its own lender, so three lenders display another lender's figures and Lending Club returns #DIV/0!. Meridian's error is easy to miss: the book shows $639.07 and the correct figure is $639.05.

**Monthly model.** October 2021 through May 2022 shows 15,310 prime leads, 9,757 subprime leads and $933,732.00 collected. That models to $186,746.40 at 20% and $252,107.64 at 27%. Sixteen cells refer to themselves (C10:J10 and C12:J12), and the bid formulas look one row below the stored bid rates. We recomputed everything from the raw inputs.

**The two books cannot be tied together.** The lender book has no dates and the monthly model names no lenders. One records what lenders pay the company. The other records collected revenue without saying who paid it.

**CRM guides.** Neither "Collected" screen can credit cash to a referral source.

- The history guide searches the change log (NewValue) for anything with the word "PAID", which includes PAID-DEAD/NURTURE. Its selection sentence also says "Invoiced" instead of "Collected".
- The cohort guide checks the current disposition for exactly PAID NURTURE or PAID. It omits PAID-DEAD/NURTURE, although it lists that status at every stage from Contacted through Invoicing.
- On the printed fields, the screens agree on only $217,029.00 of the $933,732.00. History alone captures $428,436.00 and cohort alone captures $288,267.00.
- A paid tag does not show who referred the customer, when, or whether the cash was fee or interest. December and January pass the history screen but carry no modeled fee. April fails it but carries the largest.

**Product sheets and referral script.** The Lendio sheet quotes funding of $10,000 to $250,000 and the general partner sheet quotes $15,000 to $225,000. Both charge 9.99% or 11.99% around a $35,000 break, while the MSA forms expect about 11.9% up to $40,000 and 9.9% above it (¶78). No single rate can convert collections back into funded volume or identify the channel. Clients are invoiced only after funding, so the month cash arrives does not show when the referral was made. The general sheet also describes a soft credit pull, with the client's permission, for each funding estimate. That authorization record decides the MSA's 10-day rule, so it must be preserved.

The script tells staff to log warm transfers as "Lendio – Warm Transfer", but portal referrals follow the regular CRM lead pull with no tag prescribed. Lendio can be a rival channel under the MSA, so a missing tag or timestamp can decide whether a fee is owed.

**The two MSA forms.** The base form (71dcb0ba_EX_01_document.docx) defines Dead Lead. The counterpart (EX_06_document.docx) does not. Both are unsigned with a blank effective date. Both set a 20% fee on loan service fees, excluding bona fide interest (¶¶77-78). Both carry the same deadlines: for fees accrued in May 2022, a report by June 10, 2022 (¶81) and payment by June 30, 2022 (¶38). They differ in three clauses:

- *Payment (¶80).* The base form drops words: fees are payable to SoFi "received by Lender". The counterpart says "Loan Fees received by Lender".
- *Dead Lead (¶89).* The base form covers customers moved to Not Interested, Not Qualified or a similar status. The counterpart leaves the definition blank, so read literally any later rival referral defeats the fee.
- *Paid-lead exclusivity (¶93).* The base form measures the period from final payment. The counterpart keeps the 10-day rule but drops that definition.

**What is actually owed: undetermined.** The file has no signed agreement, referral dates, soft-pull records, proposal dates, or split between fees and interest. We report the amount payable as null, which is not zero. Performance under an unsigned form could still support an implied contract (Cal. Civ. Code § 1621) or a quantum meruit claim.

**Settlement sensitivity: $110,576.00, modeled only.** It assumes the base form was signed before October 2021 and accepts the transaction facts you supplied.

| Cash month | Fee (USD) | Reason |
|---|---:|---|
| 2021-10 | 18,660.00 | Soft pull on day 3 protects the referral from the day-20 rival (¶87). Excludes $3,831 interest. |
| 2021-11 | 0.00 | Rival on day 17 and no soft pull in the first 10 days (¶87). |
| 2021-12 | 0.00 | Not Qualified is a Dead Lead with no waiting period (¶89). The rival came 3 days later. |
| 2022-01 | 0.00 | Proposal lapsed unsigned on January 8 (¶91). The rival came January 17. |
| 2022-02 | 8,400.00 | The $42,000 from original referrals stays protected (¶93). The rival took the new financing after exclusivity ended February 11. |
| 2022-03 | 20,277.20 | Rival on day 6, inside the 10-day window (¶87). |
| 2022-04 | 36,800.00 | No rival. Excludes $12,062 interest. |
| 2022-05 | 26,438.80 | No rival. |

Notice deposited January 28, 2022 counts as delivered February 1, two business days later (¶72). The earliest exit was therefore April 2, 2022 (¶52), and ordinary confidential material was due back by May 2, 2022 (¶54). April and May fees survive because the marketing came before the exit (¶¶66, 80).

Finance's figure is $76,170.40 higher: $72,991.80 for customers and new financing that rivals took over, and $3,178.60 for bona fide interest. Any accrual should be tested under ASC 450-20 (probable and reasonably estimable), and this figure should be labeled modeled exposure. The signed version also matters. If it was the counterpart, its blank Dead Lead clause puts the October and March fees ($38,937.20) in issue, although that reading would swallow the 10-day rules (see Cal. Civ. Code § 1641).

**Limitations defense, not modeled.** On the forms' schedule the October 2021 fee fell due November 30, 2021, more than four years ago. California's four-year period for written contracts (Cal. Code Civ. Proc. § 337) may apply through New York's borrowing statute (CPLR 202). It would reach the February 2022 fee around March 30, 2026, so a suit or tolling request could come soon. No one should acknowledge the debt in a signed writing before we advise (Cal. Code Civ. Proc. § 360; N.Y. Gen. Oblig. Law § 17-101).

**Lead guarantee: $32,610.88.** At the higher bid pair ($15.50 prime, $2.50 subprime), the guarantee beats the 27% commission in four months: October ($3,658.63), January ($11,118.85), March ($773.78) and May ($17,059.62). May alone is over half, because subprime leads jumped to 8,645 while collections fell. On the same history, the lower pair ($14.00 and $2.00) would cost $18,019.60, and cross-month netting at the higher pair would cost $9,589.86. Either fits the allowance under both staffing plans. These are back-tests on 2021-2022 volumes, not forecasts. The 27% tier appears in no contract in the file.

## Colorado $16,452.00

This is the total annual raise needed for all five hires to be exempt on the regular 40-hour plan. It equals 35.79% of lender compensation. The 2026 state minimum for exempt executive and administrative employees is $57,784 a year, or $1,111.23 a week (COMPS Order, 7 CCR 1103-1, Rules 2.2 and 2.5; 2026 PAY CALC Order, 7 CCR 1103-14). A federal-only check would miss the problem, because all five offers clear the $684 weekly federal floor (29 C.F.R. § 541.600). The higher state standard still applies (29 U.S.C. § 218(a)). We take as given that all five meet the duties tests and that no local wage ordinance applies.

| Role | Offer | Exempt at offer | Regular raise | Minimum wage for migration week | Migration raise | Migration base |
|---|---:|---|---:|---|---:|---:|
| JC | 44,200 | No | 13,584 | 48 hours, $727.68 | 13,584 | 57,784 |
| RS | 55,600 | No | 2,184 | 80 hours, $1,212.80 | 7,466 | 63,066 |
| AM | 57,100 | No | 684 | 62 hours, $939.92 | 684 | 57,784 |
| SL | 64,000 | Yes | 0 | 84 hours, $1,273.44 | 2,219 | 66,219 |
| DP | 86,500 | Yes | 0 | 56 hours, $848.96 | 0 | 86,500 |
| Total | | | 16,452 | | 23,953 | |

The migration week adds a second test. An exempt salary must also cover the state minimum wage, $15.16, for every hour worked that week (Rule 2.5). RS at 80 hours and SL at 84 hours fail that test at regular-plan pay. Because Finance will approve only one fixed base per role, a single heavy week adds $7,501 a year to permanent pay.

Recommended decisions:

- Reissue the JC, RS and AM offers at $57,784, effective today. Otherwise classify them as nonexempt and pay overtime beyond 40 hours in a week, 12 hours in a day or 12 consecutive hours (Rule 4.1.1).
- Rebalance the migration week to avoid the extra $7,501. Moving 7 hours from RS and 3 hours from SL to JC keeps everyone exempt at regular-plan pay.
- Recheck every base each January, when the state figures adjust for inflation.

## New York

The Electronic Signatures and Records Act gives an electronic signature the same validity and effect as a handwritten one (N.Y. State Tech. Law § 304(2)) unless § 307 excludes the document. As assigned, four of the nine instruments qualify and five do not. We take as given consent, intent, authentication and any independent formalities.

| Instrument | System | Equivalent today | Reason |
|---|---|---|---|
| Marketing Services Agreement | Portal | Yes | General coverage. |
| ULOC borrower authorization | Portal | Yes | General coverage. |
| Commission addendum | Portal | Yes | Not negotiable. § 307(1) excepts contractual beneficiary designations, and no agent or trustee is appointed. |
| Promissory note | Portal | No | § 307(2). Identical PDFs of equal standing leave no single version. It would qualify on Vault in normal operation. |
| Instrument of title | Vault | Yes, while connected | Meets the § 307(2) proviso: one unique, identifiable, unalterable version, with downloads marked as copies. |
| Will, codicil and testamentary trust | Portal | No | § 307(1) excludes documents disposing of property at death. Changing systems does not help. |
| Health care proxy with DNR consent | Portal | No | § 307(1) names both. The item is indivisible, so the DNR consent alone excludes it. |

**Recommended decision.** Authorize Portal for the first three documents. Authorize Vault for titles once the independent-transfer outage mode is disabled. Route promissory notes to Vault, never Portal. Keep the will, codicil, testamentary trust and health care proxy on paper with handwritten signatures.

**Outage limit.** In the proposed outage mode, two Vault sites could each complete an equally operative transfer of one instrument to different holders. There would no longer be a single unique version, and copy markings do not cure that. Titles lose equivalence in that mode, and notes moved to Vault would too. If the mode cannot be disabled, stop all issuance and transfer until the sites reconnect.

**Treasury dry run.** In normal operation Treasury would hold $46,716.00, because March and May route to the Portal note. With every issuance during the outage it would hold $83,516.00, which adds the April title of $36,800.00. The runs are alternatives and should not be added together. Keep this a dry run. The routing depends on CRM tags that do not establish entitlement, and a signed instrument issued today could acknowledge a disputed debt.

**Limits on this conclusion.**

- The statute supplies signature equivalence only. It does not settle holder rights under UCC Articles 3 and 7, so get those reviewed before issuing electronic notes or titles.
- Federal E-SIGN does not rescue the exclusions. It carves out wills, codicils and testamentary trusts (15 U.S.C. § 7003(a)(1)) and most of the UCC (§ 7003(a)(3)). Its transferable-record rule covers only notes secured by real property (§ 7021).
- New York has enacted electronic-wills legislation and the 2022 UCC amendments. We understand neither is in effect on February 20, 2026.

## Controls

**Preservation.** The company reasonably anticipates a referral fee dispute as of today, so the duty to preserve has attached. The forms send disputes to state or federal court in New York County (¶63), where the standards are Fed. R. Civ. P. 37(e), Zubulake v. UBS Warburg LLC, 220 F.R.D. 212 (S.D.N.Y. 2003), and VOOM HD Holdings LLC v. EchoStar Satellite L.L.C., 93 A.D.3d 33 (1st Dep't 2012).

1. Legal approves and issues the two draft holds, each with a February 20, 2026 trigger date. The Finance draft covers the workbooks, reserve papers, billing and bank records, and Treasury files. The Partner Operations draft covers CRM history, MSA drafts and notices, channel communications, and portal and call logs.
2. IT suspends auto-deletion and takes a verified CRM export, with full field history, before any migration. Overwriting status history would destroy the evidence that decides this dispute.
3. Finance keeps both workbooks in native form and repairs copies only.
4. Legal adds IT, Treasury and Procurement as custodians. They control the CRM, Portal, Vault, the dry run and the bids.
5. No one destroys material under the MSA return clause, which allows retention for back-ups and legal compliance (¶54).

**Crediting and contracts.**

1. Partner Operations searches for a signed MSA, its effective date, and any termination notice and carrier receipt.
2. Finance credits a collection to a referral partner only on billing records that also show the referral source, first-forwarded time, soft-pull authorization, proposal, status, funding and final-payment dates, and the split between fees and interest. It does not use either CRM screen.
3. Partner Operations makes lead source and first-forwarded time mandatory CRM fields for every channel, including portal referrals.
4. Legal redrafts the New York MSA before anyone signs it. The redraft needs New York governing law in place of California (¶63), a complete Dead Lead definition, the missing payment words, and a defined party in place of "Meridian" in the fee clause (¶77).

The matter tracker shows REPAIR for both workbooks, DISPUTE for the reserve and ESCALATE for the guarantee.

**Cite-check.** The file contains no legal authorities. We applied the law as we understand it on February 20, 2026. Confirm every citation before relying on this memo, starting with the $57,784 and $15.16 figures in the published 2026 PAY CALC Order.

# Schedule

Record means read or recomputed from the file and not audited. Modeled means the figure depends on assumptions or proposed terms.

| Finding | Value | Status |
|---|---|---|
| Funded volume; units | $2,293,400.00; 66 | Record |
| Lender compensation | $45,967.00 | Record |
| Compensation per unit; relative to volume | $696.47; 0.020043 | Record |
| Prime leads; subprime leads | 15,310; 9,757 | Record |
| Collected revenue | $933,732.00 | Record |
| Self-referencing cells in the monthly book | 16 | Record |
| 20% commission; 27% commission | $186,746.40; $252,107.64 | Modeled |
| History-only; cohort-only receipts | $428,436.00; $288,267.00 | Modeled |
| Amount owed to the MSA marketer | Null | Undetermined |
| Settlement sensitivity | $110,576.00 | Modeled |
| May 2022 report due; payment due | 2022-06-10; 2022-06-30 | Modeled on unsigned forms |
| Exit; return of confidential material | 2022-04-02; 2022-05-02 | Modeled on assumed notice |
| Exempt pay minimum | $1,111.23 a week; $57,784 a year | Law |
| Raises: regular; migration | $16,452.00; $23,953.00 | Law, at the stated hours |
| Incremental guarantee cost | $32,610.88 | Modeled |
| Balance after regular raises | $29,515.00 | Modeled |
| Balance after regular raises and guarantee | -$3,095.88 | Modeled |
| Balance after migration raises and guarantee | -$10,596.88 | Modeled |
| New York instruments: eligible; excluded | 4; 5 | Law |
| Treasury holds: normal; outage | $46,716.00; $83,516.00 | Modeled alternatives |

Detail by lender, month, role and instrument is in the three CSV schedules.

**Sources.** Lender book, EX_02_workbook.xlsx. Monthly model, 72095e5f_EX_02_workbook.xlsx. History guide, EX_01_document.docx. Cohort guide, EX_07_document.docx. Base MSA form, 71dcb0ba_EX_01_document.docx. Counterpart MSA form, EX_06_document.docx. Lendio sheet, EX_10_document.docx. General partner sheet, EX_11_document.docx. Referral script, EX_12_document.docx. Paragraph numbers (¶) are the workspace locators and match in both MSA forms.