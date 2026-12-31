**Privileged and confidential. Attorney work product. Internal draft, not for service.**

**To:** Litigation partner

**From:** Case team

**Date:** February 20, 2026

**Re:** Entity A: discovery responses, Exchange exports and the 2025 Illinois unemployment contribution claim

# Executive Summary

- **Interrogatories.** Answer ROG_1, ROG_2 and ROG_3 and object to ROG_4, ROG_5 and ROG_6, in one response served by Friday, March 13, 2026.
- **Document request.** Respond by Monday, March 16, 2026. Produce all five Exchange exports. Withhold and log only outside counsel's January 14, 2026 message to the general counsel.
- **Unemployment contribution claim.** Dispute $9,120.18 of the $11,985.64 claimed. Plaintiff applied the rate to all gross pay, but Illinois taxed only the first $13,916 paid to each employee in 2025. The fourth quarter accounts for $165.09 of the annual liability.
- **Preservation.** The duty began on January 14, 2026. Two hold notices are drafted and need your approval before they go out.
- **Caution for the conference.** Do not describe the Exchange collection as complete. The exports are numbered segments ("shards") of a larger archive. The five we have do not overlap, but seven numbers are skipped and about half of the address range is not represented.

Annual figures for the contribution claim:

Employer tax $2,865.46

Overstatement $9,120.18

# Interrogatory Scope Analysis

Local Civil Rule 33.3 is limited by its terms to the Southern District and would not ordinarily apply in this court. It applies here because the coordination order puts both actions under the Southern District's local provisions for written discovery. At the commencement of discovery, Local Civil Rule 33.3(a) limits interrogatories to the names of witnesses, the computation of each category of damage, and the existence, custodian, location and general description of relevant documents.

| Request | Response | Reason |
|---|---|---|
| ROG_1 | Answer | Witness names are within Local Civil Rule 33.3(a). |
| ROG_2 | Answer | Damage computations are within Local Civil Rule 33.3(a). Give our rebuttal computation below without conceding liability. Plaintiff must still compute and prove its own damages (Fed. R. Civ. P. 26(a)(1)(A)(iii)). |
| ROG_3 | Answer | The existence, custodian, location and description of documents are within Local Civil Rule 33.3(a). Disclose that the January 14 message exists and is withheld, but do not describe the advice. |
| ROG_4 | Object | A narrative history is outside Local Civil Rule 33.3(a). Local Civil Rule 33.3(b) allows it later only by court order or if an interrogatory is more practical than a document request or deposition. Records and depositions are readily available, so it is not. |
| ROG_5 | Object as premature | Contention interrogatories wait until other discovery ends (Local Civil Rule 33.3(c)). This is a timing objection, not a privilege objection. Rule 33(a)(2) allows contention interrogatories at the proper stage. |
| ROG_6 | Object | It is outside Local Civil Rule 33.3(a), and it necessarily asks for privileged advice and counsel's mental impressions (Rule 26(b)(3)(B)). It is the only request that privilege bars at every stage. |

| Deadline | Count | Last day |
|---|---|---|
| Interrogatory answers and objections (emailed February 11 with written consent) | 30 days under Rule 33(b)(2). Rule 6(d) adds nothing for electronic service under Rule 5(b)(2)(E). | Friday, March 13, 2026 |
| Document response (mailed February 11; service complete on mailing under Rule 5(b)(2)(C)) | 30 days under Rule 34(b)(2)(A) plus 3 under Rule 6(d), 33 in total | Monday, March 16, 2026 |
| New contention interrogatories, served electronically | At least 30 days before the July 29, 2026 cutoff under Local Civil Rule 33.3(c) | Monday, June 29, 2026 |

The scope objections must still be served on time. A late objection is waived unless the court excuses it (Rule 33(b)(4)). An Entity A representative must sign the answers under oath, and counsel signs the objections (Rule 33(b)(3) and (5)).

The window for contention interrogatories, ours and plaintiff's, opens when other discovery ends on June 12 and closes on June 29. Answers to a set emailed on June 29 fall due on July 29, the cutoff itself, and mailing would push them past it. To leave room for follow-up, serve ours on Monday, June 15.

# Exchange Records and Privilege

**The January 14 family is split.** The message and its enclosures call for different treatment.

- **Message (GC_COUNSEL_EMAIL_20260114): withhold in full and log.** Outside counsel gave legal advice in confidence to the general counsel alone, so the attorney-client privilege applies (*Upjohn Co. v. United States*, 449 U.S. 383 (1981)). It was written because of the suit threatened that day, so it is also work product (Rule 26(b)(3); *United States v. Adlman*, 134 F.3d 1194 (2d Cir. 1998)).
- **Enclosures (EX_01_1_exchange.eml and 186db44e_EX_01_1_exchange.eml): produce.** They are unchanged copies of 2024 business records that went to the adversary and are held independently in the archive. Attaching them to counsel's email does not make them privileged (*Fisher v. United States*, 425 U.S. 391, 403-04 (1976)).

**Production.** Produce all five exports in native form as ENTITYA_PST_VOL01, with no objections. The response must say that the January 14 message is being withheld (Rule 34(b)(2)(C)).

**Log.** Local Civil Rule 26.2 requires the log details with the response that asserts the privilege. We assert it against ROG_6 on March 13, so serve the entry then and again on March 16. It should give the date, document type, author, sole recipient, general subject and both grounds (see also Rule 26(b)(5)(A)). The file does not state the basis for jurisdiction. If state law supplies the rule of decision, state privilege law governs (Fed. R. Evid. 501) and the log must name the state rule, which in New York is CPLR 4503.

**Counsel's selection.** Which two exports counsel chose to enclose may hint at counsel's thinking. The Second Circuit protects that kind of selection only narrowly (*In re Grand Jury Subpoenas Dated March 19, 2002 & August 2, 2002*, 318 F.3d 379 (2d Cir. 2003)), and it is no reason to withhold the exports themselves. State in the response that the enclosures are among the five exports produced, without volunteering which two. The attached_to_gc_email column in pst_shard_schedule.csv is internal, so remove it before sharing that schedule.

**Reconciliation.** All five exports are dated June 15, 2024 and went from custodian_ce4bbb@meridiancap-example.test to counterparty_dfc008@meridiancap-example.test. The ranges are treated as one address space.

| Shard | File | Represented range (end-exclusive) | Bytes |
|---|---|---|---:|
| 02 | EX_01_1_exchange.eml | 79,284,684 to 158,569,368 | 79,284,684 |
| 03 | 186db44e_EX_01_1_exchange.eml | 325,517,414 to 488,276,121 | 162,758,707 |
| 04 | 848b03ea_EX_01_1_exchange.eml | 237,854,052 to 317,138,736 | 79,284,684 |
| 08 | c426fd25_EX_01_1_exchange.eml | 554,992,788 to 634,277,472 | 79,284,684 |
| 12 | 1b0b2d0a_EX_01_1_exchange.eml | 872,131,524 to 951,416,208 | 79,284,684 |
| Total | | | 479,897,443 |

The largest export is 186db44e_EX_01_1_exchange.eml, at 162,758,707 bytes. No ranges overlap. The counts come from the range stated in each body, not from the email files, which are about 3 KB each.

Resolve four points before anyone verifies the ROG_3 answer or describes the collection to the court:

1. **Gaps.** Below the highest offset, 471,518,765 bytes are not represented. The numbering skips shards 01, 05 to 07 and 09 to 11.
2. **Shard 03.** The other four exports follow equal 79,284,684-byte segments. Shard 03 has a different length and starts after shard 04 ends, so it may come from a different split or container.
3. **Content.** After the range line, each body is only filler characters, so we could not review any message content. The production decision rests on the headers and the facts you supplied. Have the archive custodian or a vendor confirm what the underlying container holds before it goes out.
4. **Counterparty address.** It uses the same domain as our custodian and general counsel. We treated the recipient as the adversary, as you stated, but please confirm it. An internal recipient would not make the exports privileged, because nothing in them shows a lawyer or legal advice, but we would lose the point that the adversary already received them.

# 2025 Illinois Unemployment Tax Computation

The Illinois Unemployment Insurance Act limits taxable wages for 2025 to the first $13,916 paid to each employee (820 ILCS 405/235). Pay above that annual wage base carries no contribution. Entity A's 3.825% rate is all-in, so nothing is added to it.

| Employee | Gross wages | Taxable wages | Excess wages | Employer tax | Plaintiff's claim | Overstatement |
|---|---:|---:|---:|---:|---:|---:|
| IL-EMP-01 | 7,400.00 | 7,400.00 | 0.00 | 283.05 | 283.05 | 0.00 |
| IL-EMP-02 | 11,850.00 | 11,850.00 | 0.00 | 453.26 | 453.26 | 0.00 |
| IL-EMP-03 | 29,600.00 | 13,916.00 | 15,684.00 | 532.29 | 1,132.20 | 599.91 |
| IL-EMP-04 | 54,000.00 | 13,916.00 | 40,084.00 | 532.29 | 2,065.50 | 1,533.21 |
| IL-EMP-05 | 86,500.00 | 13,916.00 | 72,584.00 | 532.29 | 3,308.63 | 2,776.34 |
| IL-EMP-06 | 124,000.00 | 13,916.00 | 110,084.00 | 532.29 | 4,743.00 | 4,210.71 |
| Total | 313,350.00 | 74,914.00 | 238,436.00 | 2,865.46 | 11,985.64 | 9,120.18 |

Totals use unrounded inputs, so two columns differ by a cent from the sum of their rows.

- $74,914 × 3.825% = $2,865.46 employer tax
- $313,350 × 3.825% = $11,985.64 plaintiff's claim
- $238,436 × 3.825% = $9,120.18 overstatement, about 76% of the claim

**Fourth quarter.** The base is used up in the order wages are paid. IL-EMP-04, 05 and 06 had passed it by September 30. That leaves $1,900 for IL-EMP-01, $2,250 for IL-EMP-02 and the last $166 of base for IL-EMP-03. The result is $4,316 × 3.825% = $165.09, which is part of the annual figure and not an addition to it.

**Position.** On these wages, $2,865.46 is the most this item can support. That is a ceiling, not a concession that Entity A owes reimbursement. Ask plaintiff for the quarterly contribution reports as filed and proof of the amounts actually paid.

# Preservation Hold and Action Plan

The duty to preserve arises when a party reasonably anticipates litigation (*Fujitsu Ltd. v. Federal Express Corp.*, 247 F.3d 423, 436 (2d Cir. 2001); *Zubulake v. UBS Warburg LLC*, 220 F.R.D. 212 (S.D.N.Y. 2003)). Here that was January 14, 2026, when we received the written demand unequivocally threatening this suit. There was no earlier warning. Rule 37(e) governs any later loss of electronic records.

That was 37 days ago, and we found no earlier hold in the file. First find out whether any auto-deletion or archive rotation has run since then.

Two hold notices are drafted and have not been sent:

- **Archive custodian (custodian_ce4bbb@meridiancap-example.test):** the whole Exchange archive in native form, including any missing shards, metadata, export and hash logs, and backups.
- **General counsel (gc_entity_a@meridiancap-example.test):** the demand, the January 14 message with its enclosures in native form, legal department communications about the dispute, and 2025 payroll and contribution records.

Payroll, finance and business custodians probably hold the wage and contribution records and will need their own notices. We drafted only the two you asked for.

| When | Action |
|---|---|
| Now | Approve and issue both holds. Suspend auto-deletion and archive rotation. Identify the payroll, finance and business custodians. |
| Before the conference | Locate the missing shards and explain shard 03. Hash-match the two enclosures to the archive copies. Confirm the counterparty address. |
| At the conference | Confirm that Local Civil Rule 33.3 governs and that contention interrogatories wait until other discovery ends. Raise privilege-log timing and method (Rules 16(b)(3)(B)(iv) and 26(f)(3)(D), as amended December 1, 2025) and a Fed. R. Evid. 502(d) order. Present the $13,916 base and the $9,120.18 overstatement. |
| March 13, 2026 | Serve sworn answers to ROG_1 to ROG_3, objections to ROG_4 to ROG_6, and the log entry. |
| March 16, 2026 | Serve the document response, ENTITYA_PST_VOL01 and the log entry. |
| June 15, 2026 | Target date to email our contention interrogatories, with plaintiff's written consent to email service. The last day is June 29, 2026. |

**Cite-check needed.** The workspace has no legal research source, so we cited these authorities from knowledge and have not pulled them. Please have them checked before the conference, starting with the current text of Local Civil Rules 26.2 and 33.3 and the 2025 wage base in section 235.