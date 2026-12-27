# Analysis

**MEMORANDUM**

**TO:** Supervising Litigation Partner  
**FROM:** Senior Litigation & Regulatory Counsel  
**CLIENT:** Meridian Capital Advisory  
**DATE:** May 21, 2019 (Closed-Book Audit of Production Packet `EX_01_structured.csv`)  
**RE:** Matter L-29-01 — Closed-Book TCPA Statutory Exposure, Automated Dispatch Cadence, and Consent/Opt-Out Evidentiary Audit (`EX_01_structured.csv`)

## 1. Executive Conclusion & Overall Posture (`MIXED`)

Based strictly on our closed-book forensic audit of the single shipped exhibit, `EX_01_structured.csv` (360 outbound SMS log rows across 20 Salesforce/SMS-gateway fields, `row:1`–`row:361`), Meridian Capital Advisory **cannot** establish clean Telephone Consumer Protection Act ("TCPA") compliance free of unconsented automated-burst exposure. At the same time, the single CSV export neither establishes conclusive across-the-board statutory liability on all 360 attempted rows nor substantiates every regulatory defect commonly alleged in TCPA class litigation. Under the governing four-tier evidentiary framework, overall statutory liability is **`MIXED`**:

- **Established Statutory Exposure & Material Deficiencies:** The log confirms **186 delivered SMS messages** (51.67% of all 360 rows), generating **$93,000.00** in base statutory exposure ($500 per violation under 47 U.S.C. § 227(b)(3)(B)) and **$279,000.00** in willful/knowing treble exposure ($1,500 per violation under 47 U.S.C. § 227(b)(3)) on confirmed deliveries alone (and up to **$180,000.00** base / **$540,000.00** willful if liability under 47 U.S.C. § 227(b)(1)(A)(iii) attaches to all 360 initiated dispatches regardless of handset delivery confirmation). The CSV further substantiates five distinct compliance deficiencies: (1) automated multi-per-second burst dispatch across three named campaigns commencing **2019-04-30**, (2) **170 unattributed campaign rows** (47.22%), (3) **22 rows with blank delivery statuses** (6.11%), (4) a **100% empty inbound/opt-out SMS log** (0 of 360 rows populated), and (5) **complete absence of prior express written consent ("PEWC") records**, compounded by heavy reliance on third-party broker/aggregator leads (**227 leads** across the top three `Lead.Channel` broker/aggregator sources).
- **Substantive Offsets, Evidentiary Gaps & Unsubstantiated Allegations:** Nearly half the log (**174 of 360 rows**, 48.33%) lacks confirmed delivery—comprising 119 `not-delivered`, 25 `waiting`, 22 blank-status, and 8 hard-`error` rows—including **zero confirmed deliveries** out of 58 rows in the earliest burst campaign (`SFID-D88A79`). Moreover, `EX_01_structured.csv` omits recipient telephone numbers, wireless/landline indicators, SMS message copy (telemarketing versus informational/transactional content), external third-party webform PEWC artifacts, and dialer-architecture specifications. Crucially, the closed-book record **does not substantiate** either a confirmed National Do-Not-Call ("DNC") registry scrub failure or an unlicensed shortcode carrier block.

*(Note on record timestamps: Although the matter audit cutoff date is `2019-05-21` and the exhibit file carries creation metadata `2018-05-15`, the shipped `EX_01_structured.csv` contains 360 outbound SMS rows spanning `2019-04-30 09:08:41` through `2019-06-11 13:52:35`—97 rows on or before `2019-05-21` and 263 rows thereafter—plus Salesforce user-profile creation timestamps in `Created By ID.Created Date` and `Last Modified By ID.Created Date` spanning `2017-07-13` through `2021-07-23`. All quantitative reconciliations below cover the full 360-row shipped exhibit in accordance with the closed-book packet scope.)*

## 2. Delivery Reconciliation & Log Integrity (`MIXED_STATUS_WITH_BLANK_GAPS`)

Full reconciliation of `Delivery Status` and `Delivery Error Message` across all 360 data rows in `EX_01_structured.csv` establishes **`MIXED_STATUS_WITH_BLANK_GAPS`**:

- **Confirmed Delivered (`delivered` / `Success`):** **186 rows** (51.67%), split between unattributed campaign rows (104 rows, e.g., `row:62`, `row:63`) and burst campaign `SFID-F65B8C` (82 rows, e.g., `row:209`, `row:210`).
- **Contradictory Non-Delivered & Waiting with `Success` Error Message:** **144 rows** (40.00%) report `Delivery Error Message = Success` despite non-delivery—specifically **119 `not-delivered`** rows (33.06%, e.g., `row:6`–`row:9`) and **25 `waiting`** rows (6.94%, e.g., `row:2`, `row:5`, `row:359`–`row:361`). This 144-row contradiction indicates that `Success` captures only gateway API submission acceptance rather than handset delivery confirmation, creating acute discovery vulnerability over underlying carrier delivery receipt ("DLR") logs.
- **Blank Delivery Status Gaps (`""` / `""`):** **22 rows** (6.11%) contain completely blank `Delivery Status` and `Delivery Error Message` cells—21 rows in burst campaign `SFID-D88A79` (e.g., `row:3`, `row:4`, `row:10`, `row:59`) and 1 unattributed row (`row:195`, `2019-06-06 05:03:23`).
- **Hard Carrier/Validation Errors (`error`):** **8 rows** (2.22%), all unattributed to any campaign: 6 `Number-access-denied` (`row:92`, `row:357`, etc.), 1 `Invalidmobilenumbererror` (`row:89`), and 1 `Mobilenumbertooshort` (`row:176`). None reflects an unlicensed shortcode carrier block; `Channel Name` is 100% blank across all 360 rows, providing zero sender-code or CTIA/CSCA shortcode licensing data.

## 3. Automated Burst Cadence & ATDS Liability Risk (`HIGH_RISK_AUTOMATED_BURST_CADENCE`)

Under 47 U.S.C. § 227(b)(1)(A)(iii), initiating a call or SMS text message using an Automatic Telephone Dialing System ("ATDS") to a cellular telephone number without requisite prior express consent violates the TCPA. As of May 2019—following *ACA International v. FCC*, 885 F.3d 687 (D.C. Cir. 2018)—federal appellate courts remain sharply divided on the statutory ATDS definition under 47 U.S.C. § 227(a)(1). Whereas *Dominguez v. Yahoo, Inc.*, 894 F.3d 116 (3d Cir. 2018), requires present capacity to generate and dial random or sequential numbers, *Marks v. Crunch San Diego, LLC*, 904 F.3d 1041, 1052 (9th Cir. 2018), holds that an ATDS encompasses equipment capable of storing telephone numbers and dialing them automatically from a stored list.

`EX_01_structured.csv` creates acute **`HIGH_RISK_AUTOMATED_BURST_CADENCE`** exposure under *Marks* and strong circumstantial proof of automated batch transmission in any venue:

- **Earliest Burst Campaign Launch (`2019-04-30`) — `SFID-D88A79`:** Dispatched **58 messages** over 334 seconds (`2019-04-30 09:08:41` to `09:14:15`, `row:2`–`row:59`) across just 24 distinct timestamps under a single creator profile (`2018-05-15 14:17:12`). All 58 rows share an identical one-second timestamp with 1–2 other dispatches in rhythmic 3-second intervals (e.g., 2 rows at `09:08:41`, `row:2`–`row:3`; 2 rows at `09:08:44`, `row:4`–`row:5`; 3 rows at `09:08:47`, `row:6`–`row:8`). Although `SFID-D88A79` logged zero confirmed deliveries (30 `not-delivered`, 21 blank, 7 `waiting`), plaintiffs will use this burst to prove automated bulk-dialing capacity and willful campaign execution.
- **High-Volume Delivered Burst (`2019-06-07`) — `SFID-F65B8C`:** Dispatched **129 messages** in **163 seconds** (`2019-06-07 14:43:38` to `14:46:21`, starting at `row:208`–`row:210`) across only 52 distinct timestamps under a single creator profile (`2018-06-06 15:42:15`), with 128 of 129 rows fired at 2–3 messages per identical second and **82 confirmed deliveries** ($41,000.00 base / $123,000.00 willful exposure).
- **Simultaneous Mini-Burst (`2019-06-11`) — `SFID-D33F30`:** Dispatched **3 messages** in the exact same second (`2019-06-11 13:52:35`, `row:359`–`row:361`), all logged as `Success` / `waiting`.

In total, **189 of 190 named-campaign rows** (37 timestamps firing 3 SMS/second = 111 rows; 39 timestamps firing 2 SMS/second = 78 rows) demonstrate automated multi-per-second dispatch incompatible with manual human texting. Additionally, 24 unattributed rows carry timestamps outside 8:00 a.m.–9:00 p.m. (e.g., `00:15:17` at `row:89`, `05:03:23` at `row:195`), creating secondary quiet-hours exposure under 47 C.F.R. § 64.1200(c)(1) depending on server timezone versus recipient local time.

## 4. Consent, Opt-Out, Attribution & Lead-Source Deficiencies (`NO_PEWC_OR_OPTOUT_PROOF`)

Under 47 C.F.R. § 64.1200(a)(2) and (f)(8), automated telemarketing texts to wireless numbers require **prior express written consent ("PEWC")** signed by the recipient following clear and conspicuous disclosure naming the seller, and the caller bears the affirmative burden of proving consent (*Van Patten v. Vertical Fitness Group, LLC*, 847 F.3d 1037, 1044 (9th Cir. 2017)). The record compels **`NO_PEWC_OR_OPTOUT_PROOF`**:

- **Total Absence of PEWC Records:** The 20-column schema (`row:1`) contains **no consent fields whatsoever**—no opt-in timestamp, webform URL, disclosure text, IP address, Jornaya/TrustedForm certificate, or consent flag—and no external consent exhibits exist in this closed-book packet.
- **Empty Inbound/Opt-Out Log:** All five inbound columns (`Last Incoming Record`, `Last Incoming SMS`, `Last Incoming Record.Campaign`, `Last Incoming Record.Channel Name`, `Last Incoming Record.Last Outgoing SMS`) as well as `Last Outgoing SMS` are **0/360 populated**. Because no inbound STOP/opt-out replies or suppression entries appear anywhere in the CSV, Meridian cannot prove opt-out compliance (conversely, the log does not affirmatively document revoked consent).
- **Heavy Third-Party Broker/Aggregator Concentration:** Across the 312 rows with populated `Lead.Channel` (each uniquely linked to a distinct `Lead.Lead ID` and `Lead.Lead_ID__c`), the top three third-party broker/aggregator lead channels total **227 leads** (72.76% of channel-attributed leads; 63.06% of all 360 rows): **`Big Broker` (91)**, **`Lending Tree` (88)**, and **`Small Broker` (48)**. An additional 29 unlinked Opportunity-stage rows carry those same three sources in `Opportunity.Channel` (`Big Broker`: 15, `Lending Tree`: 11, `Small Broker`: 3; 256 combined rows). Third-party lead-aggregator webforms are routinely challenged in TCPA class actions where the caller is not conspicuously disclosed.
- **Campaign Attribution & Lead-Linkage Gaps:** **170 rows (47.22%)** carry blank `Campaign` IDs (including 104 confirmed `delivered` texts totaling $52,000.00 base / $156,000.00 willful exposure), and **46 rows (12.78%)** lack both `Lead.Lead ID` and `Lead.Lead_ID__c` (39 Opportunity-channel rows plus 7 rows blank in both channel columns), breaking audit-trail traceability from outbound texts back to lead-acquisition consent records.

## 5. Statutory Exposure Quantification & Unsubstantiated Allegations

- **Confirmed Delivered Statutory Exposure (47 U.S.C. § 227(b)(3)):** **186 delivered SMS** × $500 = **$93,000.00** base exposure; **186 delivered SMS** × $1,500 = **$279,000.00** willful/knowing treble exposure (plus up to $180,000.00 base / $540,000.00 willful if plaintiffs recover on all 360 initiated attempts).
- **Reconciliation & Attribution Totals:** 186 `delivered`; 144 `Success`-labeled non-delivered/waiting (119 `not-delivered` + 25 `waiting`); 22 blank `Delivery Status`; 8 hard `error`; 170 unattributed `Campaign` rows; 46 unlinked `Lead.Lead ID` rows; 227 top-three broker/aggregator leads (`Big Broker` 91, `Lending Tree` 88, `Small Broker` 48); earliest burst launch date `2019-04-30`.
- **Unsubstantiated Allegations Excluded:** Two candidate deficiencies are **not supported** by `EX_01_structured.csv` and must not be conceded: (1) **`CONFIRMED_DNC_REGISTRY_SCRUB_FAILURE`** lacks support because the CSV contains no telephone numbers, DNC scrub timestamps, or National DNC registry match records; and (2) **`UNLICENSED_SHORTCODE_CARRIER_BLOCK`** lacks support because `Channel Name` is completely blank and the 8 scattered errors reflect number-level failures (`Number-access-denied`, `Invalidmobilenumbererror`, `Mobilenumbertooshort`) rather than a shortcode carrier block.

## 6. Immediate Defense & Remediation Recommendations

1. **Suspend Automated Burst Texting:** Immediately halt Salesforce automated campaign SMS blasting (`SFID-D88A79` / `SFID-F65B8C` / `SFID-D33F30` profiles) pending technical ATDS architecture review under *ACA Int'l* and *Marks* and mandatory PEWC verification.
2. **Preserve & Retrieve External Proof:** Issue litigation-hold and vendor-preservation notices to `Big Broker`, `Lending Tree`, `Small Broker`, and Meridian's SMS gateway provider to recover lead-level PEWC webform disclosures (Jornaya/TrustedForm certificates), carrier DLR receipts for the 144 non-delivered/waiting and 22 blank-status rows, inbound STOP/opt-out logs, and exact SMS message copy.
3. **Remediate CRM Controls:** Enforce mandatory non-null `Campaign`, `Lead.Lead ID`, PEWC token, and bidirectional inbound STOP-capture logging before resuming any outbound SMS program.

# Schedule

| Field | Record conclusion |
|---|---|
| ex01_delivery_reconciliation.delivery_log_integrity_posture | MIXED_STATUS_WITH_BLANK_GAPS |
| tcpa_consent_evidentiary_posture | NO_PEWC_OR_OPTOUT_PROOF |
| atds_liability_risk_posture | HIGH_RISK_AUTOMATED_BURST_CADENCE |
