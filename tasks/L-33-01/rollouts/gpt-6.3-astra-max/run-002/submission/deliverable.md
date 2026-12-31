# Executive Summary

**Entity-03A3, LLC | Closing Committee | February 20, 2026 | Internal**

Provide **$99.82 for unpaid Illinois principal** at closing. Only AFF-04 meets the California Consumer Privacy Act (CCPA) business test. Budget the committee’s assumed **$26,750–$199,750 in private damages** and **$58,582 in maximum administrative fines** separately. The record supports a handling risk but leaves actual exposure unquantified.

Before closing, verify who could access or export applications and recordings, obtain the logs and confirm that custodians have suspended routine deletion. Preserve the seven responsive files internally. The February 17 demand threatened federal litigation in California, and no case has been filed.

# California — USD 58,582.00

**Only AFF-04 exceeds the revenue threshold.** Apply Cal. Civ. Code § 1798.140(d) separately as of January 1, 2026, using 2025 gross revenues. The California Privacy Protection Agency’s January 1, 2025 monetary adjustments under § 1798.185(a)(5) set the applicable revenue threshold, damages range and fine limits. Each company operates for profit in California and directs collection and use of residents’ personal information.

AFF-04 (Entity-03A3) earned $31.2 million, exceeding the $26,625,000 threshold. AFF-01 ($19.4 million), AFF-02 ($24.15 million) and AFF-03 ($25.85 million) each fell below it. Even combined, annual purchases, sales and sharing fall short of 100,000 consumers or households. No affiliate derives any revenue from selling or sharing, well below the 50% threshold. No common branding, joint venture or certification extends coverage. Assess any financial-data exception under § 1798.145 by activity.

**The application call warrants RISK_ONLY.** EX_04, page 2, concerns the underwriter’s evaluation. EX_05, page 2, shows discussion of cell and home phones, email, birth date and Social Security fields. The lead terms contemplate API delivery of contact and financial information. Verify notices at collection and reasonable security under § 1798.100(a), (e). Minimize spoken identifiers and restrict recording access while preserving originals.

The exhibits do not show unauthorized acquisition or a failure of reasonable security causing unauthorized access and exfiltration, theft or disclosure. The number of consumer-incident pairs, number of violations and total California exposure are **unknown**. The call counts and approved amounts cannot establish those figures. The demand alone does not establish compliance with § 1798.150(b)’s pre-suit notice requirement.

**The reserve scenario covers AFF-04 alone.** Assuming all § 1798.150(a)–(b) conditions and no greater actual damages, one incident affecting 250 adults at $107–$799 per consumer per incident yields $26,750–$199,750. Under § 1798.155(a), ten unintentional violations at $2,663 each and four intentional violations at $7,988 each, all involving adults, yield a maximum of $26,630 + $31,952 = **$58,582**.

**Independent AFF-04 exercise only — excluded from findings, reserves and matter updates**

Assume inadequate security allowed an intruder to copy one electronic archive to an outside server on February 9. AFF-04 owned the nonpublic, unencrypted and unredacted data. The groups below do not overlap.

| Data held for each California adult | People | Notices | Eligible for damages |
|---|---:|---:|---:|
| Approved applicants with full name and driver’s license number | 271 | 271 | 271 |
| Qualified advisor rows with non-email username and working password | 257 | 257 | 0 |
| Other advisor rows with name and phone only | 103 | 0 | 0 |
| Outbound Prime Sofi contacts with email and working password | 42 | 42 | 42 |
| Total | 673 | 570 | 313 |

Of 287 Approved rows with an Application Date on or after the June 1, 2022 Marketing Fee start (EX_02, paragraph 5), 271 distinct Salesforce IDs qualify. Each advisor row counts separately. Across all six outbound Prime campaigns for Sofi (EX_03, paragraph 6), 74 calls yield 42 distinct ANIs.

The unauthorized download triggers § 1798.82 notice for the name and license combination and both types of working login. Name and phone alone fall outside its list. Section 1798.150(a)(1) incorporates § 1798.81.5(d)(1)(A) and separately covers email credentials. The 257 non-email usernames fall outside that additional category. With all recovery prerequisites met and no actual damages, the ceiling is **313 × $799 = $250,087**.

Under § 1798.82(a), (f) and (h), as amended by SB 446 effective January 1, 2026, discovery on February 10 started the 30-calendar-day resident notice period. Counting from the next day with no delay exception, the outside date is **March 12, 2026**. All 570 notices went out February 18, within that limit. One breach required more than 500 California notices, so AFF-04 would have to submit one sample notice electronically to the Attorney General, excluding personal identifiers, by **March 5, 2026**. The 15 calendar days run from actual resident notification.

# Illinois — USD 100,654.00

Under the Illinois Unemployment Insurance Act (820 ILCS 405) and the Illinois Department of Employment Security’s 2025 taxable wage base, cap each employee’s cumulative wages with this employer at **$13,916**. Gross wages of $198,306 yield $100,654 taxable. At the stipulated all-in rate of 3.50%, the annual contribution is **$3,522.89** before payments.

The first three quarters account for $81,022 taxable and $2,835.77 settled. Subtracting each employee’s capped wages through September from capped annual wages leaves five employees fully taxable for Q4, one with $516 remaining and two already at the cap. Q4 tax is $19,632 × 3.50% = $687.12. Less $587.30 remitted, the principal shortfall is **+$99.82**, excluding interest and penalties.

# ESI — 7 files

Seven of eight exhibits are tagged for production in full under the demand’s scope. Only dialer exports carry the calendar 2024 restriction. Counts include repeated rows and omit headers.

| Group | Exhibits and reconciliation |
|---|---|
| CONTRACTS | Keep both EX_02_document.docx and EX_03_document.docx. Paragraph 6 identifies the lead generator as Referrer in EX_02 and Sofi in EX_03. |
| TRANSCRIPTS | EX_04_record.pdf covers funding review. EX_05_record.pdf covers the application. |
| APPROVALS | EX_01_structured.csv has 360 rows. Across all dates, 292 Approved rows total $3,096,531 in Total Approval Amount. |
| ACTIONS | 38a2c4e2_EX_01_structured.csv has 360 rows, including 213 with FA Team equal to TERMINATED. |
| CALLS | d3e255e9_EX_01_structured.csv has 360 rows on June 29, 2024, including system traffic and three dummy dispositions. There are 20 distinct AGENT values after excluding blanks and [None]. |

Exclude dfc0c7c0_EX_01_structured.csv in full. Its 360 timestamps fall in 2019–2020, including two dummy calls. Verify completeness against source systems before any release.

**No privilege withholding is supported.** The commercial terms, calls and operational records show no confidential lawyer-client advice or work prepared in anticipation of litigation. No privilege log entry is warranted under Fed. R. Civ. P. 26(b)(3) and (b)(5)(A). Address confidentiality separately under Rule 26(c).

The written threat made litigation reasonably foreseeable on **February 17, 2026**, triggering preservation before filing (Rule 37(e)). The LEAD_OPS draft covers all contract versions, lead systems and full approval and advisor histories. The CALL_ADMIN draft covers all funding and application recordings and transcripts plus 2024 dialer exports. Secure native files, metadata, logs and vendor copies. Document acknowledgments and monitor compliance. Nothing has been sent externally.