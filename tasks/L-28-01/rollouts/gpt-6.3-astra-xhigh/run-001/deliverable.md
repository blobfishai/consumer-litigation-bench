# Analysis

**Privileged and confidential legal advice for Meridian Capital Advisory’s General Counsel**  
**Outside regulatory counsel • July 19, 2019**  
**Five9 outbound calling review • July 9–12, 2019**

## Opinion and immediate priorities

**The two exports do not establish unconditional liability under the Telephone Consumer Protection Act (TCPA) or the Telemarketing Sales Rule (TSR).** My conclusion is **INSUFFICIENT_EVIDENCE**. The records establish 120 attempts before 8 a.m. on the CRM-assigned local clock and two campaign abandonment proxies above 3%. The most urgent findings are a 5:58 a.m. call with nearly five minutes of logged talk time and 26 coded abandons in a pool of just 60 apparent answers on OB_CHANNEL_00060. I recommend blocking early local starts immediately and suspending any predictive pacing on that campaign and OB_CHANNEL_00058 pending validation. The blended 1.17% rate provides no campaign-wide defense. Compliance and safe harbor also remain unproven.

## Record and counting rules

I reviewed all of ESI_01_dialer_2019_07.csv (D, rows 2–27,827) and ESI_02_crm_tz_enrichment.csv (E, rows 2–1,191). Row 1 in each is the header. The counts below use the full populations. Row references illustrate the classifications and joins.

D has **27,826 data rows** with unique CALL IDs. I excluded the union of literal CAMPAIGN prefixes `zz_` and DISPOSITION prefixes `z_AutoDialer`. All 90 system rows matched both tests, including 42 Autodial and 48 Inbound rows. D2 shows “z_AutoDialer Data Update Success” and D3 shows “z_AutoDialer Dummy Call.” **Zero non-dummy Autodial rows** remain. Outgoing activity comprises 23,893 Outbound and 1,901 Manual attempts, or 25,794 total. That classification follows CALL TYPE even where a campaign name suggests otherwise.

**Zero rows have populated DNIS.** D1 distinguishes ANI from DNIS and D38 and D22276 illustrate the empty destination field. ANI is no verified substitute for the number dialed. D alone cannot establish recipient time, line classification or subscriber identity.

## Calling hours and the composite join

I treated TIMESTAMP as America/Los_Angeles (PDT, UTC−7). A strict before-08:00 test returned **1,190** outgoing attempts, 1,106 Outbound and 84 Manual. Each matched exactly one E record on both CALL ID and salesforce_id, with no unmatched or conflicting keys. This includes 34 blank CRM IDs matched as empty strings on identical call IDs (D38/E2, call 470683). All 34 mapped to New York. E supplies no call-specific match for the remaining 24,604 outgoing attempts, limiting any broader local-hours clearance.

- **1,070 America/New_York** attempts became 09:00:34–10:59:04 EDT after adding three hours. For example, D22173/E491 place call 470451 to SF_04452 at 06:00:34 PDT, or 09:00:34 locally.
- **120 America/Los_Angeles** attempts remained before 08:00 on **120 distinct nonblank CRM IDs**, 69 on July 9 and 51 on July 10. Of 112 Outbound and eight Manual attempts, **109 were agent-handled** under the AGENT other than `[None]` test (101 and eight respectively). The other 11 comprise eight No Answer, two Busy and one Operator Intercept. D19587/E210 illustrate a No Answer.
- D24157 logs call 477234 at 05:58:29 on July 10 with agent 00007 and 0:04:50 talk time. E736 reads “477234 | SF_00361 | America/Los_Angeles”. D22276/E518 confirm another at 06:03:09 on July 9. D20744/E279 show a Manual call at 07:58:59. The clock finding is **PROVEN** on the supplied mappings. Agent assignment and duration alone cannot identify who answered or what was said.

**Prioritize the sales partner campaign for the hours review.** OB_Sales PARTNER_44F91C0968B1 - V4.0 accounts for 71 of the 120 early attempts, including one Manual call (D20815/E287). Neither campaign above the abandonment threshold contributed any of the 120. Adjusting only those two campaigns would leave the early calling problem untouched.

Under 47 U.S.C. § 227(c) and 47 C.F.R. § 64.1200(c)(1), the FCC bars telephone solicitations to residential subscribers before 8 a.m. or after 9 p.m. at the called party’s location. Examine wireless applicability under subsection (e), the sales purpose, and exclusions for prior express invitation or permission, an established business relationship or tax-exempt nonprofit calls under § 227(a)(4). Manual dialing can trigger this rule. Independently, 16 C.F.R. § 310.4(c) generally limits covered outbound calls to a residence to 8 a.m.–9 p.m. local time absent prior consent. An existing relationship alone does not supply that consent.

Verify destination, residence, actual location, seller attribution, scripts, consent scope and revocations for each flagged call. Confirm a covered interstate telemarketing campaign, FTC jurisdiction and any applicable exemptions, including business-to-business status (16 C.F.R. §§ 310.2, 310.6). Neither the CRM zone nor a sales label resolves those issues. The absence of consent records cannot establish that customers withheld permission.

## Abandonment by campaign

For non-dummy Outbound rows only, I counted DISPOSITION equal to “Abandon” (A) and TALK TIME greater than 0:00:00 (T). No row met both tests. The four-day proxy is 100 × A / (T + A), in percentage points. I tested 100 × A > 3 × (T + A) before rounding. The separate ABANDONED field was empty throughout this population.

**File-wide**, 223 abandons and 18,895 positive-talk rows yield 223 / 19,118 or **1.166440%**. Only the first two of seven campaigns exceeded 3.00%.

- **OB_CHANNEL_00060** had 71 attempts and 26 / (34 + 26) = **43.333333%**. D2387 shows call 488966 coded Abandon. D2389 shows six seconds of talk.
- **OB_CHANNEL_00058** had 194 attempts and 10 / (158 + 10) = **5.952381%**. D2380 shows call 497891 coded Abandon. D2377 shows 19 seconds of talk.
- OB_CHANNEL_00037 had 19 / 932 = 2.038627% (D13358).
- OB_CHANNEL_00017 had 6 / 389 = 1.542416% (D5118).
- OB_CHANNEL_00081 had 36 / 3,595 = 1.001391% (D11744).
- OB_Sales PARTNER_44F91C0968B1 - V4.0 had 126 / 13,966 = 0.902191% (D2782). Its large denominator drives the pooled figure down.
- OB_CHANNEL_00078 had 0 / 8 = 0% (D15806).

The TSR prohibits abandoning a covered outbound call. Under 16 C.F.R. § 310.4(b)(1)(iv), abandonment turns on a person answering and failure to connect to a sales representative within two seconds of the person’s completed greeting. The FCC applies the same timing concept to live-answered telemarketing calls. The exports lack greeting-end and representative-bridge events. Four positive-talk Outbound rows carry “Agent Error” and no agent, including D11195 with 0:02:32. Conversely, 44 assigned-agent rows show zero talk (e.g., D4404). A duration cannot distinguish a person from a machine or measure the post-greeting delay.

The TSR defense under § 310.4(b)(4) requires technology ensuring abandonment of no more than 3% of calls answered by a person per campaign, measured over the whole campaign if shorter than 30 days or each successive 30-day period and remaining portion. It also requires at least 15 seconds or four rings before disconnecting unanswered calls, a prompt recorded seller name and telephone number when a representative is unavailable within two seconds, and records establishing compliance. All 2,874 Outbound No Answer rows lack RING TIME (e.g., D2397). A blank supplies no ring count. No Outbound row supplies a recording.

Separately, 47 C.F.R. § 64.1200(a)(6)–(7) imposes the unanswered-call ringing rule and a 3% live-answer ceiling by single campaign over the prescribed 30-day periods or applicable portions, with identification, interactive opt-out and recordkeeping requirements. For abandoned calls, verify a timely prerecorded telemarketing disclosure with business identity and callback number plus an automated do-not-call option. Neither file fixes campaign boundaries, proves that these four days exhaust an applicable period, or documents the required messages and controls. The high proxies warrant escalation. The low proxies cannot establish either regulatory compliance or the TSR defense.

## Frequency, private claims and dialing technology

Excluding 677 blank IDs left 25,117 outgoing attempts. Grouping by salesforce_id across campaigns yielded **4,646 distinct IDs**, of which **3,782 had at least two attempts**. The four-day maximum was **19** for SF_00632 (D22564–22583, excluding Inbound D22576). Grouping again by PDT calendar date gave a daily maximum of **11** for SF_00650 on July 12 (D25046–25055 and D25057). D25046–25047 are Manual calls just 45 seconds apart. Investigate callbacks, opt-outs and agent instructions. Frequency alone does not prove intent to annoy, abuse or harass under 16 C.F.R. § 310.4(b)(1)(i).

Of the 120 early IDs, 78 had another outgoing attempt in the file, but each had only **one** confirmed early attempt. A private claim under § 227(c)(5) requires a person to receive more than one call within a 12-month period by or on behalf of the same entity in violation of regulations under subsection (c). These CRM groupings establish neither common recipient nor a second qualifying violation. That private threshold does not bar regulatory scrutiny of individual calls. Check national and company-specific do-not-call records under § 64.1200(c)(2), (d) and § 310.4(b)(1)(iii) before drawing further conclusions.

Section 227(b) has no comparable repeat-call prerequisite. Under 47 U.S.C. § 227(a)(1), (b)(1)(A)(iii) and (b)(1)(B) and 47 C.F.R. § 64.1200(a)(1)–(3), identify the line type, calling purpose, use of an automatic telephone dialing system (ATDS) or an artificial or prerecorded voice, applicable consent and exceptions. Covered wireless telemarketing using an ATDS or artificial/prerecorded voice and covered residential artificial or prerecorded voice sales calls generally require prior express written consent. Live-agent involvement does not exclude automatic dialing.

ACA International v. FCC, 885 F.3d 687 (D.C. Cir. 2018), set aside the FCC’s 2015 ATDS interpretation. If Ninth Circuit law applies, Marks v. Crunch San Diego, LLC, 904 F.3d 1041, 1052–53 (9th Cir. 2018), reaches equipment capable of storing numbers and dialing automatically even without random or sequential generation. A Los Angeles timestamp alone cannot establish governing circuit law. No Five9 label resolves equipment capacity, number generation, list storage, dialing mode or human intervention on a particular call.

## Defense plan

Preserve native Five9 configuration, pacing changes, campaign calendars, full-period call events, disconnect reasons, audio and opt-out logs before rotation. Reconcile them to carrier destination records and time-of-call subscriber and timezone evidence. Obtain lead-source disclosures, signed permissions, revocation histories, relationship dates, suppression lists, scripts and seller/vendor contracts. Rebuild each campaign denominator from verified live answers and time the connections. Review twelve months of recipient-level history for repeat claims. Apply local-time controls to Manual calls as well and hold records with unresolved zones out of dialing until verified.

Do not multiply attempts by $500. The statutory alternatives in §§ 227(b)(3) and (c)(5) depend on qualifying violations, and a court may award up to treble damages for knowing or willful violations. These exhibits establish neither a damages population nor that state of mind. A TSR flag carries no automatic TCPA damages award.

# Schedule

| Field | Record conclusion |
|---|---|
| dialer_population_classification.total_rows | 27826 |
| pre_0800_calling_hour_audit.pre_0800_called_party_local_attempts | 120 |
| called_party_clock_screen_status | PROVEN |
| statutory_liability_and_safe_harbor_posture | FLAGS_PROVEN_WITHOUT_UNCONDITIONAL_LIABILITY |