# Executive Summary

Privileged and confidential attorney work product. Internal draft as of February 20, 2026. Nothing has been sent.

**Interrogatories.** Answer ROG_1, ROG_2 and ROG_3, and object to ROG_4, ROG_5 and ROG_6. Answers and objections are both due Friday, March 13, 2026.

**Documents.** Respond to the document request by Monday, March 16, 2026. Produce all five June 2024 exports. Withhold and log outside counsel's January 14, 2026 message to the GC.

**Amount to dispute.** Contest $9,120.18 of the $11,985.64 plaintiff claims for 2025 Illinois unemployment contributions. Illinois taxes only the first $13,916 paid to each employee in 2025, and plaintiff applied the rate to all gross pay. The annual figures are:

Employer tax $2,865.46

Overstatement $9,120.18

The fourth quarter accounts for $165.09 of the annual contribution.

**Preservation.** The duty to preserve attached on January 14, 2026. Hold notices for the archive custodian and the GC are drafted and should issue now.

**Two points to settle before the conference.** Plaintiff's requests refer to a message that went only to the GC, and we need to know how plaintiff learned of it. Separately, the five exports are parts of an Exchange container, not a complete mailbox, and we should not describe them as complete.

# Interrogatory Scope Analysis

Local Civil Rule 33.3 is a Southern District rule and would not ordinarily apply in the Eastern District. It governs here because the coordination order puts both actions under the Southern District's local provisions for written discovery. At the commencement of discovery, Local Rule 33.3(a) limits interrogatories to witness names, the computation of each category of damage, and the existence, custodian, location and general description of relevant documents, or similar information.

| Request | Response | Reason |
|---|---|---|
| ROG_1 | Answer | Witness names are within Local Rule 33.3(a). |
| ROG_2 | Answer | Damage computations are within Local Rule 33.3(a). Give our computation of the Illinois contribution. Plaintiff must compute its other categories itself (Fed. R. Civ. P. 26(a)(1)(A)(iii)). |
| ROG_3 | Answer | The existence, custodian, location and description of documents are within Local Rule 33.3(a). |
| ROG_4 | Object | A narrative of the business dispute is outside Local Rule 33.3(a). Local Rule 33.3(b) does not save it, because records and depositions are the more practical source. |
| ROG_5 | Object as premature | It asks for contentions, which Local Rule 33.3(c) defers until other discovery is finished. |
| ROG_6 | Object | It is outside Local Rule 33.3(a). It also necessarily calls for privileged advice and counsel's mental impressions (*Hickman v. Taylor*, 329 U.S. 495 (1947)). It is the only request barred on that ground. |

**Interrogatory responses are due March 13, 2026.** Plaintiff served by email on February 11 with written consent. Fed. R. Civ. P. 33(b)(2) allows 30 days, and Rule 6(d) adds nothing for electronic service under Rule 5(b)(2)(E). An Entity A officer or agent must sign the answers under oath, and objections not stated on time are waived unless the court finds good cause (Rule 33(b)(1)(B), (b)(3)-(5)).

**The document response is due March 16, 2026.** Plaintiff mailed this request the same day, and service was complete on mailing (Rule 5(b)(2)(C)). Rule 34(b)(2)(A) allows 30 days and Rule 6(d) adds three for mail, for a total of 33.

**The last day to serve a contention interrogatory is June 29, 2026.** Local Rule 33.3(c) requires service at least 30 days before the July 29 discovery cutoff. The window runs from the close of other discovery on June 12 to June 29, for our contention interrogatories as well as plaintiff's. Answers to a set served electronically on June 29 would fall due on the cutoff itself, so ours should go out earlier in the window.

# Exchange Records and Privilege

**Withhold the January message.** Outside counsel sent it in confidence to the GC alone to give legal advice, so it is privileged (*Upjohn Co. v. United States*, 449 U.S. 383 (1981)). It is also work product, because counsel wrote it on account of the suit threatened that day (Fed. R. Civ. P. 26(b)(3); *United States v. Adlman*, 134 F.3d 1194 (2d Cir. 1998)).

**Release its enclosures.** The two enclosures, EX_01_1_exchange.eml and 186db44e_EX_01_1_exchange.eml, call for the opposite decision. They are unchanged copies of June 2024 business emails already sent to our commercial adversary. Pre-existing documents do not become privileged by passing through counsel's hands (*Fisher v. United States*, 425 U.S. 391 (1976)).

**Produce from the archive.** Produce all five exports from the business archive, not the GC's mailbox, and do not tell plaintiff which two counsel enclosed. Plaintiff gets every export either way. Counsel's selection may itself be opinion work product, though the Second Circuit protects selection only narrowly (*In re Grand Jury Subpoenas Dated March 19, 2002 and August 2, 2002*, 318 F.3d 379 (2d Cir. 2003)). The log entry says the enclosures are being produced but does not name them. The `attached_to_gc_email` column in pst_shard_schedule.csv does identify them, so keep that file internal.

**Have the log entry ready by March 13.** Local Civil Rule 26.2(b), which applies in both districts, requires the log information with the written response. Our ROG_6 objection already asserts privilege over this message, so the entry is needed three days before the document response. The document response must also state that the message is being withheld (Rule 34(b)(2)(C)).

**Reconciliation.** All five exports are dated June 15, 2024 and went from custodian_ce4bbb@meridiancap-example.test to counterparty_dfc008@meridiancap-example.test. Together they represent 479,897,443 bytes.

| Export | Shard | Start byte | End byte (excluded) | Bytes |
|---|---|---:|---:|---:|
| EX_01_1_exchange.eml | 02 | 79,284,684 | 158,569,368 | 79,284,684 |
| 848b03ea_EX_01_1_exchange.eml | 04 | 237,854,052 | 317,138,736 | 79,284,684 |
| 186db44e_EX_01_1_exchange.eml | 03 | 325,517,414 | 488,276,121 | 162,758,707 |
| c426fd25_EX_01_1_exchange.eml | 08 | 554,992,788 | 634,277,472 | 79,284,684 |
| 1b0b2d0a_EX_01_1_exchange.eml | 12 | 872,131,524 | 951,416,208 | 79,284,684 |
| Total | | | | 479,897,443 |

The ranges do not overlap. The largest export is 186db44e_EX_01_1_exchange.eml, at 162,758,707 bytes.

**What we cannot yet tell plaintiff or the court:**

- *That the set is complete.* The ranges leave 471,518,765 bytes uncovered below the highest offset, and shard numbers 01, 05 to 07 and 09 to 11 are absent. The ROG_3 answer should describe the exports as partial.
- *That we have collected 480 MB.* The byte figures are the ranges the emails describe. The five files themselves total 16,576 bytes and hold a range label followed by repeated characters, with no readable content. The vendor needs to locate the underlying container.
- *That all five came from one container.* Shards 02, 04, 08 and 12 each end at the shard number times 79,284,684. Shard 03 ends at three times 162,758,707, which suggests a separate export job or container. I treated all five as one address space, as you instructed, and the no-overlap finding depends on that.
- *That the recipient is outside Entity A.* The recipient's address uses the same domain as the custodian and the GC. I relied on the file's statement that the exports went to our adversary, and the client should confirm it. The exports would not be privileged either way.

# 2025 Illinois Unemployment Tax Computation

The 2025 Illinois taxable wage base is $13,916 per employee. Section 235 of the Illinois Unemployment Insurance Act (820 ILCS 405/235) excludes from taxable wages anything an employer pays an employee above that amount during the calendar year. Plaintiff applied Entity A's 3.825% rate to all gross pay instead. The rate is all-in, so nothing is added to it. Amounts below are in USD.

| Employee | Gross wages | Taxable wages | Employer tax | Plaintiff's figure | Overstated | Q4 taxable | Q4 tax |
|---|---:|---:|---:|---:|---:|---:|---:|
| IL-EMP-01 | 7,400 | 7,400 | 283.05 | 283.05 | 0.00 | 1,900 | 72.68 |
| IL-EMP-02 | 11,850 | 11,850 | 453.26 | 453.26 | 0.00 | 2,250 | 86.06 |
| IL-EMP-03 | 29,600 | 13,916 | 532.29 | 1,132.20 | 599.91 | 166 | 6.35 |
| IL-EMP-04 | 54,000 | 13,916 | 532.29 | 2,065.50 | 1,533.21 | 0 | 0.00 |
| IL-EMP-05 | 86,500 | 13,916 | 532.29 | 3,308.63 | 2,776.34 | 0 | 0.00 |
| IL-EMP-06 | 124,000 | 13,916 | 532.29 | 4,743.00 | 4,210.71 | 0 | 0.00 |
| Total | 313,350 | 74,914 | 2,865.46 | 11,985.64 | 9,120.18 | 4,316 | 165.09 |

Annual tax is 3.825% of $74,914 in taxable wages. Plaintiff's figure is 3.825% of $313,350 in gross wages. The overstatement is 3.825% of the $238,436 paid above the wage base. Rows are rounded individually and totals use unrounded inputs, so the employer tax and overstatement columns each foot one cent away from the total shown.

**Fourth quarter.** Contributions accrue on wages when paid (820 ILCS 405/1400), so pay uses up the wage base in date order. IL-EMP-04, IL-EMP-05 and IL-EMP-06 passed it by September 30 and add nothing. IL-EMP-03 had $166 left. IL-EMP-01 and IL-EMP-02 never reached it, so all of their fourth-quarter pay is taxable.

**At the conference.** We can say that the 2025 Illinois contribution could not exceed $2,865.46 even if Entity A is liable for it. These figures test plaintiff's arithmetic and concede nothing on liability, and the ROG_2 answer should say so.

# Preservation Hold and Action Plan

The duty to preserve attached when the January 14, 2026 demand unequivocally threatened this suit. There was no earlier warning (*Fujitsu Ltd. v. Federal Express Corp.*, 247 F.3d 423 (2d Cir. 2001); Fed. R. Civ. P. 37(e)). The archive custodian's draft notice covers the whole container, including ranges not yet exported, and does not mention the January message. The GC's draft covers the demand, the complete January family and the legal files. The file does not show that any hold has issued, and 37 days have passed since the demand.

| When | Action |
|---|---|
| Now | Issue both holds, suspend auto-delete, and ask IT what has been deleted since January 14. |
| Now | Ask the GC whether the January message or its contents reached anyone else. The document request asks for that message with its attachments, and ROG_6 refers to counsel's selection of exports and advice to the GC. If it was disclosed, prompt recovery matters to waiver (see Fed. R. Evid. 502(b); Rule 26(b)(5)(B)). |
| Now | Identify who holds the payroll and finance records. They need a hold too. I drafted only the two you asked for. |
| At the conference | Propose a Fed. R. Evid. 502(d) order and settle the timing and method of privilege logging. Rules 16(b)(3)(B)(iv) and 26(f)(3)(D), as amended December 1, 2025, cover both topics. |
| By March 13, 2026 | Get witness names from the client, because the file has only email addresses. Serve verified answers to ROG_1 to ROG_3, objections to ROG_4 to ROG_6, and the log entry. |
| By March 16, 2026 | Serve the document response, produce the five exports as ENTITYA_PST_VOL01, and state that the January message is withheld. |
| June 12 to June 29, 2026 | Serve our contention interrogatories. |

**Still to verify.** I had no legal research access, so every authority here and the $13,916 wage base need a cite-check before we file or quote them. I have not seen the coordination order and relied on your description of it. The file does not state the basis for federal jurisdiction. In a diversity case, state law governs the attorney-client claim (Fed. R. Evid. 501) and the log must name the state rule (Local Civil Rule 26.2(a)(1)). I expect the same result either way.