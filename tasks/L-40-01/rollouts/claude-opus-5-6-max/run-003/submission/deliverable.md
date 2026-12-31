# Affiliate expansion decision: Entity-03A3

**To:** General Counsel and VP of Partner Operations

**From:** Counsel (draft for attorney review)

**Date:** February 20, 2026

**Privileged and confidential.** Attorney-client communication prepared in anticipation of litigation.

## Short answers

1. **Referral fee reserve: do not approve it as proposed.** Finance's $186,746.40 is 20% of everything collected. The record has no signed agreement and no customer-level attribution, so the amount actually owed cannot be determined. On the settlement facts you asked us to assume, the fee would be $110,576.00, which is $76,170.40 less.
2. **Five-person desk: approve only with raises.** Three of the five salaries are below the state minimum for overtime exemption. Fixing that costs $16,452.00 a year. Until it is fixed, those three employees must be treated as overtime-eligible.
3. **New York signing: approve in part.** Portal works for the services agreement, the borrower authorization and the commission addendum. Vault works for the instrument of title while its sites are connected. Promissory notes must move to Vault. Wills, codicils, testamentary trusts and health care proxies stay on paper.
4. **Lead guarantee: escalate.** It would have added $32,610.88 over the ledger period, October 2021 through May 2022. With the regular raises, that is $3,095.88 more than the allowance.
5. **Launch during a systems migration: $56,563.88 in cash.** That pays for the larger raises and the guarantee. It is $10,596.88 more than the allowance.

## Budget balance $29,515.00

This is what remains of the one-time $45,967.00 allowance after one year of regular-plan raises and nothing else.

| Plan | Annual raises | Guarantee | Allowance remaining |
|---|---:|---:|---:|
| Regular raises only | $16,452.00 | $0.00 | $29,515.00 |
| Regular raises and guarantee | $16,452.00 | $32,610.88 | -$3,095.88 |
| Migration raises and guarantee | $23,953.00 | $32,610.88 | -$10,596.88 |

We assume base salaries, payroll taxes, the 27% commission and any referral fee settlement are funded separately. The raises recur every year. The allowance does not.

**How the guarantee was priced.** The higher paired bid is $15.50 per prime lead and $2.50 per subprime lead. It beats the 27% commission in four months: October 2021 ($3,658.63), January 2022 ($11,118.85), March 2022 ($773.78) and May 2022 ($17,059.62). The other four months cost nothing extra. May is more than half the total because 8,645 subprime leads arrived that month while collections fell from April. The partner is paid for volume whether or not a lead funds, so the exposure has no ceiling.

**Ways to close the gap.** On the same leads, the lower paired bid ($14.00 and $2.00) would cost $18,019.60. The allowance would then cover either plan, leaving $11,495.40 after the regular raises or $3,994.40 after the migration raises. Any guarantee should also cap paid subprime leads each month.

## Compensation $45,967.00

This is total lender compensation on 66 units and $2,293,400.00 of funded volume, or $696.47 per unit and 2.00% of volume.

**Both workbooks share a defect: formulas that read one row too low.** The typed inputs hold together, but no source ledger in the record verifies them. Corrected figures by lender and month are in partner_reconciliation_schedule.csv.

- *Lender book* (EX_02_workbook.xlsx). The first three lenders show the next lender's results, and Lending Club returns a division error. Meridian's printed $639.07 per unit looks right by coincidence (the correct figure is $639.05), but its printed 2.16% of volume should be 1.57%.
- *Monthly model* (72095e5f_EX_02_workbook.xlsx). It totals 15,310 prime leads, 9,757 subprime leads and $933,732.00 collected. The 20% and 27% scenarios compute correctly at $186,746.40 and $252,107.64. The bid section fails: 16 formulas in the dated columns refer to themselves, the bid rows multiply by blank cells, and the typed bid pairs the higher prime quote with the lower subprime quote. We priced the guarantee outside the workbook.

The two books should not be netted or tied to each other. One has no dates, the other has no lenders, and lender pay at 2.00% of volume is a different revenue stream from the 9.99% to 11.99% client fee in the product overviews.

**Crediting collections to a partner.** No operating document in the record can do this alone.

- *CRM guides.* The history guide (EX_01_document.docx) reads status changes and captures anything containing the word "PAID". Its Collected step also mislabels the client group as "Invoiced". The cohort guide (EX_07_document.docx) reads the current disposition and accepts only PAID and PAID NURTURE, so it misses PAID-DEAD/NURTURE. On the statuses you supplied, the two screens agree for two of eight months. History alone captures $428,436.00 and cohort alone $288,267.00, together 76.8% of receipts. Either tag shows a payment status. Neither shows who referred the customer or how much of the receipt was interest.
- *Product overviews.* The Lendio overview (EX_10_document.docx) gives a funding range of $10,000 to $250,000, and the general overview (EX_11_document.docx) gives $15,000 to $225,000. Neither fee schedule matches the agreement forms, which expect about 11.9% up to $40,000 and 9.9% above it. Service fees must come from invoices, not from funding size.
- *Referral script.* The script (EX_12_document.docx) has staff log warm transfers under the lead source "Lendio – Warm Transfer", while portal submissions follow the regular CRM process. Lead source and agent notes are the only channel markers in the record. Nothing outside the agreement forms mentions SoFi, the marketer named in them.

**The two Marketing Services Agreement forms.** Both are unsigned, and both leave the day in February 2021 blank. Both set the fee at 20% of loan service fees, exclude bona fide interest and excuse payment when the customer does not pay. Both require a report within 10 days after month-end and payment within 30. For fees assumed to accrue in May 2022, those dates are June 10 and June 30, 2022. The forms differ in three places:

| Term | Form defining Dead Lead (71dcb0ba_EX_01_document.docx) | Other form (EX_06_document.docx) |
|---|---|---|
| Payment sentence | "due and payable to SoFi received by Lender" (words missing after "SoFi") | "due and payable to SoFi Loan Fees received by Lender" |
| Dead Lead | Any Not Interested, Not Qualified or similar status | No definition, so the zero-day clock has no trigger |
| Paid-lead exclusivity | 10 days from final payment | 10 days, with no starting event |

**Modeled amounts and supported obligations.**

| Amount | Status |
|---|---|
| $933,732.00 collected; $45,967.00 from lenders | Recorded business figures, not debts to a partner |
| $186,746.40 and $252,107.64 | Modeled: flat percentages of all collections |
| $110,576.00 | Modeled: assumed contract terms and transaction facts |
| $32,610.88 | Modeled: a bid no one has accepted, priced on past leads |
| $16,452.00 or $23,953.00 in raises | Legally required if all five roles are to be exempt under the plan chosen |
| Amount owed for the ledger period | Indeterminate, so reported as null |

Null does not mean zero. A contract can be shown by conduct (Cal. Civ. Code § 1621), and signed pages may still turn up. A loss is accrued only when it is probable and reasonably estimable (ASC 450-20). This record does not support accruing the full scenario, and Finance should confirm the treatment with the auditors.

**Settlement sensitivity.** The $110,576.00 assumes the form defining Dead Lead was signed and in force before October 2021. It uses the verified transaction facts you supplied, not the CRM tags.

| Month | Modeled fee | Reason |
|---|---:|---|
| October 2021 | $18,660.00 | Soft pull on day 3 protects the referral. Interest of $3,831 is excluded. |
| November 2021 | $0.00 | Rival arrived on day 17 with no soft pull authorized. |
| December 2021 | $0.00 | Dead Lead from December 3, rival December 6. That rule has no grace period and controls despite the soft pull. |
| January 2022 | $0.00 | The unsigned proposal lapsed January 8, before the January 17 rival. |
| February 2022 | $8,400.00 | 20% of the $42,000 paid on original referrals. Exclusivity ended February 11, so the new financing belongs to the rival. |
| March 2022 | $20,277.20 | Rival arrived on day 6, inside the 10-day window. |
| April 2022 | $36,800.00 | Funded March 22, before exit. Interest of $12,062 is excluded. |
| May 2022 | $26,438.80 | Funded March 28, before exit, with no rival. |

Rival referrals account for $72,991.80 of the gap to Finance's figure, and excluded interest for $3,178.60.

Termination does not cut off April or May. The notice deposited on January 28, 2022 counts as given on February 1, so the exit date is April 2, 2022. Ordinary confidential material is due back by May 2, 2022. Archival copies and records the law requires may be kept. Fees for marketing services performed before exit stay payable.

The December and February results rest on wording found only in this form. If the other form was the one signed, another $35,311.80 is open to argument.

**Limitations.** The forms choose California law and New York County courts. California's four-year period for written contracts (Code Civ. Proc. § 337(a)), which New York courts can apply to an out-of-state claimant under CPLR 202, may already bar the October 2021 amount. The next modeled fee reaches four years on March 30, 2026, which gives a claimant reason to act soon. Our figures do not reflect this defense.

## Colorado $16,452.00

This is the total annual increase needed for all five roles to be exempt on the regular plan. It equals 35.79% of the allowance. Duties and all other conditions are assumed met.

Colorado exempts executive and administrative employees only if the salary passes two tests (COMPS Order, 7 CCR 1103-1, Rules 2.2 and 2.5):

- It meets the annual minimum, which is $57,784 for 2026, or $1,111.23 a week (PAY CALC Order, 7 CCR 1103-14).
- It covers the state minimum wage, $15.16, for every hour worked in the week.

The federal minimum of $684 a week (29 C.F.R. § 541.600) is lower, so the state rule governs.

| Role | Proposed salary | Exempt as proposed | Regular raise | Migration week hours | Migration raise |
|---|---:|---|---:|---:|---:|
| JC, affiliate coordinator | $44,200 | No | $13,584 | 48 | $13,584 |
| RS, reporting specialist | $55,600 | No | $2,184 | 80 | $7,466 |
| AM, account manager | $57,100 | No | $684 | 62 | $684 |
| SL, operations lead | $64,000 | Yes | $0 | 84 | $2,219 |
| DP, director | $86,500 | Yes | $0 | 56 | $0 |
| Total | | | $16,452 | | $23,953 |

In the migration week the hourly test overtakes the annual minimum for two roles. RS needs a base of $63,066 to cover 80 hours, and SL needs $66,219 to cover 84. Because Finance wants one fixed base all year, that single week adds $7,501.00 to annual pay. We recommend capping RS at 73 hours and SL at 81 that week instead. That moves 10 hours to other roles and needs no raise beyond the regular plan.

**Exceptions.** Any role left below the minimum is nonexempt. It earns overtime after 40 hours in a week, 12 in a day or 12 consecutive hours, and it must receive meal and rest periods (Rules 4 and 5). We assumed no local wage ordinance applies. If the desk sits in Denver, which has its own higher minimum wage, the hourly test must be rerun.

## New York

The Electronic Signatures and Records Act gives an electronic signature the same validity as one made by hand (State Technology Law § 304(2)). Section 307 withholds that rule from two categories:

- *Death, incapacity and fiduciary documents* (§ 307(1)). These dispose of a person or property on death or incompetence, or appoint a fiduciary. The statute names wills, trusts, consents to do-not-resuscitate orders and health care proxies. Contractual beneficiary designations are excepted and stay covered.
- *Negotiable instruments and instruments of title where possession confers title* (§ 307(2)). These are covered only if the system keeps one unique, identifiable and unalterable version, and any copy is recognizable as a copy.

| Item | System | Normal | Outage | Why |
|---|---|---|---|---|
| Services agreement; borrower authorization | Portal | Eligible | Eligible | General rule |
| Commission addendum | Portal | Eligible | Eligible | The death beneficiary is a contractual designation, and no agent or trustee is appointed |
| Promissory note | Portal | Excluded | Excluded | Every party holds an equal PDF. It would qualify on Vault. |
| Instrument of title | Vault | Eligible | Excluded | Two disconnected sites could each transfer it, so no single version controls |
| Will; codicil; testamentary trust; health care proxy with DNR consent | Portal | Excluded | Excluded | Excluded by category. Changing systems does not help. |

Four of the nine items qualify in normal operation and five do not. In an outage only three qualify.

**Operational limits.** Marking downloads as copies does not cure the outage problem, because the risk is two competing transfers. Vault must suspend transfers whenever its sites cannot confirm a single holder. Portal must be blocked from issuing notes or title instruments. Keep agent or trustee appointments out of the commission addendum, since they could bring it within the first exclusion.

**Other law does not fill the gap.** The federal E-SIGN Act excludes wills, codicils, testamentary trusts and most instruments under the Uniform Commercial Code (15 U.S.C. § 7003(a)), and a health care proxy is not a commercial transaction (§ 7006(13)). New York's electronic wills legislation is not yet in effect.

**Treasury dry run.** On the modeled fees, Treasury would hold $46,716.00 in normal processing, because the March and May pools are assigned to promissory notes on Portal. If every issuance happened during an outage, it would hold $83,516.00, because April's instrument of title would also fail. This must stay a simulation. A signed note or addendum would acknowledge a debt the record does not establish and could restart a limitations period (Cal. Code Civ. Proc. § 360; N.Y. Gen. Oblig. Law § 17-101).

## Controls

**Preservation.** We reasonably anticipate a referral fee dispute as of today, so the duty to preserve attaches on February 20, 2026 (Fed. R. Civ. P. 37(e); *VOOM HD Holdings LLC v. EchoStar Satellite L.L.C.*, 93 A.D.3d 33 (1st Dep't 2012)). Separate holds for Finance and Partner Operations are drafted. Nothing has been sent. On your approval:

1. Issue both holds and suspend auto-delete in accounting, Treasury, CRM, telephony, email and chat.
2. Export CRM change history and current dispositions with timestamps. Secure both original workbooks in native form, and repair formulas only on copies.
3. Collect any signed agreement, termination notice and courier receipt.
4. For each customer, collect the forwarding date and channel, soft pull authorization, proposal and signature dates, funding date, and an invoice separating interest from service fees.

**Recommended decisions.**

- *Finance:* withdraw the $186,746.40 reserve request. If a planning scenario is needed, use $110,576.00 and label it assumed. Make no payment, written acknowledgment or settlement offer without counsel.
- *Partner Operations:* adopt the three raises before the first payroll, or run those roles as nonexempt from today. Cap hours in any migration week.
- *Procurement:* return with the lower paired bid or a monthly cap. Do not sign the guarantee on current funding.
- *New York hub:* route promissory notes to Vault, prohibit the outage mode and keep the four excluded personal documents on paper.
- *Legal:* in the new New York agreement, repair the payment sentence, define "Meridian" and "Company" (the current fee clause uses both undefined) and give each attribution clock a starting event.
- *CRM owners:* after preservation copies are made, correct the history guide's label, adopt one definition of Collected, require a lead source on every referral and change the portal passwords carried in the Lendio overview (redacted in our copy).

All nine exhibits are tagged responsive. The matter tracker marks both workbooks for repair, the reserve as disputed and the bid for escalation.

**Verification.** The statutes, regulations, case and accounting standard cited here are not among the nine exhibits. Confirm the 2026 state salary and wage figures against the published orders before payroll is set, and cite-check the rest before relying on this memo.