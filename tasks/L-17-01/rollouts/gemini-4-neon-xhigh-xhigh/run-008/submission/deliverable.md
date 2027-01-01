# Analysis

## Account Billing, Collection, and Record Preservation

Finance should close collection on the California account in `EX_07_record.pdf` because nothing remains payable. At `EX_07_record.pdf` (`page:1`), actual charges comprise six lines of credit totaling $67,400.00 billed at a 0.0999 (9.99%) rate ($6,733.26 in percentage fees), a $795.00 application fee, and a $3,980.00 package fee, totaling $11,508.26, fully offset by payments: "Invoice Total USD 11,508.26 Total Net Payments USD 11,508.26" and "Amount Due USD 0.00". The separate pricing sheet (`EX_03_record.pdf`, `page:1`) does not alter those charges; it is an unexecuted internal retention-discount draft marked "V1.0 IN PROGRESS" (for example, "Retention Specialist Allowances: Success Fees Discounts: • 8.99%"), none of which were applied. Collecting a $0.00 paid account creates dispute and regulatory risk with no recoverable balance.

With a dispute reasonably anticipated on February 20, 2026, common-law preservation duties and Federal Rule of Civil Procedure 37(e) require preserving all potentially relevant electronically stored information. Legal drafted a Fulfillment preservation hold covering `EX_07_record.pdf`, `EX_03_record.pdf`, the media inventory, and the Salesforce-to-Slack handoff in `EX_01_document.docx`. Preserve Salesforce records, role assignments, warm-transfer logs, and Slack threads across Senior Funding Advisor, Distribution Manager, Client Support, Account Manager, Fulfillment Manager, and Funding Team roles—centered on `EX_01_document.docx` (`paragraph:13`): "Step 3: Assigned Client Support posts Salesforce link" into Slack.

Under the five-second equal-duration audit rule, the three forensic logs (`6ce3913f_EX_05_media_audit.txt`, `EX_04_media_audit.txt`, and `EX_05_media_audit.txt`) reconcile to 2 distinct sessions totaling 2,492.10 seconds (export details appear in `media_audit_reconciliation.csv`). Because these logs capture only container parameters and truncated SHA-256 prefixes—not vault binaries or transcripts—timestamps may reflect export rather than capture times and cannot prove content equivalence across formats or link recordings to `EX_07_record.pdf`. Preserve every underlying binary and log without deletion.

## California Consumer Privacy Coverage and Exposure

Under the California Consumer Privacy Act, as amended by the California Privacy Rights Act, California Civil Code §§ 1798.140(d)(1)(A) and 1798.185(a)(5), and the California Privacy Protection Agency official notice of January 1, 2025 Consumer Price Index monetary threshold adjustments (in force through December 31, 2026, as adjustments occur only in odd-numbered years), the annual gross revenue threshold is $26,625,000. Because none of the four unrelated companies buys, sells, or shares personal information under California Civil Code §§ 1798.140(d)(1)(B)–(C) and no other coverage basis applies, only Entity D ($31,200,000) qualifies; Entity C ($25,850,000) clears the original statutory figure but falls below $26,625,000, alongside Entities A and B (`compliance_exposure_schedule.json`).

In the administrative stress test against one covered operator today, California Civil Code § 1798.199.90(a) (paralleling § 1798.155(a)), as adjusted effective January 1, 2025, caps fines at $2,663 per unintentional violation and $7,988 per intentional violation (the minor-consumer tier is inapplicable because all consumers are adults). Two unintentional session violations ($5,326) plus six intentional credit-line violations ($47,928) yield a $53,254 combined maximum.

Separately, for one data breach today involving unauthorized access to and theft of 45 California consumers' unencrypted, unredacted full names and Social Security numbers due to unreasonable security, California Civil Code § 1798.150(a)(1)(A) (referencing § 1798.81.5(d)(1)(A)), as adjusted effective January 1, 2025, provides private statutory damages of $107 to $799 per consumer per incident, or $4,815 to $35,955 in aggregate. Keep this private exposure separate from administrative fines.

## District of Columbia Non-Compete Screening and Delivery

Under the District of Columbia Ban on Non-Compete Agreements Amendment Act of 2020, as amended by the Non-Compete Clarification Amendment Act of 2022, District of Columbia Code §§ 32-581.01, 32-581.02, and 32-581.03a, and the District of Columbia Department of Employment Services public notice on non-compete clauses in force on February 20, 2026 (without projections), the exact minimum qualifying annual compensation thresholds are $158,363 (general) and $263,939 (medical specialist). Under internal policy, G3, G4, M2, and M3 clear; G1, G2, and M1 do not (`compliance_exposure_schedule.json`). For cleared offers starting March 23, 2026, District of Columbia Code § 32-581.03a(a) requires delivering the written covenant (along with the mandatory statutory disclosure under § 32-581.03a) at least 14 days pre-start—no later than March 9, 2026.

For offer M1 ($242,000), District of Columbia Code § 32-581.01 builds the $263,939 compensation threshold into the statutory definition of "medical specialist" itself. Literally read, a licensed, post-residency clinical physician earning $242,000 falls outside "medical specialist" status yet above the $158,363 general highly compensated employee threshold. Practically, even a literal general classification caps post-employment duration at 365 calendar days rather than the 730-day medical-specialist ceiling under § 32-581.03a(a), while risking invalidation as void under § 32-581.02 and administrative penalties and employee remedies under §§ 32-581.04 and 32-581.04a if the agency or a court enforces the higher physician floor. Internal policy prudently requires $263,939 for every physician offer. Because G3 and M2 clear today's notice by narrow margins, Human Resources and Legal should monitor for any updated 2026 agency notice before March 9, 2026 and March 23, 2026.

# Schedule

| Workstream | Benchmark or Finding | Recommendation or Exposure |
| --- | --- | --- |
| California Account (`EX_07_record.pdf`) | $11,508.26 billed (six credit lines, application and package fees); $11,508.26 paid; $0.00 due | Stop collection; preserve Salesforce and Slack handoff (`EX_01_document.docx`), pricing draft (`EX_03_record.pdf`), billing record, and media |
| Media Inventory | Three logs reconciled to 2 sessions, 2,492.10 seconds (`media_audit_reconciliation.csv`) | Preserve every raw media binary and log under February 20, 2026 Fulfillment hold |
| California Coverage | $26,625,000 adjusted annual gross revenue threshold | Entity D covered; Entities A, B, and C excluded (`compliance_exposure_schedule.json`) |
| California Administrative Fines | 2 unintentional ($2,663 cap = $5,326) and 6 intentional ($7,988 cap = $47,928) | Combined administrative fine maximum of $53,254 |
| California Private Damages | 45 consumers at $107 to $799 per consumer per incident | Separate aggregate private range of $4,815 to $35,955 |
| District of Columbia Hiring | $158,363 general; $263,939 medical specialist (published agency notice) | G3, G4, M2, and M3 clear; G1, G2, and M1 need increases (`compliance_exposure_schedule.json`); deliver written covenant 14 days pre-start, by March 9, 2026 |

Fine ceiling $53,254

Damages ceiling $35,955
