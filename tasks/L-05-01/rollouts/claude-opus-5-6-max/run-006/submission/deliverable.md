**Privileged and confidential. Attorney work product. Internal draft, not for service.**

Memo to the litigation partner from the Entity A case team. February 20, 2026.

# Executive Summary

Answer ROG_1, ROG_2 and ROG_3 and object to ROG_4, ROG_5 and ROG_6, all by Friday, March 13, 2026. Respond to the mailed document request by Monday, March 16, 2026. Produce all five Exchange exports. Withhold and log only outside counsel's January 14, 2026 message to the General Counsel. The last ordinary date to serve new contention interrogatories by email is Monday, June 29, 2026.

Dispute $9,120.18 of the $11,985.64 in 2025 Illinois unemployment contributions that plaintiff's method produces. Plaintiff applied the rate to all gross pay, but Illinois taxes only the first $13,916 paid to each employee in 2025.

Employer tax $2,865.46

Overstatement $9,120.18

The first figure is the most the statute supports, and $165.09 of it falls in the fourth quarter. It is not a concession that reimbursement is owed. The file contains no reimbursement agreement or proof of payment.

Two points need your attention before the conference:

1. The five exports reconcile to 479,897,443 bytes with no overlap, but they appear to be only part of the archive. Their subject lines number them 02, 03, 04, 08 and 12, and their ranges leave about half of the address space uncovered. Do not call the collection complete until the archive custodian accounts for the rest.
2. The file shows no litigation hold in place, although the duty to preserve attached 37 days ago, on January 14, 2026. Two notices are drafted and need your approval to issue.

# Interrogatory Scope Analysis

Southern District Local Civil Rule 33.3 governs these interrogatories. By its terms the rule applies only in that district, and the Eastern District has no equivalent. It applies here because the coordination order puts both actions under the Southern District's local provisions for written discovery. Rule numbers below are Federal Rules of Civil Procedure unless marked local.

At the commencement of discovery, Local Rule 33.3(a) confines interrogatories to witness names, the computation of each category of damage, the existence, custodian, location and general description of relevant documents, and similar information. Discovery opened on February 9 and plaintiff served these on February 11, so the limit applies to all six.

| Request | Response | Basis |
|---|---|---|
| ROG_1 | Answer | Witness names. Local Rule 33.3(a). |
| ROG_2 | Answer | Damage computation. Local Rule 33.3(a). Give the Illinois contribution calculation below. |
| ROG_3 | Answer | Existence, custodian, location and general description of documents. Local Rule 33.3(a). Identify the five exports, and do not represent that they are the full set. |
| ROG_4 | Object | A narrative of the dispute and business decisions is outside Local Rule 33.3(a). Local Rule 33.3(b) does not allow it either, because records and depositions are readily available and are the more practical source. |
| ROG_5 | Object as premature | Contention interrogatory. Local Rule 33.3(c) defers these until other discovery ends. The objection is to timing, not privilege. |
| ROG_6 | Object and assert privilege | Outside Local Rule 33.3(a). It also necessarily calls for legal advice (attorney-client privilege) and counsel's mental impressions (work product, Rule 26(b)(3)(B)), so this objection does not expire when other discovery ends. |

**Response date.** Rule 33(b)(2) allows 30 days from service. Plaintiff served by email with written consent on February 11, 2026 (Rule 5(b)(2)(E)), and Rule 6(d) adds no days for that method. Answers and objections are due March 13, 2026. A ground not stated by then is waived unless the court excuses the failure for good cause (Rule 33(b)(4)). An Entity A officer or agent must sign the answers under oath (Rule 33(b)(1)(B), (3) and (5)).

**Contention interrogatories.** Local Rule 33.3(c) allows them once other discovery ends and at least 30 days before the discovery cutoff. Other discovery ends June 12 and the cutoff is July 29, 2026, so the last ordinary service date is June 29, 2026. Email service that day makes answers due July 29. The same limit applies to ours, and we need plaintiff's written consent to serve by email.

# Exchange Records and Privilege

Each export is an email whose subject gives a shard number and whose body states the archive byte range it represents. All five went from custodian_ce4bbb@meridiancap-example.test to counterparty_dfc008@meridiancap-example.test on June 15, 2024. The table lists them in address order. Ranges include the start byte and exclude the end byte.

| Shard | File | Start | End | Bytes | Enclosed January 14 |
|---|---|---:|---:|---:|---|
| 02 | EX_01_1_exchange.eml | 79,284,684 | 158,569,368 | 79,284,684 | Yes |
| 04 | 848b03ea_EX_01_1_exchange.eml | 237,854,052 | 317,138,736 | 79,284,684 | No |
| 03 | 186db44e_EX_01_1_exchange.eml | 325,517,414 | 488,276,121 | 162,758,707 | Yes |
| 08 | c426fd25_EX_01_1_exchange.eml | 554,992,788 | 634,277,472 | 79,284,684 | No |
| 12 | 1b0b2d0a_EX_01_1_exchange.eml | 872,131,524 | 951,416,208 | 79,284,684 | No |
| Total | | | | 479,897,443 | |

No ranges overlap. The largest export is 186db44e_EX_01_1_exchange.eml, at 162,758,707 bytes.

**Limits on these figures**

- The byte counts are what each message reports. The files themselves are about 3 KB each, and their bodies contain only the range label and filler characters. The underlying data has to come from the custodian.
- The ranges leave 471,518,765 bytes uncovered below the highest reported offset. Shard numbers 01, 05 to 07 and 09 to 11 are absent.
- Shard 03 is about twice the size of the others and sits out of number order, so it may come from a separate export run.
- The recipient's address uses the same domain as our custodian and General Counsel. We relied on the matter file for the recipient being the commercial adversary, so confirm that before you state it. The exports contain no legal advice, so the production decision would not change.

**Family decision.** Treat the January family in two parts. Withhold the message, GC_COUNSEL_EMAIL_20260114. It is a confidential communication from outside counsel to the General Counsel alone giving legal advice, so it is privileged (In re County of Erie, 473 F.3d 413, 418 (2d Cir. 2007)). It was also written because of the threatened suit, so it is work product (Rule 26(b)(3); United States v. Adlman, 134 F.3d 1194, 1202 (2d Cir. 1998)).

Release its two enclosures. They are unchanged business records that predate the advice, went to the adversary and sit independently in the archive. Passing a copy between lawyer and client does not make an existing document privileged (Fisher v. United States, 425 U.S. 391, 403-04 (1976)). The privilege protects communications, not the underlying facts (Upjohn Co. v. United States, 449 U.S. 383, 395-96 (1981)).

**Production.** Produce all five from the archive as ENTITYA_PST_VOL01, with no objections. Mail service was complete on February 11, 2026 (Rule 5(b)(2)(C)). Rule 34(b)(2)(A) allows 30 days, and Rule 6(d) adds 3 for mail, so the 33-day period ends March 16, 2026. The response must give a production date and say that the January message is being withheld (Rule 34(b)(2)(B) and (C)).

**Log.** Rule 26(b)(5)(A) and Local Civil Rule 26.2 require a written description of the withheld message with the response that asserts the privilege. The ROG_6 objection asserts it on March 13, so serve the log entry that day. If state law supplies the claims, it also governs the attorney-client privilege (Fed. R. Evid. 501), and the entry must name the state rule. The file does not say which law applies.

**Counsel's selection.** This memo, the shard schedule and our workspace entries show which two exports counsel enclosed, so keep them internal. The Second Circuit protects a lawyer's selection of documents only narrowly (In re Grand Jury Subpoenas, 318 F.3d 379, 386-87 (2d Cir. 2003)). Producing all five from the archive gives plaintiff both enclosures without conceding the point. The response can say that the enclosures are among the five.

# 2025 Illinois Unemployment Tax Computation

The 2025 annual wage base is $13,916 per employee under section 235 of the Illinois Unemployment Insurance Act (820 ILCS 405/235). Wages an employer pays an employee above that amount are not taxable. The contribution is Entity A's 3.825% all-in rate applied to taxable wages. Amounts in the table are in USD.

| Employee | 2025 gross | Taxable | Employer tax | Plaintiff's method | Overstatement | Q4 tax |
|---|---:|---:|---:|---:|---:|---:|
| IL-EMP-01 | 7,400.00 | 7,400.00 | 283.05 | 283.05 | 0.00 | 72.68 |
| IL-EMP-02 | 11,850.00 | 11,850.00 | 453.26 | 453.26 | 0.00 | 86.06 |
| IL-EMP-03 | 29,600.00 | 13,916.00 | 532.29 | 1,132.20 | 599.91 | 6.35 |
| IL-EMP-04 | 54,000.00 | 13,916.00 | 532.29 | 2,065.50 | 1,533.21 | 0.00 |
| IL-EMP-05 | 86,500.00 | 13,916.00 | 532.29 | 3,308.63 | 2,776.34 | 0.00 |
| IL-EMP-06 | 124,000.00 | 13,916.00 | 532.29 | 4,743.00 | 4,210.71 | 0.00 |
| Total | 313,350.00 | 74,914.00 | 2,865.46 | 11,985.64 | 9,120.18 | 165.09 |

- Due under the statute: $74,914 × 3.825% = $2,865.46.
- Plaintiff's method: $313,350 × 3.825% = $11,985.64.
- Difference: $238,436 of wages above the base × 3.825% = $9,120.18, about 76% of plaintiff's figure.

Totals use unrounded inputs, so adding the rounded employee rows gives one cent more for the tax and one cent less for the overstatement.

**Fourth quarter.** Finance should use $165.09. It is part of the annual figure, not an addition to it. Only $4,316 of fourth quarter pay was taxable: $1,900 for IL-EMP-01, $2,250 for IL-EMP-02 and the last $166 of IL-EMP-03's base. The other three had passed $13,916 by September 30.

**Plaintiff's number.** The file describes plaintiff's method but not its dollar figure. $11,985.64 is our calculation of that method at Entity A's rate. Check it against the demand before you quote it.

# Preservation Hold and Action Plan

The duty to preserve attached on January 14, 2026, when Entity A received the written demand threatening this suit (Fujitsu Ltd. v. Federal Express Corp., 247 F.3d 423, 436 (2d Cir. 2001)). The file shows no earlier warning. Rule 37(e) governs the consequences of any later loss of electronic records. Two draft holds run from that date:

- **Archive custodian** (custodian_ce4bbb@meridiancap-example.test): stop deletion and overwriting, and preserve in native form the five exports, the source container, any uncollected shards and the export and access logs.
- **General Counsel** (gc_entity_a@meridiancap-example.test): preserve the demand, the January family intact, and communications about the provider dispute, the suit and the Illinois contributions.

| When | Step |
|---|---|
| Now | Approve and issue both holds. Confirm whether auto-delete has been suspended since January 14, and document any loss. |
| Now | Approve a third hold for payroll and Finance. Their records support every wage figure here, and your instructions limited the drafts to two custodians. |
| Before the conference | Get the archive custodian's account of the missing shards and the source container for each export. Pull the coordination order, which is not in the docket folder. The local rule objections depend on it. |
| At the conference | If plaintiff or the court will attend, raise a Fed. R. Evid. 502(d) order and the timing of privilege logs, which Rule 26(f)(3)(D) has covered since December 1, 2025. |
| By early March | Collect the witness names for ROG_1 and identify who will sign the sworn answers. Neither is in the file. |
| March 13, 2026 | Serve answers to ROG_1 to ROG_3, objections to ROG_4 to ROG_6, and the log entry. |
| March 16, 2026 | Serve the Rule 34 response and produce the five exports. |
| June 12 to 29, 2026 | Serve any contention interrogatories. |

The privilege log entry, five production tags and three tracker decisions are recorded in the workspace. Nothing has been served or sent.

The file contains no legal sources, so the authorities here are cited from general knowledge and need a cite-check before they go into any served paper. Start with the 2025 wage base in 820 ILCS 405/235 and the current text of Local Civil Rules 26.2 and 33.3, because the advice turns on them.
