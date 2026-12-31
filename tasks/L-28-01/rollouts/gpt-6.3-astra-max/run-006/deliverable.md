**Permanent receivership · C.D. Cal. · February 17, 2026**  
**Memorandum for the conference with defense counsel**

## Filing

**The defendant should file today, Tuesday, February 17, 2026.** Have the receiver provide the books immediately and defense counsel complete electronic filing before midnight Pacific. Request the filing receipt. [C.D. Cal. L.R. 5-4.6.1](https://www.cacd.uscourts.gov/sites/default/files/documents/2025%20June%20LRs%20Chap%201.pdf#page=34).

[C.D. Cal. L.R. 66-5, Schedule of Creditors](https://www.cacd.uscourts.gov/sites/default/files/documents/2025%20June%20LRs%20Chap%201.pdf#page=102), requires the temporary receiver to file a schedule listing the names, addresses and claim amounts of all known creditors of the defendant “within five (5) days after appointment of a permanent receiver.” If no temporary receiver was appointed, “the defendant shall file that schedule within the same time.” There was no temporary receiver here. The permanent receiver’s qualification and possession leave that duty and trigger intact. The order is silent and no extension was granted.

Exclude Wednesday, February 11, the appointment date. Count February 12–16, including Lincoln Day and the weekend. Day five, Monday, February 16, was Washington’s Birthday. Roll forward to February 17 under the federal and California judicial calendars. Service adds no days. [Fed. R. Civ. P. 6(a)(1), (4)–(6), (d)](https://www.law.cornell.edu/rules/frcp/rule_6) and [5 U.S.C. § 6103(a)](https://www.law.cornell.edu/uscode/text/5/6103).

**Separate holiday argument.** Rule 6(a)(6)(C) reaches state-declared holidays for periods measured after an event. California designates [Lunar New Year (February 17)](https://www.si.edu/spotlight/lunar-year-horse) as a state holiday, supporting an argument for February 18. California expressly excludes it from judicial holidays. Keep the earlier date under firm policy. The Ninth Circuit’s focus on state judicial holidays under the analogous bankruptcy rule supports that approach. [Cal. Gov’t Code § 6700(a)(4)–(6) and Cal. Civ. Proc. Code § 135](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260AB268). See [*In re Dwyer*, 426 F.3d 1041, 1043–44 (9th Cir. 2005)](https://cdn.ca9.uscourts.gov/datastore/opinions/2005/10/12/0455044.pdf#page=4).

**No individual consumer listing is required on these exhibits alone.** [L.R. 66-5.1](https://www.cacd.uscourts.gov/sites/default/files/documents/2025%20June%20LRs%20Chap%201.pdf#page=102) covers creditors listed as such in the defendant’s records or books of account. Neither the dialer nor the CRM lists a consumer as a creditor. Check payables, ledgers, litigation files and claims registers immediately. Include recorded creditors even if disputed, identify any unliquidated claims and seek directions on missing amounts. Keep the reserve separate.

## Consumer Claims

**Only CALL ID 470708 was corroborated as early.** Four of five short extracts contained July 2019 rows. Counting each July `OB_Manual` ID once per extract and once overall yielded 39 distinct calls. The master confirmed 24 by ID, Eastern timestamp and campaign. Only 470708 also matched a unique CRM time zone by CALL ID. The remaining 38 are unresolved regardless of switch time, leaving zero in the “other” category.

The federal rule bars initiating telephone solicitations to residential subscribers before **08:00** or after 21:00 at the called party’s location. It covers manual calls independently of national do-not-call registration. Check residential use even for wireless lines. [47 C.F.R. § 64.1200(c)(1)–(2), (e) (2019)](https://www.govinfo.gov/content/pkg/CFR-2019-title47-vol3/pdf/CFR-2019-title47-vol3-part64.pdf#page=79) and [*Chennette v. Porch.com, Inc.*, 50 F.4th 1217, 1225 (9th Cir. 2022)](https://cdn.ca9.uscourts.gov/datastore/opinions/2022/10/12/20-35962.pdf#page=19).

For 470708, `d5eb3421_EX_01_structured.csv` row 3 matches `ESI_01_dialer_2019_07.csv` row 40. Row 3 of `ESI_02_crm_tz_enrichment.csv` gives America/New_York. The CRM zone and Eastern switch both used daylight time in July, yielding **2019-07-09 07:51:06** local. Combined early master TALK TIME was **27 seconds**. That suggests a connection, possibly voicemail. The master shows “No Disposition” and blank destination, customer and Salesforce ID fields. Talk time alone proves neither human receipt nor solicitation content. Even unanswered calls can count. Compare [*Barton v. JMS Associate Marketing, LLC*, No. 21-35836, at 5 (9th Cir. Feb. 15, 2023)](https://cdn.ca9.uscourts.gov/datastore/memoranda/2023/02/15/21-35836.pdf#page=5) (unpublished, registry calls).

**Individual proof.** Under [47 U.S.C. § 227(c)(5)](https://www.law.cornell.edu/uscode/text/47/227#c_5), one person must receive at least two violating calls within any 12-month period by or on behalf of the same entity. These files establish no such pair for anyone. No individual claim is proven. The aggregate owed is indeterminate. A zero balance would also be unsupported.

**Reserve only.** Assume 470708 meets every remaining recovery requirement, including proof of a second qualifying call outside this calculation, with no actual monetary loss. Section 227(c)(5)(B) allows the greater of actual loss or up to $500 per violation. If the court finds a willful or knowing violation, it may increase the award up to threefold. These are alternative ceilings for that one call alone, with the base included in the enhanced amount.

| Scenario | Maximum (USD) |
|---|---:|
| Ordinary | $500.00 |
| Enhanced | $1,500.00 |

**Records requests before assigning balances**

- **Dialer team** — The master ends July 12. Supply the July 15–16 master records for the 15 unconfirmed IDs 499806, 500116, 500631, 500699, 500873, 501054, 501537, 503713, 505231, 505448, 507270, 507997, 509833, 510402, 511249.
- **CRM team** — Supply historical zones and supporting location data for the 23 master-confirmed IDs missing from CRM, namely 470729, 470811, 470831, 470901, 470965, 471422, 471689, 471786, 472963, 474008, 474050, 475147, 475369, 475840, 476136, 477005, 478760, 480579, 483768, 487195, 487220, 489844, 494196.
- **Counsel and custodians** — Link each CALL ID to the dialed number, subscriber, recipient, address, line use and location at initiation. Obtain carrier logs, recordings, declarations and complete histories for all relevant 12-month windows. Use scripts and agency agreements to establish whose goods, services or property the caller promoted for purchase, rental or investment. Check prior express permission or invitation, revocations, established business relationships and tax-exempt nonprofit status. [47 U.S.C. § 227(a)(4)](https://www.law.cornell.edu/uscode/text/47/227#a_4) and [47 C.F.R. § 64.1200(f)(5), (14) (2019)](https://www.govinfo.gov/content/pkg/CFR-2019-title47-vol3/pdf/CFR-2019-title47-vol3-part64.pdf#page=80).
- **Damages and defenses** — Request loss records, settlements and judgments. Review time-zone controls, training, audits and overrides for willfulness or knowledge and for the § 227(c)(5) affirmative defense of reasonable preventive procedures established and implemented with due care.