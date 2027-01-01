# Memorandum: release of the personal-debt judgment workflow

**To:** Consumer litigation partner

**As of:** February 20, 2026

**Recommendation: withhold release.** No exhibit proves that the debtor's address was verified, that the prior order was served on the employer, or that the court terminated that order. Our policy requires all three.

## Calendar

**Address verification.** When a judgment is for personal debt (Code Civ. Proc., § 683.110), the creditor's written instructions to the levying officer must give the debtor's correct address (§§ 684.130, 687.010). Under the personal-debt amendments in AB 2837 (2024), the creditor must have verified that address within the preceding 12 months and must support the instructions with a declaration. For instructions and a declaration executed today, the earliest qualifying verification date is February 20, 2025. The cutoff moves forward with the signing date.

**Repeat application.** After a court terminates an ordinary earnings withholding order, § 706.105, subdivision (h) bars the creditor from applying for another order against the same debtor and employer until two periods have both run: 100 days from service of the prior order and 60 days from its termination. The later date controls. Your assumptions remove the exceptions for a contrary court order and a material change of circumstances, and they exclude support and tax debts.

| Rule | Duration |
| --- | --- |
| Lookback | 12 months |
| Service | 100 days |
| Termination | 60 days |

**Simulated verifications.** These results apply today's law to the assigned 2025 dates. Five of the six dated audits qualify. Rank 1 (`e34645d87bc265d4`, assigned February 19, 2025) misses the cutoff by one day. Rank 2 (`a786dedf2d82113f`, assigned February 20, 2025) falls on the cutoff and qualifies, as do ranks 3 through 6. The two undated audits are unranked.

**Simulated repeat applications.** Each trigger is day zero, and every calendar day after it counts. Operations should review on these dates:

- **Ranks 1 and 2: Friday, May 30, 2025.** The service period controls. The termination period ended on April 21.
- **Ranks 3 and 4: Monday, June 23, 2025.** The termination period controls and ends on Saturday, June 21. The service period ended on June 1.
- **Ranks 5 and 6: Tuesday, September 2, 2025.** Both periods end on Sunday, August 31, and Monday, September 1 is Labor Day.

These are internal review dates only. None authorizes a filing, and the assigned dates prove nothing about actual events.

**Cite-check needed.** The exhibits contain no legal authority, and I had no statutory database for this review. Before anyone relies on these periods, have the cited sections checked against the current code, including any amendments effective January 1, 2026.

## Evidence

**Financing marketed.** The sales script, `b532997a_EX_01_document.docx` (`b532997aca487124`), is titled for an unsecured credit card with line-of-credit capabilities. It pitches business funding, mainly to startups and early-stage businesses. If the customer declines credit repair, it offers a personal loan (paragraph 146). No exhibit mentions a merchant cash advance; the "MCA" prefix on the documents is only a label. No exhibit shows a judgment at all, so nothing establishes that any debt being enforced is personal rather than business.

**Staff conduct.** The record does not show that sales staff knowingly bypassed required safeguards or directed others to do so.

- The script includes a recording disclosure (paragraph 7). It comes after the customer has already answered questions, and none is scripted for co-signers or others who join later. That merits separate review but does not prove knowing circumvention.
- `EX_06_document.docx` (`97e54cfa51958417`) tells staff to open and fill in a home address field when preparing a document for notarization. That is data entry, not verification. It also says to disable "Annotation Tools," but nothing identifies that feature as a required safeguard.
- `EX_01_document.docx` (`ae5f68d50b126292`) only explains calendar invitations and sharing.
- The eight media audits report file metadata, not what anyone said. They neither show misconduct nor clear staff of it.

**Media audits.** In rank order, the six dated audits are `e34645d87bc265d4`, `a786dedf2d82113f`, `85c0245e30e2260e`, `b169f5706dc14c9c`, `ef89207981391097` and `952a6f913a9c80b3`. Ranks 2 and 5 are audio only; the other four show both a video stream and a recording instant. The two undated audits, `6ec6d9111de23fd3` and `7a424beb7f0b3787`, are audio only and have no embedded recording time. Ranks 1 and 2 start one second apart and run almost the same length, so they may record the same event; I kept them separate. All eight are tagged for native collection.

**Recommendation.** Withhold release because all three required proofs are missing. Knowing circumvention is not established, so it is not a ground for withholding on this record.

**Collect next:**

1. The debtor address verification record, showing its date, source and method, with the signed declaration.
2. Proof that the prior earnings withholding order was served on the employer, such as the levying officer's proof of service, showing the service date.
3. The court's order terminating that withholding order, showing the termination date.
4. The judgment, writ and underlying credit agreement, to confirm that the debt is personal and the parties match.
5. Native recordings for all eight audits, with transcripts, original metadata and any system logs that could date the two undated files. Request them by source ID, because several audits share an internal exhibit name.
6. Sales training, supervision and internal messaging records that bear on required safeguards.
