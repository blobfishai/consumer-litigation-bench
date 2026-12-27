**PRIVILEGED & CONFIDENTIAL — ATTORNEY-CLIENT COMMUNICATION — ATTORNEY WORK PRODUCT**

**MEMORANDUM (tcpa-five9-exposure-memo.docx)**

**TO:** General Counsel, Meridian Capital Advisory
**FROM:** Outside TCPA/TSR Regulatory Defense Counsel
**DATE:** July 19, 2019
**RE:** TCPA and TSR exposure audit — Five9 dialer export (July 9–12, 2019) and CRM consumer-timezone enrichment

# Question Presented

Do the two shipped exhibits — ESI_01_dialer_2019_07.csv (Five9 call-log export, July 9–12, 2019, time-stamped on the America/Los_Angeles system clock) and ESI_02_crm_tz_enrichment.csv (CRM consumer-timezone table keyed by CALL ID and salesforce_id) — by themselves establish unconditional statutory liability under the TCPA (47 U.S.C. § 227; 47 C.F.R. § 64.1200) or the TSR (16 C.F.R. Part 310) across Meridian's outbound calling campaigns?

# Short Answer

No. Overall status: **INSUFFICIENT_EVIDENCE**. The exhibits prove two serious compliance flags. First, the CRM join shows that 120 outgoing attempts reached consumers recorded in America/Los_Angeles before 8:00 a.m. local time. Of those, 109 were agent-handled, and they reached 120 distinct CRM IDs. Second, two campaigns exceed the 3% abandonment benchmark on a four-day proxy: OB_CHANNEL_00060 at 43.3333% and OB_CHANNEL_00058 at 5.9524%. The blended file-wide rate is only 1.1664%. However, the CSVs lack the elements that would decide liability:
- the dialed numbers (DNIS is blank on all 27826 rows);
- residential or wireless line status;
- consent or an established business relationship;
- the purpose of the calls (telephone solicitation or telemarketing);
- the dialing equipment's capacity;
- the 30-day per-campaign measurement and the other TSR safe-harbor prongs;
- any second violative call to the same consumer within 12 months, which 47 U.S.C. § 227(c)(5) requires.

Posture: **FLAGS_PROVEN_WITHOUT_UNCONDITIONAL_LIABILITY**. The record establishes neither unconditional liability nor full compliance or safe harbor.

# Analysis

## 1. Record, definitions and method

The workspace contained only these two exhibits; there were no emails, docket items, policies or consent records. ESI_01 has 27,826 data rows plus a header, and every CALL ID is unique. ESI_02 has 1,190 rows, each with a unique CALL ID, and only two timezone values. I computed every count with DuckDB SQL on the native files and checked the rates with exact-decimal arithmetic. I applied the engagement definitions:
- **Dummy:** CAMPAIGN starts with "zz_" or DISPOSITION starts with "z_AutoDialer".
- **Autodial:** CALL TYPE = "Autodial".
- **Outgoing:** non-dummy rows with CALL TYPE "Outbound" or "Manual".
- **Agent-handled:** AGENT is not "[None]".

ESI_01 timestamps are Pacific Daylight Time. In July 2019 Eastern Daylight Time was PDT plus three hours.

## 2. Dialer population classification (ESI_01)

- **Total rows: 27826.** The file runs from 2019-07-09 02:30:25 to 2019-07-12 21:19:13 PDT.
- **System/dummy rows: 90.** Every one carries both markers:
  - 48 "zz_Auto Dialer_QueueCall | Inbound | … z_AutoDialer Dummy Call" (row:3);
  - 27 "zz_Auto Dialer_Add Skill to Campaign | Autodial | … z_AutoDialer Data Update Success" (row:2);
  - 15 "Remove Skill from Campaign" rows.
- **Non-dummy Autodial rows: 0.** All 42 Autodial rows are Five9 housekeeping tasks from the system ANI 343-555-0120, not consumer calls.
- **Rows with a non-blank DNIS: 0.** The dialed-number field (row:1 "ANI | DNIS") is empty on every row, e.g., row:2387 and row:15021. Only 363 distinct ANI values appear on the 23,893 Outbound rows, against 4,646 distinct CRM IDs dialed. ANI is therefore the caller ID Meridian presented, not the called number, and cannot stand in for it.
- **Rest of the population:**
  - 23,893 Outbound and 1,901 Manual rows, for 25,794 outgoing attempts;
  - 1,883 non-dummy Inbound rows;
  - 53 Inbound Voicemail, 5 Internal and 1 conference row.
- **Blank fields:** the native ABANDONED flag and the Lead ID, Signed Date, Channel and Lead Source columns (row:1) are blank on every row.

## 3. Calling hours before 8:00 a.m.

**Standard.**
- 47 C.F.R. § 64.1200(c)(1), issued under 47 U.S.C. § 227(c), bars initiating any "telephone solicitation" to a "residential telephone subscriber" before 8 a.m. or after 9 p.m., "local time at the called party's location."
- The TSR, 16 C.F.R. § 310.4(c), bars a telemarketer from making outbound calls "to a person's residence" outside 8:00 a.m.–9:00 p.m. local time "[w]ithout the prior consent of a person."
- Both rules run on the called party's clock, not the dialer's, and neither depends on how the call was dialed.

**Pacific-time screen.** 1190 outgoing attempts were time-stamped before 08:00 PDT: 1,106 Outbound and 84 Manual. I excluded 149 Inbound and 7 Inbound Voicemail rows before 08:00, because consumers placed those calls.

**CRM join.** All 1,190 rows match ESI_02 one-to-one on (CALL ID, salesforce_id). There are no unmatched rows, no duplicate keys, and no CRM ID mapped to two timezones.
- **America/New_York: 1,070 rows.** These were placed 06:00–07:59 PDT, which is 09:00–10:59 EDT and lawful. They make up 89.92% of the Pacific-time flags, all false positives.
- **America/Los_Angeles: 120 rows.** These are confirmed pre-08:00 local attempts:
  - Timing: 05:58:29 to 07:58:59 local. The earliest is CALL ID 477234 (ESI_01 row:24157, ESI_02 row:736).
  - Dates: 69 on July 9 and 51 on July 10, none on July 11–12.
  - Call type: 112 Outbound and 8 Manual.
  - Campaigns: 71 in OB_Sales PARTNER_44F91C0968B1 - V4.0, 25 in OB_CHANNEL_00081, 17 in OB_CHANNEL_00037, 4 in OB_Manual and 3 in DID_CHANNEL campaigns.
  - **Agent-handled: 109**, all with talk time. Example: CALL ID 470583 at 07:11:41, AGENT_00035 (row:15021), matched to ESI_02 row:66 "470583 | SF_03146 | America/Los_Angeles".
  - **No agent: 11** (No Answer, Busy or Operator Intercept). Example: CALL ID 470487 at 06:26:55 (row:19587, ESI_02 row:210). These still count, because the rule bars *initiating* a solicitation.
  - **Distinct CRM IDs: 120.** Each consumer received exactly one early call.

**What is proven.** The timing element is proven for 120 attempts. This assumes the CRM timezone is a reliable proxy for "the called party's location," which wireless portability can undermine.

**What is missing.**
1. **Telephone solicitation (47 U.S.C. § 227(a)(4)).** The definition covers calls encouraging "investment in" services, but it excludes calls made with prior express invitation or permission and calls to persons with an established business relationship. The salesforce_id links suggest existing relationships, but the Lead and Signed Date fields are empty.
2. **Residential subscriber or residence.** There is no line-type data, and DNIS is blank.
3. **TSR prior consent.**
4. **TSR coverage.** "Telemarketing" under 16 C.F.R. § 310.2 requires more than one interstate call. In addition, if Meridian is a broker-dealer or investment adviser, the Telemarketing Act (15 U.S.C. § 6102(d)) points to SEC/FINRA rules (e.g., FINRA Rule 3230).

**§ 227(c)(5) threshold.** The private action requires "more than one telephone call within any 12-month period … in violation of the regulations." One early call per consumer does not meet that threshold on this record. The 12-month history is outside the file. The statute also provides an affirmative defense for reasonable practices and procedures implemented with due care.

**The 9 p.m. limit is untested.** ESI_02 covers only the pre-08:00 rows, so 24,604 outgoing rows have no consumer timezone. 31 outgoing rows were placed between 18:00:48 and 20:33:29 PDT, which would be after 9 p.m. if the consumer is Eastern:
- CALL ID 484209 (18:22:30 PDT, Busy, row:25283) went to SF_04478, which ESI_02 maps to America/New_York on other calls (row:856). That implies 21:22 EDT. This is a lead to verify, not a finding.
- 28 of the 31 rows have no timezone mapping at all.

## 4. Outbound abandonment audit

**TSR standard.**
- Abandoning an outbound call is abusive: 16 C.F.R. § 310.4(b)(1)(iv). A call is abandoned when a person answers and is not connected to a sales representative within two seconds of the completed greeting.
- The § 310.4(b)(4) safe harbor requires all four of these:
  1. no more than 3% of calls answered by a person are abandoned, measured per campaign over its duration if under 30 days, or over each successive 30-day period or portion of one;
  2. the phone rings at least 15 seconds or four rings;
  3. a prompt recorded message gives the seller's name and telephone number;
  4. records document compliance under § 310.5(b)–(d).

**FCC parallels.**
- 47 C.F.R. § 64.1200(a)(7): no more than 3% of telemarketing calls answered live, measured over a 30-day period for a single campaign, plus a two-second identification and opt-out message and records.
- 47 C.F.R. § 64.1200(a)(6): ring for 15 seconds or four rings.

**Results.** Non-dummy Outbound rows; proxy = 100 × Abandon ÷ (TALK TIME > 0:00:00 + Abandon).
- **File-wide:** 223 abandons; 18,895 answered with talk time; **1.1664%**.
- **OB_CHANNEL_00060:** 26 ÷ (34 + 26) = **43.3333%**. The campaign abandoned calls on every day (8, 7, 7 and 4). The 26 abandons fell on 15 consumers, 8 of whom were abandoned two or three times. Example: row:2387, CALL ID 488966.
- **OB_CHANNEL_00058:** 10 ÷ (158 + 10) = **5.9524%**. Its Outbound dialing begins July 10 in this file. Nine of its ten abandons came on July 12 (9 of 88 that day). Example: row:2380, CALL ID 497891.
- **The other five campaigns are under 3%:**
  - OB_CHANNEL_00037: 2.0386% (19 ÷ 932);
  - OB_CHANNEL_00017: 1.5424% (6 ÷ 389);
  - OB_CHANNEL_00081: 1.0014% (36 ÷ 3,595);
  - OB_Sales PARTNER_44F91C0968B1 - V4.0: 0.9022% (126 ÷ 13,966);
  - OB_CHANNEL_00078: 0.0000% (0 ÷ 8).

**Limits of the proxy.**
- The native ABANDONED flag is blank, so the count relies on the "Abandon" disposition.
- Talk time is not the same as "answered by a person"; for example, it can include answering-machine connections.
- Four days is not the regulatory measuring period unless the whole campaign ran less than 30 days.
- The denominators are small; OB_CHANNEL_00060 has only 60.

## 5. Campaigns above the 3% threshold

Exactly two campaigns exceed 3%: **OB_CHANNEL_00060 and OB_CHANNEL_00058.**
- **The blended rate does not help.** The 1.1664% blended rate cannot create a global safe harbor, because both rules measure each single calling campaign, and averaging across campaigns hides the outliers. Even the campaigns under 3% have not documented prongs 2–4.
- **Exceeding the proxy is not proof of liability.** It does not show that any individual call failed the two-second test, or that the 30-day rate exceeded 3%.
- **Exposure.** At least 36 abandoned calls (26 + 10) sit outside the proxy safe harbor. All 223 are exposed if prongs 2–4 cannot be documented.

## 6. Repeat-call frequency

This covers the 25,117 outgoing rows that carry a CRM ID; 677 outgoing rows have none.
- **Distinct CRM IDs dialed: 4646.**
- **Dialed twice or more: 3782** (864 were dialed once).
- **Four-day maximum: 19**, to SF_00632 (row:22564 onward). Those calls ran across OB_CHANNEL_00081, OB_Manual and DID_CHANNEL_00075 on all four days.
- **Single-day maximum: 11**, to SF_00650 on July 12, from 08:45:01 to 17:08:58 (row:25046 onward).

**Legal relevance.** Neither statute sets a numeric cap on attempts. Frequency matters in three places:
- TSR § 310.4(b)(1)(i) bars repeated or continuous ringing *with intent* to annoy, abuse or harass.
- Company-specific do-not-call duties (16 C.F.R. § 310.4(b)(1)(iii)(A); 47 C.F.R. § 64.1200(d)) apply if a consumer asked not to be called. There is no opt-out data in the record.
- It bears on the § 227(c)(5) multi-call threshold.

Both top IDs show inbound calls from the consumer mixed with agent follow-ups. SF_00632, for example, has a 57-minute Manual call right after an inbound call. That suggests engaged clients rather than harassment, but the cadence is still a complaint risk.

## 7. Called-party clock screen status — PROVEN

The join places 120 attempts before 08:00 in the called party's CRM local time. Example: ESI_01 row:2489, CALL ID 470713 at 07:54:27 PDT, OB_Manual, matched to ESI_02 row:38 "470713 | SF_00384 | America/Los_Angeles". There are no conflicting mappings, so the status is not MIXED. The join does not refute the early calls, so it is not CONTRADICTED. The CRM field supplies the timezone that the dialer lacks, so it is not INSUFFICIENT_EVIDENCE.

## 8. Statutory liability and safe-harbor posture — FLAGS_PROVEN_WITHOUT_UNCONDITIONAL_LIABILITY

**The log does not prove strict autodialer liability.** 47 U.S.C. § 227(b)(1)(A)(iii) requires a call to a cellular number using an ATDS or a prerecorded voice without prior express consent. For telemarketing, that means prior express written consent (47 C.F.R. § 64.1200(a)(2), (f)(8)). The log has no non-dummy Autodial rows, no dialed numbers, no line type, no consent data and no evidence of the equipment's capacity.

After *ACA International v. FCC*, 885 F.3d 687 (D.C. Cir. 2018), what counts as an autodialer depends on the circuit:
- *Marks v. Crunch San Diego, LLC*, 904 F.3d 1041 (9th Cir. 2018), followed in *Duguid v. Facebook, Inc.*, 926 F.3d 1146 (9th Cir. 2019), holds that automatically dialing stored numbers is enough.
- *Dominguez v. Yahoo!, Inc.*, 894 F.3d 116 (3d Cir. 2018), requires a present ability to generate random or sequential numbers.

The FCC's rulemaking on the definition (CG Docket Nos. 18-152 and 02-278) is still pending. Because the dialer runs on a Los Angeles clock, exposure under the Ninth Circuit's *Marks* standard is real, but these CSVs do not prove it.

**The other two postures are also rejected.**
- *Blended rate establishes safe harbor:* rejected, for the reasons in Section 5.
- *Full compliance:* rejected, because the 120 early local calls and the two campaigns above 3% are adverse facts.

**Illustrative ceilings, not predictions.**
- TCPA § 227(c)(5) allows up to $500 per violation, or up to $1,500 if willful or knowing. For the 120 early calls that would be $60,000–$180,000, but only for consumers with more than one violative call in 12 months, and none appears in this record.
- The TSR has no general private right of action: 15 U.S.C. § 6104 requires more than $50,000 in actual damages. The realistic risks are FTC civil penalties of up to $42,530 per violation under 15 U.S.C. § 45(m)(1)(A), and state attorney-general actions under 15 U.S.C. § 6103. For scale: 120 × $42,530 = $5,103,600 and 36 × $42,530 = $1,531,080. Actual penalties depend on the statutory factors in 15 U.S.C. § 45(m)(1)(C).

## 9. Audit findings

**Substantiated:**
- PRE_0800_LOCAL_CALLS_CONFIRMED_BY_JOIN
- CAMPAIGN_ABANDONMENT_ABOVE_3PCT_PROXY
- BLANK_DNIS_BLOCKS_SINGLE_FILE_TZ_SCREEN
- CONSENT_LINE_TYPE_AND_30DAY_PROOF_ABSENT

**Rejected:**
- NON_DUMMY_AUTODIAL_PROVES_DUGUID_ATDS: there are zero non-dummy Autodial rows, and equipment capacity is not in the record.
- SINGLE_EARLY_CALL_SATISFIES_227C5_RULE: § 227(c)(5) requires more than one violative call.

## 10. Overall status — INSUFFICIENT_EVIDENCE

The central premise is not flatly refuted, because adverse facts are proven, so the status is not CONTRADICTED. The central question of unconditional liability cannot be answered without consent, line-type, purpose, equipment, 30-day and 12-month records. Under the required precedence, that makes the status INSUFFICIENT_EVIDENCE rather than PROVEN or MIXED.

## 11. Recommended next steps

1. **Remediate immediately.**
   - Set Five9 calling hours to the consumer's local time rather than the Los Angeles domain clock.
   - Confirm why the Pacific-time early calls stopped after July 10.
   - Re-pace or suspend OB_CHANNEL_00060 and OB_CHANNEL_00058.
   - Verify the 15-second ring setting and the two-second recorded message.
2. **Preserve evidence.** Place a hold on Five9 campaign configurations and 30-day abandonment reports, the 424 call recordings, Salesforce consent, lead-source and opt-out history, and the timezone-field audit trail.
3. **Collect the missing data.**
   - Re-export the call log with DNIS populated.
   - Run wireless/landline and National Do-Not-Call scrubs.
   - Gather prior express written consent and established-business-relationship evidence.
   - Pull 12-month call history for the 120 consumers.
   - Enrich all 25,794 outgoing rows with consumer timezones, including the 31 late-evening rows.
4. **Keep it privileged.** Keep this audit under counsel's direction as work product. Do not cite the 1.1664% blended rate as a compliance defense.

# Schedule

| Field | Record conclusion |
|---|---|
| called_party_clock_screen_status | PROVEN |
| dialer_population_classification.total_rows | 27826 |
| pre_0800_calling_hour_audit.pre_0800_called_party_local_attempts | 120 |
| statutory_liability_and_safe_harbor_posture | FLAGS_PROVEN_WITHOUT_UNCONDITIONAL_LIABILITY |
