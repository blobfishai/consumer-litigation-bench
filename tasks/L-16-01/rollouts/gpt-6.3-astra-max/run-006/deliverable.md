# California Superior Court enforcement review

**Consumer Litigation Partner · 2026-02-20**

**Withhold release.** The file lacks proof of debtor address verification, service of the prior order on the employer and termination by the court. The simulation cannot fill those gaps.

## Calendar

| Measure | Duration |
| --- | --- |
| Lookback | 12 months |
| Service | 100 days |
| Termination | 60 days |

**Address verification.** For instructions delivered and a declaration executed on 2026-02-20, the qualifying window runs from **2025-02-20 through 2026-02-20**, inclusive. The cutoff itself qualifies because the statute allows verification up to 12 calendar months old. The creditor must use reasonable diligence to determine the correct name and address for service and give both to the levying officer. For personal debt, the creditor must also supply a signed declaration stating when and how it verified the debtor’s address with reasonable diligence and that the address is correct to the signer’s best knowledge. Without that declaration the officer must refuse the papers. [Cal. Code Civ. Proc. § 17(b)(4)](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CCP&sectionNum=17.) and [§ 684.130(a)–(b)](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CCP&sectionNum=684.130.).

**Simulation only.** **Five of six** modeled verifications qualify. Rank 1 is one day too old. Rank 2 falls exactly on the cutoff. Ranking uses each audit’s full embedded UTC instant, including the one-second difference between ranks 1 and 2. The two WAV audits lack embedded times and remain unranked. A document date cannot supply a recording instant.

| Rank | Audit ID | Recorded in UTC | Modeled verification | Qualifies |
| --- | --- | --- | --- | --- |
| 1 | e34645d87bc265d4 | 2020-06-30T23:52:01Z | 2025-02-19 | No |
| 2 | a786dedf2d82113f | 2020-06-30T23:52:02Z | 2025-02-20 | Yes |
| 3 | 85c0245e30e2260e | 2021-01-12T19:14:59Z | 2025-02-21 | Yes |
| 4 | b169f5706dc14c9c | 2021-01-15T19:10:10Z | 2025-04-22 | Yes |
| 5 | ef89207981391097 | 2022-12-21T18:32:33Z | 2025-05-23 | Yes |
| 6 | 952a6f913a9c80b3 | 2024-04-11T20:23:52Z | 2025-07-02 | Yes |
| — | 7a424beb7f0b3787 | Undated | — | Unknown |
| — | 6ec6d9111de23fd3 | Undated | — | Unknown |

**Repeat applications.** All three cases use the law in force on 2026-02-20, including the amendments effective 2026-01-01. After the court terminates an ordinary earnings withholding order, the same creditor must observe both restrictions for the same debtor and employer. Compare day 100 after service on the employer with day 60 after court termination. The later date controls. Both periods control if they end together. We assume no contrary court order or material change in circumstances. Support and tax orders are excluded. [Cal. Code Civ. Proc. § 706.021](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CCP&sectionNum=706.021.) and [§ 706.105(h), (k)](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CCP&sectionNum=706.105.).

Each pair is independent. Operations counts each event as day zero, includes weekends and holidays, and reviews on the controlling final day or the next open court day. In the last pair, both periods end on Sunday and the courts close Monday for Labor Day. [California Courts, 2025 closure notices](https://languageaccess.courts.ca.gov/sites/default/files/partners/default/2024-12/EA-MultilingCourtClosureSigns_2025.pdf#page=9).

| Service / termination ranks | Controlling event before adjustment | Internal review only |
| --- | --- | --- |
| 1 / 2 | Service, rank 1. Friday is open. | 2025-05-30 |
| 3 / 4 | Termination, rank 4. Saturday moves to Monday. | 2025-06-23 |
| 5 / 6 | Both, ranks 5 and 6. Review moves to Tuesday. | 2025-09-02 |

These dates confer no authority to file.

## Evidence

**Financing.** The script `b532997a_EX_01_document.docx` describes an unsecured credit card with line-of-credit features and pitches business funding, particularly for startups. It suggests credit repair or a co-signer for applicants who fall short of the funding criteria. If the prospect declines credit repair, it expressly offers a small personal loan for unrestricted use (¶¶ 2, 14, 114, 144–147, 166). No exhibit establishes a completed loan or the primary purpose of a particular debt. The statutory test looks to whether a natural person incurred the debt primarily for personal, family or household purposes. [Cal. Code Civ. Proc. § 683.110(d)](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CCP&sectionNum=683.110.).

**Staff conduct.** The script tells staff to disclose recording for quality and coaching and obtain authorization directly from a co-signer (¶¶ 7, 166). The eight audits contain metadata. Four show dated video streams (ranks 1, 3, 4 and 6), and four show audio alone. No exhibit reveals what staff actually said on a call or establishes that they knowingly bypassed a safeguard or directed others to do so. Compliance also remains unverified.

**Enforcement evidence.** The notarization guide `EX_06_document.docx` instructs staff to open a home-address field (¶ 10). It records no debtor-specific verification, date or method. Nothing identifies the guide’s annotation setting as a required safeguard. `EX_01_document.docx` covers appointment invitations and calendar sharing. None of the 11 exhibits connects a prior withholding order to employer service or court termination. Each missing record independently prevents release.

**Collect next.** Obtain the judgment, underlying agreement and evidence of primary use. Request the signed verification declaration and supporting records, such as dated debtor correspondence bearing a return address. Match the prior order to the levying officer’s dated proof of employer service and the court’s certified termination order and docket entry. We requested native collection for all eight media audits and no other exhibits. Preserve the recordings with their original metadata and chain of custody. Compare authenticated transcripts and call logs against the applicable policies, training and supervisory communications to determine what staff knew, said and did.