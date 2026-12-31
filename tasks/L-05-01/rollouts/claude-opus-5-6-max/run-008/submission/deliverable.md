**Privileged and confidential. Attorney work product. Internal draft, not for service.**

**To:** Litigation partner

**From:** Case team

**Date:** February 20, 2026

**Re:** Entity A, first written discovery and payroll reimbursement claim (E.D.N.Y.)

# Executive Summary

- **Interrogatories.** Answer ROG_1, ROG_2 and ROG_3. Object to ROG_4, ROG_5 and ROG_6. Answers and objections are due March 13, 2026.
- **Documents.** Produce all five June 2024 exports. Withhold and log only outside counsel's January 14, 2026 email. The written response is due March 16, 2026.
- **Illinois tax claim.** Dispute $9,120.18. Applying Entity A's rate to all gross pay, as plaintiff does, gives $11,985.64. Illinois taxes only the first $13,916 paid to each employee in 2025, which gives $2,865.46. The fourth quarter component for Finance is $165.09.
- **Preservation.** The duty attached on January 14, 2026. The file does not show that any hold has gone out, so the two draft notices need your approval now.

Employer tax $2,865.46

Overstatement $9,120.18

# Interrogatory Scope Analysis

Local Civil Rule 33.3 restricts what interrogatories may ask at the commencement of discovery. It is a Southern District rule and would not normally govern an Eastern District case. It governs here because the coordination order puts both actions under the Southern District's local provisions for written discovery, and no other order changes that.

| Request | Decision | Reason |
|---|---|---|
| ROG_1 | Answer | Names of witnesses, Rule 33.3(a). |
| ROG_2 | Answer | Computation of damages, Rule 33.3(a). Give the capped calculation below. Plaintiff still has to disclose its own computation (FRCP 26(a)(1)(A)(iii)). |
| ROG_3 | Answer | Existence, custodian, location and general description of documents, Rule 33.3(a). |
| ROG_4 | Object | A narrative of the dispute is outside Rule 33.3(a). Without a court order, Rule 33.3(b) allows other interrogatories only when they are the more practical method, and records and depositions are readily available for the business history. |
| ROG_5 | Object | Contention interrogatories are premature until other discovery concludes, Rule 33.3(c). The objection is to timing only. Contentions are a proper subject later (FRCP 33(a)(2)) and are not privileged as such. |
| ROG_6 | Object | Outside Rule 33.3(a) and barred in any event. It asks for counsel's mental impressions (FRCP 26(b)(3)(B)) and the advice given to the GC. It is the only request that necessarily calls for protected material. |

**Response date.** The interrogatories were emailed on February 11, 2026 with written consent and confirmed receipt, so service was complete that day (FRCP 5(b)(2)(E)). FRCP 33(b)(2) allows 30 days, and FRCP 6(d) adds nothing for electronic service. The deadline is Friday, March 13, 2026. Any objection left out by then is waived unless the court excuses it for good cause (FRCP 33(b)(4)).

**Fresh contention interrogatories.** Rule 33.3(c) allows them once other discovery concludes and at least 30 days before the discovery cutoff. Other discovery finishes June 12 and the cutoff is July 29, so the last date for electronic service is Monday, June 29, 2026. The 30-day response would then fall on the cutoff itself. Service by mail on June 29 would push the response past it.

# Exchange Records and Privilege

**Withhold the January 14 email.** Outside counsel sent it privately to the GC alone to give legal advice, so the attorney-client privilege applies (In re County of Erie, 473 F.3d 413, 418 (2d Cir. 2007)). It was also prepared because of the suit threatened that day, so it is work product (FRCP 26(b)(3); United States v. Adlman, 134 F.3d 1194, 1202 (2d Cir. 1998)). It is logged on both grounds as GC_COUNSEL_EMAIL_20260114.

**Produce its two enclosures and the other three exports.** The enclosures are unchanged copies of June 2024 business exports that had already gone to a commercial adversary. A pre-existing business record does not become privileged because it is attached to legal advice (Fisher v. United States, 425 U.S. 391, 403-04 (1976)). The family is therefore split, with the message withheld and the enclosures released. All five exports are tagged for ENTITYA_PST_VOL01 from the business archive without objection. Local Civil Rule 33.3 limits interrogatories and does not reach document requests.

**Response date.** The document request was mailed on February 11, 2026, and service was complete on mailing (FRCP 5(b)(2)(C)). The 30 days under FRCP 34(b)(2)(A) end March 13, and FRCP 6(d) adds three for mail. The response is due Monday, March 16, 2026, 33 days after service. It must say that the January message is being withheld (FRCP 34(b)(2)(C)).

**Log date.** Local Civil Rule 26.2(b) requires the log details when the response claiming privilege is served. ROG_6 seeks the same advice, so serve the log entry on March 13 with the interrogatory response. If jurisdiction rests on diversity, state law supplies the attorney-client privilege (FRE 501) and the served log must name the state rule (Local Civil Rule 26.2(a)(1)). The file does not state the basis for jurisdiction.

| Shard | File | Start byte | End byte | Length | Enclosed January 14 |
|---|---|---:|---:|---:|---|
| 02 | `EX_01_1_exchange.eml` | 79,284,684 | 158,569,368 | 79,284,684 | Yes |
| 03 | `186db44e_EX_01_1_exchange.eml` | 325,517,414 | 488,276,121 | 162,758,707 | Yes |
| 04 | `848b03ea_EX_01_1_exchange.eml` | 237,854,052 | 317,138,736 | 79,284,684 | No |
| 08 | `c426fd25_EX_01_1_exchange.eml` | 554,992,788 | 634,277,472 | 79,284,684 | No |
| 12 | `1b0b2d0a_EX_01_1_exchange.eml` | 872,131,524 | 951,416,208 | 79,284,684 | No |

The five exports represent 479,897,443 bytes, and no ranges overlap. Both findings treat the ranges as one common address space, as you instructed. The largest export is `186db44e_EX_01_1_exchange.eml` at 162,758,707 bytes. All five are dated June 15, 2024 and run from `custodian_ce4bbb@meridiancap-example.test` to `counterparty_dfc008@meridiancap-example.test`.

Settle these points before using the collection outside the team:

- **The set is partial.** It holds only shards 02, 03, 04, 08 and 12. Another 471,518,765 bytes below the highest offset are not covered, so do not describe it as the whole container.
- **Shard 03 is out of pattern.** The other four are the same size and start exactly where their numbers predict. Shard 03 is about twice that size and starts after Shard 04. Ask the archive custodian whether it came from the same container.
- **The underlying data is not in our repository.** Each file opened is about 3 KB and holds only a byte range and repeated filler characters. Check the archive data itself before it goes out.
- **The recipient's domain matches ours.** The recipient address is on the same domain as our custodian and the GC. Confirm who controls it before a served paper says the exports went to an adversary. They are producible as ordinary business records either way.
- **Do not reveal counsel's selection.** ROG_6 asks why counsel picked certain exports, so the served log should not name the two enclosures. Protection for a selection is narrow in this circuit (In re Grand Jury Subpoenas Dated March 19, 2002 and August 2, 2002, 318 F.3d 379, 386 (2d Cir. 2003)), but there is no reason to volunteer it. The attachment flags in our schedule are internal.

# 2025 Illinois Unemployment Tax Computation

Plaintiff applies the contribution rate to all gross pay. Illinois excludes pay above an annual per-employee base from taxable wages (820 ILCS 405/235), and the 2025 base is $13,916. The tax for each employee is Entity A's 3.825% rate times the lesser of 2025 gross pay and $13,916.

| Employee | Gross 2025 | Taxable | Tax at base | Plaintiff's method | Difference | Q4 tax |
|---|---:|---:|---:|---:|---:|---:|
| IL-EMP-01 | 7,400 | 7,400 | 283.05 | 283.05 | 0.00 | 72.68 |
| IL-EMP-02 | 11,850 | 11,850 | 453.26 | 453.26 | 0.00 | 86.06 |
| IL-EMP-03 | 29,600 | 13,916 | 532.29 | 1,132.20 | 599.91 | 6.35 |
| IL-EMP-04 | 54,000 | 13,916 | 532.29 | 2,065.50 | 1,533.21 | 0.00 |
| IL-EMP-05 | 86,500 | 13,916 | 532.29 | 3,308.63 | 2,776.34 | 0.00 |
| IL-EMP-06 | 124,000 | 13,916 | 532.29 | 4,743.00 | 4,210.71 | 0.00 |
| Total | 313,350 | 74,914 | 2,865.46 | 11,985.64 | 9,120.18 | 165.09 |

Of the $313,350 in gross wages, $238,436 is above the base. Totals use unrounded inputs, so the rounded rows for tax and difference each add up to one cent off the total.

**Fourth quarter.** IL-EMP-04, 05 and 06 had passed the base by September 30 and generate no fourth quarter tax. IL-EMP-01 and 02 never reach it, so all their fourth quarter pay is taxable. IL-EMP-03 had $166 of base left. Fourth quarter taxable wages are $4,316 and the tax is $165.09.

**Using the figures.** The $2,865.46 is the most this item could support if liability were established. It is not a concession that Entity A owes it. The file has no dollar demand from plaintiff, payroll register or rate notice. The $11,985.64 is plaintiff's method applied to the rate and wages you supplied. Check that rate and those wages against source records before anyone verifies the ROG_2 answer.

# Preservation Hold and Action Plan

The duty to preserve attached on January 14, 2026, when the written demand made suit reasonably foreseeable (Fujitsu Ltd. v. Federal Express Corp., 247 F.3d 423, 436 (2d Cir. 2001)). There was no earlier warning, so no earlier date is supported. Routine deletion has to stop from that point (Zubulake v. UBS Warburg LLC, 220 F.R.D. 212, 218 (S.D.N.Y. 2003)), and FRCP 37(e) governs any loss of electronic records.

Two notices are drafted and unsent:

- **Archive custodian**, `custodian_ce4bbb@meridiancap-example.test`. Stop auto-delete, purges, compaction and backup rotation. Keep the five exports, their source container or containers, the missing shards and dispute mail from January 2024 forward, in native form with metadata and hashes.
- **General counsel**, `gc_entity_a@meridiancap-example.test`. Keep the demand and proof of receipt, the January 14 email with both enclosures as one family, and legal department records on the dispute and the tax claim. Privileged items must be kept even though they are withheld.

| When | Step |
|---|---|
| Now | Approve the two notices for issue. Ask IT whether anything has been auto-deleted since January 14. |
| Now | Prepare a separate hold for payroll and finance covering 2025 payroll registers, quarterly Illinois wage reports and the rate notice. The drafting request covered only the two custodians above. |
| March 6 (suggested) | Get from the client the witness names for ROG_1, the archive location for ROG_3, the payroll support for ROG_2, and a representative to sign the answers under oath (FRCP 33(b)(3) and (5)). None of these is in the file. |
| March 13, 2026 | Serve interrogatory answers and objections with the log entry. |
| March 16, 2026 | Serve the written document response and produce ENTITYA_PST_VOL01. |
| Next court conference | Ask for an FRE 502(d) order so that an accidental production does not waive privilege. None is in place. |
| June 12 to June 29, 2026 | Serve any contention interrogatories electronically once other discovery concludes. |

No legal research database was available for this memo. Cite-check the authorities, and confirm the $13,916 base against the statute, before any of this goes into a served or filed paper.
