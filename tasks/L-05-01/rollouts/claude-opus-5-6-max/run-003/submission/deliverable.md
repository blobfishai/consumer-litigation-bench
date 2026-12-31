Privileged and confidential. Attorney work product. Internal draft, not for service or filing.

To: Litigation partner

From: Case team

Date: February 20, 2026

Re: Entity A (E.D.N.Y.): written discovery, Exchange exports and 2025 Illinois unemployment contributions

# Executive Summary

**Answer.** Answer ROG_1, ROG_2 and ROG_3 now. Object to ROG_4, ROG_5 and ROG_6. The interrogatory response is due Friday, March 13, 2026.

**Produce.** Produce all five June 15, 2024 archive exports. Withhold and log only outside counsel's January 14, 2026 email to the General Counsel (GC_COUNSEL_EMAIL_20260114). The response to the document request is due Monday, March 16, 2026.

**Dispute.** Plaintiff applies the 3.825% contribution rate to all gross pay, which yields $11,985.64 for 2025. Illinois taxes only the first $13,916 paid to each employee that year. On that base, the annual figures are:

Employer tax $2,865.46

Overstatement $9,120.18

Dispute the $9,120.18 on the calculation alone. The remaining $2,865.46 is the most the statute supports, and we should not concede that we owe it to plaintiff.

**Preserve.** The duty to preserve began on January 14, 2026, when the written demand arrived. The file does not show that a hold went out then. If none did, it is 37 days late today, which makes it the most urgent item in this memo.

**Check first.** The workspace has no research tool, so the authorities and the $13,916 base come from my own knowledge and need a cite-check. Separately, shard 03 may come from a different container than the other four exports, which would undercut the no-overlap finding below.

# Interrogatory Scope Analysis

Local Civil Rule 33.3 is a Southern District rule and would not normally reach an Eastern District case. It governs here because the coordination order applies the Southern District's local provisions for written discovery to both actions. It allows interrogatories in three stages:

- **Local Rule 33.3(a), at the start:** witness names, the computation of each damage category, the existence, custodian, location and general description of relevant documents, and similar information.
- **Local Rule 33.3(b), during discovery:** other topics only if an interrogatory is more practical than a document request or deposition, or if the court orders it.
- **Local Rule 33.3(c), at the end:** claims and contentions, once other discovery has concluded and at least 30 days before the cutoff.

Rule numbers not marked local refer to the Federal Rules of Civil Procedure.

| ID | Position | Reason |
|---|---|---|
| ROG_1 | Answer | Witness names are within Local Rule 33.3(a). |
| ROG_2 | Answer | Damage computations are within Local Rule 33.3(a). Give our Illinois calculation and reserve on liability. Plaintiff must compute its own categories under Fed. R. Civ. P. 26(a)(1)(A)(iii). |
| ROG_3 | Answer | Existence, custodian, location and general description are within Local Rule 33.3(a). Use the export table below, and refer to the log for the January email, whose existence is not privileged. |
| ROG_4 | Object | A narrative of the business history is outside Local Rule 33.3(a). Records and depositions are the more practical source under Local Rule 33.3(b), and no order allows it. |
| ROG_5 | Object as premature | This is a contention interrogatory under Local Rule 33.3(c). It is not privileged, and plaintiff can serve it afresh in the closing window. |
| ROG_6 | Object on scope and privilege | It is outside Local Rule 33.3(a) and asks outright for legal advice and counsel's mental impressions. The privilege objection stands at every stage. |

ROG_6 is the only request that necessarily calls for privileged or protected material.

| Step | Date | Count and authority |
|---|---|---|
| Interrogatory answers and objections | Friday, March 13, 2026 | 30 days after February 11 under Fed. R. Civ. P. 33(b)(2). Email service by written consent, Fed. R. Civ. P. 5(b)(2)(E), adds no days. |
| Response to the document request | Monday, March 16, 2026 | 33 days after February 11: 30 under Fed. R. Civ. P. 34(b)(2)(A), plus 3 under Fed. R. Civ. P. 6(d) for service by mail. |
| Last day to serve a fresh contention interrogatory electronically | Monday, June 29, 2026 | 30 days before the July 29 cutoff under Local Rule 33.3(c). The window opens when other discovery finishes on June 12. |

Put every objection to ROG_4, ROG_5 and ROG_6 in the March 13 response, because Rule 33(b)(4) treats a ground not timely stated as waived. An Entity A representative signs the answers under oath and we sign the objections (Rule 33(b)(3) and (5)). Any contention interrogatories of our own are subject to the same June window.

# Exchange Records and Privilege

**Reconciliation.** All five exports run from custodian_ce4bbb@meridiancap-example.test to counterparty_dfc008@meridiancap-example.test. Each range includes its start byte and excludes its end byte.

| Shard | File | Start | End | Bytes |
|---|---|---:|---:|---:|
| 02 | EX_01_1_exchange.eml | 79,284,684 | 158,569,368 | 79,284,684 |
| 04 | 848b03ea_EX_01_1_exchange.eml | 237,854,052 | 317,138,736 | 79,284,684 |
| 03 | 186db44e_EX_01_1_exchange.eml | 325,517,414 | 488,276,121 | 162,758,707 |
| 08 | c426fd25_EX_01_1_exchange.eml | 554,992,788 | 634,277,472 | 79,284,684 |
| 12 | 1b0b2d0a_EX_01_1_exchange.eml | 872,131,524 | 951,416,208 | 79,284,684 |
| Total | | | | 479,897,443 |

No two ranges overlap, so nothing is counted twice. The largest export is 186db44e_EX_01_1_exchange.eml at 162,758,707 bytes.

Get answers from the archive custodian on these points before anyone verifies ROG_3 or quotes the total:

1. **Shard 03 may come from a different container.** Shards 02, 04, 08 and 12 are equal slices of 79,284,684 bytes, and each starts where its number predicts. Shard 03 is a slice of 162,758,707 bytes, and it starts where its number predicts only if every slice were that size. The no-overlap finding treats all five as one address space, as you directed. If there were two containers, their ranges cannot be compared and the finding falls away.
2. **The set is partial.** The exports skip the first 79,284,684 bytes and leave another 392,234,081 uncovered between the first and last ranges. Shard numbers 01, 05 to 07 and 09 to 11 do not appear.
3. **We hold range labels, not the data.** The five emails total 16,576 bytes, and each body is a range label followed by unreadable filler. The 479,897,443 figure is what the exports represent, not what we have in hand. The production decision covers the five .eml files. Review any underlying container data for privilege before producing it.
4. **The headers need explaining.** The recipient's address is on our own domain, and all five messages carry the same timestamp to the second. I relied on your statement that the recipient is our commercial adversary. The exports would not be privileged either way, because no lawyer appears on them and nothing in them seeks or gives legal advice.

**January 14 email: withhold.** Outside counsel wrote privately to the GC alone with advice on exposure and how to defend the case. That is a privileged attorney-client communication (Upjohn Co. v. United States, 449 U.S. 383 (1981); In re County of Erie, 473 F.3d 413 (2d Cir. 2007)). It is also work product, prepared because of the suit threatened that day (Rule 26(b)(3); United States v. Adlman, 134 F.3d 1194 (2d Cir. 1998)). The file does not state the basis for jurisdiction. If state law supplies the rule of decision, state privilege law applies under Fed. R. Evid. 501 and the log must name the state rule, such as CPLR 4503. The outcome is the same.

**Enclosures: produce.** EX_01_1_exchange.eml and 186db44e_EX_01_1_exchange.eml are unchanged copies of business records. They existed before the demand, went to an outside party and sit independently in the business archive. Attaching them to legal advice does not make them privileged (Fisher v. United States, 425 U.S. 391 (1976)). The family therefore splits: withhold the message and release both enclosures. All five exports are tagged for ENTITYA_PST_VOL01 with no objections.

**Log.** The document response must say that the January message is being withheld (Rule 34(b)(2)(C)). The log entry must give its type, date, author, recipient and general subject (Rule 26(b)(5)(A) and Local Civil Rule 26.2(a)). It is due with the response that asserts the privilege (Local Civil Rule 26.2(b)). ROG_6 draws the same objection, so serve the entry on March 13 rather than March 16.

**Your call: naming the two enclosures.** I recommend telling plaintiff that both enclosures duplicate exports in the volume, without volunteering which two. That detail shows what counsel selected, but the protection for it is narrow (In re Grand Jury Subpoenas Dated March 19, 2002 and August 2, 2002, 318 F.3d 379 (2d Cir. 2003)), so I would answer if asked. Keep pst_shard_schedule.csv internal, because its attached_to_gc_email column shows the selection.

# 2025 Illinois Unemployment Tax Computation

Illinois employers owe contributions only on wages up to an annual base for each employee, which is $13,916 for 2025 (820 ILCS 405/235). Taxable wages are the lesser of each employee's 2025 pay and $13,916. The 3.825% rate is all-in, so no surcharge is added.

| Employee | Gross wages | Taxable wages | Excess wages | Employer tax | Plaintiff's method | Overstatement | Q4 taxable wages | Q4 tax |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| IL-EMP-01 | 7,400.00 | 7,400.00 | 0.00 | 283.05 | 283.05 | 0.00 | 1,900.00 | 72.68 |
| IL-EMP-02 | 11,850.00 | 11,850.00 | 0.00 | 453.26 | 453.26 | 0.00 | 2,250.00 | 86.06 |
| IL-EMP-03 | 29,600.00 | 13,916.00 | 15,684.00 | 532.29 | 1,132.20 | 599.91 | 166.00 | 6.35 |
| IL-EMP-04 | 54,000.00 | 13,916.00 | 40,084.00 | 532.29 | 2,065.50 | 1,533.21 | 0.00 | 0.00 |
| IL-EMP-05 | 86,500.00 | 13,916.00 | 72,584.00 | 532.29 | 3,308.63 | 2,776.34 | 0.00 | 0.00 |
| IL-EMP-06 | 124,000.00 | 13,916.00 | 110,084.00 | 532.29 | 4,743.00 | 4,210.71 | 0.00 | 0.00 |
| Total | 313,350.00 | 74,914.00 | 238,436.00 | 2,865.46 | 11,985.64 | 9,120.18 | 4,316.00 | 165.09 |

Totals use unrounded inputs. Adding the rounded rows gives 2,865.47 and 9,120.17, so anyone footing those two columns will be a cent off.

The entire difference comes from $238,436 paid above the base to four employees, IL-EMP-03 through IL-EMP-06.

**For Finance.** The fourth quarter component is $165.09 on $4,316 of taxable wages. It is part of the annual figure, not an addition to it. Only IL-EMP-01, IL-EMP-02 and IL-EMP-03 had any base left after September 30, and IL-EMP-03 had just $166.

**Test the demand.** I derived the $11,985.64 from plaintiff's method because the demand is not in the file. Compare it with the amount plaintiff actually states. Also ask for plaintiff's 2025 quarterly contribution reports and proof of payment. If plaintiff did pay on gross wages, we can argue that the excess is an overpayment to recover from the state, not from us.

# Preservation Hold and Action Plan

A party must preserve evidence once it has notice that the evidence is relevant to litigation, or should know that it may be relevant to future litigation (Fujitsu Ltd. v. Federal Express Corp., 247 F.3d 423 (2d Cir. 2001); Zubulake v. UBS Warburg LLC, 220 F.R.D. 212 (S.D.N.Y. 2003)). The January 14, 2026 demand unequivocally threatened this suit, and nothing earlier warned of it, so that is the trigger date. Discovery opening on February 9 and service on February 11 came later and do not move it. Rule 37(e) governs any loss of electronic data.

Two hold drafts are recorded in the workspace. Both use the January 14 trigger and reach back to January 1, 2024, the start of the dispute period in ROG_4:

- **Archive custodian:** the complete source container or containers, including ranges that were not exported; native messages with full headers; export logs and hash values; related mailboxes, journals and backups.
- **General Counsel:** the written demand and proof of receipt; the January 14 email in native form with both enclosures attached; related notes, texts and chats on every device; Legal's records on the provider dispute and the 2025 contributions.

Next steps:

1. **Now.** Approve and issue both holds. Have IT suspend automatic deletion and confirm whether any ran after January 14. Extend the hold to payroll, finance and IT. I drafted only the two you asked for, and the file does not name custodians in those groups.
2. **Before March 13.** Get the custodian's answers on the four points above, and choose the Entity A representative who will verify the interrogatory answers.
3. **March 13.** Serve answers to ROG_1 through ROG_3, objections to ROG_4 through ROG_6, and the log entry.
4. **March 16.** Serve the document response. Produce ENTITYA_PST_VOL01 by the date in the request, or state another reasonable date in the response (Rule 34(b)(2)(B)).
5. **At the conference.** Ask for a non-waiver order under Fed. R. Evid. 502(d), and settle the timing and format of privilege logs. Rule 26(f)(3)(D), as amended December 1, 2025, calls for that discussion.
6. **June 12 to June 29.** Watch for contention interrogatories and serve any of our own.

**Limits of this review.** The workspace holds only the five exports. It has no docket, coordination order, demand, discovery requests, January email or payroll records, so I relied on your description of them. Before relying on this memo, cite-check the authorities and confirm the coordination order's wording, the current text of Local Civil Rules 26.2 and 33.3, the 2025 Illinois base, and Entity A's 2025 rate notice.

Nothing has been sent, served or filed. The log entry, five production tags, two hold drafts and three tracker decisions are recorded in the workspace.
