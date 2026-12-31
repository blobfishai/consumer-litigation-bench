**Privileged and confidential: attorney-client communication and attorney work product**

**To:** Closing Committee, Entity-03A3, LLC

**As of:** February 20, 2026

**Re:** Pre-closing review of California privacy exposure, the Illinois unemployment contribution and the internal discovery set

# Executive Summary

We recommend that the committee proceed to closing, subject to five steps:

1. **Treat AFF-04 as the only affiliate covered by the California Consumer Privacy Act (CCPA).** The other three are below the current USD 26,625,000 revenue threshold and meet no other test.
2. **Carry the California reserve as a planning scenario, not a finding.** It is USD 26,750 to USD 199,750 for private recovery, plus up to USD 58,582 for administrative fines. The record does not show whether any incident or violation has occurred.
3. **Pay the Illinois principal shortfall of USD 99.82 at closing.** Interest and penalties are separate.
4. **Issue the litigation holds now.** The duty to preserve attached on February 17, 2026. Holds for LEAD_OPS and CALL_ADMIN are drafted in the matter but have not been issued.
5. **Keep the seven-file discovery set internal.** No file is privileged, but the set has gaps to close before anyone calls it complete.

The main unknown is the February 17 demand. It is not among the eight exhibits, and the reserve does not cover telemarketing or call-recording claims it may raise.

The buyer's incident response exercise appears under California. It is hypothetical and is excluded from every reserve, finding and matter update.

# California — USD 58,582

The heading figure is the maximum administrative fine budget for AFF-04.

**Authority.** The CCPA covers a for-profit company that does business in California, decides how consumers' personal information is used and meets any one of three tests (Civ. Code § 1798.140(d)(1)):

- gross revenue in the preceding calendar year above the adjusted threshold
- buying, selling or sharing the personal information of 100,000 or more consumers or households a year
- earning at least half of annual revenue from selling or sharing personal information

The California Privacy Protection Agency adjusts the dollar figures in January of each odd-numbered year (§ 1798.199.95(d)). The January 2025 figures therefore still apply: a USD 26,625,000 threshold, private damages of USD 107 to USD 799 per consumer per incident (§ 1798.150(a)(1)), and fines of up to USD 2,663 per violation or USD 7,988 per intentional violation (§ 1798.155(a)).

**Coverage.** Each company is tested on its own revenue.

| Affiliate | 2025 gross revenue (USD) | Against threshold (USD) | Covered |
|---|---:|---:|---|
| AFF-01 | 19,400,000 | 7,225,000 below | No |
| AFF-02 | 24,150,000 | 2,475,000 below | No |
| AFF-03 | 25,850,000 | 775,000 below | No |
| AFF-04 (Entity-03A3) | 31,200,000 | 4,575,000 above | Yes |

AFF-03 is the close call. It exceeds the statute's original USD 25,000,000 figure but not the adjusted one. No affiliate meets the volume or revenue-share test. None is covered through a related company, because there is no common branding, joint venture or voluntary certification (§ 1798.140(d)(2)–(4)). Adding common branding and data sharing with AFF-04 after closing could change that.

**The record against the reserve scenario.**

| Item | Supported by the record | Committee scenario for AFF-04 |
|---|---|---|
| Incidents | Undetermined | One, affecting 250 California adults |
| Violations | Undetermined | 10 unintentional and 4 intentional |
| Private recovery | Undetermined | 250 × USD 107 = USD 26,750 minimum; 250 × USD 799 = USD 199,750 maximum |
| Administrative fines | Undetermined | (10 × USD 2,663) + (4 × USD 7,988) = USD 58,582 maximum |

"Undetermined" does not mean zero. The exhibits do not say whether an incident or violation occurred, so management should produce its incident and complaint logs before closing.

**Data handling.** We assess the application call as RISK_ONLY: a handling risk without evidence of a qualifying breach. In EX_05 (page 2), an applicant reads through form fields with a representative, including date of birth, Social Security number, home and cell phone, and email address. The call was recorded and transcribed, and the transcript still contains personal details that redaction missed. Nothing shows the unauthorized access and exfiltration, theft or disclosure that a private claim requires (§ 1798.150(a)(1)). The applicant also gave an out-of-state business address, so the call may not involve a California consumer. The lead addenda call for name, phone, email, state and self-reported credit score. Those are personal information but do not by themselves trigger the breach statutes.

Three points on the calls bear on the demand but sit outside the reserve:

- **Recording consent.** EX_04 includes a quality-and-coaching statement (page 2). The EX_05 extract has no recording notice. California generally requires every party's consent to record (Penal Code §§ 632, 632.7).
- **Application accuracy.** In EX_05 the representative told the applicant that income would not be confirmed and to enter any figure (page 20).
- **Sales statements.** EX_04 includes approval, fee and tax statements that should be checked against actual practice (pages 11 and 17).

**Incident response exercise (hypothetical).** On the assumed facts:

| Population | People | Data copied | Resident notice | CCPA private claim |
|---|---:|---|---|---|
| Approval file | 271 | Full name and driver's license number | Required | Yes |
| Advisor activity, Qualified | 257 | Non-email username and password | Required | No |
| Advisor activity, all other rows | 103 | Name and phone number | Not required | No |
| Outbound Prime Sofi dialer campaigns | 42 | Email address and password | Required | Yes |
| **Total** | **673** | | **570 required** | **313 people** |

The 271 are distinct Salesforce IDs with an Approved application dated June 1, 2022 or later. The advisor counts are rows, split by Qualified Lead Status. The 42 are distinct phone numbers (the ANI field) across all six outbound Prime Sofi campaigns, so a number that appears in several campaigns counts once.

The breach notice law covers a name with a driver's license number, and a username or email address with a working password (Civ. Code § 1798.82(h)). The private claim is narrower. It covers the license records and the email-and-password records, but not a non-email username (§§ 1798.150(a)(1), 1798.81.5(d)(1)(A)). The maximum is 313 × USD 799 = USD 250,087.

When more than 500 residents must be notified, a sample notice must also be filed with the Attorney General (§ 1798.82(f)). The 257 username records carry no CCPA claim, but they are what takes the count past 500.

| Date (2026) | Event |
|---|---|
| February 9 | Intrusion and copying |
| February 10 | Discovery; the 30-day resident notice period starts |
| February 18 | All resident notices sent; the 15-day Attorney General period starts |
| March 5 | Last day to file the sample notice with the Attorney General |
| March 12 | Last day for resident notices, met 22 days early |

Both periods run in calendar days and took effect January 1, 2026 (SB 446, amending § 1798.82). The resident period runs from discovery. The Attorney General period runs from the date residents were notified, so mailing on February 18 put that deadline ahead of the resident one. Because AFF-04 was the source of the breach, the 271 license-number notices must also offer at least 12 months of free identity theft services (§ 1798.82(d)(2)(G)).

**Limits of the California figures.**

- **Revenue.** Finance's figures are untested. If AFF-03's revenue were restated above USD 26,625,000, AFF-03 would be covered and the scenario would double. Coverage is retested each January 1, and the next dollar adjustment is due in January 2027.
- **Amounts.** The private range assumes no greater actual damages, and a court would set the award within it (§ 1798.150(a)(2)). The fine figure is a ceiling. If both lines reached their maximum, the total would be USD 258,332 before defense costs.
- **Exemptions.** Data governed by the Gramm-Leach-Bliley Act or the Fair Credit Reporting Act is largely exempt from the CCPA, but not from the private breach claim (§ 1798.145(d)–(e)). If AFF-04's application data qualifies, the fine budget may be too high.
- **Cure period.** If the demand also serves as a 30-day notice under § 1798.150(b), that period ends March 19, 2026. Counsel should check the letter now.
- **Exercise.** The counts depend on the stated assumptions. A Salesforce ID, activity row or phone number stands in for a person and is not a verified head count.

# Illinois — USD 100,654

The heading figure is total 2025 taxable wages. Illinois taxes only the first USD 13,916 paid to each employee in 2025 (820 ILCS 405/235).

| Employees | Count | Gross wages (USD) | Taxable wages (USD) | Q4 taxable (USD) |
|---|---:|---:|---:|---:|
| At or below the base all year | 5 | 58,906 | 58,906 | 19,116 |
| Passed the base during Q4 | 1 | 18,400 | 13,916 | 516 |
| Passed the base before Q4 | 2 | 121,000 | 27,832 | 0 |
| **Total** | **8** | **198,306** | **100,654** | **19,632** |

At the stipulated 3.50% rate, the full-year contribution is USD 3,522.89. The Q4 share is USD 19,632 × 3.50% = USD 687.12. Finance remitted USD 587.30, so **USD 99.82 of principal is still due**. The remittance covers only USD 16,780 of taxable wages, leaving USD 2,852 uncovered. The record does not show why.

The result relies on Payroll's wage figures, the stipulated rate and the statement that the first three quarters were settled correctly. The Q4 due date has passed, so interest is likely accruing on top of the principal (820 ILCS 405/1401). Employee-level figures are in il_suta_schedule.csv.

# ESI — 7 files

No case has been filed, so no production is due (Fed. R. Civ. P. 26(d)(1)), and nothing has been sent outside the matter. Seven of the eight files are tagged responsive and producible. The demand's date limit applies only to dialer exports, so the older approval and advisor records stay in.

| File | Category | Data rows | Decision and key counts |
|---|---|---:|---|
| EX_02_document.docx | CONTRACTS | n/a | Produce |
| EX_03_document.docx | CONTRACTS | n/a | Produce |
| EX_04_record.pdf | TRANSCRIPTS | n/a | Produce |
| EX_05_record.pdf | TRANSCRIPTS | n/a | Produce |
| EX_01_structured.csv | APPROVALS | 360 | Produce; 292 Approved rows totaling USD 3,096,531 |
| 38a2c4e2_EX_01_structured.csv | ACTIONS | 360 | Produce; 213 rows with FA Team of TERMINATED |
| d3e255e9_EX_01_structured.csv | CALLS | 360 | Produce; 20 distinct agents, 3 dummy-call rows |
| dfc0c7c0_EX_01_structured.csv | EXCLUDED | 360 | Do not produce; every row is dated July 9, 2019 or November 4, 2020; 2 dummy-call rows |

**Gaps to close.**

- **Dialer.** The 2024 export covers one day, June 29, 2024, but the demand covers the whole year. Call IDs are masked and the dialed-number field is blank on every row, which makes calls hard to match to recordings.
- **Row counts.** All four CSV files have exactly 360 rows. That suggests capped or sampled exports, not the full histories demanded.
- **Advisor names.** The advisor field is blank on 289 of the 360 activity rows, so the file alone does not identify who handled the leads.
- **Transcripts.** EX_04 stops mid-sentence. EX_05 is labeled call 1 of 2, and the second call is not in the set.
- **Contract versions.** EX_02 says the "Referrer" will generate and deliver the leads, and EX_03 says Sofi will (paragraph 6 of each). Both state a June 1, 2022 effective date for the Marketing Fee (paragraph 5), and both signature blocks are blank. We need the signed version and the underlying Marketing Services Agreement.
- **Repeats.** Two Approved rows exactly repeat other rows, together USD 14,000. We counted them as instructed. Without them, the Approved total is 290 rows and USD 3,082,531.

**Privilege.** We recommend no withholding and made no privilege log entries. None of the eight files shows a lawyer's involvement, legal advice or work prepared for litigation, and all predate the demand (Fed. R. Evid. 501; Fed. R. Civ. P. 26(b)(3), (b)(5)(A)). If counsel commissioned the transcripts, tell us before they are produced. Personal details are a confidentiality issue, handled through redaction and a protective order rather than withholding.

**Preservation.** The duty to preserve attaches once litigation is reasonably foreseeable (*In re Napster, Inc. Copyright Litig.*, 462 F. Supp. 2d 1060, 1067 (N.D. Cal. 2006)). The written threat of a federal suit met that test on February 17, 2026. Rule 37(e) allows sanctions when electronic records are lost after that point because reasonable steps were not taken to keep them. Both holds run from January 1, 2019 forward and are deliberately wider than the production set. They reach call recordings, the 2019 and 2020 dialer file we are not producing, and departed advisors' accounts, which matter because 213 of the 360 advisor rows are marked TERMINATED. Automatic deletion should be suspended today.

**Sharing.** Do not forward this memo to the buyer, because that could waive privilege. If the buyer needs the exercise, give it a standalone version that counsel has cleared.