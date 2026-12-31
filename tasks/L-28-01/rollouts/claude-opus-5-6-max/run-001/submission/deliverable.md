*Privileged and confidential. Attorney work product. February 17, 2026.*

**Short answer.** The defendant, not our client, must file the schedule of creditors, and it is due today, Tuesday, February 17, 2026. This production does not require an entry for any individual consumer. Of the 39 calls reviewed, one is corroborated as early, meaning before 8:00 a.m. at the recipient's location. It supports a planning reserve of $500 ordinary or $1,500 enhanced. It does not prove any individual's claim.

# Filing

**Governing rule.** Central District Local Civil Rule 66-5, "Schedule of Creditors," assigns this filing to the defendant. In substance:

- If a temporary receiver is appointed, the defendant must file a schedule of the names, addresses and amounts of claims of all its known creditors within five (5) days of that appointment.
- If no temporary receiver has been appointed, the defendant must file the same schedule within five (5) days of the permanent receiver's appointment.

The second part applies, because there was no temporary receiver. The appointment order says nothing about scheduling and the court has granted no extension, so the rule's period controls. Fed. R. Civ. P. 66 likewise looks to federal practice or a local rule for how a receivership is administered.

**Confirm the wording first.** The exhibits contain no legal sources, and I could not open the rule from this workspace. The summary above is from my knowledge of the rule, not a copy of it. Before you quote it this morning, have someone check the rule on the court's website, especially the filing party and the five-day period. The other authorities in this memo need the usual cite check.

**Who files.** The defendant files, through its counsel. Our client's possession of the business does not move the duty to the receiver. Defense counsel may need records our client now holds, so offer access at the conference and confirm in writing that the filing remains the defendant's. Also check whether the appointment order gives our client control over the defendant's filings. If it does, our client may have to authorize this one.

**Deadline.** Calendar Tuesday, February 17, 2026. Fed. R. Civ. P. 6(a) governs periods set by a local rule.

- Wednesday, February 11, the day of appointment, is excluded. Every later day counts, including Lincoln's Birthday on February 12 and the weekend (Rule 6(a)(1)(A)-(B)).
- Day five is Monday, February 16. That is Washington's Birthday, a legal holiday (Rule 6(a)(6)(A)).
- The period runs to the end of the next day that is not a weekend or legal holiday, which is today (Rule 6(a)(1)(C)). Electronic filing closes at midnight Pacific time (Rule 6(a)(4)(A)).

**Argument for one more day (not calendared).** Today is also Lunar New Year, a state holiday under Cal. Gov. Code § 6700. For periods measured after an event, Rule 6(a)(6)(C) counts any other day "declared a holiday by the state where the district court is located" as a legal holiday. On that reading the deadline would be Wednesday, February 18. But Cal. Code Civ. Proc. § 135 excludes Lunar New Year from the judicial holidays, so it is not on the calendars our docketing policy uses. Use the argument only if the filing is late.

**If the defendant cannot finish today.** It should file the creditors it can identify now and ask the court today for time to supplement. A request made before the deadline needs good cause (Rule 6(b)(1)(A)). A later motion must also show excusable neglect (Rule 6(b)(1)(B)). Counsel's agreement alone does not extend the date. If the defendant refuses to file, I would file a short notice stating that the duty is the defendant's and that our client has offered its records.

**Individual entries.** I recommend no individual consumer entry based on this production. The rule calls for a name, an address and a claim amount. The exhibits mask or omit every customer name, contain no addresses and support no claim amount. That does not establish that no consumer is a creditor. The defendant must still check the pleadings and its own records for named plaintiffs, demands, settlements and judgments. Anyone identified there should be listed, marked disputed or unliquidated where that applies. Bankruptcy practice is a useful guide, and it treats disputed and unliquidated rights to payment as claims (11 U.S.C. § 101(5)(A)). The reserve figures below are not claim amounts and should stay off the schedule.

# Consumer Claims

**Result.** CALL ID 470708 is the only corroborated early call. The switch logged it on July 9, 2019 at 07:51:06 Eastern (`d5eb3421_EX_01_structured.csv`, row 3). The master log confirms its ID, timestamp and campaign (`ESI_01_dialer_2019_07.csv`, row 40), and the CRM file puts the recipient in the Eastern zone (`ESI_02_crm_tz_enrichment.csv`, row 3). Local time was therefore also 07:51:06, just under nine minutes before calls are permitted. Total early talk time is 27 seconds.

| Reserve ceiling | USD |
| --- | --- |
| Ordinary | $500.00 |
| Enhanced | $1,500.00 |

**Law.** 47 C.F.R. § 64.1200(c)(1) bars telephone solicitations to residential subscribers before 8 a.m. or after 9 p.m., local time at the called party's location. 47 U.S.C. § 227(c)(5) gives a private action to a person who has received more than one call in violation of those rules within any 12-month period, by or on behalf of the same entity. Recovery is the greater of actual monetary loss or up to $500 per violation. If the violation was willful or knowing, the court may increase the award to no more than three times that amount.

**Reserve assumptions.** As you asked, I assumed that each corroborated early call meets every other requirement for recovery and that there is no actual monetary loss. One call at $500 gives the ordinary ceiling, and three times that gives the enhanced ceiling. The two figures are alternatives, and the enhanced figure includes the base award.

**Reconciliation.** Four of the five short extracts contain July 2019 records, with 39 distinct OB_Manual calls and no repeats. The fifth, f39f6fa0, holds only June 2024 calls. I matched each call to the master log on ID, timestamp and campaign, then looked up the recipient's zone in the CRM file by CALL ID. One call is early and 38 are unresolved. None was confirmed as placed during permitted hours, so the 38 are unknown, not cleared.

- **Return to the dialer records team (15 calls, no master confirmation):** 499806, 500116, 500631, 500699, 500873, 501054, 501537, 503713, 505231, 505448, 507270, 507997, 509833, 510402, 511249. All are dated July 15 or 16, 2019, and the master log ends on July 12.
- **Return to the CRM records team (23 calls, no zone):** 470729, 470811, 470831, 470901, 470965, 471422, 471689, 471786, 472963, 474008, 474050, 475147, 475369, 475840, 476136, 477005, 478760, 480579, 483768, 487195, 487220, 489844, 494196. The CRM file covers only calls logged before 8:00 a.m. Eastern, and all 23 were logged later. The first eight listed, and 478760, were logged before 11:00 a.m. Eastern and would be early for a recipient on Pacific time.

**Start with 470965.** It shares a lead ID with call 470588, which the CRM file puts in Los Angeles (master log rows 20349 and 20350; CRM file row 260). If that zone is right for 470965, the call was placed at 06:08:06 local time and both reserve figures double. I have not counted it, because the CRM file has no entry for its CALL ID.

**Talk time and receipt.** The 27 seconds is consistent with a connected call. It does not show that the subscriber, or any person, received it. All 467 OB_Manual calls in the master log show zero ring time and "No Disposition," so the talk timer may include ringing or voicemail. The dialed-number and recording fields are blank for every one of them.

**Proof of individual claims.** The production proves no individual claim. The amount owed to individuals is indeterminate, which is different from zero. The gaps are:

- **Identity.** For 470708, the dialed-number, customer and lead fields are all blank.
- **Residential line.** Other campaign names in the extracts refer to small-business funding, so a business line is a real possibility.
- **Second call.** Nothing links 470708 to a second violating call to the same person within 12 months, and one call cannot support the private action.
- **Solicitation.** The logs do not show the purpose of the call, or whether consent or an established business relationship takes it outside 47 U.S.C. § 227(a)(4).
- **Zone.** The CRM file is dated June 2024, five years after the call, and does not say how it assigned the zone.
- **Willfulness.** Nothing in the logs shows a willful or knowing violation, which the enhanced figure requires.

**Request before assigning any balance.**

- **Dialer team:** the master log for the rest of July 2019, at minimum July 13 to 17; dialed numbers, recordings and carrier call records for all 39 calls; and how the switch starts and stops TALK TIME on manual calls.
- **CRM team:** zones for the 23 calls now, and for the 15 once the master log confirms them; the source and date of every zone, including 470708; and unmasked subscriber name, address, line type, consent and relationship history.
- **Both teams:** all calls to the same numbers in the 12 months before and after each call.
- **Defense counsel:** consumer complaints, demands, settlements and judgments; call scripts; and calling-hours policies, which bear on willfulness and on the reasonable-procedures defense in § 227(c)(5).

**Exposure outside the extracts.** The reserve covers only the short extracts, as you asked. The master log and CRM file show 17 more OB_Manual calls before 8 a.m. local time that appear in no extract. Across all campaigns, 317 lead IDs have two or more outbound or manual calls before 8 a.m. local time between July 9 and 12. I would not tell defense counsel that exposure stops at one call, or that no consumer can reach the two-call minimum. On the same assumptions, each further confirmed call adds $500 to the ordinary ceiling and $1,500 to the enhanced ceiling.
