**Creditor schedule and TCPA reserve • Counsel to the permanent receiver • February 17, 2026**

## Filing

**Calendar Tuesday, February 17, 2026. The defendant must file.** Ask defense counsel to complete electronic filing before midnight Pacific today and send us the receipt.

Under “Schedule of Creditors,” the temporary receiver must file a schedule giving each known creditor’s name, address and amount claimed against the defendant “within five (5) days after appointment of a permanent receiver.” If no temporary receiver was appointed, “the defendant shall file that schedule within the same time.” No temporary receiver was appointed here. Our client’s qualification and possession on February 11 do not shift the duty to the permanent receiver or reset the period. [C.D. Cal. L.R. 66-5](https://www.cacd.uscourts.gov/sites/default/files/documents/2025%20June%20LRs%20Chap%201.pdf#page=102) and [L.R. 5-4.6.1](https://www.cacd.uscourts.gov/sites/default/files/documents/2025%20June%20LRs%20Chap%201.pdf#page=34).

The order is silent and no extension was granted. Exclude Wednesday, February 11, the appointment date. Count every day, including Lincoln Day on February 12 and the intervening weekend. Day five is Monday, February 16, Washington’s Birthday. That federal holiday moves the deadline to February 17 under the federal and California judicial calendars. Appointment triggers the period, so Rule 6(d) adds no time for service. [Fed. R. Civ. P. 6(a)(1), (4)–(6), (d)](https://www.law.cornell.edu/rules/frcp/rule_6), [district calendar](https://www.cacd.uscourts.gov/calendars/court-holidays) and [California court calendar](https://courts.ca.gov/about/court-holidays).

**Holiday argument only.** For periods measured after an event, Rule 6(a)(6)(C) covers any day the state declares a holiday. California designates [February 17 (Lunar New Year)](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260HR80) a state holiday. That supports an argument for one more day, through February 18. Do not rely on it. California expressly excludes Lunar New Year from judicial holidays, and the Ninth Circuit focused on state judicial holidays under the analogous bankruptcy rule. [Cal. Gov’t Code § 6700(a)(4) and Code Civ. Proc. § 135](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260AB268), [*In re Dwyer*, 426 F.3d 1041, 1044 (9th Cir. 2005)](https://cdn.ca9.uscourts.gov/datastore/opinions/2005/10/12/0455044.pdf#page=4).

**No individual consumer entry is required from these exhibits alone.** Known creditors are those listed as creditors in the defendant’s records or books of account. These logs record calls and time zones without identifying any consumer as a creditor. Check the ledgers, claims register, demands, settlements and judgments now. Provide counsel the necessary creditor details, marking disputed or contingent claims accurately. Flag the pending TCPA exposure separately and seek directions on any uncertain entry without delaying the filing. [C.D. Cal. L.R. 66-5.1](https://www.cacd.uscourts.gov/sites/default/files/documents/2025%20June%20LRs%20Chap%201.pdf#page=102).

## Consumer Claims

**One early call, no proven individual claim.** The federal rule bars initiating telephone solicitations to residential subscribers before **08:00 (8 a.m.)** or after 9 p.m. at the called party’s location. The time restriction applies to manual calls independently of national do-not-call registration. [47 C.F.R. § 64.1200(c)(1)–(2), (e) (2019)](https://www.govinfo.gov/content/pkg/CFR-2019-title47-vol3/pdf/CFR-2019-title47-vol3-part64.pdf#page=79).

Four of five extracts contained July 2019 timestamps, including one file dated 2020. We found **39 distinct OB_Manual calls**, counting each CALL ID once per extract in review.csv and once overall. The master confirmed 24 by ID, timestamp and campaign. Only one of those IDs had a unique CRM zone. Converting from Eastern time using the zone on the call date yielded **1 early, 0 other resolved and 38 unresolved**. We did not infer anyone’s location from switch time.

**CALL ID 470708** appears in d5eb3421_EX_01_structured.csv row 3 and ESI_01_dialer_2019_07.csv row 40. ESI_02_crm_tz_enrichment.csv row 3 gives America/New_York. The switch and CRM location both used EDT that day. The earliest corroborated recipient time was **2019-07-09 07:51:06**. Total early master TALK TIME was **27 seconds** (call time 28, rounded bill time 30). That suggests a connection, possibly to voicemail. The master says “No Disposition” and the CRM Salesforce ID is blank. Duration alone cannot prove who received the call, whether a human answered or what was said. An unanswered call can still reach a subscriber. Compare [*Barton v. JMS Associate Marketing*, No. 21-35836, at 4–5 (9th Cir. Feb. 15, 2023)](https://cdn.ca9.uscourts.gov/datastore/memoranda/2023/02/15/21-35836.pdf#page=5) (unpublished, unanswered registry calls).

**Individual recovery.** The private action requires proof that the same claimant received at least two calls violating the regulations within any 12-month period, by or on behalf of the same entity. The sole corroborated early call cannot establish that pair. Neither a CALL ID nor a shared campaign identifies a repeat recipient. The aggregate actually owed is indeterminate. [47 U.S.C. § 227(c)(5)](https://www.law.cornell.edu/uscode/text/47/227#c_5).

**Reserve only.** For 470708 alone, assume all recovery requirements are independently met, including the repeat-call threshold, with no successful defense or actual monetary loss. Exclude all unresolved calls. Recovery is the greater of actual monetary loss or statutory damages of up to $500 per violation. If the court finds a willful or knowing violation, it may increase the award to at most three times the ordinary amount. The enhanced ceiling includes the base. These are alternatives, and neither establishes a debt. [47 U.S.C. § 227(c)(5)(B) and concluding provisions](https://www.law.cornell.edu/uscode/text/47/227#c_5).

| Alternative | Ceiling (USD) |
|---|---:|
| Ordinary | $500.00 |
| Enhanced | $1,500.00 |

**Evidence needed before assigning balances**

- Link each call to the subscriber and actual recipient through historical number assignments, carrier records, recordings and declarations. Confirm residential use, location at initiation, receipt and complete call histories for the relevant 12-month windows.
- Obtain scripts, campaign instructions and agency agreements to identify the seller and any agents. Verify that the call encouraged purchase, rental or investment in property, goods or services. Check prior express invitation or permission, revocations, established business relationships and the tax-exempt nonprofit exception.
- Request documented losses, warnings and override logs bearing on willfulness or knowledge. Obtain time-zone controls, training and audits to test the affirmative defense of reasonable preventive procedures established and implemented with due care. [47 U.S.C. § 227(a)(4), (c)(5)](https://www.law.cornell.edu/uscode/text/47/227) and [47 C.F.R. § 64.1200(f)(14) (2019)](https://www.govinfo.gov/content/pkg/CFR-2019-title47-vol3/pdf/CFR-2019-title47-vol3-part64.pdf#page=81).

**Return to the records teams**

- **Dialer team (15).** The master spans July 9–12. Obtain native July 15–16 logs for the IDs lacking master confirmation, then request their zones. Check 499806, 500116, 500631, 500699, 500873, 501054, 501537, 503713, 505231, 505448, 507270, 507997, 509833, 510402, 511249.
- **CRM team (23).** These master-confirmed IDs lack CRM zones. Supply each recipient’s time zone on the call date for 470729, 470811, 470831, 470901, 470965, 471422, 471689, 471786, 472963, 474008, 474050, 475147, 475369, 475840, 476136, 477005, 478760, 480579, 483768, 487195, 487220, 489844, 494196.
