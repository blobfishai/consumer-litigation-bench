**To:** Bank regulatory and employment partner

**Date:** February 28, 2026

**Re:** District credit-lead launch: non-compete pay test and Experian statements

*Privileged and confidential*

**Bottom line.** Under the offers as made, only the leads hire meets the District's pay requirement for a non-compete. The contacts hire needs $2,764 more in annual cash, and the applications hire needs $42,364 more. The record does not prove either Experian statement, so management should not make them. I reserve a final opinion on enforceability.

# Compensation

**Governing law.** All work will be in the District, so its Ban on Non-Compete Agreements Amendment Act of 2020, as amended in 2022, governs (D.C. Code § 32-581.01 et seq.). An employer may ask for a non-compete only from a "highly compensated employee." For a new hire, that means someone reasonably expected to earn at least the statutory minimum from the employer over 12 consecutive months, counting salary and commissions. Below the minimum, the employer may not even request a non-compete, and any such term is void.

**2026 District schedule for payroll**

| Occupational class | Minimum annual compensation |
| --- | --- |
| General (everyone except medical specialists) | $162,164 |
| Medical specialists | $270,274 |

None of these roles is medical, so the general minimum of $162,164 applies to all three.

**Desk decisions.** Guaranteed first-year cash is $100,000 plus $75 × monthly files × 12. The monthly count is Lender 1's volume for April 2023, the only month with activity on its tab. For applications I used "App Received" (22), not "Application Sent" (32).

| Desk | Monthly files | First-year cash | Added annual cash needed | Meets pay test as offered |
| --- | --- | --- | --- | --- |
| Leads | 128 | $215,200 | $0 | Yes |
| Contacts | 66 | $159,400 | $2,764 | No |
| Applications | 22 | $119,800 | $42,364 | No |

- **Contacts is a near miss.** It would have cleared the 2025 minimum of $158,363, so an outdated table would give payroll the wrong answer.
- **The April count may be partial.** Lender 1's tab is marked "AS OF APRIL 25th." Seventy files a month clears the minimum, so a final April contacts count of 70 or more would change that result.
- **The two gaps call for different choices.** A $2,764 guaranteed raise is a modest price for a non-compete on the contacts desk. For applications, $42,364 is hard to justify, and a confidentiality covenant, which the Act still allows, may be enough.

Pay is only the first condition. The provision must also be in writing and state the restricted work, the geographic limits and a duration of no more than 365 days after separation for these roles. The hire must receive it, with the statutory notice, at least 14 days before starting work. I have not seen the proposed restriction.

# Data provenance

**"ECS supplied the earliest lead's score as a consumer report": not proven.** The earliest exported lead is recorded at March 27, 2024, 4:04, under campaign 1614, with the score band "680 - 719 (Great)." The export has no field for the score's source, the scoring model or a credit inquiry. The row's other entries are form-style choices such as "inventory" and "ASAP," so the band may simply be the applicant's own answer.

The only Experian Consumer Services (ECS) document is a test agreement effective August 4, 2022. It points away from management's statement:

- Its six-month term ended about February 4, 2023, more than a year before this lead, and the record shows no renewal.
- It provides anonymized profiles, to be used only to evaluate ECS's services.
- The signature blocks are blank in our copy.

"Consumer report" is also a defined term under the Fair Credit Reporting Act (15 U.S.C. § 1681a(d)). Using it would assert that a consumer reporting agency furnished the score, and it would raise permissible-purpose and adverse-action questions that the record does not answer.

**"The roster was delivered to Experian Business": not proven.** The Experian Business contributor form is dated April 14, 2020. The roster is labeled 2021-2022, but its valid open/funded dates run from December 28, 2020 to November 18, 2022. All are later than the form, so the form cannot show that this roster was sent. At most it shows that someone began a contributor set-up; the subscriber code, account count and first-file date are blank. The record has no transmission log, receipt or load confirmation, and the workbook names no recipient.

**What the correspondence adds.** It is a generic notice that Experian's Origin system is replacing EWACS for user administration, under a June 15, 2024 header. It mentions no lead, score, roster or file transfer, so it supports neither statement. It does say that consumer and commercial reports are pulled through separate applications (Access and BusinessIQ), which tells us which logs to request. Both header addresses use a Meridian domain, not an Experian one, so confirm where the notice came from before anyone uses its login link.

**Whose records these are.** The form and the test agreement name the company doing business as Meridian Capital Advisory, not the bank. Nothing in the record explains how the bank obtained these files or whether it may use them.

# Next steps

**Before offers go out**

- Include a non-compete only in the leads offer, and only after we have reviewed its terms, notice and 14-day timing. HR should send us the draft.
- Leave it out of the contacts and applications offers unless guaranteed annual cash is first raised by at least $2,764 and $42,364, respectively.
- Ask the client for Lender 1's final April 2023 counts, then write the agreed number of files into each offer.
- Have payroll check both minimums against the Department of Employment Services (DOES) posting. The amounts and statutory points above are not in the exhibits, and I had no outside research access, so they need a cite-check.
- Retest pay each January 1, when the minimums adjust; when the first-year file guarantee ends; and before enforcing any restriction.

**Before anyone makes either Experian statement**

- Hold both statements. Supportable wording for now: "The export shows a 680-719 score band for the earliest lead; its source is unverified" and "A contributor form and a reporting roster are on file; delivery is unconfirmed."
- For ECS, obtain the signed agreement and any later contract, the campaign 1614 vendor contract and lead form, a request-and-response log matching this lead, the scoring model, the permissible-purpose basis and ECS's written confirmation.
- For Experian Business, obtain the signed data contribution agreement and subscriber code, a transmission log showing file name, time and record count, the receipt or load report, and its written confirmation.

**Before the unit goes live**

- Preserve the original files with their metadata and hash values, and work only from copies.
- Give each desk only the fields it needs, and log access and exports. Mask tax IDs and contact details, and keep the roster out of the lead unit's systems.
- Keep the score bands out of credit decisions and marketing until their source and permitted use are confirmed.
- Isolate any ECS test data. Do not use it for live leads or try to re-identify anyone, and ask ECS whether it must be destroyed.
- Send nothing to Experian Business until the bank's authority and the contribution agreement are confirmed and the roster is corrected; 30 of its 240 entries show "N/A" for the open/funded date. Then use an encrypted, logged channel and keep the receipt.
