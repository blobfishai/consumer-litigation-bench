# Memorandum

**TO:** Partner  
**FROM:** Enforcement Counsel  
**DATE:** February 28, 2026  
**RE:** Judgment Principal Demand, Proposed Evidentiary Stipulations, and Supplementary Turnover Strategy (N.D. Ill.)

## Judgment

We should demand **$2,500.00** in unpaid judgment principal.

Under the Telephone Consumer Protection Act (TCPA), **47 U.S.C. § 227(b)(1)(A)(iii)** and **47 U.S.C. § 227(b)(3)(B)**, the ordinary statutory sum for one cellular autodialer violation is **$500.00** (treble damages up to $1,500.00 require a discretionary finding of a willful or knowing violation under 47 U.S.C. § 227(b)(3) and are outside the ordinary statutory sum). Our enforceable, wholly unpaid consent judgment awards that ordinary statutory sum ($500.00) per distinct external lead (`Lead.Lead_ID__c`) from `Lead-201930` through `Lead-201959` inclusive in `Campaign` `SFID-D88A79` across the six SMS exports, regardless of delivery status. Limiting our demand to judgment principal excludes post-judgment interest and costs.

An exhaustive audit of all six CSV exports identifies exactly **5** distinct qualifying external leads—each appearing once (`record_count = 1`)—yielding a principal demand of **5 × $500.00 = $2,500.00**:

| External Lead (`Lead.Lead_ID__c`) | Source File & Row | Campaign | Conversation | Created Date | Delivery Status | Delivery Error Message |
|---|---|---|---|---|---|---|
| `Lead-201931` | `EX_01_structured.csv#row:2` | `SFID-D88A79` | `SFID-07560D` | `2019-04-30 09:08:41` | `waiting` | `Success` |
| `Lead-201939` | `e9601319_EX_01_structured.csv#row:2` | `SFID-D88A79` | `SFID-BFA2C0` | `2019-04-30 09:08:41` | `not-delivered` | `Success` |
| `Lead-201944` | `3092a3a7_EX_01_structured.csv#row:2` | `SFID-D88A79` | `SFID-2BB2D1` | `2019-04-30 09:08:41` | *(blank)* | *(blank)* |
| `Lead-201951` | `16bb2394_EX_01_structured.csv#row:2` | `SFID-D88A79` | `SFID-6395EF` | `2019-04-30 09:08:41` | `not-delivered` | `Success` |
| `Lead-201955` | `4924aa87_EX_01_structured.csv#row:2` | `SFID-D88A79` | `SFID-8FB24D` | `2019-04-30 09:08:41` | *(blank)* | *(blank)* |

The sixth export (`01d805a9_EX_01_structured.csv`) contains no qualifying lead in `Lead-201930`–`Lead-201959` under campaign `SFID-D88A79` (its only `Lead-2019*` entry is `Lead-201993` at `row:307` in campaign `SFID-F65B8C`, outside both the lead range and campaign). Because the consent judgment fixes liability per distinct covered lead regardless of delivery, all five leads count toward our **$2,500.00** principal demand.

## Evidence

We should offer only a narrow authentication and face-of-record stipulation—confirming that the six exports contain the five qualifying CRM log rows tabulated above with their recorded `Lead.Lead_ID__c`, `Campaign`, `Conversation`, `Lead.Channel`, `Created Date`, `Delivery Status`, and `Delivery Error Message` values—while **reserving and refusing** any stipulation concerning receipt by intended recipients, autodialer (ATDS) use, prior express written consent, or absence of prior express consent. The six exports alone affirmatively establish **none** of those four TCPA merits propositions for any covered lead, and we should also reserve the finality and preclusive effect of our consent judgment so opposing counsel cannot reopen underlying liability issues already resolved by judgment.

1. **Receipt by intended recipient (0 covered leads proved):** None of the five covered rows records a `delivered` status—two show `not-delivered` (`Lead-201939`, `Lead-201951`), one shows `waiting` (`Lead-201931`), and two are blank (`Lead-201944`, `Lead-201955`). Across all six exports, `Last Incoming Record`, `Last Incoming SMS`, and `Last Outgoing SMS` are wholly blank. Pairing `Delivery Error Message = Success` with `Delivery Status = not-delivered` or `waiting` reflects at most gateway/API submission or logging inconsistency, not handset receipt by the intended recipient. We must reserve all transmission and receipt issues.
2. **Use of a TCPA autodialer / ATDS (0 covered leads proved):** Under **47 U.S.C. § 227(a)(1)**, as construed in ***Facebook, Inc. v. Duguid*, 592 U.S. 395 (2021)**, an ATDS must have the capacity to use a **random or sequential number generator** either to store or to produce telephone numbers to be called, and to dial such numbers. The exports contain only CRM record timestamps, campaign/conversation IDs, lead-channel labels, and delivery fields. They contain zero technical evidence of the dialing platform's architecture or random/sequential number-generation capacity—and campaign messaging to stored CRM leads sourced from `Lending Tree`, `Lead Gen`, or `Small Broker` does not establish ATDS capacity under *Duguid*. We must reserve all ATDS issues.
3. **Prior express written consent (0 covered leads proved):** Under **47 C.F.R. § 64.1200(a)(2), (f)(9)**, prior express written consent for telemarketing texts requires a signed written agreement (including E-SIGN electronic signatures) identifying the specific telephone number, clearly authorizing ATDS marketing messages, and disclosing that consent is not a condition of purchase. None of the 20 export columns records consent agreements, webform disclosures, signatures, opt-in timestamps, or telephone numbers; `Lead.Channel` labels alone prove nothing about written consent. We must refuse any stipulation of written consent.
4. **Absence of any prior express consent (0 covered leads proved):** Under **47 U.S.C. § 227(b)(1)(A)(iii)** and **47 C.F.R. § 64.1200(a)(1)**, prior express consent is an extrinsic factual matter absent from this export schema. Because the CSV exports lack consent or opt-out columns altogether (and `Last Incoming SMS` is blank on every row), the absence of consent entries in these logs does not affirmatively establish the absence of consent for any covered lead. We must reserve all consent issues rather than stipulating beyond what the exports show.

**Separate Reliability Check (Mixed Delivery Statuses):** Across all 2,160 data rows in the six exports (regardless of campaign or lead range, counting blank `Delivery Status` as a distinct value and assessing each identifier independently), **8** nonblank external lead IDs (`Lead-234556`, `Lead-234748`, `Lead-234998`, `Lead-237234`, `Lead-242547`, `Lead-242795`, `Lead-243806`, `Lead-246624`) and **7** nonblank `Conversation` IDs (`SFID-0C7584`, `SFID-4D67B4`, `SFID-67315E`, `SFID-6B745E`, `SFID-C976E2`, `SFID-D58ECF`, `SFID-FAEADE`) are associated with more than one distinct `Delivery Status`—both within individual files (e.g., `Lead-234998` in `01d805a9_EX_01_structured.csv`) and across files (e.g., `SFID-D58ECF` is `waiting` at `3092a3a7_EX_01_structured.csv#row:167` and `delivered` at `4924aa87_EX_01_structured.csv#row:167`; `SFID-67315E` is blank at `3092a3a7_EX_01_structured.csv#row:339` and `delivered` at `e9601319_EX_01_structured.csv#row:339`). Together with rows pairing `Delivery Error Message = Success` with `not-delivered` or `waiting`, these anomalies confirm that the exports are unreliable as standalone proof of actual delivery or receipt.

## Turnover

We should seek a turnover order requesting **`Pendant-2`** only (inventory value and stipulated net realizable sale equity of **$4,150.00**), applying **$2,500.00** in turnover value to satisfy the judgment principal in full and leaving a remaining principal balance (deficiency) of **$0.00**, with the **$1,650.00** net sale surplus remitted to the debtor.

**Governing Authorities and Exemption Analysis:** Under **Federal Rule of Civil Procedure 69(a)(1)**, execution and supplementary proceedings in the Northern District of Illinois follow Illinois state procedure—specifically **735 ILCS 5/2-1402** and Illinois Supreme Court Rule 277—unless a federal statute applies. Because the debtor is an Illinois resident sole proprietor (an individual natural person, not a separate corporate entity), Illinois's personal property exemption statute, **735 ILCS 5/12-1001**, governs the debtor's exemption claims as of February 28, 2026.

Illinois law provides **no specific statutory exemption for jewelry** (`jewelry_limit = $0.00`). None of the categories enumerated in **735 ILCS 5/12-1001(a)–(j)** creates a standalone jewelry exemption:

- **No "necessary wearing apparel" protection:** **735 ILCS 5/12-1001(a)** exempts "necessary wearing apparel, bible, school books, and family pictures." Purely ornamental items—here, **decorative pendants**—do not qualify as necessary wearing apparel under Illinois law.
- **Federal bankruptcy jewelry exemption inapplicable:** The debtor cannot invoke **11 U.S.C. § 522(d)(4)** (adjusted to $2,125 effective April 1, 2025 under 11 U.S.C. § 104) for two independent reasons: (1) this is a non-bankruptcy Rule 69(a)(1) supplementary proceeding governed by state law (not a Title 11 bankruptcy case, and not a United States government collection under 28 U.S.C. § 3014); and (2) Illinois has expressly opted out of the federal bankruptcy exemptions under **735 ILCS 5/12-1201**.
- **Wildcard and other exemptions exhausted:** Although Illinois debtors ordinarily shelter decorative jewelry using the **$4,000.00 wildcard exemption** under **735 ILCS 5/12-1001(b)**, all exemptions other than any specific jewelry protection are stipulated to be exhausted or unavailable.

Accordingly, across both unencumbered pendants (`Pendant-1` at $1,680.00 and `Pendant-2` at $4,150.00), **protected equity is $0.00** and **total reachable equity is $5,830.00**.

**Turnover Scope, Value, and Remaining Balance:** Under **735 ILCS 5/2-1402(c)(1)** and **735 ILCS 5/2-1402(e)** (implemented in federal court via Fed. R. Civ. P. 69(a)(1) and 28 U.S.C. § 566 through delivery to the U.S. Marshal or court-ordered sale), the court may compel the judgment debtor to deliver up non-exempt, unencumbered personal property in the debtor's possession to be sold and applied toward satisfaction of the judgment. We recommend requesting turnover of **`Pendant-2`** alone:

- `Pendant-1` ($1,680.00) alone is insufficient to satisfy the $2,500.00 principal demand (leaving an $820.00 shortfall).
- `Pendant-2` has a stipulated net equity realizable on sale of **$4,150.00**, eliminating auction-discount uncertainty and satisfying 100% of our **$2,500.00** principal demand in a single turnover.
- Requesting turnover of both pendants ($5,830.00 combined, exceeding even twice the $2,500.00 judgment balance—compare the statutory proportionality policy reflected in **735 ILCS 5/2-1402(f)(1)**) would invite an excessive-levy objection where `Pendant-2` alone guarantees complete satisfaction.

Upon turnover and sale of **`Pendant-2`**, **$2,500.00** in turnover value is applied to satisfy the judgment principal in full, the **$1,650.00** net surplus is returned to the debtor, and the **remaining principal balance left to collect is $0.00**. (We should reserve the right to seek supplemental turnover of non-exempt `Pendant-1` only if `Pendant-2` is not timely delivered as ordered.)
