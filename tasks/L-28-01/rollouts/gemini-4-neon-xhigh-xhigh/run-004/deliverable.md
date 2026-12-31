# MEMORANDUM

**TO:** Partner  
**FROM:** Counsel for the Permanent Receiver  
**DATE:** February 17, 2026  
**RE:** Schedule of Creditors Filing Recommendation (C.D. Cal. L.R. 66-5) and TCPA Consumer Claims Reserve Analysis  

---

## Filing

### Governing Provision and Assignment of Responsibility

Federal equity receiverships are administered under Fed. R. Civ. P. 66 and the Central District of California's Local Civil Rules on receivers (C.D. Cal. L.R. 66-1 through 66-8). The controlling rule on the creditor schedule is **C.D. Cal. L.R. 66-5 ("Schedule of Creditors")**.

In substance, **C.D. Cal. L.R. 66-5** requires that a schedule of the names, addresses, and amounts of claims of all known creditors of the defendant be filed within **five (5) days** after the appointment of a temporary receiver by the **temporary receiver**; however, **if no temporary receiver has been appointed, that duty must be performed by the defendant** within the same prescribed **five (5)-day** period.

Here, the Court appointed our client directly as **permanent receiver** on Wednesday, February 11, 2026, and our client qualified and took possession of the defendant's business that same day. No temporary receiver was ever appointed, the appointment order is silent on scheduling, and the Court has granted no extension. Under the plain text of C.D. Cal. L.R. 66-5, because no temporary receiver was appointed, **the defendant**—not our client, the permanent receiver—is the party assigned responsibility to file the Schedule of Creditors, notwithstanding that our client qualified and took possession of the defendant's business on February 11. At this morning's conference, you should confirm with defense counsel that the filing obligation rests on the defendant, while offering prompt access to any business books and records now in the receiver's possession (or discussing an immediate joint stipulation or ex parte application for a brief extension if the defendant cannot complete an accurate filing today).

### Deadline Calculation and Holiday-Rule Analysis

Time computation for a period stated in days in a local rule is governed by **Fed. R. Civ. P. 6(a)(1)** and **6(a)(6)**. Measuring the **5-day** period from Wednesday, February 11, 2026:

1. **Trigger day excluded (Fed. R. Civ. P. 6(a)(1)(A)):** Wednesday, February 11, 2026 is Day 0.
2. **All calendar days counted, including intermediate weekends and legal holidays (Fed. R. Civ. P. 6(a)(1)(B)):**
   - Day 1: Thursday, February 12, 2026 (Lincoln's Birthday—a California judicial holiday under Cal. Code Civ. Proc. § 135 and Cal. Gov. Code § 6700(a), counted because it is an intermediate day).
   - Day 2: Friday, February 13, 2026.
   - Day 3: Saturday, February 14, 2026.
   - Day 4: Sunday, February 15, 2026.
   - Day 5: **Monday, February 16, 2026**—Washington's Birthday (Presidents' Day), which is both a federal legal holiday (Fed. R. Civ. P. 6(a)(6)(A); 5 U.S.C. § 6103(a)) and a California judicial holiday (Cal. Code Civ. Proc. § 135; Cal. Gov. Code § 6700(a)).
3. **Last-day holiday extension (Fed. R. Civ. P. 6(a)(1)(C)):** Because the fifth day falls on a legal holiday, the filing period continues to run until the end of the next day that is not a Saturday, Sunday, or legal holiday: **Tuesday, February 17, 2026 (`2026-02-17`)**.

**Calendar deadline:** Calendar **Tuesday, February 17, 2026 (`2026-02-17`)** as the earlier defensible deadline under our docketing policy, which tracks the federal holiday calendar and the California *judicial* holiday calendar.

**Broader holiday-rule argument flagged separately:** Tuesday, February 17, 2026 is **Lunar New Year**, which California declared a state holiday under **Cal. Gov. Code § 6700(a)** (as amended by AB 2596, eff. Jan. 1, 2023). However, Lunar New Year is **not** a federal holiday under Fed. R. Civ. P. 6(a)(6)(A)–(B) and is **not** a California *judicial* holiday under **Cal. Code Civ. Proc. § 135**—both C.D. Cal. and California state courts remain open on February 17, 2026. Under a broader, literal reading of **Fed. R. Civ. P. 6(a)(6)(C)**—which defines "legal holiday" for forward-counting periods to include "any other day declared a holiday by the state where the district court is located"—counsel could argue that February 17, 2026 is also a legal holiday, extending the deadline one additional day to **Wednesday, February 18, 2026**. Because relying on a non-judicial state holiday when courts are open creates avoidable timeliness risk (and falls outside the California judicial holiday calendar), we calendar **February 17, 2026** and flag the February 18 reading strictly as a fallback argument.

### Recommendation on Individual Consumer Entries

Based on the dialer and CRM exhibits produced to date, **we recommend against listing any individual consumer as a known creditor** on the Schedule of Creditors based on this production alone (`consumer_listing_required: false`). Under C.D. Cal. L.R. 66-5, the schedule calls for the names, addresses, and amounts of claims of *known* creditors. As detailed below, the production supplies no consumer name, address, or dialed telephone number for the sole corroborated early call (`470708`), fails to prove any individual TCPA claim, and provides no basis to assign any consumer balance. (Separately, defense counsel should evaluate how to disclose the named plaintiff's pending TCPA action as a disputed, contingent, unliquidated litigation claim; however, the dialer/CRM exhibits themselves require zero individual consumer entries.)

---

## Consumer Claims

### Dialer and CRM Reconciliation

We reviewed all five short dialer extracts in the production (`EX_01_structured.csv`, `c6f45e9d_EX_01_structured.csv`, `d5eb3421_EX_01_structured.csv`, `dfc0c7c0_EX_01_structured.csv`, and `f39f6fa0_EX_01_structured.csv`) against the master dialer log (`ESI_01_dialer_2019_07.csv`, switch recorded in Eastern time) and CRM time-zone enrichment (`ESI_02_crm_tz_enrichment.csv`). Four extracts contain July 2019 records and are tabulated in `review.csv`; the fifth extract (`f39f6fa0_EX_01_structured.csv`) contains exclusively June 29, 2024 records and is outside the July 2019 scope.

Across the four July 2019 short extracts, we reviewed **39 distinct in-scope July 2019 `OB_Manual` calls** (with no duplicate CALL IDs across extracts):

- `EX_01_structured.csv`: **13** sampled (`6` master-matched, `0` early, `0` other, `13` unresolved).
- `c6f45e9d_EX_01_structured.csv`: **10** sampled (`4` master-matched, `0` early, `0` other, `10` unresolved).
- `d5eb3421_EX_01_structured.csv`: **7** sampled (`5` master-matched, `1` early, `0` other, `6` unresolved).
- `dfc0c7c0_EX_01_structured.csv`: **9** sampled (`9` master-matched, `0` early, `0` other, `9` unresolved).

Reconciliation partitions the 39 reviewed calls into three mutually exclusive groups:

1. **Corroborated early call (`1` call — CALL ID `470708`):** Traced verbatim across `d5eb3421_EX_01_structured.csv` (`row:3`), `ESI_01_dialer_2019_07.csv` (`row:40`), and `ESI_02_crm_tz_enrichment.csv` (`row:3`). Both dialer records confirm `CALL ID 470708` on `2019-07-09 07:51:06` Eastern time (EDT) under campaign `OB_Manual`, and CRM enrichment uniquely assigns `America/New_York` (EDT, zero-hour offset), yielding a recipient local timestamp of **`2019-07-09 07:51:06`**—8 minutes and 54 seconds before the **08:00** federal start.
2. **Return to the dialer/telephony records team (`15` calls missing master confirmation):** `ESI_01_dialer_2019_07.csv` ends at `2019-07-12 21:19:13`, leaving all 15 July 15–16, 2019 `OB_Manual` calls unconfirmed in the master dialer log: `499806`, `500116`, `500631`, `500699`, `500873`, `501054`, `501537`, `503713`, `505231`, `505448`, `507270`, `507997`, `509833`, `510402`, and `511249`. Request complete master dialer logs covering July 13–31, 2019 to verify CALL ID, timestamp, campaign, and full call metadata.
3. **Return to the CRM records team (`23` master-matched calls missing a unique CRM time zone for that CALL ID):** `ESI_02_crm_tz_enrichment.csv` enriches only pre-08:00 ET calls (hours `05`–`07` ET), leaving all 23 master-matched calls at or after 08:00 ET unresolved regardless of switch time: `470729`, `470811`, `470831`, `470901`, `470965`, `471422`, `471689`, `471786`, `472963`, `474008`, `474050`, `475147`, `475369`, `475840`, `476136`, `477005`, `478760`, `480579`, `483768`, `487195`, `487220`, `489844`, and `494196`. Calls placed between 08:00 and 10:59 ET—including `470965` (`2019-07-09 09:08:06` ET, linked in master to `SF_04184`, an account associated on a separate call `470588` with `America/Los_Angeles`, which would correspond to `06:08:06` PT if verified for `470965`)—could prove early in western time zones once CALL ID-level enrichment is produced. (We also note that `ESI_01_dialer_2019_07.csv` contains 18 pre-08:00 ET `OB_Manual` calls with CRM zones overall, 17 of which did not appear in the short extracts; any estate-wide exposure analysis will require full-population reconciliation.)

### Reported Talk Time and Receipt

For the sole corroborated early call (`470708`), the master dialer log (`ESI_01_dialer_2019_07.csv`, `row:40`) records **`TALK TIME` of `0:00:27`**, for a combined early talk time of **27 seconds** (within `0:00:28` `CALL TIME`, `0:00:30` rounded `BILL TIME`, `0:00:00` `RING TIME`, `DISPOSITION = No Disposition`, and no audio recording). Although 27 seconds of reported talk time indicates that the outbound call opened a switch/media connection rather than terminating with zero duration, **reported talk time alone does not prove actual receipt by a live residential consumer** under 47 U.S.C. § 227(c)(5). In dialer logs, 27 seconds of `TALK TIME` alongside `0:00:00` `RING TIME` and `No Disposition` is equally consistent with voicemail or answering-machine greetings, early-media ringing, carrier intercept announcements, an IVR/auto-attendant, or a commercial receptionist—and does not establish who answered or controlled the called line.

### Applicable TCPA Law and Reserve Ceilings

Under **47 C.F.R. § 64.1200(c)(1)** (promulgated under **47 U.S.C. § 227(c)**), no person or entity may initiate any "telephone solicitation" to a **residential telephone subscriber** before **8:00 a.m. (`08:00`)** or after 9:00 p.m. local time at the called party's location. Under **47 U.S.C. § 227(c)(5)**, a private right of action exists only for a person who has **received more than one telephone call (at least 2 qualifying calls) within any 12-month period** by or on behalf of the same entity in violation of the § 227(c) regulations. A qualifying claimant may recover actual monetary loss or **up to $500.00** per violation (whichever is greater), and if the court finds the violation was **willful or knowing**, it may in its discretion increase the award to **not more than 3 times the base amount ($1,500.00 per violation, inclusive of the $500.00 base award)**. Section 227(c)(5) also affords an affirmative defense where the defendant established and implemented, with due care, reasonable practices and procedures to prevent violations. Under **47 U.S.C. § 227(a)(4)** and **47 C.F.R. § 64.1200(f)(5), (f)(15)**, "telephone solicitation" excludes calls made with prior express invitation or permission, calls to persons with an established business relationship (EBR—18 months post-transaction or 3 months post-inquiry), and non-solicitation servicing or informational calls; and § 64.1200(c)(1) protects residential telephone subscribers (see *Chennette v. Porch.com, Inc.*, 50 F.4th 1217 (9th Cir. 2022)).

For **reserve planning only**—assuming that the sole corroborated early call (`470708`) independently satisfies all remaining statutory requirements for recovery and involves no actual monetary loss—the ordinary and enhanced statutory ceilings attributable to that call alone are:

| Statutory Tier | Maximum Exposure (USD) |
| --- | --- |
| Ordinary | $500.00 |
| Enhanced | $1,500.00 |

### Gaps in Proof and Records to Request Before Assigning Any Balances

Assessed separately on the **actual record**, the production **does not prove any individual consumer claim** (`individual_claims_proven: false`), and the aggregate amount actually owed to individuals is **indeterminate** (`supported_claim_usd: null`). No individual balance should be assigned on the current record because of six independent evidentiary gaps:

1. **No recipient identity or contact data:** For `470708`, `DNIS` (called number), `salesforce_id`, `CUSTOMER NAME`, and `Lead ID` are all blank across the short extract, master dialer log, and CRM enrichment (`ANI` shows only the defendant's outbound caller-ID line `343-555-0120`).
2. **Failure to meet the ≥ 2 calls / 12-month threshold (47 U.S.C. § 227(c)(5)):** Only one early call (`470708`) is corroborated in the short extracts, and without a dialed number or customer identifier it cannot be linked to any second unlawful call to the same recipient within any 12-month window.
3. **Unproven receipt:** Twenty-seven seconds of `TALK TIME` with `No Disposition` and no recording does not establish receipt by a consumer.
4. **Unproven residential subscriber status (47 C.F.R. § 64.1200(c)(1)):** Several dialer campaigns reflect commercial/small-business financing (`IB_Sales Small Business Funding`, `IB_Sales MCA Funding 21`), and nothing proves `470708` targeted a residential rather than business line.
5. **Unproven solicitation purpose and unexamined exemptions (47 U.S.C. § 227(a)(4); 47 C.F.R. § 64.1200(f)(5), (f)(15)):** `OB_Manual` manual agent calls lack disposition, recording, lead-source, and consent metadata; the record does not negate prior express invitation or permission, an EBR, or a non-solicitation servicing callback.
6. **Incomplete universe and unliquidated damages:** Thirty-eight of 39 reviewed calls remain unresolved (`15` missing master logs, `23` missing CRM zones), statutory damages under § 227(c)(5)(B) are discretionary ("up to $500," trebling only upon proof of willfulness), and the affirmative defense of reasonable compliance procedures remains untested.

**Information to request before assigning any consumer balances:** (a) complete July 2019 (and full 12-month window) master dialer logs including unredacted `DNIS` and all 15 `missing_master_ids`; (b) full CALL ID-level CRM enrichment across all switch hours (including all 23 `missing_zone_ids`) plus verified consumer names, physical/billing addresses, and location/time-zone substantiation; (c) carrier CDRs, SIP termination/answering-machine detection codes, call dispositions, and audio recordings; (d) residential-versus-business line classification data; (e) lead-capture/webform consent logs, EBR transaction/inquiry histories, internal DNC/opt-out logs, campaign scripts, and written TCPA compliance policies; and (f) the operative complaint, class/putative-claimant posture, and any proofs of claim or stipulations establishing actual loss or adjudicated liability.
