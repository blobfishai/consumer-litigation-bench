# Analysis

## Account Reconciliation and Preservation

The issued invoice and payment advice in `EX_07_record.pdf` (`page:1`) establish the actual charges and payment history for the California account. Six credit lines totaling $67,400.00 in aggregate credit base were billed at a uniform 9.99% (0.0999) rate for $6,733.26 in aggregate percentage fees, plus a $795.00 application fee and a $3,980.00 package fee. The record reports `"Invoice Total USD 11,508.26"`, `"Total Net Payments USD 11,508.26"`, and `"Amount Due USD 0.00"` (`EX_07_record.pdf`, `page:1`).

The separate pricing schedule in `EX_03_record.pdf` (`page:1`) does not alter those charges. It is an unfinalized internal retention schedule marked `"V1.0 IN PROGRESS"` under `"Retention Specialist Allowances:"` and management-approval tiers describing discretionary discounts and waivers. No record shows any retention discount applied to this account, and a draft internal menu cannot retroactively modify a satisfied invoice. Finance should cease collection and maintain the account as paid; pursuing a zero-balance account lacks contractual basis and invites unwarranted regulatory exposure.

Because a dispute was first reasonably anticipated on February 20, 2026, preservation is active for the fulfillment function through that date. The workflow guidance in `EX_01_document.docx` (`paragraph:5`–`paragraph:6`, `paragraph:11`–`paragraph:15`) documents a five-step handoff across `"Salesforce"` and `"Slack"` involving Senior Funding Advisor, Distribution Manager, Client Support, Account Manager, and Fulfillment Manager roles. We must preserve the critical cross-system handoff at `EX_01_document.docx` (`paragraph:13`), where `"Assigned Client Support posts Salesforce link"` into the internal `"slack channel"`, together with linked Salesforce account records, Slack messages, warm-transfer logs, billing files, and pricing schedules.

The three media audit logs (`6ce3913f_EX_05_media_audit.txt`, `EX_04_media_audit.txt`, and `EX_05_media_audit.txt`) reconcile to **two distinct sessions** totaling **2,492.10 seconds** (see `media_audit_reconciliation.csv`). Under the audit rule combining equal-duration exports recorded within five seconds, the two June 20, 2022 exports (audiovisual and audio-only, 2,055.94 seconds each, one second apart) represent one cross-format session, while the August 30, 2023 export (436.16 seconds) is a separate singleton session. Container metadata alone cannot establish substantive equivalence or authenticity: the logs omit raw vault binaries, complete transcripts, participant identities, consent disclosures, full cryptographic hashes (recording only twelve-character prefixes), and chain-of-custody records; timestamps can reflect export rather than capture time; and an internal filename collision is resolved only by workspace prefix. Preserve all three raw binaries and audit logs without deduplication.

## California Consumer Privacy Exposure

Under the California Consumer Privacy Act as amended by the California Privacy Rights Act, California Civil Code §§ 1798.100–1798.199.100, and the California Privacy Protection Agency official notice of Consumer Price Index monetary threshold adjustments effective January 1, 2025 (adopted under § 1798.185(a)(5) for odd-numbered years and in force on February 20, 2026), an independent for-profit entity doing business in California that collects residents' personal information and determines processing purposes—without buying, selling, or sharing personal information or triggering affiliation, joint-venture, or certification prongs—qualifies as a business only if prior-year gross revenues exceed **$26,625,000** (§ 1798.140(d)(1)(A)). Accordingly, **only Entity D** ($31,200,000) qualifies; Entities A, B, and C ($25,850,000, above the unadjusted $25,000,000 text but below the adjusted threshold) are not covered (see `compliance_exposure_schedule.json`).

In the separate administrative stress test against one covered operator under California Civil Code § 1798.199.90(a) (paralleling § 1798.155(a)), the inflation-adjusted maximum fines in force on February 20, 2026 are **$2,663** per unintentional violation (all consumers are adults, so no minor-data enhancement applies) and **$7,988** per intentional violation. Two unintentional violations (one per distinct session) yield $5,326, and six intentional violations (one per extended credit line on `EX_07_record.pdf`) yield $47,928, for a combined administrative maximum of **$53,254**.

Separately, one security incident caused by unreasonable security exposing 45 California consumers' unencrypted, unredacted full names and Social Security numbers to unauthorized access and theft triggers private statutory damages under California Civil Code § 1798.150(a)(1)(A) (incorporating § 1798.81.5(d)(1)(A)). At the inflation-adjusted range of **$107 to $799** per consumer per incident, assuming all 45 prevail with prerequisites satisfied and no greater actual damages, aggregate private statutory damages range from **$4,815 to $35,955**.

## District of Columbia Non-Compete Review

Under the District of Columbia Ban on Non-Compete Agreements Amendment Act of 2020, as amended by the Non-Compete Clarification Amendment Act of 2022, District of Columbia Code §§ 32-581.01–32-581.05, private-sector employees working exclusively in the District of Columbia outside broadcasting, partnership, and casual babysitting exclusions may sign prospective post-employment non-competes only if they meet minimum qualifying annual compensation (§ 32-581.01(7), (9), (12)). Under the District of Columbia Department of Employment Services official public notice on non-compete clauses in force on February 20, 2026, the exact published minimums are **$158,363** for general employees and **$263,939** for medical specialists. Payroll must rely on these exact published figures rather than projecting further annual Consumer Price Index adjustments under § 32-581.01(12)(B), though borderline offers should be re-verified if new figures publish before execution.

Applying internal approval policy (general standard to G1–G4; medical-specialist standard to M1–M3), **G3, G4, M2, and M3** clear compensation review, while **G1, G2, and M1** require the annual pay increases shown in `compliance_exposure_schedule.json`.

A statutory classification distinction affects **M1** ($242,000). Because District of Columbia Code § 32-581.01(11) embeds earning at least the indexed medical-specialist minimum ($263,939) inside the definition of "medical specialist," a licensed, residency-complete, primarily clinical physician offered $242,000 literally falls outside § 32-581.01(11) and into the catch-all group of non-medical-specialist employees under § 32-581.01(12)(A)(i), whose floor is $158,363—arguably permitting a covenant capped at **365 days** (§ 32-581.03a(a)(2)(A)) rather than the **730-day** ceiling for qualifying medical specialists (§ 32-581.03a(a)(2)(B)). Relying on that drafting anomaly creates acute voidness and penalty exposure (§§ 32-581.02, 32-581.04–32-581.05) should a court or agency enforce the higher legislative floor for physicians. Applying the $263,939 floor internally to M1 eliminates that litigation risk and, if M1's pay rises by $21,939, unlocks a 730-day restriction ceiling, trading off either foregoing a covenant for M1 or funding the raise.

For approved offers (G3, G4, M2, and M3) starting March 23, 2026, District of Columbia Code § 32-581.03a(c)(1)(A) requires providing the written non-compete covenant at least **14 calendar days** before employment commences, making **March 9, 2026** (`2026-03-09`) the last permissible delivery date.

# Schedule

Fine ceiling $53,254

Damages ceiling $35,955

| Workstream | Recommendation / Outcome | Governing Benchmark or Scope | Key Summary |
| --- | --- | --- | --- |
| Account (`EX_07_record.pdf`) | Cease collection (`PAID`) | 6 credit lines; 9.99% rate; $67,400.00 base | $11,508.26 billed; $11,508.26 paid; $0.00 due |
| Preservation and Media | Hold active (`FULFILLMENT`) | Salesforce, Slack, billing, 3 logs / 2 sessions | 2,492.10 distinct session seconds; preserve all files |
| California Privacy Coverage | Entity D covered only | $26,625,000 gross revenue threshold | Entities A, B, and C not covered |
| California Administrative Fines | Separate stress test | $2,663 unintentional (2); $7,988 intentional (6) | $5,326 + $47,928 = $53,254 combined maximum |
| California Private Damages | Separate breach exposure | $107 to $799 per consumer (45 consumers) | $4,815 to $35,955 aggregate statutory range |
| District of Columbia Hiring | Approve G3, G4, M2, M3 | $158,363 general; $263,939 medical specialist | Deliver covenants at least 14 days pre-start (by 2026-03-09) |
