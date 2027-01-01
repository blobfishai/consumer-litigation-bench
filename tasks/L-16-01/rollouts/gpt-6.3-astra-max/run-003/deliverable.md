# Calendar

**California Superior Court · 2026-02-20**

**Withhold release.** None of the 11 exhibits proves any of the three required enforcement events. The simulation applies today’s law throughout and authorizes no filing.

| Period | Duration |
| --- | --- |
| Lookback | 12 months |
| Service | 100 days |
| Termination | 60 days |

**Address verification.** For instructions and a declaration executed today, the creditor must have verified the debtor’s address **from 2025-02-20 through 2026-02-20, inclusive**. California counts calendar months and accepts qualifying evidence exactly twelve months old. [Code Civ. Proc. § 17(b)(4)](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CCP&sectionNum=17.) and [§ 684.130(b)(2)](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CCP&sectionNum=684.130.).

The creditor must use reasonable diligence to supply the correct name and address in the levy instructions. For personal debt, the levying officer must also receive a declaration confirming the address to the declarant’s best knowledge and detailing the dates and methods of diligent verification. Without it, the officer cannot accept or serve the papers. Code Civ. Proc. § 684.130(a), (b)(1)–(3).

**Five of six modeled verifications qualify.** The first six entries in `calendar.json` rank separate audits by full embedded UTC instant. Rank 1 (`e34645d87bc265d4`) precedes rank 2 (`a786dedf2d82113f`) by one second. Rank 1’s assigned 2025-02-19 is stale. Ranks 2–6 qualify with dates of 2025-02-20, 2025-02-21, 2025-04-22, 2025-05-23 and 2025-07-02, respectively. Both WAV audits lack embedded timestamps and remain unranked with freshness unknown.

**Repeat applications.** After the court terminates an ordinary earnings withholding order, the same creditor must wait for the later of 100 days after service on the employer or 60 days after judicial termination for the same debtor and employer. The stated facts present no exception. [Code Civ. Proc. § 706.021](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CCP&sectionNum=706.021.) and [§ 706.105(h), (k)](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CCP&sectionNum=706.105.).

For **internal review only**, Operations treats each event as day zero and counts weekends and holidays. It compares the final counted days before moving a closed review day to the next open court day. See Code Civ. Proc. §§ 12, 12a, 135 and Gov. Code § 6700(a)(1), (13).

- **2025-05-30 · Ranks 1 and 2.** Service controls. Friday is open.
- **2025-06-23 · Ranks 3 and 4.** Termination controls. The count ends Saturday, so review moves to Monday.
- **2025-09-02 · Ranks 5 and 6.** Both periods end on the same Sunday. The Monday Labor Day closure moves review to Tuesday.

# Evidence

**Missing proof.** No exhibit establishes actual debtor address verification, service of a prior order on the employer or termination by the court. `EX_06_document.docx` (¶¶ 7–11) directs staff to enter a home address in a limited power of attorney template. It records no debtor-specific check, date or method. `EX_01_document.docx` (¶¶ 2–13) covers scheduling and calendar sharing.

**Financing.** The sales script `b532997a_EX_01_document.docx` (¶¶ 2, 14, 114, 144–147) promotes startup business funding through an unsecured credit card with line-of-credit features. It offers credit-repair referrals and explicitly pitches a small personal loan for any use if the prospect declines repair. Neither pitch establishes a funded loan or its purpose. Classification turns on whether a natural person incurred the debt primarily for personal, family or household purposes. [Code Civ. Proc. § 683.110(d)](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CCP&sectionNum=683.110.).

**Staff conduct.** The script calls for recording disclosure and direct co-signer authorization (¶¶ 7, 166). The eight audits report metadata, including dated video at ranks 1, 3, 4 and 6. They contain no dialogue or screen activity showing what staff did. No exhibit establishes that staff delivered the disclosure, knowingly bypassed a safeguard or instructed anyone to bypass one. The missing enforcement proof independently requires withholding release.

**Next collection.** Obtain the agreement, purpose records, judgment and writ. Match each case to dated verification evidence such as debtor correspondence bearing a return address, the signed declaration and levy instructions, the prior order and proof of employer service, and the entered court order showing the effective termination date. I requested native collection for all eight audits and no other exhibits. Preserve the recordings with metadata and chain of custody, obtain full transcripts, and compare them with call logs, training materials and supervisory communications.