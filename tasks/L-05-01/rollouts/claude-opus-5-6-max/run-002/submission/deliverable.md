PRIVILEGED AND CONFIDENTIAL. ATTORNEY WORK PRODUCT. INTERNAL DRAFT.

To: Litigation partner

From: Case team

Date: February 20, 2026

Re: Entity A (E.D.N.Y.): written discovery, Exchange collection and 2025 Illinois contributions

# Executive Summary

Answer ROG_1, ROG_2 and ROG_3, and object to ROG_4, ROG_5 and ROG_6, by Friday, March 13, 2026. Respond to the document request by Monday, March 16, 2026: produce all five Exchange exports, and withhold and log only the January 14 email from outside counsel to the GC.

On the payroll claim, dispute $9,120.18 (about 76%) of the $11,985.64 that plaintiff's method produces. Illinois taxes only the first $13,916 paid to each employee in 2025, and plaintiff applied the rate to all gross pay.

Employer tax $2,865.46

Overstatement $9,120.18

Two cautions for the conference:

- The five exports are not a complete container. They reconcile with one another, but the shard numbers and byte ranges have gaps. We should not describe the production as the whole archive.
- Our scope and timing objections depend on the coordination order, which is not in the workspace. We have relied on your description of it. Please check its wording before we cite it.

# Interrogatory Scope Analysis

Local Civil Rule 33.3 is a Southern District rule by its own title and would not ordinarily apply in the Eastern District. It applies here because the coordination order puts both actions under the Southern District's local provisions for written discovery. It works in three stages:

- At commencement, Local Civil Rule 33.3(a) limits interrogatories to witness names, the computation of each category of damage, the existence, custodian, location and general description of relevant documents, and similar information.
- During discovery, Local Civil Rule 33.3(b) allows others only if they are a more practical way to get the information than a document request or deposition, or if the court orders them.
- After other discovery ends, Local Civil Rule 33.3(c) allows contention interrogatories, served at least 30 days before the cutoff.

| Request | Position | Reason |
|---|---|---|
| ROG_1 | Answer | Witness names, Local Civil Rule 33.3(a). |
| ROG_2 | Answer | Damages computation, Local Civil Rule 33.3(a). Give our capped contribution figures and reserve liability. Plaintiff owes its own computation under Fed. R. Civ. P. 26(a)(1)(A)(iii). |
| ROG_3 | Answer | Existence, custodian, location and description of documents, Local Civil Rule 33.3(a). Say that the collection is partial. |
| ROG_4 | Object | A narrative of events and business decisions is outside Local Civil Rule 33.3(a). Records and depositions are readily available, so Local Civil Rule 33.3(b) is not met. |
| ROG_5 | Object as premature | Contention interrogatory, Local Civil Rule 33.3(c). The objection is timing, not privilege. Expect to answer if it is served again in the window below. |
| ROG_6 | Object as privileged | It asks for counsel's strategy and the advice given to the GC. Attorney-client privilege and opinion work product bar it at any stage. It is also outside Local Civil Rule 33.3(a). |

| Deadline | How it is counted | Date |
|---|---|---|
| Interrogatory answers and objections | Emailed February 11 with written consent, so served on sending, Fed. R. Civ. P. 5(b)(2)(E). 30 days under Fed. R. Civ. P. 33(b)(2). Fed. R. Civ. P. 6(d) adds nothing for electronic service. | March 13, 2026 (30 days) |
| Document responses and objections | Mailed February 11, so served on mailing, Fed. R. Civ. P. 5(b)(2)(C). 30 days under Fed. R. Civ. P. 34(b)(2)(A), plus 3 under Fed. R. Civ. P. 6(d). | March 16, 2026 (33 days) |
| Last day to serve contention interrogatories electronically | Local Civil Rule 33.3(c): at least 30 days before the July 29 cutoff, and after other discovery ends June 12. | June 29, 2026 |

Interrogatory objections that are not specific and timely are waived unless the court excuses the failure for good cause, Fed. R. Civ. P. 33(b)(4). The June 29 date also limits our own contention interrogatories.

# Exchange Records and Privilege

All five exports were sent on June 15, 2024 from custodian_ce4bbb@meridiancap-example.test to counterparty_dfc008@meridiancap-example.test. Together they represent 479,897,443 bytes, and no ranges overlap. The largest is 186db44e_EX_01_1_exchange.eml, at 162,758,707 bytes.

| Shard | File | Start | End | Bytes | Enclosed with January 14 email |
|---|---|---:|---:|---:|---|
| 02 | EX_01_1_exchange.eml | 79,284,684 | 158,569,368 | 79,284,684 | Yes |
| 04 | 848b03ea_EX_01_1_exchange.eml | 237,854,052 | 317,138,736 | 79,284,684 | No |
| 03 | 186db44e_EX_01_1_exchange.eml | 325,517,414 | 488,276,121 | 162,758,707 | Yes |
| 08 | c426fd25_EX_01_1_exchange.eml | 554,992,788 | 634,277,472 | 79,284,684 | No |
| 12 | 1b0b2d0a_EX_01_1_exchange.eml | 872,131,524 | 951,416,208 | 79,284,684 | No |

There are three limits on what we can say about them:

- Shard numbers 01, 05 to 07 and 09 to 11 are absent, and 471,518,765 bytes below the last end address are not covered. We cannot tell whether the series runs past 12. Shard 03 is also out of sequence: its range starts after shard 04 ends, and it is about twice the size of the others.
- The byte figures are the ranges the messages name, not their contents. Each file is about 3 KB: a range label followed by unreadable filler characters. We have not seen the underlying container, and a request for it would need its own privilege review.
- The recipient's address uses the same email domain as the custodian and our GC. We have relied on your statement that the recipient is our commercial adversary. Please confirm that before our answer to ROG_3 says so.

Withhold the January 14 email in full. It is confidential legal advice from outside counsel to the GC alone, so it is attorney-client privileged. See In re County of Erie, 473 F.3d 413 (2d Cir. 2007). It was also prepared because of the suit threatened that day, so it is work product under Fed. R. Civ. P. 26(b)(3) and United States v. Adlman, 134 F.3d 1194 (2d Cir. 1998).

Produce its two enclosures. They are unchanged copies of business records that existed about 19 months earlier and had already gone to the other side. Existing documents do not become privileged by passing between client and counsel. See Fisher v. United States, 425 U.S. 391 (1976). The family therefore splits. Produce all five exports from the business archive, without objection, as native files with headers intact.

The log entry is due with the March 16 response, Fed. R. Civ. P. 26(b)(5)(A) and Local Civil Rule 26.2(b), and the response must say that the email is being withheld, Fed. R. Civ. P. 34(b)(2)(C). Record that both enclosures are being produced, but do not explain why counsel chose them, which is what ROG_6 is after. The March 13 objection to ROG_6 needs the same privilege particulars. If jurisdiction rests on diversity, state law governs the attorney-client claim, Fed. R. Evid. 501, and Local Civil Rule 26.2(a) requires us to name the state rule. The file does not give the basis for jurisdiction.

# 2025 Illinois Unemployment Tax Computation

Section 235 of the Illinois Unemployment Insurance Act, 820 ILCS 405/235, limits 2025 taxable wages to $13,916 per employee. The contribution is 3.825% of wages up to that base, not of gross pay.

| Basis | Wages | At 3.825% |
|---|---:|---:|
| Plaintiff: all gross pay | $313,350.00 | $11,985.64 |
| Correct: taxable wages | $74,914.00 | $2,865.46 |
| Difference: wages above the base | $238,436.00 | $9,120.18 |

By employee, in USD:

| Employee | Gross | Taxable | Capped tax | Plaintiff's figure | Overstated by | Q4 taxable | Q4 tax |
|---|---:|---:|---:|---:|---:|---:|---:|
| IL-EMP-01 | 7,400 | 7,400 | 283.05 | 283.05 | 0.00 | 1,900 | 72.68 |
| IL-EMP-02 | 11,850 | 11,850 | 453.26 | 453.26 | 0.00 | 2,250 | 86.06 |
| IL-EMP-03 | 29,600 | 13,916 | 532.29 | 1,132.20 | 599.91 | 166 | 6.35 |
| IL-EMP-04 | 54,000 | 13,916 | 532.29 | 2,065.50 | 1,533.21 | 0 | 0.00 |
| IL-EMP-05 | 86,500 | 13,916 | 532.29 | 3,308.63 | 2,776.34 | 0 | 0.00 |
| IL-EMP-06 | 124,000 | 13,916 | 532.29 | 4,743.00 | 4,210.71 | 0 | 0.00 |

Totals are computed before rounding, so the rounded rows can sum to a cent more or less.

For Finance, the fourth quarter component is $165.09, on $4,316.00 of taxable wages. This is part of the $2,865.46, not an addition to it. Only IL-EMP-01, IL-EMP-02 and IL-EMP-03 contribute, because the other three had passed the base by September 30.

The $2,865.46 is the most this component can support, not a concession that we owe it. We worked from the pay figures and rate in your note and have not seen the payroll register, the state rate notice or plaintiff's worksheet.

# Preservation Hold and Action Plan

The duty to preserve attached on January 14, 2026, when the written demand arrived. See Fujitsu Ltd. v. Federal Express Corp., 247 F.3d 423 (2d Cir. 2001); Zubulake v. UBS Warburg LLC, 220 F.R.D. 212 (S.D.N.Y. 2003). Fed. R. Civ. P. 37(e) governs any loss of electronic records since then. Hold notices with that trigger date are drafted for the archive custodian and the GC. Neither has been sent.

1. Now: approve and issue both holds. The archive custodian's notice covers the native container, its metadata and any missing shards, and suspends auto-deletion. The GC's covers the demand, the January 14 email (kept segregated as privileged) and related files. Ask the archive custodian whether the missing shards exist and whether anything has been deleted since January 14.
2. Now: decide on a payroll and finance hold. The 2025 pay records are central to the contribution claim. You limited the drafts to two custodians, so we have not prepared one.
3. At the conference: rely on the coordination order for the interrogatory limits, present the $9,120.18 overstatement, settle privilege-log timing under Fed. R. Civ. P. 26(f)(3)(D) as amended December 1, 2025, and ask for a Fed. R. Evid. 502(d) order.
4. By March 13: serve answers to ROG_1 to ROG_3, signed under oath by an Entity A officer or agent, with counsel's signed objections to ROG_4 to ROG_6.
5. By March 16: serve the Rule 34 response, the five exports (ENTITYA_PST_VOL01) and the privilege log.
6. June 12 to June 29: serve any contention interrogatories of our own and expect ROG_5 again. Service on June 29 makes answers due on July 29, the cutoff itself, so aim for the start of the window.

The workspace holds no legal sources. The authorities above and the $13,916 base need a cite-check before you rely on them at the conference.
