# Analysis

## Account Billing and Preservation

The California account charges and payment status are established by `EX_07_record.pdf` (`page:1`), reflecting six credit lines totaling $67,400.00 in aggregate credit extended billed at 9.99% ($6,733.26 in aggregate percentage fees), a $795.00 application fee, and a $3,980.00 package fee: "Invoice Total USD 11,508.26 Total Net Payments USD 11,508.26 Amount Due USD 0.00". The internal schedule in `EX_03_record.pdf` (`page:1`), labeled "V1.0 IN PROGRESS" and beginning "Retention Specialist Allowances: Success Fees Discounts: • 8.99%", is non-binding draft retention guidance that does not alter the billed charges. Because $0.00 remains payable, Finance should stop collection immediately and close the balance as paid.

With dispute anticipation beginning February 20, 2026, we drafted a fulfillment litigation hold covering Salesforce, Slack, `EX_07_record.pdf`, `EX_03_record.pdf`, and all media records. The primary cross-system handoff to preserve is recorded in `EX_01_document.docx` (`paragraph:13`): "Step 3: Assigned Client Support posts Salesforce link" into Slack (connecting the Salesforce and Slack systems noted in `paragraph:5` and `paragraph:6`). Under the five-second cross-format audit rule, the three forensic logs reconcile to two distinct sessions totaling 2,492.10 seconds (detailed in `media_audit_reconciliation.csv`). Because the logs provide only container metadata while raw unredacted binaries remain in a separate vault without transcripts, speaker attribution, or verified account linkage—and container timestamps can reflect export drift without proving identical content across formats—every media file and log must be preserved intact.

## California Consumer Privacy Exposure

Under California Civil Code §§ 1798.140(d)(1)(A) and 1798.185(a)(5) and the California Privacy Protection Agency's biennial inflation adjustments to California Consumer Privacy Act monetary thresholds effective January 1, 2025, the gross-revenue threshold in force on February 20, 2026, is $26,625,000. Because none of the four independent companies buys, sells, or shares personal information, only entity D ($31,200,000) qualifies as a covered business; A, B, and C ($25,850,000) fall below $26,625,000 (see `compliance_exposure_schedule.json`).

In the administrative stress test under California Civil Code §§ 1798.155(a), 1798.185(a)(5), and 1798.199.90(a) (reflecting the same January 1, 2025 California Privacy Protection Agency inflation adjustments), maximum fines for adult consumers are $2,663 per unintentional violation (2 sessions = $5,326) and $7,988 per intentional violation (6 credit lines = $47,928), totaling $53,254. Separately, a single security incident exposing 45 California consumers' unencrypted, unredacted full names and Social Security numbers carries private statutory damages under California Civil Code §§ 1798.150(a)(1)(A), 1798.81.5(d)(1)(A), and 1798.185(a)(5) of $107 to $799 per consumer, or $4,815 to $35,955 in aggregate.

## District of Columbia Hiring and Non-Compete Review

Under District of Columbia Code §§ 32-581.01(10), 32-581.01(13), 32-581.02, 32-581.03a, and 32-581.04 and the District of Columbia Department of Employment Services' public notice on non-compete clauses in force on February 20, 2026 (without projections), minimum qualifying annual compensation is $158,363 for general highly compensated employees and $263,939 for medical specialists. Under our internal policy, G3, G4, M2, and M3 clear review while G1, G2, and M1 do not (exact pay gaps appear in `compliance_exposure_schedule.json`); Payroll and the hiring team should monitor for any subsequent agency notice before onboarding because G3 and M2 clear narrowly.

Candidate M1 ($242,000) highlights a statutory classification distinction: as a licensed clinical physician who completed residency earning below $263,939 under District of Columbia Code § 32-581.01(13)(D) yet above $158,363 under § 32-581.01(10)(A)(i), M1 literally falls outside the medical-specialist definition and might arguably qualify as a general highly compensated employee capped at a 365-day restriction under § 32-581.03a(a)(1)(C)(i) rather than 730 days under § 32-581.03a(a)(1)(C)(ii). Because purposive enforcement readings treat $263,939 as shielding clinical physicians from non-competes entirely—exposing employers to invalidation, penalties, and employee remedies under § 32-581.04—applying our internal medical-specialist screen avoids enforcement risk and preserves 730-day eligibility if M1 receives a $21,939 increase, at the trade-off of foregoing a non-compete otherwise. For approved offers starting March 23, 2026, District of Columbia Code § 32-581.03a(b)(1) requires written covenant delivery at least 14 days before start—no later than March 9, 2026—with mandatory notices under § 32-581.03a(c).

# Schedule

Fine ceiling $53,254

Damages ceiling $35,955

| Review Area | Governing Benchmark or Record | Determination and Action |
| --- | --- | --- |
| Account and Collection | `EX_07_record.pdf` (`page:1`); `EX_03_record.pdf` (`page:1`) | $11,508.26 billed and paid; $0.00 balance due; cease collection (`PAID`) |
| Workflow and Media Hold | `EX_01_document.docx` (`paragraph:13`); 3 media logs | Preserve Salesforce and Slack handoff and all 3 files (2 sessions, 2,492.10 seconds) from 2026-02-20 |
| California Privacy Coverage | California Civil Code § 1798.140(d)(1)(A) ($26,625,000) | Only entity D covered; A, B, and C below threshold |
| California Administrative Fines | California Civil Code § 1798.155(a) ($2,663 / $7,988) | 2 unintentional ($5,326) + 6 intentional ($47,928) = $53,254 maximum |
| California Private Damages | California Civil Code § 1798.150(a)(1)(A) ($107–$799) | 45 consumers in 1 incident: $4,815 to $35,955 separate range |
| District of Columbia Hiring | District of Columbia Code §§ 32-581.01, 32-581.03a ($158,363 / $263,939) | G3, G4, M2, and M3 eligible; deliver covenants at least 14 days early, by 2026-03-09 |
