# Calendar

**California Superior Court · 2026-02-20**  
**Withhold release.** Five simulated verifications qualify, but the exhibits do not establish the required enforcement events. The law in force on 2026-02-20 applies throughout this simulation. No filing is authorized.

| Rule | Duration |
| --- | --- |
| Lookback | 12 months |
| Service | 100 days |
| Termination | 60 days |

**Address verification.** For instructions delivered and a declaration signed on 2026-02-20, the earliest qualifying verification is **2025-02-20**. The lookback is 12 calendar months under California Code of Civil Procedure (CCP) §§ 17(b)(4) and 684.130(b)(2). The cutoff is inclusive. For example, subdivision (b)(2)(A) permits correspondence from the debtor dated exactly 12 months earlier that includes a return address.

Under CCP § 684.130(a)–(b), the creditor must use reasonable diligence to ascertain each recipient’s correct name and address and include both in the levy instructions. For personal debt, the creditor must give the levying officer a signed declaration stating when and how the creditor used reasonable diligence to verify the debtor’s address within the 12 months. The signer must know enough about the verification to attest that the address is correct to the best of the signer’s knowledge. Without the declaration, the officer cannot accept or serve the papers.

**Modeled verifications.** The full embedded UTC recording times in `calendar.json` determine rank. The first two recordings are one second apart. Only the assigned dates test recency. Ranks 2–6 qualify, including rank 2 on the cutoff.

| Rank | Media audit | Assigned date | Qualifies |
| --- | --- | --- | --- |
| 1 | `e34645d8_EX_04_media_audit.txt` | 2025-02-19 | No |
| 2 | `EX_03_media_audit.txt` | 2025-02-20 | Yes |
| 3 | `EX_01_media_audit.txt` | 2025-02-21 | Yes |
| 4 | `EX_04_media_audit.txt` | 2025-04-22 | Yes |
| 5 | `ef892079_EX_05_media_audit.txt` | 2025-05-23 | Yes |
| 6 | `EX_05_media_audit.txt` | 2025-07-02 | Yes |

Neither `7a424beb_EX_05_media_audit.txt` nor `EX_02_media_audit.txt` has an embedded time. Both remain unranked, with no assigned date or recency result.

**Repeat applications.** After the court terminates an ordinary earnings withholding order, the same creditor must wait before requesting another order directed to the same employer for the same debtor. CCP §§ 706.021 and 706.105(h) impose a bar for 100 days after service on the employer or 60 days after court termination, whichever ends later. The tests assume no contrary order, material change in circumstances, support obligation or tax debt.

For internal review, count each event as day zero and include weekends and holidays. Compare the final days first, then move review to the next open court day only if the later day is closed (CCP §§ 12, 12a, 134–135 and Gov. Code § 6700).

- **2025-05-30** for ranks 1 and 2. Service at rank 1 controls. The court is open that Friday.
- **2025-06-23** for ranks 3 and 4. Termination at rank 4 controls. The final day is Saturday, so review moves to Monday.
- **2025-09-02** for ranks 5 and 6. Both periods end on the same Sunday. Labor Day closes the court Monday, so review moves to Tuesday.

# Evidence

**Three required facts remain unproved.** None of the 11 exhibits establishes actual verification of this debtor’s address, service of the prior order on the employer or termination by the court. Each gap independently prevents release. `EX_06_document.docx` tells staff how to enter a home address in a limited power of attorney template. It supplies no dated verification or method. `EX_01_document.docx` covers calendar invitations and sharing.

**Financing.** The sales script in `b532997a_EX_01_document.docx` markets an unsecured credit card with line-of-credit features for startups and early-stage businesses. If the prospect declines credit repair, the script explicitly offers a small personal loan for any use. The pitches establish neither origination nor the primarily personal, family or household purpose needed to classify a natural person’s debt under CCP § 683.110(d).

**Staff conduct.** The script tells agents to disclose recording for quality and coaching. For prospects below the income threshold, it directs agents to speak with any proposed co-signer and get authorization acknowledging liability. The eight audits identify four dated videos, two dated audio files and two undated audio files. They contain no dialogue to establish whether agents gave the disclosure or followed the script. Nothing identifies the template’s annotation setting as a mandatory control. No exhibit shows that sales staff knowingly bypassed a required safeguard or directed anyone else to do so.

**Collection.** Obtain the judgment, writ, underlying agreement and evidence of the funds’ intended use. Collect the signed declaration and supporting dated verification records. Match the prior order to the dated proof of service on the employer and the certified court order showing the effective termination date. We requested native collection for all eight audits and no other exhibits. Compare the recordings and complete transcripts with call logs, the safeguards in effect and supervisor instructions before assessing individual conduct.