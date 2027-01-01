**MEMORANDUM (privileged; attorney work product)**

**To:** Supervising partner

**Re:** Enforcing the consent judgment and answering the proposed stipulations (N.D. Ill.)

**As of:** February 28, 2026

# Analysis

**Bottom line.** Demand $2,500.00 in judgment principal. Seek turnover of Pendant-2 only and apply $2,500.00 of its $4,150.00 net equity to the judgment, which would leave nothing to collect. Stipulate only to what the export rows say. One check is needed before filing: that 735 ILCS 5/12-1001, as now in force, contains no jewelry exemption. The turnover figures depend on it.

## Judgment

Demand **$2,500.00**: five covered leads at $500.00 each, principal only.

**Count.** The payment term covers each distinct external lead from Lead-201930 through Lead-201959 in campaign SFID-D88A79. Five qualify: Lead-201931, Lead-201939, Lead-201944, Lead-201951 and Lead-201955. Each has exactly one record, and each sits in a different export. The sixth export, 01d805a9, has none.

**Rate.** The ordinary TCPA sum is $500 per violation under 47 U.S.C. § 227(b)(3)(B). Trebling is available only for willful or knowing violations, and the payment term does not award it.

**Scope.** The term applies regardless of delivery, so the delivery entries discussed below do not change the amount. As instructed, the demand leaves out post-judgment interest (28 U.S.C. § 1961) and costs. I suggest stating that they are reserved, so the demand is not read as a waiver.

## Evidence

The judgment already fixes liability and amount. A supplementary proceeding asks what assets can satisfy it, not whether it was right. Schak v. Blom, 334 Ill. App. 3d 129 (1st Dist. 2002). We need no stipulation about the texts in order to collect.

**What we can offer.** The exports support a stipulation limited to their contents: that they contain the five rows in the schedule, with the identifiers, creation time, status and error entries shown, and that the message-text, channel-name and incoming-record fields in those rows are blank. Suggested text:

> Solely for this supplementary proceeding, the parties stipulate that the six exports contain the five records listed in the attached schedule, with the entries shown. Nothing here concedes transmission, receipt, dialing technology, or the presence or absence of consent, and nothing here modifies or reopens the judgment.

**What to decline and reserve.** The exports alone prove none of these four propositions for any covered lead:

- **Receipt by the intended recipient.** No covered row is marked delivered. One is waiting, two are not-delivered and two are blank. "Success" in the error column does not show delivery, because it sits beside waiting and not-delivered entries. We should not concede non-receipt either; the status field alone does not settle it.
- **Use of an autodialer.** The exports do not describe the sending equipment. The statute requires the capacity to use a random or sequential number generator. 47 U.S.C. § 227(a)(1); Facebook, Inc. v. Duguid, 592 U.S. 395 (2021). All five rows share one creation time (2019-04-30 09:08:41), which fits batch processing but does not show that capacity.
- **Prior express written consent.** There is no signed agreement, disclosure or authorized telephone number, as 47 C.F.R. § 64.1200(f)(9) requires. A lead-source label is not consent.
- **Absence of any prior express consent.** Missing data does not prove a negative. Consent is an affirmative defense on which the TCPA defendant bears the burden. Blow v. Bijora, Inc., 855 F.3d 793, 803 (7th Cir. 2017).

Also reserve authenticity, completeness and hearsay until a custodian explains how the exports were made and what each field means.

**Reliability check.** Across all 2,160 records, eight external leads and seven conversations carry more than one delivery status. None involves a covered lead. In SFID-D58ECF, for example, one export shows waiting, and a record created 31 seconds later in another export shows delivered. These may be separate messages or later updates rather than errors, so raise them with the custodian. They are a good reason not to stipulate that the status field is accurate or final.

## Turnover

Request **Pendant-2**. Its turnover value is **$2,500.00**, and the balance left to collect would be **$0.00**.

**Authority.** Fed. R. Civ. P. 69(a)(1) applies Illinois procedure. Under 735 ILCS 5/2-1402(c)(1), the court may order a debtor to deliver up non-exempt property in the debtor's possession when title is not substantially disputed. The debtor owns and holds both pendants free of liens. Section 2-1402(e) governs the sale.

**Exemption.** On the statute as I know it, the debtor's maximum jewelry-specific protection is $0.00. The Illinois list of exempt personal property, 735 ILCS 5/12-1001, has no jewelry category. Decorative pendants are not "necessary wearing apparel" under § 12-1001(a). Jewelry is ordinarily covered only by the exemption for "any other property" in § 12-1001(b), which is exhausted. The federal jewelry exemption, 11 U.S.C. § 522(d)(4), applies in bankruptcy, and Illinois has opted out of it even there. 735 ILCS 5/12-1201. Protected equity is therefore $0.00 and reachable equity is $5,830.00 ($1,680.00 plus $4,150.00). If either pendant proves to be business stock, § 12-1001 would not protect it in any event, because that section covers only property used for personal purposes.

**Why Pendant-2 alone.** It covers the whole demand and returns $1,650.00 to the debtor. Pendant-1 cannot cover the demand by itself, and taking both would go well past the judgment. The order should direct delivery of Pendant-2 for sale, apply $2,500.00 of the net proceeds to principal, return the surplus, and let us come back for Pendant-1 if the sale falls short or the court allows an exemption.

**Check before filing.** The workspace holds only the six exports, so the authorities here are cited from memory and need a cite-check. The exemption is the one that could change the result. I recall, but could not confirm, that Illinois raised its homestead exemption effective January 1, 2026; check whether § 12-1001 was amended at the same time. If it now has a jewelry cap, Pendant-2 alone still pays the judgment as long as no more than $1,650.00 of it is protected. Both pendants together do so up to $3,330.00 of total protection. Above that, the shortfall equals the protected amount minus $3,330.00.

# Schedule

**Covered leads (row 2 of each export)**

| External lead | Export | Conversation | Delivery status | Delivery error message |
|---|---|---|---|---|
| Lead-201931 | EX_01_structured.csv | SFID-07560D | waiting | Success |
| Lead-201939 | e9601319_EX_01_structured.csv | SFID-BFA2C0 | not-delivered | Success |
| Lead-201944 | 3092a3a7_EX_01_structured.csv | SFID-2BB2D1 | (blank) | (blank) |
| Lead-201951 | 16bb2394_EX_01_structured.csv | SFID-6395EF | not-delivered | Success |
| Lead-201955 | 4924aa87_EX_01_structured.csv | SFID-8FB24D | (blank) | (blank) |

**Amounts**

| Item | USD |
|---|---|
| Award per covered lead | 500.00 |
| Demand | 2,500.00 |
| Jewelry exemption ceiling | 0.00 |
| Protected equity, both pendants | 0.00 |
| Reachable equity, both pendants | 5,830.00 |
| Turnover value applied to judgment | 2,500.00 |
| Deficiency | 0.00 |

**Identifiers with more than one delivery status (all records)**

| Type | Identifiers |
|---|---|
| External leads (8) | Lead-234556, Lead-234748, Lead-234998, Lead-237234, Lead-242547, Lead-242795, Lead-243806, Lead-246624 |
| Conversations (7) | SFID-0C7584, SFID-4D67B4, SFID-67315E, SFID-6B745E, SFID-C976E2, SFID-D58ECF, SFID-FAEADE |
