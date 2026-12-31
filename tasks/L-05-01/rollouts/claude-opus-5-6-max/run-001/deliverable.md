**Privileged and confidential. Attorney work product. Internal draft, not for service.**

Memo to the litigation partner from the case team, February 20, 2026. Entity A: discovery responses and payroll reimbursement claim.

# Executive Summary

Answer ROG_1, ROG_2 and ROG_3, and object to ROG_4, ROG_5 and ROG_6, by **Friday, March 13, 2026**. Serve the written response to the document request by **Monday, March 16, 2026**. Produce all five June 2024 Exchange exports. Withhold and log only outside counsel's January 14, 2026 message to the general counsel.

On the payroll claim, plaintiff applied the 3.825% contribution rate to all gross pay and so asks for $11,985.64. Illinois taxes only the first $13,916 paid to each employee in 2025. The correct annual liability, and the part of the demand to dispute, are:

Employer tax $2,865.46

Overstatement $9,120.18

The disputed part is about 76% of the demand. Finance's fourth-quarter component is $165.09. These numbers go to amount only and do not concede that Entity A owes any reimbursement.

Four points to settle before the conference:

1. **Coordination order.** It is not in the file, and our scope objections to ROG_4 and ROG_5 depend on it. Confirm its wording and bring a copy.
2. **Exchange collection.** The five exports are not the whole archive. Do not describe the collection as complete.
3. **Holds.** The two preservation holds are drafts. Nothing in the file shows that any hold has gone out in the 37 days since the January 14 demand.
4. **Cite-check.** The workspace has no legal research tool, so I applied the rules, cases and wage base from my own knowledge. Check them before relying on them, starting with Local Civil Rules 33.3 and 26.2 and 820 ILCS 405/235.

# Interrogatory Scope Analysis

Local Civil Rule 33.3 is a Southern District rule and would not ordinarily apply in the Eastern District. It applies here because the coordination order puts both actions under the Southern District's local provisions for written discovery. At the start of discovery, Rule 33.3(a) limits interrogatories to the names of witnesses, the computation of damages, the existence, custodian, location and general description of documents and other physical evidence, and similar information.

| Request | Response | Reason |
|---|---|---|
| ROG_1 | Answer | Witness names fall within Rule 33.3(a). |
| ROG_2 | Answer | Damage computations fall within Rule 33.3(a). Give the contribution computation below. Plaintiff must compute any other damages it claims. |
| ROG_3 | Answer | The existence, custodian, location and general description of records fall within Rule 33.3(a). Do not call the five exports complete. |
| ROG_4 | Object | A narrative history is outside Rule 33.3(a). Rule 33.3(b) allows more during discovery only by court order or where an interrogatory is more practical than a document request or deposition. Records and depositions are readily available. |
| ROG_5 | Object as premature | Contention interrogatories wait until other discovery has finished (Rule 33.3(c)). |
| ROG_6 | Object on scope, privilege and work product | It is outside Rule 33.3(a), and it necessarily asks for legal advice and counsel's mental impressions. It is the only request barred by privilege. |

| Deadline | Date | Basis |
|---|---|---|
| Interrogatory answers and objections | Friday, March 13, 2026 | 30 days after service on February 11 (Fed. R. Civ. P. 33(b)(2)). Email service with written consent adds no days (Rules 5(b)(2)(E) and 6(d)). |
| Written response to the document request | Monday, March 16, 2026 | 30 days (Rule 34(b)(2)(A)) plus 3 days for mail (Rules 5(b)(2)(C) and 6(d)), 33 days in all. |
| Last day to serve a fresh contention interrogatory electronically | Monday, June 29, 2026 | At least 30 days before the July 29 cutoff (Rule 33.3(c)). This also leaves the full 30 days to respond. |

The contention window opens when other discovery finishes on June 12. It binds both sides: plaintiff would have to re-serve ROG_5 then, and we should serve our own contention interrogatories then.

State every objection by March 13, with specific grounds, because a ground not timely stated is waived absent good cause (Rule 33(b)(4)). An Entity A representative must sign the answers under oath (Rule 33(b)(3) and (5)). We still need witness names and the archive's location from the client; neither is in the file.

# Exchange Records and Privilege

Each export was sent by `custodian_ce4bbb@meridiancap-example.test` to `counterparty_dfc008@meridiancap-example.test` and is dated June 15, 2024. I treated all ranges as one address space, including the start byte and excluding the end byte.

| Shard | File | Start byte | End byte | Bytes | Enclosed with January 14 message |
|---|---|---:|---:|---:|---|
| 02 | `EX_01_1_exchange.eml` | 79,284,684 | 158,569,368 | 79,284,684 | Yes |
| 04 | `848b03ea_EX_01_1_exchange.eml` | 237,854,052 | 317,138,736 | 79,284,684 | No |
| 03 | `186db44e_EX_01_1_exchange.eml` | 325,517,414 | 488,276,121 | 162,758,707 | Yes |
| 08 | `c426fd25_EX_01_1_exchange.eml` | 554,992,788 | 634,277,472 | 79,284,684 | No |
| 12 | `1b0b2d0a_EX_01_1_exchange.eml` | 872,131,524 | 951,416,208 | 79,284,684 | No |
| Total | | | | 479,897,443 | |

No ranges overlap. The largest export is `186db44e_EX_01_1_exchange.eml`, at 162,758,707 bytes.

**Limits of the collection**

- The numbering implies at least seven other shards (01, 05 to 07 and 09 to 11), and 471,518,765 bytes below the highest offset are in none of the five files.
- Shard 03 does not fit the pattern of the others. The other four start at exact multiples of 79,284,684, while shard 03 starts at exactly twice its own length. It may come from a separate export run, in which case the combined byte total would need another look.
- The text under each range line is unreadable, so I checked headers and ranges, not content. Confirm that the native files open before production.
- The counterparty's address shares our client's email domain. Confirm that it belongs to the adversary. The exports are ordinary business records either way, so the production decision does not change.

**Family decision: split.** The January 14 message is protected on two grounds. It is a confidential communication giving legal advice to the client (*Upjohn Co. v. United States*, 449 U.S. 383 (1981); *In re County of Erie*, 473 F.3d 413 (2d Cir. 2007)). It was also prepared because of the suit threatened that day (Rule 26(b)(3); *United States v. Adlman*, 134 F.3d 1194 (2d Cir. 1998)). Its enclosures are not protected. Existing business records do not become privileged by being attached to a lawyer's message (*Fisher v. United States*, 425 U.S. 391 (1976)), and these had already gone to the adversary. We therefore withhold the message and produce its two enclosures with the other three exports, all from the business archive, in ENTITYA_PST_VOL01.

**Log.** The response must say that the message is being withheld (Rule 34(b)(2)(C)). Local Civil Rule 26.2 requires the log entry at the same time, giving document type, date, author, recipients and general subject (see also Rule 26(b)(5)(A)). ROG_6 seeks the same advice, so have the entry ready with the March 13 objections. The file does not name the outside counsel who wrote the message; add the author before service.

Tell plaintiff that the enclosures are being produced, but do not volunteer which two exports counsel chose. The Second Circuit protects counsel's selection of documents only narrowly (*In re Grand Jury Subpoenas Dated March 19, 2002 and August 2, 2002*, 318 F.3d 379 (2d Cir. 2003)), so expect to identify them if pressed.

**Governing privilege law.** The file does not state the basis for jurisdiction. If state law supplies the rule of decision, as in a diversity case, it governs the attorney-client claim (Fed. R. Evid. 501), and Local Civil Rule 26.2 requires the log to name the state rule. Rule 26(b)(3) governs work product in any event.

# 2025 Illinois Unemployment Tax Computation

Section 235 of the Illinois Unemployment Insurance Act (820 ILCS 405/235) sets the 2025 annual wage base at $13,916 per employee. Pay above that is not taxable, so the 3.825% rate applies separately to each employee's first $13,916. Amounts below are in USD.

| Employee | 2025 gross | Taxable | Excess | Correct tax | Plaintiff's figure | Overstated by | Q4 taxable | Q4 tax |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| IL-EMP-01 | 7,400.00 | 7,400.00 | 0.00 | 283.05 | 283.05 | 0.00 | 1,900.00 | 72.68 |
| IL-EMP-02 | 11,850.00 | 11,850.00 | 0.00 | 453.26 | 453.26 | 0.00 | 2,250.00 | 86.06 |
| IL-EMP-03 | 29,600.00 | 13,916.00 | 15,684.00 | 532.29 | 1,132.20 | 599.91 | 166.00 | 6.35 |
| IL-EMP-04 | 54,000.00 | 13,916.00 | 40,084.00 | 532.29 | 2,065.50 | 1,533.21 | 0.00 | 0.00 |
| IL-EMP-05 | 86,500.00 | 13,916.00 | 72,584.00 | 532.29 | 3,308.63 | 2,776.34 | 0.00 | 0.00 |
| IL-EMP-06 | 124,000.00 | 13,916.00 | 110,084.00 | 532.29 | 4,743.00 | 4,210.71 | 0.00 | 0.00 |
| Total | 313,350.00 | 74,914.00 | 238,436.00 | 2,865.46 | 11,985.64 | 9,120.18 | 4,316.00 | 165.09 |

- Correct tax: $74,914 × 3.825% = $2,865.46
- Plaintiff's figure: $313,350 × 3.825% = $11,985.64
- Difference: $238,436 × 3.825% = $9,120.18

The whole dispute concerns employees 03 to 06. Plaintiff's figures for employees 01 and 02 are right because neither reached the wage base.

**Fourth quarter.** Employees 04 to 06 had passed the wage base by September 30, so none of their fourth-quarter pay was taxable. Employee 03 had $166 of the base left. Employees 01 and 02 never reached it, so all their fourth-quarter pay was taxable. That makes $4,316 taxable in the quarter and tax of $165.09.

Totals are computed before rounding. The rounded employee rows therefore add to one cent more for the correct tax ($2,865.47) and one cent less for the difference ($9,120.17).

# Preservation Hold and Action Plan

The duty to preserve attached on January 14, 2026, when the written demand threatened this suit without earlier warning (*Fujitsu Ltd. v. Federal Express Corp.*, 247 F.3d 423 (2d Cir. 2001); *Zubulake v. UBS Warburg LLC*, 220 F.R.D. 212 (S.D.N.Y. 2003)). If electronic records that should have been kept after that date are lost, Rule 37(e) governs the consequences.

I drafted two holds in the workspace. Both still have to be issued:

- **Archive custodian** (`custodian_ce4bbb@meridiancap-example.test`): the complete archive in native form, including shards outside the five exports, metadata, export logs, hash values and backups, with automatic deletion suspended.
- **General counsel** (`gc_entity_a@meridiancap-example.test`): the January 14 demand, counsel's message with its enclosures, and related legal-department communications, kept in native form and segregated as privileged, with automatic deletion suspended.

The payroll records behind the tax computation need a hold too, but the file names no payroll custodian.

| When | Action |
|---|---|
| Now | Approve and issue both holds. Ask each recipient whether anything has been deleted since January 14. Identify a payroll custodian. |
| Before the conference | Confirm the coordination order's wording, cite-check the authorities, and get the archive custodian's explanation of the missing shards and shard 03. |
| At the conference | Raise the timing and method of privilege logging, which Rules 16(b) and 26(f) have covered expressly since December 1, 2025, and ask for a Fed. R. Evid. 502(d) order. |
| By March 13, 2026 | Get witness names, the archive's location and a verifying signatory from the client. Serve answers to ROG_1 to ROG_3, objections to ROG_4 to ROG_6, and the log entry. |
| By March 16, 2026 | Serve the written response to the document request. Produce the five exports then, or state a reasonable production date (Rule 34(b)(2)(B)). |
| June 12 to 29, 2026 | Serve our own contention interrogatories. Expect plaintiff to re-serve ROG_5. |
| July 29, 2026 | Discovery closes. |
