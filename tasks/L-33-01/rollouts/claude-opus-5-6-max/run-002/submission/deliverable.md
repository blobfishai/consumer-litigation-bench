**To:** Closing Committee, Entity-03A3, LLC

**Date:** February 20, 2026

**Re:** Pre-closing review of California privacy exposure, the Illinois unemployment contribution and the internal discovery set

Privileged and confidential. For internal use only.

# Executive Summary

We recommend proceeding toward closing on the four conditions below. Nothing in the eight exhibits shows a California data breach or violation, but the exhibits are too incomplete to rule one out.

| Issue | Conclusion | Action |
|---|---|---|
| California coverage | AFF-04 (Entity-03A3) is the only affiliate covered by the California Consumer Privacy Act (CCPA) | Confirm AFF-03's final revenue, reported at USD 775,000 below the threshold |
| California reserve scenario | Private claims of USD 26,750 to USD 199,750, plus administrative fines of up to USD 58,582 | Size any escrow or indemnity to a ceiling of USD 258,332. This is a model, not an established liability |
| Actual California exposure | Indeterminate from the record | Obtain incident and complaint histories |
| Illinois contribution | Q4 2025 principal is USD 99.82 short | Pay at closing, with any interest assessed |
| Discovery set | Seven exhibits staged, one excluded, none privileged | Produce nothing yet, because no case is filed |
| Preservation | Duty arose on February 17, 2026 | Issue the two drafted holds now |

Conditions before signing:

1. **Review the demand letter.** It is not among the exhibits. If it doubles as a CCPA pre-suit notice, the 30-day cure period would end on March 19, 2026 (Civ. Code § 1798.150(b)).
2. **Obtain written incident and complaint histories** from all four affiliates.
3. **Close the record gaps** listed in the ESI section.
4. **Negotiate a specific indemnity** for the calling and lending-practice claims that the reserve figures leave out.

The legal thresholds and deadlines below come from public law, not the exhibits. No research database was available in the workspace, so cite-check them before any outside use.

# California — USD 58,582

The heading figure is the maximum administrative fine budget for AFF-04, the only covered business.

**Coverage.** A for-profit company that does business in California and determines how consumers' personal information is processed is covered if it meets any one of three tests (Civ. Code § 1798.140(d)(1)):

- its gross revenue for the preceding calendar year exceeded the threshold;
- it buys, sells or shares the personal information of 100,000 or more consumers or households a year; or
- it earns at least half its annual revenue from selling or sharing that information.

The statute's USD 25,000,000 revenue figure is adjusted for inflation. It has been USD 26,625,000 since January 1, 2025, and the next adjustment is due in January 2027 (§ 1798.199.95(d)).

| Affiliate | Gross revenue (USD) | Against threshold (USD) | Covered |
|---|---:|---:|---|
| AFF-01 | 19,400,000 | 7,225,000 below | No |
| AFF-02 | 24,150,000 | 2,475,000 below | No |
| AFF-03 | 25,850,000 | 775,000 below | No |
| AFF-04 | 31,200,000 | 4,575,000 above | Yes |

No affiliate meets the second or third test. Revenue is tested company by company, and the other three are not drawn in through AFF-04 because there is no common branding, joint venture or voluntary certification (§ 1798.140(d)(2) to (4)). AFF-03 needs care: it exceeds the unadjusted USD 25,000,000 figure, and an upward correction of more than USD 775,000 (about 3%) would bring it into coverage and double the reserves. The uncovered companies still owe reasonable security and breach notice (§§ 1798.81.5 and 1798.82).

**Reserve scenario.** The committee's model assumes one incident affecting 250 California adults, with every condition for recovery met, plus ten unintentional and four intentional violations.

| Item | Calculation | USD |
|---|---|---:|
| Private recovery, minimum | 250 × 107 | 26,750 |
| Private recovery, maximum | 250 × 799 | 199,750 |
| Administrative fines, maximum | (10 × 2,663) + (4 × 7,988) | 58,582 |

Statutory damages run per consumer per incident (§ 1798.150(a)(1)(A)). Administrative fines run per violation (§ 1798.155(a)). The rates are the adjusted amounts in force since January 1, 2025.

**What the record shows.** The exhibits contain no incident report, breach notice or sign of unauthorized access. No data file records where anyone lives, and the application call refers to a business address outside California. The number of affected California consumers, the number of violations and the actual exposure are therefore indeterminate. We report each as null, not zero, because an incomplete record does not prove that nothing happened.

The application call (EX_05) does show a handling risk. On a recorded and transcribed call, the applicant reads through fields that include date of birth, Social Security, home and cell phone, email and street address (page 2). The applicant also gives an answer used for later identity checks (page 4). The transcript shows no Social Security number, but the recording may hold more than the transcript does. None of this is evidence of a qualifying breach, so the tracker status is RISK_ONLY. Restrict access to these files now, but do not purge them, because the litigation hold applies.

**What the figures leave out.**

- **Larger losses.** Actual damages replace the statutory amount if they are higher. Defense costs and injunctive relief are also unpriced.
- **Defenses.** Data subject to the Gramm-Leach-Bliley Act is exempt from most of the CCPA, which could reduce fines on application data. The exemption does not bar private breach claims (§ 1798.145(e)).
- **Calling claims.** The demand concerns funding calls, so call-recording claims (Penal Code §§ 632, 632.7 and 637.2) and telemarketing claims (47 U.S.C. § 227) are possible. The funding call mentions quality and coaching use (EX_04, page 2). The application call, as transcribed, contains no recording notice.
- **Lending practices.** An advisor tells the applicant that stated income will not be confirmed (EX_05, page 20). This needs separate review.

**Incident response exercise (hypothetical).** This exercise is separate from the reserves, the findings above and the matter tracker. It assumes one intrusion into one AFF-04 archive.

| Population | People | Data copied | Resident notice required | CCPA statutory damages |
|---|---:|---|---|---|
| Approval file | 271 | Full name and driver's license number | Yes | Yes |
| Advisor activity, Qualified | 257 | Non-email username and password | Yes | No |
| Advisor activity, all other rows | 103 | Name and phone number | No | No |
| Dialer, outbound Prime Sofi campaigns | 42 | Email address and password | Yes | Yes |
| **Total people** | **673** | | **570** | **313** |

The two laws part ways on the 257 usernames. The breach notice law covers any username or email address with a working password (§ 1798.82(h)(2)). The CCPA damages provision covers name-plus-identifier data, such as a driver's license number, and email-plus-password pairs. It does not reach other usernames (§§ 1798.150(a)(1) and 1798.81.5(d)(1)(A)). The statutory damages ceiling is 313 × USD 799 = USD 250,087.

The calendar works as follows:

- **Residents: March 12, 2026.** Notice is due within 30 calendar days of discovery, which was February 10 (§ 1798.82(a), as amended by SB 446 effective January 1, 2026). The February 18 notices went out on day 8 and were timely.
- **Attorney General: March 5, 2026.** More than 500 residents must be notified, so a sample notice is due within 15 calendar days of notifying them (§ 1798.82(f)). This clock runs from the February 18 notices, not from discovery, which is why the filing falls due before the outside date for resident notice.

The notices to the 271 license holders should also have offered at least 12 months of free identity theft protection (§ 1798.82(d)(2)(G)).

# Illinois — USD 100,654

The heading figure is total 2025 taxable wages. Illinois taxes only the first USD 13,916 that an employer paid each employee in 2025 (820 ILCS 405/235). The 2025 cap controls because the wages were paid in 2025.

| Step | USD |
|---|---:|
| Full-year contribution (100,654.00 × 3.50%) | 3,522.89 |
| Less Q1 to Q3, settled correctly (81,022.00 × 3.50%) | 2,835.77 |
| Q4 contribution due (19,632.00 × 3.50%) | 687.12 |
| Less Q4 remittance | 587.30 |
| **Principal shortfall** | **99.82** |

Four of the eight employees stayed below the cap, so all their Q4 wages are taxable. A fifth reached it exactly at year-end. A sixth had only USD 516 of room left in Q4, and two had used theirs up before Q4.

The remittance equals 3.50% of USD 16,780, which is USD 2,852 less than Q4 taxable wages. The record does not explain the difference, so payroll should trace it and correct the Q4 report if wages were under-reported. The shortfall excludes interest and penalties. Interest may already be running, because Q4 contributions were due by early February. We used the stipulated 3.50% rate and have not seen the state's rate notice.

# ESI — 7 files

| File | Group | Data rows | Decision |
|---|---|---:|---|
| EX_02_document.docx | CONTRACTS | n/a | Produce |
| EX_03_document.docx | CONTRACTS | n/a | Produce |
| EX_04_record.pdf | TRANSCRIPTS | n/a | Produce |
| EX_05_record.pdf | TRANSCRIPTS | n/a | Produce |
| EX_01_structured.csv | APPROVALS | 360 | Produce |
| 38a2c4e2_EX_01_structured.csv | ACTIONS | 360 | Produce |
| d3e255e9_EX_01_structured.csv | CALLS | 360 | Produce |
| dfc0c7c0_EX_01_structured.csv | Excluded | 360 | Preserve only: 2019 and 2020 calls |

"Produce" means recommended for production once a request requires it. No case is filed, so nothing has been sent.

**Reconciliation.** Counts include repeated rows and omit headers.

- **Approvals:** 292 rows are marked Approved, totaling USD 3,096,531.00. That includes two exact repeats worth USD 14,000. It leaves out 28 rows marked Declined but approved on reconsideration, worth USD 194,400.
- **Advisor activity:** 360 rows, of which 213 show FA Team as TERMINATED.
- **Calendar 2024 dialer:** 360 rows, 20 distinct agents and 3 dummy calls. The excluded file holds 2 more dummy calls.

**Gaps.** The set answers the demand only in part.

- The 2024 dialer export covers one day, June 29, and every call ID is masked.
- All four CSVs hold exactly 360 rows, which suggests capped exports and not full histories.
- EX_05 is labeled call 1 of 2, and the second call is missing. EX_04 stops mid-conversation.
- Both addenda are unsigned. They carry the same June 1, 2022 fee date and prices but name different lead generators: "Referrer" in EX_02 and "Sofi" in EX_03. The signed versions and the underlying services agreement are missing.

**Privilege.** Nothing is withheld, so there is no privilege log entry. No lawyer is identified in any exhibit, no exhibit seeks or gives legal advice, and nothing indicates that the transcripts were prepared for litigation. If counsel commissioned them, revisit work product (Fed. R. Civ. P. 26(b)(3) and 26(b)(5)(A)). The personal and financial details in the transcripts call for redaction and a protective order, which are being handled separately.

**Preservation.** The duty to preserve arose on February 17, 2026, when the written demand made litigation reasonably foreseeable. Fed. R. Civ. P. 37(e) sets the consequences of losing electronic records after that. Two holds are drafted, both covering January 1, 2019 onward. LEAD_OPS covers customer records, approvals, advisor activity, lead delivery and contracts. CALL_ADMIN covers the dialer, recordings and transcripts, including the excluded 2019 and 2020 file. The drafts protect nothing until they are issued and automatic deletion is suspended.