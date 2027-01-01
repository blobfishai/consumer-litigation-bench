# Memorandum

**TO:** Litigation Partner  
**FROM:** Associate  
**DATE:** February 28, 2026  
**RE:** Consent Judgment Enforcement, Proposed Turnover Order, and Evidentiary Stipulations (N.D. Ill.)

---

## Judgment

We should demand **$2,500.00** in unpaid judgment principal.

Under the Telephone Consumer Protection Act (TCPA), **47 U.S.C. § 227(b)(1)(A)(iii)** prohibits making non-emergency calls—including SMS text messages (*Campbell-Ewald Co. v. Gomez*, 577 U.S. 153, 156 (2016); *Blow v. Bijora, Inc.*, 855 F.3d 793 (7th Cir. 2017))—to any cellular telephone number using an automatic telephone dialing system (ATDS) without the called party's prior express consent. The private right of action in **47 U.S.C. § 227(b)(3)(B)** fixes the ordinary statutory sum at **$500.00 per violation** (whereas enhanced damages up to $1,500.00 per violation require a discretionary finding of willful or knowing conduct under § 227(b)(3)). Because our consent judgment awards the ordinary statutory sum for one TCPA cellular autodialer violation per distinct external lead (`Lead.Lead_ID__c`) from `Lead-201930` through `Lead-201959` inclusive in campaign `SFID-D88A79` (`Campaign`) across all six exports—regardless of delivery—the unit award is **$500.00**.

Review of all 2,160 data rows across the six CSV exports identifies exactly **5** qualifying distinct external leads (each appearing once, with no duplicates across files):

| External Lead (`Lead.Lead_ID__c`) | File & Row | Campaign | Conversation | Timestamp (`Created Date`) | Delivery Status | Delivery Error Message |
|---|---|---|---|---|---|---|
| `Lead-201931` | `EX_01_structured.csv` (`row:2`) | `SFID-D88A79` | `SFID-07560D` | `2019-04-30 09:08:41` | `waiting` | `Success` |
| `Lead-201939` | `e9601319_EX_01_structured.csv` (`row:2`) | `SFID-D88A79` | `SFID-BFA2C0` | `2019-04-30 09:08:41` | `not-delivered` | `Success` |
| `Lead-201944` | `3092a3a7_EX_01_structured.csv` (`row:2`) | `SFID-D88A79` | `SFID-2BB2D1` | `2019-04-30 09:08:41` | *(blank)* | *(blank)* |
| `Lead-201951` | `16bb2394_EX_01_structured.csv` (`row:2`) | `SFID-D88A79` | `SFID-6395EF` | `2019-04-30 09:08:41` | `not-delivered` | `Success` |
| `Lead-201955` | `4924aa87_EX_01_structured.csv` (`row:2`) | `SFID-D88A79` | `SFID-8FB24D` | `2019-04-30 09:08:41` | *(blank)* | *(blank)* |

The sixth export, `01d805a9_EX_01_structured.csv`, contains no covered leads: its earliest `SFID-D88A79` lead is `Lead-202001` (`row:2`, outside the covered range), and `Lead-201993` (`row:307`) is both outside `Lead-201930`–`Lead-201959` and assigned to campaign `SFID-F65B8C`. Multiplying 5 covered leads by $500.00 yields a principal demand of **$2,500.00** (limiting our demand to judgment principal and excluding post-judgment interest under 28 U.S.C. § 1961).

---

## Evidence

### Stipulations We Can Offer
From the six exports alone, we can offer only narrow, purely clerical stipulations concerning the face of the records for the five covered leads:
1. Each of the five external leads (`Lead-201931`, `Lead-201939`, `Lead-201944`, `Lead-201951`, and `Lead-201955`) appears in one qualifying row associated with `Campaign = SFID-D88A79`, each bearing `Created Date = 2019-04-30 09:08:41`, its respective `Lead.Lead ID`, `Lead.Channel` (`Lending Tree`, `Lead Gen`, or `Small Broker`), and `Conversation` identifier.
2. As reflected in the table above, none of the five rows records a `Delivery Status` of `"delivered"`; two record `"not-delivered"` with `Delivery Error Message = "Success"`, one records `"waiting"` with `Delivery Error Message = "Success"`, and two leave both delivery fields blank.

### Propositions We Must Reserve
We should **refuse to stipulate** to—and expressly reserve all rights and proof regarding—each of the four substantive TCPA propositions because the exports alone affirmatively establish **none** of them for any covered lead:

- **Receipt by the intended recipient (`receipt_ids`: none):** None of the five covered leads even carries a `"delivered"` status. Moreover, `Delivery Error Message = "Success"` routinely appears alongside `"not-delivered"` and `"waiting"` statuses throughout the exports, showing at most messaging-gateway or API acceptance rather than actual handset delivery—much less receipt by the intended subscriber rather than a reassigned or erroneous number.
- **Use of a TCPA autodialer (`atds_ids`: none):** Under **47 U.S.C. § 227(a)(1)** and ***Facebook, Inc. v. Duguid***, 592 U.S. 395 (2021), an ATDS must have the capacity to use a random or sequential number generator either to store or to produce telephone numbers to be dialed. Simultaneous campaign timestamps (`2019-04-30 09:08:41`) and CRM campaign metadata are consistent with automated batch messaging to a stored lead list, which does not establish random or sequential number generation. The exports contain no technical evidence of dialing-system architecture or capacity.
- **Prior express written consent (`written_consent_ids`: none):** Under **47 C.F.R. § 64.1200(a)(2), (f)(9)**, prior express written consent for telemarketing requires a signed written agreement (including an E-SIGN-compliant electronic signature) clearly and conspicuously authorizing ATDS calls or texts to a designated telephone number and disclosing that consent is not a condition of purchase. Lead-acquisition labels (`Lending Tree`, `Lead Gen`, `Small Broker`) establish only lead source, not disclosures, signatures, or authorizations.
- **Absence of any prior express consent (`no_consent_ids`: none):** Conversely, silence in a transmission log does not affirmatively prove that no consent existed in extrinsic lead-intake forms or separate CRM records. All incoming-message columns (`Last Incoming SMS`, `Last Incoming Record`) are blank across all 2,160 rows, so the exports show no opt-out or revocation either. Furthermore, prior express consent is an affirmative defense on which the calling party bears the burden of proof (*Blow v. Bijora, Inc.*, 855 F.3d 793, 803 (7th Cir. 2017)).

### Export Reliability Check
Across all 2,160 rows in all six exports (regardless of campaign or lead range, counting blank status as a distinct value and assessing each identifier independently), we flagged material delivery-status inconsistencies that further counsel against overbroad stipulations:
- **8 mixed external lead IDs (`Lead.Lead_ID__c`)** appear with more than one distinct `Delivery Status`: `Lead-234556`, `Lead-234748`, `Lead-234998`, `Lead-237234`, `Lead-242547`, `Lead-242795`, `Lead-243806`, and `Lead-246624`.
- **7 mixed conversation IDs (`Conversation`)** appear with more than one distinct `Delivery Status`: `SFID-0C7584`, `SFID-4D67B4`, `SFID-67315E` (blank vs. `delivered`), `SFID-6B745E`, `SFID-C976E2`, `SFID-D58ECF` (`3092a3a7_EX_01_structured.csv#row:167` `waiting` vs. `4924aa87_EX_01_structured.csv#row:167` `delivered`), and `SFID-FAEADE`.

---

## Turnover

We should seek a turnover order targeting **`Pendant-2`** alone, applying **$2,500.00** of its net sale proceeds to satisfy the judgment principal in full and leaving a remaining principal balance (deficiency) of **$0.00** (with the **$1,650.00** net sale surplus refunded to the judgment debtor).

### Governing Authorities and Exemption Analysis
1. **Federal-State Enforcement Framework:** Under **Fed. R. Civ. P. 69(a)(1)**, proceedings supplementary to and in aid of judgment or execution in the Northern District of Illinois must accord with Illinois procedure unless a federal statute governs. No federal exemption statute applies to private TCPA civil money judgments (the Federal Debt Collection Procedures Act, 28 U.S.C. § 3014, governs only debts owed to the United States). Illinois supplementary proceedings are governed by **735 ILCS 5/2-1402** and **Illinois Supreme Court Rule 277**.
2. **Turnover Authority and Exempt-Property Bar:** Under **735 ILCS 5/2-1402(c)(1)** and **(e)**, the court may compel the judgment debtor to deliver up non-exempt personal property in the debtor's possession or control, capable of delivery and free of substantial title dispute, for execution sale with proceeds applied to the judgment and any surplus returned to the debtor. Under **735 ILCS 5/2-1402(j)**, the court may not compel turnover of statutorily exempt property.
3. **No Specific Illinois Jewelry Exemption (`jewelry_limit` = $0.00):** Because the judgment debtor is an Illinois resident sole proprietor (an individual, as a sole proprietorship has no legal existence separate from its natural-person owner), Illinois personal property exemptions under **735 ILCS 5/12-1001** apply to personal-use property. However, as of February 28, 2026, **735 ILCS 5/12-1001 contains no specific statutory exemption for jewelry**:
   - Decorative pendants do not qualify as "necessary wearing apparel" under **735 ILCS 5/12-1001(a)**; Illinois and Northern District of Illinois precedent limits that provision to ordinary clothing and at most modest items of practical or sentimental necessity, excluding purely ornamental or decorative jewelry (*In re Deacon*, 27 F. Supp. 296 (S.D. Ill. 1939); *In re Rosenzweig*, 245 B.R. 836 (Bankr. N.D. Ill. 2000)).
   - Illinois debtors ordinarily shield decorative jewelry only under the $4,000 general wildcard exemption in **735 ILCS 5/12-1001(b)**, which is not a specific jewelry exemption and is stipulated here to be exhausted or unavailable along with all other non-jewelry exemptions.
   - The federal bankruptcy jewelry exemption (**11 U.S.C. § 522(d)(4)**, adjusted to $2,125 effective April 1, 2025) does not apply for two independent reasons: this is a Rule 69 supplementary proceeding rather than a Title 11 bankruptcy case, and Illinois has opted out of the federal § 522(d) exemptions under **735 ILCS 5/12-1201**.

### Equity Accounting and Asset Selection
- **Statutory Jewelry Ceiling (`jewelry_limit`):** **$0.00**
- **Total Protected Equity (`protected_equity`):** **$0.00**
- **Total Reachable Equity (`reachable_equity`):** **$5,830.00** (`Pendant-1` at $1,680.00 + `Pendant-2` at $4,150.00, both owned free of liens with stipulated net realizable sale equity)
- **Recommended Turnover Property (`asset_ids`):** **`Pendant-2`** only
- **Turnover Value Applied to Judgment (`turnover`):** **$2,500.00**
- **Remaining Principal Balance (`deficiency`):** **$0.00**

We recommend requesting turnover of **`Pendant-2`** alone rather than `Pendant-1` alone or both pendants together. Because the parties stipulate that each inventory value equals the net equity realizable on sale, **`Pendant-2`** ($4,150.00) alone satisfies the entire $2,500.00 judgment principal in a single execution sale while returning $1,650.00 in surplus proceeds to the debtor under **735 ILCS 5/2-1402(e)**. Requesting `Pendant-1` alone ($1,680.00) would leave an $820.00 shortfall, whereas requesting both pendants ($5,830.00) would seek more than necessary to satisfy the judgment—exceeding even the statutory cap of double the balance due ($5,000.00) applicable to citation restraints under **735 ILCS 5/2-1402(f)(1)**. Should `Pendant-2` become unavailable or not be surrendered, `Pendant-1` remains unexempt and reachable for supplemental enforcement.
