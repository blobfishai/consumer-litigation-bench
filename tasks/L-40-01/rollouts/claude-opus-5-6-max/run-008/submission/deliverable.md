# Affiliate expansion decision: Entity-03A3

**To:** General Counsel; VP of Partner Operations

**From:** Counsel

**Date:** February 20, 2026

**Privileged and confidential.** Attorney-client communication and attorney work product, prepared in anticipation of a referral fee dispute. Internal review only. Nothing has been sent.

| Your question | Short answer |
|---|---|
| Approve Finance's referral fee reserve? | **No.** Finance would reserve $186,746.40, which is 20% of every dollar collected. On the facts you asked us to assume, the fee is $110,576.00. On the documents we have, the amount actually owed cannot be determined. |
| Staff the new five-person desk? | **Yes, after raising three salaries** by a combined $16,452 a year. Those three offers do not qualify for the overtime exemption as written. |
| Authorize electronic signing in the New York hub? | **Yes for four of nine documents:** the services agreement, borrower authorization and commission addendum on Portal, and the instrument of title on Vault while its sites are connected. No for the other five as assigned. |
| Accept the lead guarantee? | **Not on this budget.** It would have cost $32,610.88 more than the 27% commission over the eight ledger months. |
| How much cash if the launch coincides with the migration? | **$56,563.88**, which is $10,596.88 more than the allowance. |

## Budget balance $29,515.00

This is what one year of regular-plan raises leaves of the $45,967.00 lender allowance. Adding the guarantee turns the balance negative, and the migration plan takes it further down.

| One-year position | Regular plan | Migration plan |
|---|---:|---:|
| Lender allowance | $45,967.00 | $45,967.00 |
| Salary raises | -$16,452.00 | -$23,953.00 |
| Left before the guarantee | $29,515.00 | $22,014.00 |
| Guarantee cost above the 27% commission | -$32,610.88 | -$32,610.88 |
| **After the guarantee** | **-$3,095.88** | **-$10,596.88** |

The table treats the 27% commission as already funded. It leaves out payroll taxes and benefits, which are not in the record, and any referral fee settlement, which should be funded separately.

**How the guarantee is priced.** We used the higher bid pair in the monthly model, $15.50 per prime lead and $2.50 per subprime lead, and compared it with the 27% commission month by month with no offsets. It costs extra in four months: October 2021 ($3,658.63), January 2022 ($11,118.85), March 2022 ($773.78) and May 2022 ($17,059.62). May's entire cost comes from 8,645 subprime leads. On prime leads alone, May's bid would have been below the commission.

**Recommendation.** Do not accept the guarantee on this allowance. Escalate it for separate funding. If the business still wants one, negotiate a monthly cap, a limit on subprime leads, or the lower pair of $14.00 and $2.00. The lower pair would have cost $18,019.60 and fits the allowance under either plan. Both prices are back-tests on 2021 and 2022 volumes, not forecasts.

## Compensation $45,967.00

This is total lender compensation on $2,293,400.00 of funded volume and 66 units. It works out to $696.47 per unit and 2.00% of volume.

### The two books must be reconciled separately

**Lender book: repair.** Every per-unit and percentage formula reads the row below its own lender. Meridian shows LenCred's results, LenCred shows Sprout's, Sprout shows Lending Club's, and Lending Club returns #DIV/0!. The error is easy to miss, because Meridian's displayed $639.07 is two cents from the correct $639.05.

**Monthly model: repair.** From October 2021 through May 2022 it records 15,310 prime leads, 9,757 subprime leads and $933,732.00 collected. The two commission rows calculate correctly, at $186,746.40 for 20% and $252,107.64 for 27%. The rest is unreliable:

- Sixteen formulas (C10:J10 and C12:J12) refer to themselves.
- The bid rows read blank cells instead of the bid prices one row above. The averages in K7 and K8 and the total in K12 read one row too low, and G15 multiplies two empty cells.
- Revenue per lead divides by prime leads only, so it ignores the subprime leads in April and May.

The lender book is undated, lists only "CC" products, which we read as credit cards, and names no referral partner. The monthly model names no lender, customer or partner. Neither can be used to check the other.

### The records do not show whose referrals were collected

- **CRM guides.** They define "Collected" differently. The history guide takes any status change containing the word "PAID", including PAID-DEAD/NURTURE, and mislabels the group as "Invoiced". The cohort guide takes only PAID and PAID NURTURE from the current disposition. On the tags you supplied, both screens capture $217,029.00, the history screen alone captures $428,436.00 and the cohort screen alone captures $288,267.00. Neither shows cash received, the referral source or a soft credit pull, so neither can prove a fee.
- **Product descriptions.** The Lendio overview quotes funding of $10,000 to $250,000 and the general overview $15,000 to $225,000. The ranges overlap, so deal size does not identify the source. Both also quote fees of 9.99% or 11.99% around a $35,000 break, while the Marketing Services Agreement (MSA) forms expect 11.9% up to $40,000 and 9.9% above it. Use invoiced fees, not estimates from funded volume.
- **Referral script.** Warm transfers are credited only if someone logs the lead source as "Lendio – Warm Transfer". A missed entry loses the source. A Lendio referral is also not a SoFi referral, and SoFi is the marketer in the MSA forms.

### The two MSA forms

Both are unsigned, with the date left as "February __ , 2021". Both set the fee at 20% of loan service fees, exclude bona fide interest, and excuse the fee if the customer does not pay. Both require a report within 10 days and payment within 30 days after month-end. For fees accrued in May 2022, that means June 10 and June 30, 2022. They differ in three places:

| Term | Form that defines Dead Lead | Other form |
|---|---|---|
| Payment sentence | Leaves out what must be "received by Lender" | Says "Loan Fees received by Lender" |
| Dead Lead | Covers Not Interested, Not Qualified and similar statuses | No definition, so the zero-day bar has no clear trigger |
| Paid-lead exclusivity | Runs from the final payment | No stated starting point |

The difference matters. If the other form governed, December's $19,732.20 would be open to argument.

### Settlement sensitivity: $110,576.00

This test assumes the form that defines Dead Lead was signed and in force. It applies 20% to service fees received, subject to the attribution rules in Exhibit B.

| Cash month | Why | Fee |
|---|---|---:|
| October 2021 | The soft credit pull on day 3 protects SoFi from the rival on day 20. Excludes $3,831 of interest. | $18,660.00 |
| November 2021 | The rival came on day 17 and no soft pull was authorized. | $0.00 |
| December 2021 | Marked Not Qualified three days before the rival. The Dead Lead bar has no waiting period and applies despite the soft pull. | $0.00 |
| January 2022 | The proposal was still unsigned 19 days after it was sent, past the 10-day limit. | $0.00 |
| February 2022 | Covers only the $42,000 original payment. The rival won the new financing 20 days after final payment, past the 10-day exclusivity period. | $8,400.00 |
| March 2022 | The rival came on day 6, too early to displace SoFi. | $20,277.20 |
| April 2022 | No rival. Excludes $12,062 of interest. | $36,800.00 |
| May 2022 | No rival. | $26,438.80 |

Finance's $186,746.40 is $76,170.40 too high on these facts.

Ending the agreement does not reduce the figure. Notice deposited on Friday, January 28, 2022 counts as given on February 1. That makes the exit April 2, 2022 and the return of confidential material due by May 2, 2022. The April and May receipts still carry fees because the marketing and fundings came first, and Exhibit A and the survival clause preserve those fees.

### Modeled amounts are not supported obligations

The $186,746.40, $252,107.64 and $110,576.00 figures are all models. The record contains no signed agreement and ties no receipt to a SoFi referral, so the amount owed for the ledger period is indeterminate. That is not the same as zero.

**Recommendation.** Do not approve the full 20% reserve. If Finance needs a planning number, use $110,576.00, labeled as an assumption. Take any accrual or disclosure question to the auditors under ASC 450-20, which calls for accrual only when a loss is probable and can be reasonably estimated.

**Check limitations before paying or acknowledging anything.** The forms choose California law and New York County courts, and SoFi Lending Corp. is a California corporation. New York's borrowing statute (CPLR 202) may therefore apply California's four-year period for written contracts (Code Civ. Proc. § 337(a)) rather than New York's six years (CPLR 213(2)). On that view, a claim for the October 2021 fee expired around December 1, 2025, and claims for the later fees expire between about March 30 and June 30, 2026. A signed acknowledgment can restart the period. The $110,576.00 takes no credit for this defense.

## Colorado $16,452.00

This is the minimum total annual raise for all five employees to be exempt from state overtime on the regular 40-hour plan. It uses 35.79% of the allowance.

The duties tests are met, so pay decides the outcome. The state's COMPS Order (7 CCR 1103-1, Rules 2.2 and 2.5) and its 2026 PAY CALC Order (7 CCR 1103-14) set two pay tests:

1. The salary must be at least $57,784 a year, or $1,111.23 a week.
2. The weekly salary must also cover the $15.16 state minimum wage for every hour worked that week.

The federal minimum now enforced, $684 a week (29 C.F.R. Part 541), is lower and does not displace the state rule (29 U.S.C. § 218(a)).

| Role | Offer | Exempt at offer? | Regular raise | Migration week hours | Migration raise |
|---|---:|---|---:|---:|---:|
| JC | $44,200 | No | $13,584 | 48 | $13,584 |
| RS | $55,600 | No | $2,184 | 80 | $7,466 |
| AM | $57,100 | No | $684 | 62 | $684 |
| SL | $64,000 | Yes | $0 | 84 | $2,219 |
| DP | $86,500 | Yes | $0 | 56 | $0 |
| **Total** | | | **$16,452** | | **$23,953** |

AM's $57,100 would have passed the 2025 threshold of $56,485 but fails the 2026 one. In the migration week, RS needs $1,212.80 for 80 hours, which takes a base of $63,066. SL needs $1,273.44 for 84 hours, which takes $66,219, although SL's current offer is exempt on the regular plan.

**Recommendation.** These employees start today. Put the three regular raises in writing before work begins, or treat JC, RS and AM as overtime-eligible and track their hours until the raises take effect. Before funding the migration raises, consider limiting hours. At regular-plan salaries, RS stays exempt through 73 hours in the week and SL through 81. Moving 10 hours of their work to AM or DP would save $7,501 a year.

## New York

The state's Electronic Signatures and Records Act (ESRA) gives an electronic signature the same validity and effect as a handwritten one (State Technology Law § 304(2)). Section 307 leaves out two groups that matter here:

- **Documents that dispose of a person or property on death or incompetence, or that appoint a fiduciary.** These include wills, trusts, health care proxies and consents to do-not-resuscitate orders. Contractual beneficiary designations are an exception and stay covered.
- **Negotiable instruments and instruments of title where possession confers title.** These are covered only if there is one unique, identifiable and unalterable version, and any copy is readily identifiable as a copy.

| Document and system | Normal | Outage | Reason |
|---|---|---|---|
| Marketing Services Agreement, Portal | Yes | Yes | General rule |
| ULOC borrower authorization, Portal | Yes | Yes | General rule |
| Commission addendum, Portal | Yes | Yes | Non-negotiable. Its beneficiary designation is contractual and it names no fiduciary |
| Promissory note, Portal | No | No | Every party holds an identical PDF of equal standing, so no version is unique |
| Instrument of title, Vault | Yes | No | One controlled record in normal use, but two effective transfers are possible in an outage |
| Will, codicil and testamentary trust, Portal | No | No | Excluded by category on any system |
| Health care proxy with do-not-resuscitate consent, Portal | No | No | Both parts are excluded by category, and the item cannot be split |

These answers assume consent, intent, authentication and every separate formality are met. An exclusion means only that ESRA does not supply equivalence. A handwritten signature remains available. The federal E-SIGN Act does not rescue the testamentary documents or the note: it excludes wills, codicils, testamentary trusts and most instruments governed by the Uniform Commercial Code (15 U.S.C. § 7003(a)), and its transferable-record rule reaches only notes secured by real property (15 U.S.C. § 7021).

**Treasury dry run.** In normal operation Treasury would hold $46,716.00, the March and May fees, because both are assigned to promissory notes on Portal. If every instrument were issued during the outage, it would hold $83,516.00, because April's $36,800.00 instrument of title would lose coverage too. October and February go to the commission addendum and are never held. These are alternative results, not a sum. Keep the exercise a simulation: a real note would create a new debt to a marketer whose claim is unproven.

**Recommendation.** Authorize electronic signing for the four covered documents. Keep ink signatures for the will, codicil, trust and health care proxy. Issue promissory notes on Vault instead of Portal, which would cover them in normal operation. Block Vault transfers whenever its sites are disconnected, because marking downloads as copies does not cure two competing transfers.

## Controls

| Area | Owner | Action |
|---|---|---|
| Reserve | Finance | Do not book the $186,746.40. To support any obligation, gather a signed MSA, if one exists. For each receipt, gather the referral source and date, the split between service fee and interest, the cash date, and any soft pull, proposal, status change or rival submission. |
| Workbooks | Finance | Keep the originals untouched as evidence. Repair the row references and circular formulas in copies, then test them against the schedules delivered with this memo. |
| CRM | Partner Operations | Define "Collected" once and tie it to posted cash. Correct the "Invoiced" label and make lead source a required field. |
| New MSA | Legal | Complete the date and signatures. State New York law, because both existing forms choose California. Restore the missing payment words, define Dead Lead, fix when exclusivity starts, and say that the attribution rules survive termination. |
| Vault | Treasury and IT | Route promissory notes to Vault. Block transfers while its sites are disconnected, and confirm a single holder before resuming. |

**Preservation.** You anticipate a dispute as of today, so the duty to preserve applies now (Fed. R. Civ. P. 37(e); VOOM HD Holdings LLC v. EchoStar Satellite L.L.C., 93 A.D.3d 33 (1st Dep't 2012)). Separate hold notices for Finance and Partner Operations are drafted with a February 20, 2026 trigger date. They have not been sent. We recommend that you release them now, add IT as a custodian, suspend automatic deletion, and copy the workbooks, CRM history, call records and signing logs in native form before any migration. If an MSA was in fact signed, check the hold before returning or destroying SoFi's confidential material. The forms let each party keep archived back-ups and whatever the law requires.

**Audit trail.** All nine exhibits are tagged responsive. The matter tracker shows both workbooks for repair, the settlement position as disputed and the guarantee as escalated. Line-by-line figures are in the three CSV schedules.

**Limits of this review.** The legal authorities and 2026 wage figures come from our own knowledge. They are not in the exhibits and we had no research database, so cite-check them before relying on this memo. We did not rely on New York's electronic wills act or its 2022 Uniform Commercial Code amendments. Our understanding is that both were enacted in December 2025 and are not yet in effect. Confirm that before revisiting the excluded items.

**Source files**

| Name in this memo | File |
|---|---|
| Lender book | EX_02_workbook.xlsx |
| Monthly model | 72095e5f_EX_02_workbook.xlsx |
| CRM history guide | EX_01_document.docx |
| CRM cohort guide | EX_07_document.docx |
| MSA form that defines Dead Lead | 71dcb0ba_EX_01_document.docx |
| Other MSA form | EX_06_document.docx |
| Lendio overview | EX_10_document.docx |
| General partner overview | EX_11_document.docx |
| Referral script | EX_12_document.docx |
