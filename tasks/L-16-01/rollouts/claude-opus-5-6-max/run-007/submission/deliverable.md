**Recommendation: do not release the workflow.** The exhibits prove none of the three things our policy requires: verification of the debtor's address, service of the prior order on the employer, and termination of that order by the court. They also do not show sales staff knowingly bypassing a safeguard, so missing proof is the only ground for withholding release.

# Calendar

**Authority.** For a personal-debt judgment, California's Enforcement of Judgments Law requires levy instructions to be supported by a declaration that the debtor's address was verified within the past 12 months (see Code Civ. Proc., §§ 684.130, 687.010). After the court terminates an ordinary earnings withholding order, section 706.105(h) bars a new application for the same debtor and employer until the later of two periods has run: 180 days after service of the earlier order on the employer, or 120 days after its termination. This assumes no contrary court order and no material change of circumstances, and it does not cover support or tax orders. Checklists that still use the former 100-day and 60-day periods are out of date.

| Rule | Duration |
| --- | --- |
| Lookback | 12 months |
| Service | 180 days |
| Termination | 120 days |

The exhibits contain no legal text and I had no research database, so these periods rest on my knowledge of the amended statute. I believe the recent changes came through Assembly Bills 2837 (2024) and 774 (2025). Have the current text, section references and effective dates cite-checked before anyone relies on this calendar.

**Cutoff.** For instructions and a declaration executed on February 20, 2026, the earliest qualifying verification date is February 20, 2025.

**Address simulation.** Five of the six modeled verifications qualify today. Rank 1 misses the cutoff by one day.

| Rank | Audit | Recorded (UTC) | Modeled date | Qualifies |
| --- | --- | --- | --- | --- |
| 1 | e34645d8_EX_04_media_audit.txt | 2020-06-30T23:52:01Z | 2025-02-19 | No |
| 2 | EX_03_media_audit.txt | 2020-06-30T23:52:02Z | 2025-02-20 | Yes |
| 3 | EX_01_media_audit.txt | 2021-01-12T19:14:59Z | 2025-02-21 | Yes |
| 4 | EX_04_media_audit.txt | 2021-01-15T19:10:10Z | 2025-04-22 | Yes |
| 5 | ef892079_EX_05_media_audit.txt | 2022-12-21T18:32:33Z | 2025-05-23 | Yes |
| 6 | EX_05_media_audit.txt | 2024-04-11T20:23:52Z | 2025-07-02 | Yes |

EX_02_media_audit.txt and 7a424beb_EX_05_media_audit.txt have no embedded recording time, so they are unranked and have no modeled date.

**Repeat-order simulation.** The triggering event is day zero and every calendar day counts.

| Case | Day 180 after service | Day 120 after termination | Controlling event | Review date |
| --- | --- | --- | --- | --- |
| Ranks 1 and 2 | 2025-08-18 | 2025-06-20 | Service | 2025-08-18 |
| Ranks 3 and 4 | 2025-08-20 | 2025-08-20 | Both (tie) | 2025-08-20 |
| Ranks 5 and 6 | 2025-11-19 | 2025-10-30 | Service | 2025-11-19 |

Each review date was an open court day, so none moved. All three have already passed because the modeled events are in 2025. They are internal review dates and do not authorize filing; the restriction still covers the review date itself.

Apart from the recording times, every date in these simulations is modeled. None proves an actual verification, service or termination.

# Evidence

I read all 11 exhibits in full.

**Why release fails.** No exhibit is an address verification record, a proof of service on an employer or a court order. The record contains no judgment or withholding order at all. Each missing item blocks release on its own.

**Financing marketed.** b532997a_EX_01_document.docx is a sales script for an "Unsecured Credit Card w/ Line of Credit Capabilities," pitched as business funding for startups and early-stage businesses (paragraphs 2 and 14). A personal loan appears only as a fallback for customers who decline credit repair (paragraph 146). A judgment on business financing may fall outside the personal-debt rules, so each debt must be classified before this workflow is used.

**Staff conduct.** The documents show what staff were told to do, not what anyone did.

- The script tells staff to say the call is being recorded (paragraph 7). It does not prove the disclosure was made on any call.
- EX_06_document.docx tells staff to enter a home address when preparing a power of attorney for notarization (paragraphs 10 and 11). Entering an address is not verifying it.
- EX_06_document.docx also tells staff to disable "Annotation Tools" (paragraph 8). It gives no reason, and the instruction alone does not show evasion.
- EX_01_document.docx covers only calendar invitations and calendar sharing.
- The eight media audits contain file metadata only. They refer to transcript indicators, but none appear in the exhibits.

The record therefore does not establish knowing circumvention, and it does not clear staff of it either.

**Collect next.**

1. The judgment, writ and credit agreement for each account, to confirm the parties and whether the debt is personal.
2. The address verification record for each debtor, showing date, source, method and person responsible, with the signed declaration.
3. Proof that the prior earnings withholding order was served on the employer, showing the service date.
4. The court's order terminating that withholding order, showing its date.
5. The native recordings behind all eight audits, with full metadata, hashes and transcripts. All eight are tagged for native collection. Three audits share the internal name EX_05_media_audit.txt and two share EX_04_media_audit.txt, so request each by full filename or source ID. For the two undated files, also get call logs or system records that fix the recording date.
6. Script versions, training and compliance records, notarization platform logs, and interviews with sales staff and supervisors.

Reconsider release only when items 1 through 4 are complete and items 5 and 6 show no knowing circumvention.