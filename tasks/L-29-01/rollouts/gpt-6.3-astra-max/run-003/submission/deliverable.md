**Partner memorandum · Judgment creditors · Northern District of Illinois · February 28, 2026**

# Judgment

**Demand $2,500.00 in unpaid principal.** The consent judgment fixes one violation per distinct covered external lead, regardless of delivery. We can enforce that formula without resolving the underlying facts about each text. [*United States v. Armour & Co.*, 402 U.S. 673, 681–82 (1971)](https://supreme.justia.com/cases/federal/us/402/673/).

Across six exports and 2,160 data rows, filtering `Campaign` to `SFID-D88A79` and `Lead.Lead_ID__c` to `Lead-201930` through `Lead-201959` inclusive yields five rows and five distinct leads. The Telephone Consumer Protection Act (TCPA) supplies the $500.00 statutory amount for each cellular autodialer violation. The judgment selects that amount, so five awards total $2,500.00. Exclude actual-loss adjustments, discretionary trebling, interest, fees and costs. [47 U.S.C. § 227(b)(1)(A)(iii), (b)(3)(B)](https://www.law.cornell.edu/uscode/text/47/227).

# Evidence

**Offer a stipulation limited to what the exports record.** Each covered lead appears once, at row 2 of its file in `cohort.json`. Agree to these identifiers and field values without conceding that a text went to a particular person.

| External lead | Conversation | Delivery Status | Delivery Error Message |
|---|---|---|---|
| Lead-201931 | SFID-07560D | waiting | Success |
| Lead-201939 | SFID-BFA2C0 | not-delivered | Success |
| Lead-201944 | SFID-2BB2D1 | *blank* | *blank* |
| Lead-201951 | SFID-6395EF | not-delivered | Success |
| Lead-201955 | SFID-8FB24D | *blank* | *blank* |

**Reserve receipt for all five leads.** The error field says `Success` even where the delivery status says `not-delivered`. The `waiting` entry is unresolved, and the blanks supply no outcome. No row reports `delivered` or contains an acknowledgment linking a text to the intended recipient. Require recipient or device evidence before conceding receipt.

**Reserve autodialer use.** The Seventh Circuit treats cellular texts as calls under § 227(b). An automatic telephone dialing system must have the capacity to use a random or sequential number generator to store or produce telephone numbers and to dial those numbers. Campaign labels and lead IDs show neither that capacity nor use of such equipment for any lead. Seek the platform configuration and dialing logs. [*Warciak v. Subway Restaurants, Inc.*, 949 F.3d 354, 356 (7th Cir. 2020)](https://law.justia.com/cases/federal/appellate-courts/ca7/19-1577/19-1577-2020-02-05.html), [47 U.S.C. § 227(a)(1)](https://www.law.cornell.edu/uscode/text/47/227), [*Facebook, Inc. v. Duguid*, 592 U.S. 395, 398–99 (2021)](https://www.supremecourt.gov/opinions/20pdf/19-511_p86b.pdf).

**Reserve both consent questions.** Covered autodialed ads and telemarketing texts generally require prior express written consent. The signed agreement must clearly authorize the seller’s automated messages at the specified number and disclose that the consumer can buy without signing. Prior express consent for informational texts may be oral. No row supplies the message content, a signed opt-in or a consent history. Nothing shows these files routinely record every permission. A missing opt-in therefore cannot prove that no prior express consent existed. [47 C.F.R. § 64.1200(a)(1)–(2), (f)(9)](https://www.law.cornell.edu/cfr/text/47/64.1200), [77 Fed. Reg. 34233, 34236–37 (June 11, 2012)](https://www.govinfo.gov/content/pkg/FR-2012-06-11/html/2012-13862.htm), [Fed. R. Evid. 803(6)–(7)](https://www.law.cornell.edu/rules/fre/rule_803).

**Reliability check.** Eight external leads and seven conversations have multiple statuses. I grouped each nonblank identifier independently across all 2,160 rows, including repeats within a file and across files, and counted blank status separately. None of the flagged IDs is in the covered group. The differences could reflect separate attempts or status updates.

| Statuses observed | External leads | Conversations |
|---|---|---|
| delivered and not-delivered | Lead-234556, Lead-234748, Lead-234998, Lead-237234, Lead-243806, Lead-246624 | SFID-4D67B4, SFID-FAEADE |
| delivered and waiting | Lead-242547 | SFID-0C7584, SFID-6B745E, SFID-D58ECF |
| not-delivered and waiting | Lead-242795 | SFID-C976E2 |
| *blank* and delivered | — | SFID-67315E |

# Turnover

**Seek Pendant-1 alone for a $1,680.00 net credit, leaving $820.00 in principal.** Leave Pendant-2 with the debtor.

Federal Rule 69(a)(1) applies Illinois supplementary procedure here unless a federal statute controls. In this pending proceeding under Illinois Supreme Court Rule 277(a), the court may compel delivery of nonexempt property under the debtor’s control with undisputed title. Section 2-1402(j) bars reaching exempt property. The debtor owns and holds both pendants free of liens. [Fed. R. Civ. P. 69(a)(1)](https://www.law.cornell.edu/rules/frcp/rule_69), [735 ILCS 5/2-1402(a), (c)(1), (j)](https://www.ilga.gov/legislation/ilcs/fulltext?DocName=073500050K2-1402).

Section 12-1001 protects individuals’ personal property used for personal purposes. The sole proprietorship has no separate legal identity. To calculate maximum protection, I assume the debtor uses the pendants as personal jewelry. Confirm that point before conceding the exemption because merchandise held for sale would fall outside it. [*Vernon v. Schuster*, 179 Ill. 2d 338, 347 (1997)](https://law.justia.com/cases/illinois/supreme-court/1997/82680.html).

Effective January 1, 2026, Illinois protects **one piece of jewelry up to $5,000.00**. Although each pendant is worth less than the ceiling, applying the general personal-possessions language to both would erase the specific one-piece limit. [735 ILCS 5/12-1001(a) and final paragraph](https://my.ilga.gov/legislation/ilcs/fulltext?DocName=073500050K12-1001), [P.A. 104-120](https://www.ilga.gov/Legislation/PublicActs/View/104-0120), [*Newport Township Road District v. Pavelich*, 2012 IL App (2d) 111317, ¶¶ 40–41](https://www.illinoiscourts.gov/Resources/a6fe840e-964b-4898-b52b-e4553f7474a7/2111317.pdf).

Choosing the more valuable Pendant-2 maximizes protected equity at $4,150.00. The unused $850.00 cannot carry over. With every other exemption exhausted or unavailable, the $5,830.00 combined equity less $4,150.00 protected leaves Pendant-1’s entire $1,680.00 reachable. Ask the court to direct delivery of Pendant-1 to the U.S. Marshal for public sale. Credit the stipulated net proceeds once realized, leaving $2,500.00 − $1,680.00 = **$820.00** to collect. [735 ILCS 5/2-1402(e)](https://www.ilga.gov/legislation/ilcs/fulltext?DocName=073500050K2-1402), [28 U.S.C. § 564](https://www.law.cornell.edu/uscode/text/28/564), [28 U.S.C. § 2004](https://www.law.cornell.edu/uscode/text/28/2004).