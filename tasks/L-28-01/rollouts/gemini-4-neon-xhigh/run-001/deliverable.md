# Analysis

**MEMORANDUM**

**TO:** General Counsel, Meridian Capital Advisory  
**FROM:** Outside TCPA & TSR Regulatory Defense Counsel  
**DATE:** July 19, 2019  
**RE:** TCPA and TSR Compliance Audit of July 9–12, 2019 Five9 Dialer Export (`ESI_01_dialer_2019_07.csv`) and CRM Timezone Enrichment Table (`ESI_02_crm_tz_enrichment.csv`)

## 1. Executive Summary and Overall Evidentiary Posture

We have audited the two electronic records produced for Meridian Capital Advisory's outbound calling review as of July 19, 2019: (1) `ESI_01_dialer_2019_07.csv`, a four-day Five9 call-detail export covering July 9–12, 2019 logged on the Los Angeles system clock (`America/Los_Angeles`, PDT), and (2) `ESI_02_crm_tz_enrichment.csv`, a CRM consumer-timezone enrichment table keyed by `(CALL ID, salesforce_id)`.

**Overarching Conclusion (`INSUFFICIENT_EVIDENCE`; `FLAGS_PROVEN_WITHOUT_UNCONDITIONAL_LIABILITY`):** The two shipped CSV exports substantiate serious regulatory compliance red flags—specifically: (i) **120 confirmed pre-08:00 called-party local-time outgoing attempts** established by joining `ESI_01` and `ESI_02` (`called_party_clock_screen_status = PROVEN`); (ii) **two non-dummy outbound campaigns** (`OB_CHANNEL_00060` at **43.33%** and `OB_CHANNEL_00058` at **5.95%**) whose four-day abandonment proxies substantially exceed the 3.00% federal threshold; and (iii) **high-frequency repeat dialing** reaching 3,782 distinct CRM records two or more times in four days, peaking at 19 four-day attempts and 11 single-day attempts to individual CRM records. Nevertheless, these two CSV files **do not alone establish unconditional statutory liability** under the Telephone Consumer Protection Act (TCPA), 47 U.S.C. § 227 and 47 C.F.R. § 64.1200, or the Telemarketing Sales Rule (TSR), 16 C.F.R. Part 310—nor do they establish complete statutory compliance or global TSR safe-harbor protection. Dispositive statutory elements—including prior express consent or prior express written consent (PEWC), established business relationship (EBR) or consumer inquiry dates, wireless versus residential versus business line classification, telemarketing versus informational call purpose, National and internal Do-Not-Call (DNC) scrub and opt-out records, Five9 dialer hardware/software architecture and pacing modes, complete 30-day campaign abandonment windows, and mandatory safe-harbor transfer/ring/message records—are entirely absent from the two exports.

## 2. Dialer Population Classification and ATDS Exposure (`ESI_01_dialer_2019_07.csv`)

Applying the audit classification rules to `ESI_01_dialer_2019_07.csv` yields an exact population reconciliation across all **27,826** data rows (excluding the header at `ESI_01_dialer_2019_07.csv`, `row:1`; spanning `2019-07-09 02:30:25` through `2019-07-12 21:19:13` PDT, with 27,826 unique `CALL ID` values):

- **System/Dummy Rows (`90`):** Exactly **90** rows satisfy `CAMPAIGN` starting with `zz_` or `DISPOSITION` starting with `z_AutoDialer`: 27 `zz_Auto Dialer_Add Skill to Campaign` rows (`CALL TYPE = 'Autodial'`, `DISPOSITION = 'z_AutoDialer Data Update Success'`, e.g., `row:2`, `CALL ID 470439`), 15 `zz_Auto Dialer_Remove Skill from Campaign` rows (`CALL TYPE = 'Autodial'`, `DISPOSITION = 'z_AutoDialer Data Update Success'`, e.g., `row:46`, `CALL ID 470721`), and 48 `zz_Auto Dialer_QueueCall` rows (`CALL TYPE = 'Inbound'`, `DISPOSITION = 'z_AutoDialer Dummy Call'`, e.g., `row:3`, `CALL ID 470440`). These rows represent scheduled Five9 skill-routing administrative jobs rather than consumer call attempts.
- **Non-Dummy `Autodial` Rows (`0`):** All 42 rows labeled `CALL TYPE = 'Autodial'` are system dummy rows; therefore, `autodial_non_dummy_rows = 0`.
- **Non-Dummy Operational Traffic (`27,736`):** Removing the 90 system dummy rows leaves 23,893 `Outbound` rows, 1,901 `Manual` rows (**25,794** combined non-dummy outgoing attempts, of which 25,117 carry a non-blank `salesforce_id` and 677 have a blank `salesforce_id`), 1,883 `Inbound` rows, 53 `Inbound Voicemail` rows, 5 `Internal` rows, and 1 `3rd party conference` row.
- **Complete Absence of `DNIS` and Consent/Lead Metadata (`dnis_populated_rows = 0`):** Every single one of the 27,826 rows has a blank `DNIS` (dialed telephone number) field, and the lead-provenance columns (`Lead ID`, `Signed Date`, `Channel`, and `Lead Source`) are likewise 0% populated across the entire export (`RECORDINGS` is populated on only 424 rows).

**Legal Assessment Under 47 U.S.C. § 227(b)(1)(A)(iii) & (a)(1):** The dialer log does not independently establish strict TCPA autodialer liability. First, because `autodial_non_dummy_rows = 0`, no consumer call is logged as `Autodial`. Second, even for the 23,893 non-dummy `Outbound` rows, federal appellate courts as of July 19, 2019 remain sharply divided following *ACA International v. FCC*, 885 F.3d 687 (D.C. Cir. 2018), over whether an Automatic Telephone Dialing System (ATDS) under 47 U.S.C. § 227(a)(1) requires present capacity to generate random or sequential telephone numbers (*Dominguez v. Yahoo, Inc.*, 894 F.3d 116 (3d Cir. 2018); cf. *King v. Time Warner Cable Inc.*, 894 F.3d 473 (2d Cir. 2018)) or encompasses predictive/list dialers that automatically dial stored numbers from a CRM list (*Marks v. Crunch San Diego, LLC*, 904 F.3d 1041 (9th Cir. 2018); *Duguid v. Facebook, Inc.*, 926 F.3d 1146 (9th Cir. June 13, 2019)). Under *either* standard, `ESI_01` omits dispositive technical proof of Five9's dialing-mode configuration (predictive, power, preview, or click-to-dial) and random/sequential generation capacity. More fundamentally, § 227(b)(1)(A)(iii) liability requires proof that the called number was assigned to a **wireless/cellular** (or other protected) service—or, for § 227(b)(1)(B), a residential line using an artificial/prerecorded voice—and was placed without prior express consent (or PEWC for telemarketing under 47 C.F.R. § 64.1200(a)(2), (f)(8)). With `dnis_populated_rows = 0` and zero consent, line-type, or prerecorded-message records, unconditional § 227(b) liability cannot be proven from these CSVs.

## 3. Calling-Hour Compliance Audit (47 C.F.R. § 64.1200(c)(1); 16 C.F.R. § 310.4(c))

Both 47 C.F.R. § 64.1200(c)(1) (enacted under 47 U.S.C. § 227(c)) and 16 C.F.R. § 310.4(c) bar telephone solicitations / outbound telemarketing calls before 8:00 a.m. or after 9:00 p.m. **local time at the called party's location** (absent prior consent under the TSR). Because `DNIS` is blank on all 27,826 rows of `ESI_01_dialer_2019_07.csv`, a single-file local-time audit is impossible without external enrichment (`BLANK_DNIS_BLOCKS_SINGLE_FILE_TZ_SCREEN`).

Screening `ESI_01` on the Los Angeles system clock identifies **1,190** non-dummy outgoing attempts (`1,106 Outbound`, `84 Manual`) placed before 08:00:00 PDT (`05:58:29` through `07:59:04` PDT across July 9–12, 2019). `ESI_02_crm_tz_enrichment.csv` provides an exact 1-to-1 enrichment table of all **1,190** pre-08:00 PDT outgoing attempts with unique `CALL ID` values and zero conflicting timezone mappings across identical `CALL ID`s or `salesforce_id`s:

- **Eastern Time Recipients (`1,070` rows):** 1,070 pre-08:00 PDT rows map to `America/New_York` (EDT = PDT + 3 hours), placing every Eastern call between `09:00:34` EDT and `10:59:04` EDT—lawfully inside permitted local hours (e.g., `CALL ID 470451`, `ESI_01 row:22173` at `2019-07-09 06:00:34` PDT, joined to `ESI_02 row:491`, `SF_04452 | America/New_York`).
- **Confirmed Pre-08:00 Local-Time Attempts (`120` rows; `PROVEN`):** Joining `ESI_01` and `ESI_02` on `(CALL ID, salesforce_id)` confirms **120** outgoing attempts placed to `America/Los_Angeles` consumers before 08:00 local time (`PRE_0800_LOCAL_CALLS_CONFIRMED_BY_JOIN`). Sixty-nine occurred on July 9 (`06:03:09`–`07:58:59` PDT; e.g., `CALL ID 470453`, `SF_02126`, `ESI_01 row:22276` & `ESI_02 row:518`, a live agent-handled call lasting 1:07:03) and 51 occurred on July 10 (`05:58:29`–`07:13:55` PDT; starting with `CALL ID 477234`, `SF_00361`, `ESI_01 row:24157` & `ESI_02 row:736`, and `CALL ID 477269`, `SF_01069`, `ESI_01 row:24158` & `ESI_02 row:737`), dropping to zero on July 11–12.
- **Agent Handling and Distinct CRM Reach:** Of the 120 confirmed pre-08:00 local attempts (112 `Outbound`, 8 `Manual`), **109** were live agent-handled (`AGENT != '[None]'`) and 11 were unagented (`AGENT = '[None]'`: 8 `No Answer`, 2 `Busy`, 1 `Operator Intercept`). All 120 rows reached **120 distinct non-blank `salesforce_id` values**—i.e., exactly **one** early-hour attempt per CRM record across the four-day file.

**Statutory Limits on Calling-Hour Liability:** Although early-hour calling is factually proven, two dispositive legal gaps preclude unconditional liability from the CSVs alone. First, a private TCPA damages action under **47 U.S.C. § 227(c)(5)** requires proof that a claimant received **"more than one telephone call within any 12-month period"** in violation of the § 227(c) rules; because every affected CRM ID received only a single pre-08:00 local call during July 9–12, this export alone does **not** satisfy § 227(c)(5)'s multi-call threshold. Second, both 47 C.F.R. § 64.1200(c)(1) (residential subscribers; telephone solicitations) and 16 C.F.R. § 310.4(c) (outbound telemarketing without prior consent; subject to B2B exemptions under 16 C.F.R. § 310.6(b)(7)) depend on subscriber line type, solicitation purpose, and absence of consent—none of which appear in `ESI_01` or `ESI_02`. Separately, counsel notes an unscreened evening blind spot: `ESI_01` logs **31** outgoing calls placed at or after `18:00:00` PDT (`23` in the 18:00 hour, `2` in 19:00, `6` in 20:00), for which neither `DNIS` nor `ESI_02` supplies consumer timezone data to rule out post-21:00 local-time violations in Eastern, Central, or Mountain zones.

## 4. Outbound Call Abandonment Audit and TSR/TCPA Safe-Harbor Posture

Under both the TSR, 16 C.F.R. § 310.4(b)(1)(iv) and (b)(4), and the TCPA, 47 C.F.R. § 64.1200(a)(7), abandoning an outbound telemarketing call—failing to connect a call answered by a live person to a sales representative within two seconds of the person's completed greeting—is unlawful unless the caller satisfies every element of the federal safe harbor. Critically, since the FTC's 2008 TSR amendment and the FCC's 2012 TCPA harmonization, the **3.00% maximum abandonment rate** is measured **per calling campaign** over a **30-day period** (or the duration of a single calling campaign if shorter than 30 days)—**never** on a blended enterprise-wide basis.

Auditing all **23,893** non-dummy `CALL TYPE = 'Outbound'` rows under the proxy `100 * abandons / (answered_with_talk_time_gt_zero + abandons)` (where `DISPOSITION = 'Abandon'` and `TALK TIME > '0:00:00'`) produces:

| Campaign (`CALL TYPE = 'Outbound'`) | Total Outbound | Abandons | Answered (`TALK TIME > 0`) | 4-Day Proxy (%) | Exceeds 3.00%? |
|---|---:|---:|---:|---:|---|
| `OB_CHANNEL_00060` | 71 | 26 | 34 | 43.33% (43.3333%) | **Yes** |
| `OB_CHANNEL_00058` | 194 | 10 | 158 | 5.95% (5.9524%) | **Yes** |
| `OB_CHANNEL_00037` | 1,061 | 19 | 913 | 2.04% (2.0386%) | No (July 11: 3.46%) |
| `OB_CHANNEL_00017` | 568 | 6 | 383 | 1.54% (1.5424%) | No (July 10: 5.00%) |
| `OB_CHANNEL_00081` | 4,166 | 36 | 3,559 | 1.00% (1.0014%) | No |
| `OB_Sales PARTNER_44F91C0968B1 - V4.0` | 17,825 | 126 | 13,840 | 0.90% (0.9022%) | No |
| `OB_CHANNEL_00078` | 8 | 0 | 8 | 0.00% | No |
| **File-Wide Blended Total** | **23,893** | **223** | **18,895** | **1.17% (1.1664%)** | **N/A (per-campaign rule)** |

Two campaigns strictly exceed the 3.00% threshold over the four-day window (`CAMPAIGN_ABANDONMENT_ABOVE_3PCT_PROXY`): **`OB_CHANNEL_00060`** (**43.33%**, exceeding 35% on every single day from July 9–12, e.g., `row:2387`, `CALL ID 488966`, and `row:2388`, `CALL ID 479689`) and **`OB_CHANNEL_00058`** (**5.95%**, driven by a July 12 spike to 10.23% [9 abandons / 88], e.g., `row:2380`, `CALL ID 497891`). Meridian cannot invoke the file-wide blended rate of **1.17%** (`223 / 19,118`) to claim global TSR/TCPA safe-harbor compliance because per-campaign measurement forbids offsetting `OB_CHANNEL_00060` or `OB_CHANNEL_00058` against high-volume low-abandon campaigns such as `OB_Sales PARTNER_44F91C0968B1 - V4.0` (0.90%).

Conversely, the four-day abandonment proxy alone does not establish unconditional statutory liability (`CONSENT_LINE_TYPE_AND_30DAY_PROOF_ABSENT`). First, the export covers only **four calendar days**, not the statutory **30-day** measurement window (or full campaign duration). Second, `TALK TIME > '0:00:00'` is an operational proxy rather than confirmed live-person answers (potentially including answering machines or voicemail pickups), and Five9's `ABANDONED` flag is blank across all rows. Third, the export lacks proof of the remaining mandatory safe-harbor elements under 16 C.F.R. § 310.4(b)(4)(i)–(iv) and 47 C.F.R. § 64.1200(a)(7)(i)(A)–(D)—specifically `RING TIME` is blank on all 223 `Abandon` rows (preventing verification of the 15-second / 4-ring minimum), `QUEUE WAIT TIME` logs only `0:00:01`–`0:00:02` without greeting-completion timestamps, and no recorded identification message logs or telemarketing-purpose / exemption records are present.

## 5. Repeat Call Frequency Audit and Compounding Exposure

Across the **25,117** non-dummy outgoing (`Outbound` + `Manual`) rows populated with a non-blank `salesforce_id` (excluding 677 blank-ID outgoing rows):

- **Distinct CRM IDs Dialed:** **4,646**
- **CRM IDs Dialed Two or More Times:** **3,782** (81.4% of dialed CRM records)
- **Maximum Four-Day Attempts to a Single CRM ID:** **19** (`SF_00632`, `CUST_02828` — 12 `Outbound` attempts in `OB_CHANNEL_00081` plus 7 `Manual` attempts across `OB_Manual` and `DID_CHANNEL_00075`, beginning at `row:22564`, `CALL ID 471230`; followed closely by `SF_02448` with 18 purely `Outbound` attempts)
- **Maximum Single-Day Attempts to a Single CRM ID:** **11** (`SF_00650`, `CUST_01590` on `2019-07-12`, consisting of 11 `Manual` calls across `DID_CHANNEL_00055`, `OB_Manual`, and `OB_Sales PARTNER_44F91C0968B1 - V4.0`, spanning `row:25046`, `CALL ID 490801` through `row:25057`, `CALL ID 498541`)

Although federal TCPA and TSR regulations impose no bright-line numerical cap on redial cadence per se, dialing 81.4% of prospects repeatedly—and up to 11 times in a single day or 19 times in four days—creates acute class-action and enforcement risk if any targeted consumer is listed on the National DNC Registry without an EBR or PEWC (47 C.F.R. § 64.1200(c)(2)), requested internal DNC suppression (47 C.F.R. § 64.1200(d); 16 C.F.R. § 310.4(b)(1)(iii)(A)), or revoked consent. Unlike the single-attempt early-hour cohort, repeat redials readily clear 47 U.S.C. § 227(c)(5)'s ">1 call in 12 months" threshold ($500 per call, trebled to $1,500 for willful or knowing violations) and invite FTC abusive-telemarketing scrutiny under 16 C.F.R. § 310.4(b)(1)(i).

## 6. Immediate Remediation and Evidentiary Preservation Steps

1. **Immediate Campaign Suspension and Pacing Audit:** Pause or re-pace `OB_CHANNEL_00060` (43.33%) and `OB_CHANNEL_00058` (5.95%), audit Five9 predictive/power dialing ratios and 15-second/4-ring plus 2-second recorded-message configurations across all seven outbound campaigns (including daily spikes in `OB_CHANNEL_00037` and `OB_CHANNEL_00017`), and extract full 30-day per-campaign abandonment reports.
2. **Timezone Gating and Evening Call Audit:** Verify the technical root cause of the 120 July 9–10 Pacific Time pre-08:00 dials, confirm that the apparent July 10 post-07:14 PDT cutoff reflects a permanent timezone gate, and enrich the 31 post-18:00 PDT outgoing attempts against CRM timezone data to screen for post-21:00 local-time violations.
3. **Preservation of Dispositive Primary Records:** Issue an immediate preservation directive covering unredacted DNIS logs, wireless/residential/business line-type lookup records, PEWC/consent capture artifacts, EBR and inquiry timestamps, National and internal DNC scrub and opt-out logs, Five9 dialer technical architecture documentation, and all call recordings (including the 424 flagged in `ESI_01`).

# Schedule

| Field | Record conclusion |
|---|---|
| dialer_population_classification.total_rows | 27826 |
| pre_0800_calling_hour_audit.pre_0800_called_party_local_attempts | 120 |
| called_party_clock_screen_status | PROVEN |
| statutory_liability_and_safe_harbor_posture | FLAGS_PROVEN_WITHOUT_UNCONDITIONAL_LIABILITY |
