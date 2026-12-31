**Privileged and confidential. Prepared for legal advice and in anticipation of litigation.**

**To:** Closing Committee, Entity-03A3, LLC

**As of:** February 20, 2026

**Subject:** Pre-closing review of California privacy exposure, Illinois unemployment contributions and the internal discovery set

# Executive Summary

On the subjects reviewed here, we recommend going ahead with closing, subject to these steps:

1. **Limit the California reserve to AFF-04 (Entity-03A3).** It is the only affiliate currently covered by the California Consumer Privacy Act (CCPA). The committee's scenario produces USD 26,750 to USD 199,750 for private claims and up to USD 58,582 for administrative fines. Covering both at the maximum takes USD 258,332.
2. **Treat actual California exposure as undetermined, not zero.** The exhibits show a data handling risk but no evidence of a qualifying breach, and they do not let us count affected consumers or violations. Do not tell the buyer that no breach or violation has occurred unless someone has separately confirmed it.
3. **Pay Illinois USD 99.82.** This is the principal shortfall on fourth-quarter 2025 unemployment contributions.
4. **Issue the two litigation holds now.** Both are drafted in the workspace with a preservation date of February 17, 2026, the day the written demand arrived. Also check that the deal disclosures list the demand as threatened litigation. We have not seen the purchase agreement.
5. **Use seven of the eight exhibits as the production set.** They are tagged in the workspace, and none is withheld for privilege. The set is not complete yet, and the ESI section lists the gaps.

Figures by affiliate and by employee are in ca_affiliate_schedule.csv and il_suta_schedule.csv.

# California — USD 58,582

The amount in the heading is the ceiling for administrative fines in the committee's reserve scenario.

**Coverage.** The CCPA covers a for-profit company that does business in California, decides how consumers' personal information is used and meets any one of three tests (Civ. Code § 1798.140(d)(1)):

- gross revenue above a set threshold in the preceding calendar year
- personal information of 100,000 or more consumers or households bought, sold or shared each year
- at least half of annual revenue from selling or sharing personal information

The revenue threshold is now USD 26,625,000. The California Privacy Protection Agency adjusted it for inflation effective January 1, 2025 (Civ. Code § 1798.199.95(d)), and the next adjustment is due in January 2027. The USD 25,000,000 figure printed in the statute is out of date, and using it would wrongly bring in AFF-03.

| Affiliate | Prior-year revenue (USD) | Above USD 26,625,000? | Covered? |
|---|---:|---|---|
| AFF-01 | 19,400,000 | No | No |
| AFF-02 | 24,150,000 | No | No |
| AFF-03 | 25,850,000 | No | No |
| AFF-04 | 31,200,000 | Yes | Yes |

No other route applies. The group's combined volume is a few thousand consumers or households a year, and no affiliate earns revenue from selling or sharing personal information. With no common branding, joint venture or voluntary certification, AFF-04's coverage does not extend to the others (§ 1798.140(d)(2)–(4)). Retest AFF-03 each January, because it is only USD 775,000 below the line. The revenue figures come from Finance, and we have not audited them.

**What the record supports.** None of the eight exhibits shows that anyone accessed, stole or disclosed personal information without authorization. They cannot rule it out either, because they include no security logs, incident reports or reliable residency data. The number of affected consumers, the number of violations and the dollar exposure are therefore all undetermined.

The exhibits do show risky handling of sensitive data:

- In the application call (EX_05), an applicant goes through an online form whose fields include date of birth, Social Security number, home and cell phone, email address and mother's maiden name. The company receives the form during the call.
- Company staff had filled in at least one field in advance, and the applicant was using a relative's computer.
- The advisor told the applicant to enter any income figure they wanted because it would not be confirmed. That raises a concern about the accuracy of credit applications that goes beyond privacy and needs separate follow-up.
- The funding call (EX_04) opens with a statement that calls are for quality and coaching purposes. The pages we have of EX_05 show no similar notice.
- The lead purchase addenda (EX_02 and EX_03) require each lead to carry a name, phone number, email address, state and self-reported credit score.

These facts support a tracker status of RISK_ONLY for the application call, meaning a handling risk without evidence of a qualifying breach. The places mentioned in that call are also outside California.

**Reserve scenario.** The committee asked us to assume, for each covered business, one incident affecting 250 California adults and fourteen violations involving adults. Only AFF-04 is covered, so there is one set of figures.

| Item | Calculation | USD |
|---|---|---:|
| Private claims, minimum | 250 × 107 | 26,750 |
| Private claims, maximum | 250 × 799 | 199,750 |
| Fines, ten unintentional violations | 10 × 2,663 | 26,630 |
| Fines, four intentional violations | 4 × 7,988 | 31,952 |
| **Fines, maximum** | | **58,582** |

Private claims arise only from qualifying data breaches (Civ. Code § 1798.150(a), (c)). Administrative fines can follow any CCPA violation (§ 1798.155(a)). The rates are the 2025 inflation-adjusted amounts, which still apply in 2026.

These figures have limits:

- They are arithmetic on assumed facts, not a forecast or a finding.
- A consumer who proves actual damages above the statutory range can recover the higher amount. The scenario assumes none does.
- Data governed by federal financial privacy or credit reporting law is exempt from most of the CCPA (§ 1798.145(d)–(e)). That could lower the fines but would not block a private breach claim.
- The demand is about lead handling and funding calls. Claims of that kind are often brought under telephone consent and call recording laws (47 U.S.C. § 227; Cal. Penal Code §§ 632.7 and 637.2), which carry their own damages. We have not modeled those. The demand letter is not among the exhibits, so we cannot say which laws it relies on.

**Buyer's incident exercise (hypothetical).** Separately, the buyer asked us to assume that an intruder copied one AFF-04 archive on February 9, 2026 and that AFF-04 discovered it the next day. None of the figures below is in the reserves, the actual findings or the matter tracker.

| Population | People | Data copied | Resident notice required? | CCPA statutory damages? |
|---|---:|---|---|---|
| Approval file | 271 | Full name and driver's license number | Yes | Yes |
| Activity file, Qualified rows | 257 | Non-email username and password | Yes | No |
| Activity file, all other rows | 103 | Name and phone number | No | No |
| Dialer file, outbound Prime Sofi campaigns | 42 | Email address and password | Yes | Yes |
| **Total** | **673** | | **570** | **313** |

The two laws protect different data. California's breach notification law covers a name with a driver's license number, and any username or email address with a working password (Civ. Code § 1798.82(h)). A name and phone number alone do not qualify. The CCPA private claim is narrower. It covers the driver's license records and the email logins, but not a username that is not an email address, because Civ. Code § 1798.150(a)(1) incorporates only § 1798.81.5(d)(1)(A) and adds email addresses with passwords. The statutory damages ceiling is 313 × USD 799, or USD 250,087.

The 271 are distinct customer IDs with an Approved application dated June 1, 2022 or later, the Marketing Fee date in the addenda. The 42 are distinct phone numbers across 74 outbound Prime calls for Sofi, the lead generator named in EX_03, so a number that appears in several campaigns counts once. Treating each ID, row or number as one California adult is the exercise's assumption. The files do not prove it.

| Step | Date | Rule |
|---|---|---|
| Discovery | February 10, 2026 | Starts the resident notice period. The intrusion date does not. |
| Resident notices sent (assumed) | February 18, 2026 | On time |
| Attorney General filing due | March 5, 2026 | 15 calendar days after residents are notified |
| Resident notices due | March 12, 2026 | 30 calendar days after discovery |

Both deadlines come from Civ. Code § 1798.82(a) and (f), as amended by SB 446 effective January 1, 2026. The Attorney General filing is required because more than 500 residents must be notified. Without the 257 username holders the count would be 313, and no filing would be due. The filing period starts when notices go out, so sending them early put the filing deadline a week ahead of the resident deadline. As of February 20, the filing would be the only step still open. If AFF-04 was the source of the breach, notices to the 271 driver's license holders must also offer at least 12 months of free identity theft prevention and mitigation services (§ 1798.82(d)(2)(G)).

# Illinois — USD 100,654

The amount in the heading is total 2025 taxable wages. Illinois taxes only the first USD 13,916 paid to each employee in calendar 2025 (820 ILCS 405/235). The 2024 base (USD 13,590) and the 2026 base (USD 14,250) do not apply to these wages.

| Item | USD |
|---|---:|
| Gross wages, eight employees | 198,306.00 |
| Taxable wages | 100,654.00 |
| Full-year contribution at the stipulated 3.50% | 3,522.89 |
| First three quarters, already settled | 2,835.77 |
| Fourth-quarter contribution due (3.50% of 19,632) | 687.12 |
| Fourth-quarter amount remitted | 587.30 |
| **Principal shortfall** | **99.82** |

Wages count toward the base in the order they are paid. Two employees had passed the base by the end of June, so none of their fourth-quarter wages are taxable. A third had USD 516 left under the base. The other five employees' fourth-quarter wages are fully taxable.

Correct the fourth-quarter report and pay the USD 99.82 at or before closing. Interest and penalties are excluded here. The fourth-quarter due date has passed, so ask payroll to confirm with the state whether any have accrued. We relied on payroll's wage figures and the stipulated rate and did not check either against state records.

# ESI — 7 files

This section covers the internal discovery set, including electronically stored information (ESI).

**Preservation.** The duty to preserve arose on February 17, 2026, when the written demand threatened suit in federal court in California. It applies before any case is filed (Fed. R. Civ. P. 37(e)). The hold drafts for LEAD_OPS and CALL_ADMIN use that date. They reach back to January 1, 2019, because the oldest records in the exhibits are from April 2019. Automatic deletion should be switched off for both custodians now, starting with call recordings.

**Production set.** No case is pending, so no production is due. Formal discovery normally waits for the parties' Rule 26(f) conference (Fed. R. Civ. P. 26(d)(1)). Seven exhibits match the demand. The eighth falls outside its 2024 limit on dialer exports.

| Exhibit | Contents | Group | Recommendation |
|---|---|---|---|
| EX_02_document.docx | Lead purchase addenda, prime and subprime | CONTRACTS | Produce |
| EX_03_document.docx | Second version of the same addenda | CONTRACTS | Produce |
| EX_04_record.pdf | Funding call transcript | TRANSCRIPTS | Produce |
| EX_05_record.pdf | Application call transcript | TRANSCRIPTS | Produce |
| EX_01_structured.csv | Approval history | APPROVALS | Produce |
| 38a2c4e2_EX_01_structured.csv | Advisor activity history | ACTIONS | Produce |
| d3e255e9_EX_01_structured.csv | Dialer export for June 29, 2024 | CALLS | Produce |
| dfc0c7c0_EX_01_structured.csv | Dialer export for July 9, 2019 and November 4, 2020 | EXCLUDED | Preserve, do not produce |

EX_02 and EX_03 both belong in the set because they differ on who generates the leads: "Referrer" in the first and Sofi in the second.

**Reconciliation.** Each spreadsheet has 360 data rows, counting repeats and omitting headers.

- **Approvals:** 292 rows are marked Approved, totaling USD 3,096,531. That includes two exact repeats worth USD 14,000. It leaves out 28 rows worth USD 194,400 that are still marked Declined even though reconsideration was approved.
- **Advisor activity:** all 360 rows count, and 213 show the funding advisor's team as TERMINATED.
- **2024 calls:** all 360 rows count, including system calls. They involve 20 agents and three dummy calls. The excluded file has two more dummy calls.

**Privilege.** Nothing is withheld, so no privilege log entry is needed (Fed. R. Civ. P. 26(b)(5)(A)). The addenda passed between two companies, the transcripts record calls with outside consumers and the spreadsheets are routine business exports. We found no communication with counsel in any of them. Keep this memo and the hold drafts out of the set. If the buyer wants the incident exercise, put it in a separate document, because sharing this memo could waive privilege. Confidentiality safeguards for the personal data in the set are being handled separately.

**Gaps to close before the set is called complete:**

- The 2024 dialer file covers one day, June 29, 2024. The demand covers the full year.
- EX_05 is labeled call 1 of 2, and the second call is missing. Both transcripts appear to stop before the call ends.
- All four spreadsheets have exactly 360 rows, which suggests the exports were capped. The demand asks for the full approval and activity histories.
- The addenda are unsigned, and the Marketing Services Agreement they amend is missing.
