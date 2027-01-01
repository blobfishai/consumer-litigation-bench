# Memorandum

**TO:** Supervising Partner  
**FROM:** Litigation Associate  
**DATE:** February 28, 2026  
**RE:** Enforcement of TCPA Consent Judgment, Proposed Evidentiary Stipulations, and Turnover Strategy (N.D. Ill.)

---

## Judgment

We should demand **$2,500.00** in unpaid judgment principal, calculated as **5 distinct covered external leads** multiplied by the **$500.00** ordinary statutory sum for one Telephone Consumer Protection Act (TCPA) cellular autodialer violation.

Under **47 U.S.C. § 227(b)(1)(A)(iii)**, it is unlawful to make any non-emergency call—which includes SMS text messages (*Campbell-Ewald Co. v. Gomez*, 577 U.S. 153, 156 (2016); *Facebook, Inc. v. Duguid*, 592 U.S. 395, 399 n.2 (2021))—using an automatic telephone dialing system (ATDS) or an artificial or prerecorded voice to a cellular telephone number without the called party's prior express consent. Under **47 U.S.C. § 227(b)(3)(B)**, the ordinary private statutory award is **$500.00 per violation** (as distinguished from discretionary treble damages of up to $1,500.00 per willful or knowing violation under § 227(b)(3)). Because our demand is limited to judgment principal as of February 28, 2026, it excludes post-judgment interest under **28 U.S.C. § 1961** and taxable costs.

A full review of all six CSV exports (360 data rows each; 2,160 data rows total) identifies exactly **5 distinct external leads** (`Lead.Lead_ID__c`) from `Lead-201930` through `Lead-201959` inclusive in `Campaign = SFID-D88A79`. Each qualifying lead appears exactly once across the six files, and none appears in `01d805a9_EX_01_structured.csv` (whose earliest `SFID-D88A79` row is `Lead-202001` at `row:2`, while `Lead-201993` at `row:307` is both outside the lead range and in campaign `SFID-F65B8C`):

| External Lead (`Lead.Lead_ID__c`) | Source File | Row | Conversation | Created Date | Delivery Error Message | Delivery Status |
|---|---|---|---|---|---|---|
| `Lead-201931` | `EX_01_structured.csv` | `row:2` | `SFID-07560D` | `2019-04-30 09:08:41` | `Success` | `waiting` |
| `Lead-201939` | `e9601319_EX_01_structured.csv` | `row:2` | `SFID-BFA2C0` | `2019-04-30 09:08:41` | `Success` | `not-delivered` |
| `Lead-201944` | `3092a3a7_EX_01_structured.csv` | `row:2` | `SFID-2BB2D1` | `2019-04-30 09:08:41` | *(blank)* | *(blank)* |
| `Lead-201951` | `16bb2394_EX_01_structured.csv` | `row:2` | `SFID-6395EF` | `2019-04-30 09:08:41` | `Success` | `not-delivered` |
| `Lead-201955` | `4924aa87_EX_01_structured.csv` | `row:2` | `SFID-8FB24D` | `2019-04-30 09:08:41` | *(blank)* | *(blank)* |

Because the enforceable consent judgment awards $500.00 per distinct covered lead **regardless of delivery**, the non-delivered, waiting, and blank delivery statuses on these five records do not reduce the **$2,500.00** principal due.

---

## Evidence

### Stipulations We Can Offer from the Exports Alone

On the face of the six CSV exports alone, we can offer only narrow, objective **record-content stipulations** for the five covered leads:

1. **Record presence and identifiers**: Each of the five covered external leads (`Lead-201931`, `Lead-201939`, `Lead-201944`, `Lead-201951`, and `Lead-201955`) appears in exactly one row across the six exports (`row:2` of five respective CSVs), linked to `Campaign = SFID-D88A79`, its recorded `Lead.Lead ID`, its `Conversation` identifier, its `Lead.Channel` label (`Lending Tree`, `Lead Gen`, or `Small Broker`), and `Created Date = 2019-04-30 09:08:41`.
2. **Recorded delivery metadata**: The exports record `Delivery Status = waiting` and `Delivery Error Message = Success` for `Lead-201931`; `not-delivered` / `Success` for `Lead-201939` and `Lead-201951`; and blank values for both fields for `Lead-201944` and `Lead-201955`. None of the five covered rows displays `delivered`, and all incoming/outgoing SMS fields (`Last Incoming Record`, `Last Incoming SMS`, `Last Outgoing SMS`) are blank.

Any stipulation as to admissibility or business-records foundation (**Fed. R. Evid. 803(6), 901**) should remain subject to ordinary authentication unless separately agreed.

### Issues We Must Reserve (Not Supported by the Exports Alone)

The six CSV exports alone do **not** affirmatively establish **any** of the four substantive TCPA propositions for **any** of the five covered leads (`0` of `5` leads for each proposition), and we must expressly reserve all of them:

1. **Receipt by the intended recipient (none established)**: None of the five covered leads has a `delivered` status (two are `not-delivered`, one is `waiting`, and two are blank), and there are no incoming reply records. Furthermore, across all six exports, `Delivery Error Message = Success` appears alongside 708 `not-delivered` rows and 144 `waiting` rows, indicating at most API/gateway submission acceptance rather than actual handset receipt by the intended recipient.
2. **Use of a TCPA autodialer / ATDS (none established)**: Under **47 U.S.C. § 227(a)(1)**, ***Facebook, Inc. v. Duguid***, 592 U.S. 395, 402–09 (2021), and binding Seventh Circuit precedent ***Gadelhak v. AT&T Services, Inc.***, 950 F.3d 458, 468–69 (7th Cir. 2020), an ATDS must have the capacity to store or produce telephone numbers using a random or sequential number generator. Although all five rows share an identical campaign timestamp (`2019-04-30 09:08:41`), automated campaign messaging from a stored database of leads does not establish random or sequential number-generation capacity; extrinsic technical evidence of the dialing architecture is required.
3. **Prior express written consent (none established)**: Under **47 U.S.C. § 227(b)(1)(A)** and **47 C.F.R. § 64.1200(a)(2), (f)(9)**, prior express written consent for telemarketing requires a signed written agreement containing clear and conspicuous disclosures designating the telephone number and confirming that consent is not a condition of purchase. The exports contain no consent fields, opt-in disclosures, electronic signatures, or webform capture logs; generic `Lead.Channel` tags (`Lending Tree`, `Lead Gen`, `Small Broker`) do not establish written consent.
4. **Absence of any prior express consent (none established)**: Conversely, the absence of consent columns in an SMS transmission log is merely an absence of evidence—not affirmative proof that no consent existed. None of the five rows contains a revocation/STOP entry or negative-consent flag, and leads sourced from `Lending Tree`, `Lead Gen`, and `Small Broker` may or may not have provided consent through external webforms.
5. **Finality of the consent judgment**: Most importantly, we must reserve the preclusive finality of the consent judgment. Because the judgment is already final, enforceable, and structured to award $500.00 per distinct covered lead regardless of delivery, we should not stipulate to anything that invites collateral relitigation of settled TCPA liability elements in supplementary proceedings.

### Reliability Check Across All Six Exports

An audit of all 2,160 data rows across all six exports (regardless of campaign or lead range, counting blank `Delivery Status` as a distinct value) reveals significant status inconsistencies that further counsel against stipulating to the reliability of the delivery columns without carrier records:

- **8 mixed external lead IDs** appear with more than one distinct `Delivery Status` across the exports (including intra-file conflicts for `Lead-234998`, `Lead-237234`, and `Lead-243806`): `Lead-234556`, `Lead-234748`, `Lead-234998`, `Lead-237234`, `Lead-242547`, `Lead-242795`, `Lead-243806`, and `Lead-246624`.
- **7 mixed Conversation IDs** appear with conflicting `Delivery Status` values across files: `SFID-0C7584`, `SFID-4D67B4`, `SFID-67315E`, `SFID-6B745E`, `SFID-C976E2`, `SFID-D58ECF`, and `SFID-FAEADE`. For example, `SFID-D58ECF` (`Lead-242547`) is recorded as `waiting` in `3092a3a7_EX_01_structured.csv` (`row:167`) and `delivered` in `4924aa87_EX_01_structured.csv` (`row:167`), while `SFID-67315E` is recorded as blank in `3092a3a7_EX_01_structured.csv` (`row:339`) and `delivered` in `e9601319_EX_01_structured.csv` (`row:339`).

---

## Turnover

We recommend moving for a turnover order directed to **`Pendant-2` only** (stipulated inventory value and net equity realizable on sale of **$4,150.00**), applying **$2,500.00** of the net sale proceeds to satisfy the judgment principal in full and returning the **$1,650.00** surplus to the debtor, leaving a **$0.00** remaining principal balance (**$0.00 deficiency**).

### Governing Legal Framework and Exemption Analysis

Under **Fed. R. Civ. P. 69(a)(1)**, proceedings supplementary to and in aid of judgment or execution in the Northern District of Illinois are governed by Illinois procedure and exemption law (no federal statute supersedes; the Federal Debt Collection Procedures Act, 28 U.S.C. § 3001 et seq., applies only to debts owed to the United States). Illinois supplementary proceedings are governed by **735 ILCS 5/2-1402** and **Illinois Supreme Court Rule 277**. Under **735 ILCS 5/2-1402(c)(1)**, the court may compel the judgment debtor to deliver up non-exempt personal property in his or her possession or control, capable of delivery and to which title or right of possession is not substantially disputed, for public sale under **735 ILCS 5/2-1402(e)** (executed in federal court via the U.S. Marshal pursuant to Rule 69(a) and 28 U.S.C. § 566), with proceeds applied to satisfy the judgment and any surplus returned to the debtor.

Although the debtor—as an Illinois resident **sole proprietor** (a natural person) holding personal rather than business property—is eligible in principle to invoke Illinois personal property exemptions under **735 ILCS 5/12-1001**, **neither pendant enjoys any exemption here**:

1. **No specific Illinois jewelry exemption (`jewelry_limit = $0.00`)**: As of February 28, 2026, **735 ILCS 5/12-1001** contains **no specific statutory exemption or dollar ceiling for jewelry**.
2. **Inapplicability of "necessary wearing apparel" (`735 ILCS 5/12-1001(a)`)**: While § 12-1001(a) exempts "necessary wearing apparel, bible, school books, and family pictures," purely ornamental **decorative pendants** are not necessary wearing apparel (nor is § 12-1001(a) a specific jewelry exemption).
3. **Exhaustion of the wildcard exemption (`735 ILCS 5/12-1001(b)`)**: In Illinois, decorative jewelry can ordinarily be sheltered only under the $4,000 general wildcard exemption for "any other property" (§ 12-1001(b)), which is not a specific jewelry exemption and is stipulated to be exhausted or unavailable.
4. **Inapplicability of federal bankruptcy exemptions (`11 U.S.C. § 522(d)(4)`)**: The debtor cannot invoke the federal Bankruptcy Code's jewelry exemption (adjusted to $2,125 effective April 1, 2025 under 11 U.S.C. § 104) for two independent reasons: (a) this is a non-bankruptcy Rule 69(a) supplementary proceeding, not a Title 11 case, and (b) Illinois opted out of federal § 522(d) exemptions under **735 ILCS 5/12-1201**, prohibiting Illinois residents from claiming § 522(d) exemptions even in bankruptcy.

### Equity Summary and Proposed Turnover Selection

| Metric | Amount (USD) |
|---|---|
| Statutory jewelry dollar ceiling (`735 ILCS 5/12-1001`) | $0.00 |
| Protected equity across both pendants | $0.00 |
| Reachable equity — `Pendant-1` | $1,680.00 |
| Reachable equity — `Pendant-2` | $4,150.00 |
| Total reachable equity across both pendants | $5,830.00 |
| Judgment principal demand | $2,500.00 |
| Recommended turnover value applied to judgment (`Pendant-2`) | $2,500.00 |
| Estimated surplus returned to debtor from sale of `Pendant-2` | $1,650.00 |
| Remaining judgment principal balance (deficiency) | $0.00 |

Although both pendants are wholly non-exempt ($5,830.00 total reachable equity), our proposed order should request turnover of **`Pendant-2` only**:

- **`Pendant-1` alone ($1,680.00)** is insufficient to satisfy the $2,500.00 judgment principal, leaving an $820.00 shortfall.
- **`Pendant-2` alone ($4,150.00)**—given the parties' stipulation that $4,150.00 is the *net equity realizable on sale* and that the debtor owns and holds it free of liens—completely satisfies the **$2,500.00** judgment principal on its own, leaving a **$0.00** deficiency and returning $1,650.00 in surplus proceeds to the debtor under **735 ILCS 5/2-1402(e)**.
- **Seeking both pendants ($5,830.00)** would unnecessarily seize a second asset when one stipulated asset satisfies 100% of the debt, and would exceed Illinois's statutory double-the-balance-due restraint ceiling (**$5,000.00** = 2 × $2,500.00) under **735 ILCS 5/2-1402(f)(1)**—whereas `Pendant-2` ($4,150.00) falls cleanly within that statutory proportionality ceiling. Should the debtor prefer to retain `Pendant-2`, the debtor remains free to satisfy the $2,500.00 judgment in cash prior to liquidation.
