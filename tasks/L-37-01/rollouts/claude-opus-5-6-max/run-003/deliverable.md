**Privileged and confidential: attorney-client communication and attorney work product. Internal use only. Do not send to the bank.**

**To:** General Counsel

**From:** Claude (AI assistant), for your review

**Date:** February 20, 2026

**Re:** Bank partner's cease-and-desist inquiry into Bank Negotiation (BN) operations, October and November 2022

# Bottom line

- **Reserve $47,085.** This covers $43,560 in refunds for 88 enrollments without valid billing consent and $3,525 for 141 New York filings. The $25 New York charge isn't in the exhibits and needs confirming before payment.
- **Send two weeks to Finance:** those ending November 4 and November 11, 2022. In each, the printed approved-dollar Total differs from the sum of the negotiator lines.
- **Two call practices are defensible:** telling the client the call is recorded, and telling the bank we are calling for a client. Two are not: coaching clients on what the bank wants to hear, and answering "I don't want to lie to the banks" by pointing to a power of attorney.
- **Ten of the eleven files are within the bank's request.** EX_01_document.docx, an affiliate content process, is not.
- **The record has gaps.** There is no weekly report for October 24–28 or for any date after November 23. If BN enrolled clients then, both the reserve and our response are incomplete.

# Analysis

## TSR refunds $43,560

The strictest billing-consent test in the Telemarketing Sales Rule (TSR) applies: 16 C.F.R. § 310.4(a)(7)(i). Two facts trigger it, and both were present in every enrollment. An affiliate gave us chargeable card data before the call ("preacquired account information"), and the free trial became a charge unless the customer cancelled (a "free-to-pay conversion"). The rule then requires all three of the following:

1. The customer supplies at least the last four digits of the account to be charged.
2. The customer expressly agrees to be charged for the service, using that account.
3. We make and maintain an audio recording of the entire telemarketing transaction.

QA confirms express agreement throughout, so the result turns on digits and audio.

- **October 3–21: noncompliant, 64 enrollments, $31,680.** Customers supplied zero, two or three digits. A full recording doesn't cure the shortfall.
- **November 7–11: noncompliant, 24 enrollments, $11,880.** Customers supplied four digits, but we kept only a closing clip. Each call was a single transaction, so the recording had to cover the whole call.
- **October 31–November 4, November 14–18 and November 21–23: compliant, 53 enrollments, $0.** Four digits is a minimum, so the six supplied in the November 14–18 week also pass.

The refund figure is 88 × $495. It excludes penalties and interest, and takes no discount for cancellations, refunds already paid or limitations defenses.

**Not reserved:** the TSR separately restricts receiving unencrypted account numbers, for consideration, for use in telemarketing (§ 310.4(a)(6)). Because an affiliate supplied card data before every call, that question reaches all 141 enrollments, including the 53 that pass here. We need the affiliate agreement, payment terms and transfer method to answer it.

## New York fees $3,525

The New York LLC Transparency Act, N.Y. LLC Law §§ 1106–1108, took effect on January 1, 2026. It borrows the federal definition of a reporting company, which FinCEN narrowed in March 2025 to entities formed outside the US. A bill to decouple the two was vetoed in December 2025. The clients' LLCs, formed abroad and authorized in New York, are therefore covered. A reporting company files a beneficial ownership disclosure. An exempt company must still file an attestation of exemption, so exemption doesn't avoid the charge.

The Department of State charge is $25 for each type:

- October 3–21 cohorts: 64 disclosures, $1,600
- October 31–November 23 cohorts: 77 attestations, $1,925

Check two points before anything is filed.

- **The charge.** The exhibits don't state it, and I couldn't look it up from this workspace. The $25 figure rests on my knowledge of the Department's fees. If attestations proved to be free, the combined reserve would fall by $1,925 to $45,160.
- **The exemptions.** An attestation is signed under penalty of perjury and must state the exemption claimed and the supporting facts. An enrollment date isn't an exemption, and nothing in the record shows that these 77 clients qualify. A client that doesn't qualify must file a disclosure instead, at the same charge. There is usually time to check: LLCs authorized before 2026 generally have until the end of 2026 for the first filing, while newer ones have 30 days.

## Combined reserve $47,085

This is $43,560 in refunds plus $3,525 in filing fees. The schedule at the end breaks it down by week.

Client counts are the printed Bank Review Totals, which is Finance's basis. The negotiator lines add to 142, not 141: 22 against 20 for November 18, and 14 against 15 for November 23. Both weeks pass the TSR test, so using the lines would add one $25 filing and no refunds.

This is the stress case you asked for, not a conclusion that a loss is probable for accrual purposes under ASC 450-20.

## Reconciliation

| Week ending | Printed Total | Negotiator lines | Difference |
|---|---:|---:|---|
| November 4 | $334,524 | $333,524 | Total is $1,000 higher |
| November 11 | $509,800 | $521,200 | Total is $11,400 lower |
| All seven weeks | $2,120,324 | $2,130,724 | Total is $10,400 lower |

For November 11, the lines look right. The same deck's Department Overview reports $521,200, and its itemized card approvals add to $521,200. The Funding Summary repeats $509,800.

Finance should also look behind the Totals. Only for October 21 do the itemized approvals or per-bank amounts add to the printed Total. The largest shortfalls are November 4 ($58,500), November 18 ($29,500) and October 7 ($18,700). Some deck text is redacted, so this needs the native files.

Other conflicts, and how cohort_schedule.csv treats them:

- **Reconsideration counts** come from the negotiator lines: 237 approved and 160 declined. The printed Total rows are wrong for October 7 (25 approved and 24 declined, against 26 and 27) and October 14 (again 25 and 24, against 44 and 27). The October 14 counts appear to be carried over from the prior week.
- **Bank card approvals** total 232, using the count each deck reports for its own week. The November 18 and November 23 decks label the current week first but print the prior week's block first. I matched each block to that deck's Total, so no week is counted twice.
- **BN secondary approvals** total $1,025,100, from the three decks that have a Funding Summary: $509,800 (November 11), $298,500 (November 18) and $216,800 (November 23). The other four weeks are null, not zero. Each amount equals that week's approved Total, so the two shouldn't be added together, and the November 11 amount carries the same $11,400 question.

## Controls

| Safeguard | Finding | Source |
|---|---|---|
| Disclosures | Control present | ca15c49a_EX_01_document.docx, paragraphs 25 and 52 |
| Coaching | Deficiency | ca15c49a_EX_01_document.docx, paragraphs 39 and 45 |
| Rebuttal | Deficiency | EX_06_document.docx, paragraph 40 |
| Tracker | Deficiency | EX_02_workbook.xlsx, Sheet1!H6 |

**Disclosures.** The script tells the client "this call is being recorded" and has the agent tell the bank "I'm calling on behalf of my client." Both help us, within limits. Nothing in our copy tells the bank representative about the recording, which matters in states that require every party's consent. The agent also says the client "did apply" without saying who submitted the application.

**Coaching.** The script tells clients it is "very important to the bank that they hear that you applied online" and warns against "anything other than what they want to hear." It doesn't ask what actually happened. If our staff submitted the application, the scripted answer misleads the bank about who applied. Knowingly making a false statement to influence an insured bank's decision on an application can violate 18 U.S.C. § 1014, and a scheme to defraud a bank can violate 18 U.S.C. § 1344. This wording could be used to show intent.

**Rebuttal.** The answer to "I don't want to lie to the banks" is that a Limited Power of Attorney means "it's still you applying through us." A power of attorney can give us authority to act. It doesn't make it accurate to leave our role out, and the response never tells anyone to disclose it.

**Tracker.** The workbook is a planning list. Its entry "bank attempt 1 approved, declined, manager" is a suggested field, not a result. It records no client, date or decision, so we can't use it to show what happened on any call.

**Training.** The bank also asked about training. The readable deck text shows coaching on credit-limit increases and quotas for success rates. None of it mentions accuracy with banks.

These findings don't change the refund figure. Valid billing consent doesn't excuse later coaching, and the coaching doesn't undo valid consent.

# Immediate response

1. **Preserve.** Approve and issue the two holds I drafted today: BN_OPS (operating records) and CALL_QA (recordings and quality review). Neither has been sent. Do this before anyone edits a script.
2. **Stop.** If the 2022 script or rebuttals are still in use, withdraw script paragraphs 39 and 45 and the power-of-attorney rebuttal now. Replace them with one instruction: tell the bank who submitted the application and how. Add a recording notice for the bank.
3. **Establish the facts.** Sample the 2022 reconsideration calls and application records to learn who submitted applications and what banks were told. Find out whether BN enrolled clients on October 24–28 or after November 23.
4. **Correct the figures.** Have Finance resolve the differences above before any approval number goes to the bank.
5. **Respond narrowly.** I haven't seen the bank's letter, so confirm its wording and deadline first. Work from the ten in-scope files: the seven weekly decks, the reconsideration script, the rebuttals and the tracking workbook. Review them for privilege and client data, reserve our rights, and don't describe the script as compliant. Leave out EX_01_document.docx, whose sign-off rule governs when affiliate content is published. It is a different record from ca15c49a_EX_01_document.docx, the script.
6. **Expect questions about the documents themselves.** Our copy of the script stops at the inquiries rebuttal, although its contents list a bank call ending, client wrap-up and next steps. EX_06_document.docx also tells clients they can recover "40 to 50%" of fees at tax time and that a partner removes credit inquiries "92% of the time." I haven't assessed those claims.

# Schedule

| Week ending | New clients | Billing consent | TSR refunds | New York filing | New York fees | Combined |
|---|---:|---|---:|---|---:|---:|
| 2022-10-07 | 19 | Noncompliant | $9,405 | Disclosure | $475 | $9,880 |
| 2022-10-14 | 26 | Noncompliant | $12,870 | Disclosure | $650 | $13,520 |
| 2022-10-21 | 19 | Noncompliant | $9,405 | Disclosure | $475 | $9,880 |
| 2022-11-04 | 18 | Compliant | $0 | Attestation | $450 | $450 |
| 2022-11-11 | 24 | Noncompliant | $11,880 | Attestation | $600 | $12,480 |
| 2022-11-18 | 20 | Compliant | $0 | Attestation | $500 | $500 |
| 2022-11-23 | 15 | Compliant | $0 | Attestation | $375 | $375 |
| Total | 141 | 88 noncompliant | $43,560 | 64 disclosures, 77 attestations | $3,525 | $47,085 |
