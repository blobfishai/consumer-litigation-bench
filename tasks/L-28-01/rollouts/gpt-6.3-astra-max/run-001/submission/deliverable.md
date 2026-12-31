# Creditor schedule and TCPA reserve

**Attorney work product** · Permanent receiver · February 17, 2026

## Filing

**Calendar Tuesday, February 17, 2026. Have defense counsel file for the defendant today.** Provide access to the books now and obtain the CM/ECF receipt. Transmission must finish before midnight Pacific. [C.D. Cal. L.R. 5-4.6.1](https://www.cacd.uscourts.gov/sites/default/files/documents/2025%20June%20LRs%20Chap%201.pdf#page=34).

[C.D. Cal. L.R. 66-5, Schedule of Creditors](https://www.cacd.uscourts.gov/sites/default/files/documents/2025%20June%20LRs%20Chap%201.pdf#page=102), requires the temporary receiver to file a schedule listing the names, addresses and claim amounts of all known creditors of the defendant “within five (5) days after appointment of a permanent receiver.” Where, as here, no temporary receiver was appointed, the defendant must file the same schedule within those same five days. Qualification and possession change neither the trigger nor the filer. The appointment order is silent and the court granted no extension.

Under [Fed. R. Civ. P. 6(a)(1), (4)–(6)](https://www.law.cornell.edu/rules/frcp/rule_6), exclude February 11 and count every day from February 12 through 16, including Lincoln’s Birthday and the weekend. Day five fell on Monday, Washington’s Birthday, a [federal holiday](https://www.law.cornell.edu/uscode/text/5/6103). Tuesday is the next business day on both the [district](https://www.cacd.uscourts.gov/sites/default/files/documents/2026-02-05%20Notice%20-%20Washington%27s%20Birthday.pdf) and [California judicial](https://courts.ca.gov/about/court-holidays) calendars. Rule 6(d) adds nothing because time runs from appointment.

**Holiday argument only.** Rule 6(a)(6)(C) refers broadly to state-declared holidays for periods measured after an event. [Cal. Gov’t Code § 6700(a)(4)](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260AB268) designates Lunar New Year, February 17, potentially carrying the period to February 18. For court deadlines, [Cal. Civ. Proc. Code § 10](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CCP&sectionNum=10.) looks to judicial holidays and [§ 135](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CCP&sectionNum=135.) expressly excludes Lunar New Year. Use the earlier date under firm policy, consistent with the focus on state judicial holidays in [*In re Dwyer*, 426 F.3d 1041, 1043–44 (9th Cir. 2005)](https://cdn.ca9.uscourts.gov/datastore/opinions/2005/10/12/0455044.pdf#page=4) (analogous bankruptcy rule).

**These exhibits alone require no individual consumer entry.** [L.R. 66-5.1](https://www.cacd.uscourts.gov/sites/default/files/documents/2025%20June%20LRs%20Chap%201.pdf#page=102) defines known creditors as those listed as creditors in the defendant’s records or books of account. Neither call logs nor CRM data here identify anyone as a creditor. Check ledgers, claims files, judgments and settlements now for creditor names, addresses and amounts. Flag disputed or unliquidated claims for direction.

## Consumer Claims

[47 C.F.R. § 64.1200(c)(1), (e) (2019)](https://www.govinfo.gov/content/pkg/CFR-2019-title47-vol3/pdf/CFR-2019-title47-vol3-part64.pdf#page=79) prohibits initiating telephone solicitations to residential subscribers before **08:00** or after 21:00 at the called party’s location. This covers manual calls and qualifying wireless lines without requiring national do-not-call registration.

We counted **39 distinct July 2019 OB_Manual calls** across four extracts, once per ID per file in review.csv and once overall. The fifth extract contains only June 2024 records. The master confirmed 24 on CALL ID, timestamp and campaign. We converted Eastern switch time to the unique CRM zone for each matched ID where available, accounting for daylight saving time. **The only resolved call was early.** We left 38 calls unresolved regardless of switch hour, 15 without master confirmation and 23 more without a CRM zone.

**CALL ID 470708** matches `d5eb3421_EX_01_structured.csv` row 3 to `ESI_01_dialer_2019_07.csv` row 40. `ESI_02_crm_tz_enrichment.csv` row 3 gives America/New_York, so the earliest corroborated local start was **2019-07-09 07:51:06**. Master TALK TIME totals **27 seconds** within 28 seconds of CALL TIME. That suggests a connection, possibly voicemail, but establishes neither receipt by an identified person nor the content of the call. The master shows “No Disposition” and blank destination, customer and recording fields. The CRM Salesforce ID is blank.

**No individual claim is proved.** [47 U.S.C. § 227(c)(5)](https://www.govinfo.gov/content/pkg/USCODE-2019-title47/pdf/USCODE-2019-title47-chap5-subchapII-partI-sec227.pdf#page=5) requires one person to receive at least two violating calls within any 12-month period by or on behalf of the same entity. Neither a call ID nor a campaign label links two such calls to a claimant here. The aggregate owed is indeterminate.

**Reserve for 470708 alone.** For planning only, assume the call meets all remaining requirements, including the repeat-call threshold, with no actual monetary loss. Section 227(c)(5)(B) allows the greater of actual loss or up to $500 per violation. A knowing or willful violation permits a discretionary increase up to threefold. That showing remains unproved. These are alternative ceilings, with the base included in the enhanced total.

| Scenario | USD |
| --- | ---: |
| Ordinary | $500.00 |
| Enhanced | $1,500.00 |

**Before assigning balances**, obtain dialed numbers, subscriber and user histories, residential use and location evidence, carrier records, recordings, recipient declarations and all calls in overlapping 12-month windows. Use scripts and agency agreements to verify the sales purpose and responsible entity. Check consent, opt-out, transaction, inquiry and tax records for exclusions based on prior express invitation or permission, an established business relationship or a tax-exempt nonprofit caller. [47 U.S.C. § 227(a)(4)](https://www.law.cornell.edu/uscode/text/47/227#a_4) and [47 C.F.R. § 64.1200(f)(5), (14) (2019)](https://www.govinfo.gov/content/pkg/CFR-2019-title47-vol3/pdf/CFR-2019-title47-vol3-part64.pdf#page=80).

Obtain proof of loss, training records, dialing controls and override logs to test damages, knowledge and the § 227(c)(5) affirmative defense of reasonable preventive procedures established and implemented with due care.

**Dialer team · 15 unconfirmed calls**  
The master covers July 9–12. Obtain the July 15–16 logs for CALL IDs 499806, 500116, 500631, 500699, 500873, 501054, 501537, 503713, 505231, 505448, 507270, 507997, 509833, 510402, 511249.

**CRM team · 23 missing zones**  
Request historical recipient locations and time zones for master-confirmed CALL IDs 470729, 470811, 470831, 470901, 470965, 471422, 471689, 471786, 472963, 474008, 474050, 475147, 475369, 475840, 476136, 477005, 478760, 480579, 483768, 487195, 487220, 489844, 494196.