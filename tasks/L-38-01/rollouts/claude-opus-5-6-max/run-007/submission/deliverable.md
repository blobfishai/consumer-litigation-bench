# District credit-lead launch: pay test and Experian evidence

To: Bank regulatory and employment partner

Date: February 28, 2026

Privileged and confidential. Draft for partner review.

On the offers as made, only the leads hire meets the District's pay minimum for a non-compete. The contacts hire falls $2,764.00 a year short, and the applications hire falls $42,364.00 short. The record does not prove either statement management wants to make about Experian, so both should be held.

## Compensation

**Governing law.** All of the work will be in the District, so the District's non-compete statute governs (D.C. Code § 32-581.01 et seq.). An employer may not require, or even ask, a covered employee to agree not to work for someone else, and a clause that breaks that rule is void. The exception is for a "highly compensated employee": someone reasonably expected to earn at least the annual minimum from the employer in 12 consecutive months. Salary and commissions both count.

The minimum depends on occupational class and is indexed every January 1:

| Occupational class | 2026 annual minimum |
| --- | --- |
| General (everyone except medical specialists) | $162,164.00 |
| Medical specialists (licensed, residency-trained physicians working for medical providers) | $270,274.00 |

None of these hires is a medical specialist, so $162,164.00 applies to all three desks.

The exhibits contain no legal authority. I have stated the statute and the 2026 minimums published by the D.C. Department of Employment Services (DOES) from general knowledge, so both need a cite-check before payroll relies on them.

**Desk results.** Each offer fixes the monthly file count at Lender 1's volume in its first active month. That is April 2023, the only month with volume on the Lender 1 tab (`3d57c377_EX_02_workbook.xlsx`). First-year cash is the $100,000 salary plus the file count × $75 × 12. The attached desks.csv has the same figures for payroll.

| Desk | Files per month | First-year cash | Added annual cash needed | Qualifies as offered |
| --- | --- | --- | --- | --- |
| Leads | 128 | $215,200.00 | $0.00 | Yes |
| Contacts | 66 | $159,400.00 | $2,764.00 | No |
| Applications | 22 | $119,800.00 | $42,364.00 | No |

- **Leads.** Management may propose the restriction to this hire, subject to the conditions below.
- **Contacts.** This offer would have met the 2025 minimum of $158,363.00, but it misses the 2026 one. Leave the restriction out unless guaranteed cash is first raised by at least $2,764.00.
- **Applications.** The count is applications received (22), not applications sent (32). I recommend leaving the restriction out, because $42,364.00 a year is a high price for it.

**April may be incomplete.** The Lender 1 tab is marked "AS OF APRIL 25th". I used the counts as recorded. If management meant a full month, the contacts result could change: at 70 files a month that hire would qualify with no raise.

**What I am reserving.** This memo covers the pay test only and gives no final opinion on enforceability. Even for the leads hire, the clause must state the restricted work, the geographic limits and the duration, which cannot exceed 365 days after employment ends. The hire must receive it in writing, with the notice the statute prescribes, at least 14 days before starting work. We have not seen a proposed clause.

## Data provenance

**ECS and the earliest lead's score: not proven.** The earliest lead in the export (`EX_03_structured.csv`, row 88) is stamped March 27, 2024 at 4:04, with no time zone. It comes from campaign 1614 and carries the score band "680 - 719 (Great)". No column names a credit bureau, scoring model or inquiry number. The entry is a range and could simply be what the applicant picked on a web form.

The Test Agreement between Experian Consumer Services (ECS) and Meridian Capital Advisory (`EX_06_document.docx`) does not fill that gap:

- It took effect on August 4, 2022 and ran for six months, so it expired more than a year before this lead. The exhibits contain no extension.
- It offered anonymized profiles solely for evaluating ECS's services, and Meridian Capital Advisory promised not to link coded data to individuals.
- The signature blocks in our copy are blank.

The statement could also do harm. If the score did come from the ECS test, attaching it to a live lead would conflict with those terms. "Consumer report" is also a defined term under the Fair Credit Reporting Act. It covers information a consumer reporting agency communicates about a consumer, used or collected to help decide eligibility for credit or another listed purpose (15 U.S.C. § 1681a(d)). The export shows neither that source nor that use.

**Experian Business and the roster: not proven.** The Experian Business contributor form (`EX_01_document.docx`) is dated April 14, 2020. The roster's dated accounts (`EX_02_workbook.xlsx`) run from December 28, 2020 to November 18, 2022, so this roster did not exist when the form was prepared. The form names contacts, but its subscriber code, account count and first-file date are blank. I read a text version that does not show ticked boxes, so someone should check the original. Nothing in the exhibits is an upload log, receipt or load confirmation. At most, the form shows a plan to report.

**What the correspondence adds.** The June 15, 2024 email (`EX_03_correspondence.eml`) announces that a portal called Origin is replacing EWACS, the system for managing Experian user accounts. It says commercial reports are still pulled through BusinessIQ and consumer reports through Access. That tells us which access logs to request. It says nothing about this lead, its score or the roster. Sender and recipient share one company domain, so it also does not show that Experian sent it.

**Evidence we still need:**

| Statement | What would prove it |
| --- | --- |
| ECS supplied the score as a consumer report | The lead's original intake record and the vendor's definition of the "Credit Score" field; an Experian inquiry record matching the lead, with product, score model and subscriber account; a signed agreement in force in March 2024; the permissible purpose relied on |
| The roster was delivered to Experian Business | A signed data contribution agreement and subscriber code; the file actually sent; the transmission log; Experian's receipt or load report, matched to this roster |

The Experian papers name Meridian Capital Advisory, not the bank. We also need to know how the two are related and what right the bank has to use this data.

## Next steps

1. **HR:** put the restriction in the leads offer only, and remove it from the contacts and applications drafts. Those two can still carry ordinary confidentiality and data-return terms, which the statute does not treat as non-competes.
2. **Management:** decide whether a restriction on the contacts hire is worth at least $2,764.00 a year in added guaranteed cash. If so, revise the offer before proposing the clause.
3. **Payroll:** confirm the April counts and write them into the offers as guaranteed amounts. Retest if terms change, each January 1, and when the first-year guarantee ends.
4. **Our team:** check the 2026 minimums against the DOES notice, review the leads clause and prepare the statutory notice.
5. **Management:** hold both Experian statements. Until we have proof, say only that the export shows a score range of unconfirmed origin and that a contributor form was prepared in April 2020.
6. **Our team:** send separate evidence requests to the lead vendor, ECS and Experian Business, because an answer from one does not cover the others.

**Data controls for launch:**

- Keep the lead export, the roster and any ECS test data out of the new unit's systems until their source and the bank's right to use them are confirmed.
- Do not use the score bands to approve, decline or price credit.
- Do not send the roster to Experian Business now to make the statement true. Of its 240 entries, 30 have no open or funded date and all but one lack an industry code.
- Preserve untouched originals now, along with EWACS, Origin, report-access and file-transfer logs. EWACS logs are the most urgent because that system was being retired.
- Give each desk only the data for its stage, with individual logins, multi-factor authentication and logged downloads, under the bank's Gramm-Leach-Bliley information-security program.
- Strip names, tax IDs and contact details from working copies, and send files only through approved encrypted channels.
- Find any ECS test data still held, stop using it, and check whether ECS has asked for its destruction.
- Confirm the Origin email with a known Experian contact before anyone uses its links.
- Have new hires confirm in writing that they are bringing no lead lists or customer data from former employers.
