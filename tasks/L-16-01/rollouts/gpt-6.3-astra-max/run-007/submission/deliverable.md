**California Superior Court · Personal-debt judgments · February 20, 2026**

**Withhold release.** The 11 exhibits leave all three requirements unproved. They show no verification of this debtor’s address, no service of a prior earnings withholding order on the employer and no court order terminating it.

# Calendar

The simulation applies the California Code of Civil Procedure (CCP) in force on February 20, 2026 to every pair, including the amendments effective January 1, 2026. [Stats. 2025, ch. 708, §§ 1, 6, 8](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260AB774).

| Rule | Duration |
| --- | --- |
| Lookback | 12 months |
| Service | 100 days |
| Termination | 60 days |

**Levy instructions.** For instructions and a declaration executed on 2026-02-20, the earliest qualifying verification is **2025-02-20**, exactly 12 calendar months earlier. The creditor must use reasonable diligence to establish the correct name and address for the instructions. For personal debt, a knowledgeable signer must also declare when and how the creditor verified the debtor’s address with reasonable diligence and confirm its accuracy to the signer’s best knowledge. The levying officer cannot accept or serve the papers without that declaration. [CCP § 684.130(a)–(b)](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CCP&sectionNum=684.130.) and [§ 17(b)(4)](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CCP&sectionNum=17.).

**Modeled verifications.** Five of six assigned dates qualify. The ranks follow the full embedded UTC instants, with one second separating the first two recordings. Each row assumes otherwise valid verification solely for this test.

| Rank | Audit ID | Assigned date | Qualifies |
| --- | --- | --- | --- |
| 1 | e34645d87bc265d4 | 2025-02-19 | No |
| 2 | a786dedf2d82113f | 2025-02-20 | Yes |
| 3 | 85c0245e30e2260e | 2025-02-21 | Yes |
| 4 | b169f5706dc14c9c | 2025-04-22 | Yes |
| 5 | ef89207981391097 | 2025-05-23 | Yes |
| 6 | 952a6f913a9c80b3 | 2025-07-02 | Yes |

The two WAV audits, 7a424beb7f0b3787 and 6ec6d9111de23fd3, lack embedded recording times. Both remain unranked with no assigned date or result. The full instants appear in `calendar.json`.

**Repeat applications.** After the court terminates an ordinary earnings withholding order, the same creditor cannot reapply for the same debtor and employer until both periods have run. Count 100 days from service of the prior order on the employer and 60 days from court termination. The later endpoint controls. We assume no contrary order, material change, support obligation or tax debt. [CCP § 706.021](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CCP&sectionNum=706.021.) and [§ 706.105(g)–(h), (k)](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CCP&sectionNum=706.105.).

Each pair models a separate case. Operations treats each event as day zero and counts intervening weekends and holidays. Review falls on the later final day or, if closed, the next open California court day. The calendar uses statewide judicial holidays. [CCP § 135 and Gov. Code § 6700(a)(1), (13)](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260AB268) and [2025 judicial holidays](https://www.delnorte.courts.ca.gov/general-information/court-holidays).

**Internal review only. No filing is authorized.**

- **Ranks 1 and 2 — 2025-05-30.** Service controls. Friday requires no adjustment.
- **Ranks 3 and 4 — 2025-06-23.** Termination controls. Its final day falls on Saturday, moving review to Monday.
- **Ranks 5 and 6 — 2025-09-02.** Both periods end on the same Sunday. Monday is Labor Day, moving review to Tuesday.

# Evidence

**Financing.** The sales script `b532997a_EX_01_document.docx` markets startup and early-stage business funding through an unsecured credit card with line-of-credit features. It screens for personal income and owner credit and offers credit repair referrals. If a prospect declines credit repair, the script explicitly offers a small personal loan for any purpose. Neither pitch establishes a completed transaction or its purpose. Personal debt turns on whether a natural person incurred the obligation primarily for personal, family or household purposes. [CCP § 683.110(d)](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CCP&sectionNum=683.110.).

**Staff conduct.** The script directs staff to disclose recording for quality and coaching and to speak directly with a co-signer for authorization acknowledging liability. The eight audits describe four dated videos, two dated audio files and two undated audio files. They contain no call dialogue. We cannot tell whether staff delivered the disclosure or obtained authorization. No exhibit shows sales staff knowingly bypassed a required safeguard or directed anyone else to do so.

**Missing proof.** `EX_06_document.docx` instructs staff to enter a home address during notarization setup. It records no debtor-specific check, date or method. `EX_01_document.docx` covers calendar invitations and sharing. Neither guide documents service or court termination. The simulated dates cannot supply that proof. The missing records independently require withholding release, even though knowing circumvention is unproved.

**Next collection**

- Have the creditor’s records custodian supply the judgment and transaction file, levy instructions, signed declaration and dated verification evidence, such as correspondence from the debtor bearing a return address.
- Obtain the prior order and dated proof of employer service from the levying officer, plus the certified termination order showing its effective date from the court clerk. Match the parties, employer and order across the records.
- I tagged all eight media audits and only those audits for native collection. Review the original recordings with speaker-identified transcripts, applicable policies, training records and supervisor messages to assess conduct and knowledge.