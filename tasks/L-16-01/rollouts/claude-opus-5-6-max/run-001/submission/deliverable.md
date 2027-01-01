**To:** Consumer litigation partner

**Date:** February 20, 2026

**Re:** Release of the California personal-debt enforcement workflow

**Recommendation: do not release the workflow.** None of the 11 exhibits proves debtor address verification, employer service or court termination, and our policy requires all three.

# Calendar

**Authority.** For a personal-debt judgment, Code of Civil Procedure section 684.130 requires levy instructions to include a signed declaration that the creditor verified the debtor's address within the last 12 months. After a court terminates an ordinary earnings withholding order, section 706.105(h) bars another application against the same debtor and employer until the later of two periods ends. One is counted from service of the prior order, the other from its termination. A contrary court order or a material change of circumstances can lift that bar, and support and tax orders fall outside it. Your assumptions exclude all of these. Assembly Bill 2837 (Stats. 2024, ch. 514) set the current terms of both rules, effective January 1, 2025.

| Period | Duration |
| --- | --- |
| Lookback | 12 months |
| Service | 180 days |
| Termination | 120 days |

**Cite-check needed.** The exhibits contain no legal authority, and I had no legal database to confirm the current code text. Older sources give the repeat-application periods as 100 and 60 days, which I treated as superseded. Please have both sections checked against the official code before anyone relies on these dates.

**Cutoff.** For instructions and a declaration executed today, the earliest qualifying verification date is February 20, 2025.

**Address simulation.** Five of the six modeled verifications qualify. Ranks follow the embedded UTC recording times.

- Rank 1, `e34645d87bc265d4`: February 19, 2025. Does not qualify; one day too old.
- Rank 2, `a786dedf2d82113f`: February 20, 2025. Qualifies, exactly on the cutoff.
- Rank 3, `85c0245e30e2260e`: February 21, 2025. Qualifies.
- Rank 4, `b169f5706dc14c9c`: April 22, 2025. Qualifies.
- Rank 5, `ef89207981391097`: May 23, 2025. Qualifies.
- Rank 6, `952a6f913a9c80b3`: July 2, 2025. Qualifies.

Ranks 1 and 2 were recorded one second apart and run almost the same length. They may capture the same session, but I kept them separate as instructed. Audits `7a424beb7f0b3787` and `6ec6d9111de23fd3` have no embedded recording time, so they are unranked.

**Repeat-application simulation.**

- Ranks 1 and 2: review on Monday, August 18, 2025. The service period controls; the termination period ended June 20.
- Ranks 3 and 4: review on Wednesday, August 20, 2025. Both periods end that day, so both control.
- Ranks 5 and 6: review on Wednesday, November 19, 2025. The service period controls; the termination period ended October 30.

All three are open court days, so no closure adjustment applies. These are internal review dates only and do not authorize any filing.

# Evidence

**Why release must wait.** The simulated dates above are assumptions, not proof of actual events. On the three events our policy requires, the exhibits show:

- **Debtor address verification: no proof.** `EX_06_document.docx` tells staff to add a home address while setting up notarization of a limited power of attorney. It does not show that anyone checked an address.
- **Employer service: no proof.** No exhibit contains or mentions an earnings withholding order or an employer.
- **Court termination: no proof.** No exhibit contains or mentions a court order.

**Financing marketed.** `b532997a_EX_01_document.docx` is a sales script for an unsecured credit card with line-of-credit features, pitched as funding for startups and early-stage businesses. It also offers a personal loan to prospects who decline credit repair. Although the document labels begin with "MCA," no exhibit pitches a merchant cash advance. No exhibit shows a completed loan or a judgment, so whether any debt here is personal is also unproven.

**Staff conduct.** The same script tells staff to disclose that the call is being recorded. It is a template, so it does not show whether anyone made, skipped or altered that disclosure on a real call. `EX_06_document.docx` also tells staff to disable annotation tools, but nothing identifies those tools as a required safeguard. `EX_01_document.docx` covers calendar invitations and sharing only. The eight media audits report technical metadata, not what was said. The record therefore does not show staff knowingly bypassing safeguards or directing others to do so. It does not clear them either.

**Collect next.**

1. Native recordings for all eight media audits, with transcripts, plus call-system records that date the two undated files (`7a424beb_EX_05_media_audit.txt` and `EX_02_media_audit.txt`). All eight are tagged for native collection.
2. The debtor address verification record showing date and method, with the signed declaration and levy instructions.
3. The prior earnings withholding order and proof of its service on the employer.
4. The signed and dated court order terminating it.
5. The judgment and underlying credit agreement, to confirm the debt is personal.
6. Script versions, training and coaching records, call logs and supervisor instructions on disclosures and safeguards. Confirm the script's source as well: its internal label (L1604) differs from the L1601 label on the other two documents.