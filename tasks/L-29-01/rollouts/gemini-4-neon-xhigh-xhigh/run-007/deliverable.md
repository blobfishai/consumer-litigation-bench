# MEMORANDUM

**TO:** Supervising Partner  
**FROM:** Litigation Associate  
**DATE:** February 28, 2026  
**RE:** Judgment Enforcement, Proposed Evidentiary Stipulations, and Turnover Strategy (N.D. Ill.)

## Judgment

We should demand **$2,500.00** in unpaid judgment principal, representing **$500.00** per violation across **5 distinct covered external leads**.

Under the Telephone Consumer Protection Act (TCPA), **47 U.S.C. § 227(b)(1)(A)(iii)** prohibits making non-emergency calls—including SMS text messages, *see Campbell-Ewald Co. v. Gomez*, 577 U.S. 153, 156 (2016); *Warciak v. Subway Restaurants, Inc.*, 949 F.3d 354, 356 (7th Cir. 2020)—using an automatic telephone dialing system (ATDS) to any telephone number assigned to a cellular telephone service without prior express consent. Under **47 U.S.C. § 227(b)(3)(B)**, the ordinary statutory sum is **$500.00 per violation** (excluding discretionary treble damages of up to $1,500 for willful or knowing violations under § 227(b)(3)). Because our consent judgment is enforceable and wholly unpaid as of February 28, 2026, it binds the parties as a final judgment on its express payment term (*Rufo v. Inmates of Suffolk County Jail*, 502 U.S. 367, 378 (1992)), which awards $500.00 per distinct external lead (`Lead.Lead_ID__c`) from `Lead-201930` through `Lead-201959` inclusive in `Campaign` `SFID-D88A79` across all six exports, regardless of delivery status.

An audit of all 2,160 data rows across the six CSV exports (360 data rows per file; 347 rows in campaign `SFID-D88A79`) establishes exactly **5 qualifying rows**, corresponding to **5 distinct covered external leads** (one qualifying row per lead; `01d805a9_EX_01_structured.csv` starts at `Lead-202001` in `row:2` and contains no covered leads):

| External Lead (`Lead.Lead_ID__c`) | Source Export | Row | Campaign | Conversation | Delivery Status | Delivery Error Message |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `Lead-201931` | `EX_01_structured.csv` | `row:2` | `SFID-D88A79` | `SFID-07560D` | `waiting` | `Success` |
| `Lead-201939` | `e9601319_EX_01_structured.csv` | `row:2` | `SFID-D88A79` | `SFID-BFA2C0` | `not-delivered` | `Success` |
| `Lead-201944` | `3092a3a7_EX_01_structured.csv` | `row:2` | `SFID-D88A79` | `SFID-2BB2D1` | *(blank)* | *(blank)* |
| `Lead-201951` | `16bb2394_EX_01_structured.csv` | `row:2` | `SFID-D88A79` | `SFID-6395EF` | `not-delivered` | `Success` |
| `Lead-201955` | `4924aa87_EX_01_structured.csv` | `row:2` | `SFID-D88A79` | `SFID-8FB24D` | *(blank)* | *(blank)* |

At **$500.00** per distinct covered lead across **5** covered leads, our demand limited to judgment principal is **$2,500.00**.

## Evidence

We should offer only **narrow, face-of-record stipulations** describing what the six CSV exports log for the 5 covered leads, while **reserving (declining to stipulate to) all four substantive TCPA merits propositions** and preserving evidentiary objections to export reliability and completeness.

### Stipulations We Can Offer

From the exports alone, we can stipulate strictly to the objective record contents of the five qualifying rows: (1) that across the six exports, exactly five records match `Lead-201930` through `Lead-201959` in `Campaign` `SFID-D88A79` (`Lead-201931`, `Lead-201939`, `Lead-201944`, `Lead-201951`, and `Lead-201955`); (2) each record's exact source file, `row:2` position, `Lead.Lead ID`, `Lead.Channel` (`Lending Tree`, `Lead Gen`, or `Small Broker`), `Conversation` ID, `Created Date` (`2019-04-30 09:08:41`), and logged `Delivery Status` / `Delivery Error Message` values (`waiting`/`Success` for `Lead-201931`; `not-delivered`/`Success` for `Lead-201939` and `Lead-201951`; blank/blank for `Lead-201944` and `Lead-201955`); and (3) that all incoming-SMS columns (`Last Incoming Record`, `Last Incoming SMS`, and related fields) are blank across the exports. Any stipulation should expressly recite that under our enforceable consent judgment, the $500.00 per-lead award applies regardless of delivery and does not reopen underlying TCPA liability.

### Propositions to Reserve (Not Proved by the Exports Alone)

For **0 of the 5 covered leads** do the exports alone affirmatively establish any of the following substantive propositions:

1. **Receipt by the Intended Recipient (0 covered leads):** None of the five covered leads is logged as `delivered`—two are `not-delivered`, one is `waiting`, and two are blank. Although three rows display `Delivery Error Message = "Success"`, that string routinely co-occurs dataset-wide with `not-delivered` (708 rows) and `waiting` (144 rows), showing at most API/gateway submission without an error code rather than actual handset receipt. All incoming-SMS columns are blank, and the exports lack phone numbers, carrier delivery receipts, and subscriber verification.
2. **Use of a TCPA Autodialer (0 covered leads):** Under **47 U.S.C. § 227(a)(1)**, ***Facebook, Inc. v. Duguid*, 592 U.S. 395, 402–09 (2021)**, and ***Gadelhak v. AT&T Services, Inc.*, 950 F.3d 458, 468–69 (7th Cir. 2020)**, an ATDS must have the capacity either to store a telephone number using a random or sequential number generator (RSNG) or to produce a telephone number using an RSNG. Simultaneous campaign timestamps (`2019-04-30 09:08:41`) tied to a stored CRM lead database (`Lead.Channel`, `Lead.Lead_ID__c`, `Campaign`) do not establish RSNG capacity or use; technical platform discovery would be required.
3. **Prior Express Written Consent (0 covered leads):** Under **47 C.F.R. § 64.1200(a)(2), (f)(9)**, prior express written consent for telemarketing requires a signed written agreement clearly and conspicuously authorizing ATDS texts to a specified telephone number without conditioning purchase. The exports contain no consent agreements, opt-in webform disclosures, timestamps, signatures, or message content; `Lead.Channel` values (`Lending Tree`, `Lead Gen`, `Small Broker`) alone do not prove compliant written consent.
4. **Absence of Any Prior Express Consent (0 covered leads):** Under **47 U.S.C. § 227(b)(1)(A)** and **47 C.F.R. § 64.1200(a)(1)**, prior express consent is an affirmative defense (*Blow v. Bijora, Inc.*, 855 F.3d 793, 803 (7th Cir. 2017)). The exports contain no consent-tracking, opt-out (`STOP`), revocation, or Do-Not-Call fields (all incoming-message columns are blank). Silence in a delivery log does not affirmatively prove lack of consent.

### Reliability Check and Evidentiary Reservations

A dataset-wide reliability check across all 2,160 rows—assessing each nonblank identifier independently within and across all six files and counting blank delivery status as a distinct status—reveals material internal inconsistencies that independently require reserving authenticity and business-record trustworthiness objections under **Fed. R. Evid. 803(6)** and **Fed. R. Evid. 901**:

- **8 Mixed External Leads (`Lead.Lead_ID__c`):** `Lead-234556`, `Lead-234748`, `Lead-234998`, `Lead-237234`, `Lead-242547`, `Lead-242795`, `Lead-243806`, and `Lead-246624` appear with more than one distinct delivery status (including within single files and across files).
- **7 Mixed Conversations (`Conversation`):** `SFID-0C7584`, `SFID-4D67B4`, `SFID-67315E`, `SFID-6B745E`, `SFID-C976E2`, `SFID-D58ECF`, and `SFID-FAEADE` carry conflicting delivery statuses across exports—for instance, `SFID-D58ECF` is logged as `waiting` in `3092a3a7_EX_01_structured.csv#row:167` and `delivered` in `4924aa87_EX_01_structured.csv#row:167`, and `SFID-67315E` has a blank status in `3092a3a7_EX_01_structured.csv#row:339` but `delivered` in `e9601319_EX_01_structured.csv#row:339`.

## Turnover

We should seek a turnover order compelling the judgment debtor to surrender **`Pendant-2` only** (stipulated value and net realizable sale equity of **$4,150.00**) to the U.S. Marshal for judicial sale, applying **$2,500.00** of the net proceeds to satisfy the judgment principal in full, refunding the **$1,650.00** surplus to the debtor, and leaving a remaining balance of **$0.00** to collect.

### Governing Authorities and Illinois Exemption Analysis

Under **Fed. R. Civ. P. 69(a)(1)**, execution and supplementary proceedings on a money judgment in the Northern District of Illinois are governed by Illinois procedure and exemption law—specifically **735 ILCS 5/2-1402** (supplementary proceedings), **Illinois Supreme Court Rule 277**, and **735 ILCS 5/12-1001** (personal property exemptions), with federal judicial sales executed by the U.S. Marshal under **28 U.S.C. § 566(c)**. Under **735 ILCS 5/2-1402(c)(1)** and **(e)**, the court may compel the judgment debtor to deliver up non-exempt personal property in his possession and control for sale, with net proceeds applied toward the judgment and any surplus returned to the debtor. Exempt property cannot be ordered turned over (**735 ILCS 5/2-1402(j)**; see also **735 ILCS 5/12-1002** on scheduling exemptions).

Although an Illinois resident sole proprietor is a natural person eligible for personal-use exemptions under 735 ILCS 5/12-1001 (unlike a corporation), **Illinois provides no specific statutory exemption for jewelry (`$0.00` ceiling)** as of February 28, 2026:

- **No Illinois Jewelry Exemption (`735 ILCS 5/12-1001` & `735 ILCS 5/2-1402(b)`):** Section 12-1001 (mirrored in the statutory citation notice in 735 ILCS 5/2-1402(b)) lists all exempt personal property categories—wearing apparel, wildcard, vehicle, tools of the trade, health aids, life insurance, public benefits, bodily injury awards, and college savings/ABLE accounts—without any specific exemption for jewelry. Purely decorative pendants do not qualify as "necessary wearing apparel" under **735 ILCS 5/12-1001(a)**, and Illinois's **$4,000.00 wildcard exemption** under **735 ILCS 5/12-1001(b)** is a general property exemption rather than a specific protection for jewelry; furthermore, all exemptions other than any specific jewelry protection are stipulated exhausted or unavailable.
- **Federal Bankruptcy Exemptions Are Inapplicable:** The federal bankruptcy jewelry exemption under **11 U.S.C. § 522(d)(4)** ($2,125 as of April 1, 2025) does not apply for two independent reasons: (1) this is a civil judgment supplementary proceeding governed by Illinois law under **Fed. R. Civ. P. 69(a)(1)**, not a bankruptcy case; and (2) even in bankruptcy, Illinois has opted out of federal § 522(d) exemptions via **735 ILCS 5/12-1201** pursuant to **11 U.S.C. § 522(b)(2)**.

Accordingly, across both unencumbered decorative pendants (`Pendant-1` at $1,680.00 and `Pendant-2` at $4,150.00):
- **Statutory jewelry ceiling:** **$0.00**
- **Protected equity:** **$0.00**
- **Total reachable equity:** **$5,830.00**

### Property to Request, Turnover Value, and Remaining Balance

- **Property to Request:** **`Pendant-2` only** (stipulated net realizable equity **$4,150.00**). Seeking `Pendant-1` alone ($1,680.00) would fall short of the $2,500.00 demand and leave an **$820.00** deficiency. Conversely, requesting both pendants ($5,830.00) would seek seizure of over 233% of the judgment principal—exceeding even the double-the-balance-due ceiling ($5,000.00) reflected in **735 ILCS 5/2-1402(f)(1)**—when the parties have stipulated that `Pendant-2` alone realizes **$4,150.00** net on sale. Limiting turnover to `Pendant-2` secures complete satisfaction in one sale while avoiding excessive-seizure objections (and we may include standard language preserving our citation lien and right to seek supplemental turnover of `Pendant-1` only if `Pendant-2` is not surrendered as ordered).
- **Turnover Value Applied to Judgment:** **$2,500.00** applied to satisfy judgment principal in full, with the **$1,650.00** surplus returned to the judgment debtor pursuant to **735 ILCS 5/2-1402(e)**.
- **Balance Left to Collect (Deficiency):** **$0.00** remaining principal.
