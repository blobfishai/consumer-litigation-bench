# Memorandum

**TO:** Partner  
**FROM:** Receivership & Litigation Counsel  
**DATE:** February 17, 2026  
**RE:** C.D. Cal. L.R. 66-5 Schedule of Creditors Filing Recommendation and TCPA Consumer Claims Reserve Analysis

## Filing

### Governing Local Rule and Assignment of Responsibility

The Central District of California's Local Civil Rules on receivers govern this issue directly under **C.D. Cal. L.R. 66-5 ("Schedule of Creditors")**. To carry out the creditor-notice provisions of **C.D. Cal. L.R. 66-4**, L.R. 66-5 provides in substance that **the defendant** must, within **five (5) days** after the appointment of a temporary receiver, file a schedule of the names, addresses, and amounts of claims of all known creditors of the defendant. Crucially, the rule expressly addresses the scenario where no temporary receiver is appointed: **if no temporary receiver has been appointed, the defendant must file that schedule within five (5) days after the appointment of a permanent receiver**.

Accordingly, the procedural role assigned responsibility for filing the Schedule of Creditors in this case is the **defendant**, not our client as permanent receiver. Although our client qualified and took possession of the defendant's business on February 11, 2026, and the appointment order is silent on scheduling with no extension granted, L.R. 66-5's default allocation remains unchanged and places the 5-day filing obligation on the defendant. (By contrast, the permanent receiver's independent reporting obligation—which includes a list of known creditors, their addresses, and claim amounts—arises separately under **C.D. Cal. L.R. 66-6.1** on a semi-annual reporting schedule.) At this morning's conference, you should confirm to defense counsel that the defendant must file the L.R. 66-5 schedule, while offering reasonable, prompt access to the defendant's books and records now in our client's possession—or, if defense counsel cannot assemble the schedule today, discussing a joint stipulation for a brief court-approved extension.

### Deadline Calculation and Holiday Analysis

Because the court appointed the permanent receiver (who qualified and took possession) on **Wednesday, February 11, 2026**, the prescribed **5-day** period under **C.D. Cal. L.R. 66-5** is computed under **Fed. R. Civ. P. 6(a)**:

- **Trigger day excluded (Rule 6(a)(1)(A)):** Wednesday, February 11, 2026 is excluded.
- **Intermediate days counted (Rule 6(a)(1)(B)):** All calendar days, including intermediate Saturdays, Sundays, and legal holidays, are counted:
  - Day 1: Thursday, February 12, 2026 (Lincoln's Birthday—a California statutory and judicial holiday under **Cal. Gov't Code § 6700(a)** and **Cal. Code Civ. Proc. § 135**, but counted as an intermediate day).
  - Day 2: Friday, February 13, 2026.
  - Day 3: Saturday, February 14, 2026.
  - Day 4: Sunday, February 15, 2026.
  - Day 5: Monday, February 16, 2026—**Washington's Birthday (Presidents' Day)**, which is both a federal legal holiday under **5 U.S.C. § 6103(a)** and **Fed. R. Civ. P. 6(a)(6)(A)** and a California judicial holiday under **Cal. Code Civ. Proc. § 135** and **Cal. Gov't Code § 6700(a)**.
- **Last-day rollover (Rule 6(a)(1)(C)):** Because Day 5 falls on a legal holiday, the filing period extends to the next day that is not a Saturday, Sunday, or legal holiday: **Tuesday, February 17, 2026 (`2026-02-17`)**.

**Calendar deadline:** Calendar **Tuesday, February 17, 2026** as the filing due date under our firm's docketing policy (which applies the federal and California judicial holiday calendars).

**Broader holiday argument flagged separately:** Tuesday, February 17, 2026 is **Lunar New Year**, which California designates as a state holiday under **Cal. Gov't Code § 6700(a)** (as amended by AB 2596), even though California excluded it from the judicial holidays in **Cal. Code Civ. Proc. § 135** and it is not a federal holiday under **5 U.S.C. § 6103(a)** (both California state courts and C.D. Cal. are open today). Because **Fed. R. Civ. P. 6(a)(6)(C)** defines "legal holiday" for forward-counted periods to include *"any other day declared a holiday by the state where the district court is located,"* defense counsel could argue under a broader, literal reading of Rule 6(a)(6)(C) that February 17 is a legal holiday, rolling the deadline to **Wednesday, February 18, 2026**. Because that reading is aggressive and courts are open, we should rely on the earlier defensible date of **February 17, 2026** for docketing purposes.

### Recommendation on Individual Consumer Entries

Based on the produced dialer and CRM exhibits alone, **no individual consumer should be listed as a known creditor** on the L.R. 66-5 schedule. The production neither identifies any individual consumer's name, mailing address, or called telephone number nor establishes an actionable individual TCPA claim or liquidated debt. Unsubstantiated, unliquidated, and disputed potential statutory claims of unidentified consumers do not warrant individual creditor balances on the schedule based on these exhibits alone (any named litigation plaintiff or verified creditor known from separate pleadings or accounting records outside this production should be evaluated independently).

## Consumer Claims

### Reconciliation Summary and Cited Call Trace

We reviewed all five short dialer extracts for July 2019 `OB_Manual` campaign calls. One extract, `f39f6fa0_EX_01_structured.csv`, contains only June 29, 2024 records and is excluded from the July 2019 review schedule. Across the remaining four extracts containing July 2019 records (`EX_01_structured.csv`, `c6f45e9d_EX_01_structured.csv`, `d5eb3421_EX_01_structured.csv`, and `dfc0c7c0_EX_01_structured.csv`), we reviewed **39 distinct in-scope CALL IDs** (13, 10, 7, and 9 respectively, with no cross-extract duplicates) and reconciled them against the master dialer log (`ESI_01_dialer_2019_07.csv`, covering July 9–12, 2019) and CRM time-zone enrichment (`ESI_02_crm_tz_enrichment.csv`, matching strictly by `CALL ID`):

- **Corroborated early call (1 call — `470708`):** Only **CALL ID `470708`** is confirmed across all three datasets:
  - Short extract: `d5eb3421_EX_01_structured.csv` (`row:3`) — `470708 | 2019-07-09 07:51:06 | OB_Manual`.
  - Master dialer log: `ESI_01_dialer_2019_07.csv` (`row:40`) — `470708 | 2019-07-09 07:51:06 | OB_Manual`, matching on ID, timestamp, and campaign.
  - CRM enrichment: `ESI_02_crm_tz_enrichment.csv` (`row:3`) — `470708 |  | America/New_York`.
  - Because the switch recorded Eastern time and the recipient's unique CRM zone for `470708` is `America/New_York`, the recipient local timestamp is **`2019-07-09 07:51:06`**, which is before the `08:00` federal morning start.
  - **Combined master TALK TIME for distinct corroborated early calls:** `0:00:27`, or **27 seconds** (out of `0:00:28` call time and `0:00:30` rounded bill time).
- **Resolved non-early calls (`other`):** **0 calls**.
- **Unresolved calls to return to records teams (38 calls total):**
  - **Dialer/telephony team — 15 calls missing master confirmation (`missing_master_ids`):** All 15 occurred on July 15–16, 2019, outside the July 9–12, 2019 span of `ESI_01_dialer_2019_07.csv`: `499806`, `500116`, `500631`, `500699`, `500873`, `501054`, `501537`, `503713`, `505231`, `505448`, `507270`, `507997`, `509833`, `510402`, and `511249`.
  - **CRM team — 23 calls master-matched but missing a unique CRM zone for that CALL ID (`missing_zone_ids`):** `470729`, `470811`, `470831`, `470901`, `470965`, `471422`, `471689`, `471786`, `472963`, `474008`, `474050`, `475147`, `475369`, `475840`, `476136`, `477005`, `478760`, `480579`, `483768`, `487195`, `487220`, `489844`, and `494196`. Because `ESI_02_crm_tz_enrichment.csv` covers only pre-08:00 ET switch timestamps, all 23 remain unresolved regardless of switch time. Notably, nine of these calls occurred between 08:01 and 10:07 ET and could have landed before 08:00 local time in western U.S. time zones (for example, `470965` at 09:08:06 ET carries `SF_04184`, a Salesforce ID associated with `America/Los_Angeles` on separate call `470588` in another campaign, reinforcing why call-level CRM enrichment is mandatory). We also note for broader reserve scoping that the master log itself holds 467 July 9–12 `OB_Manual` calls (including 18 pre-08:00 ET calls with CRM zones) beyond these short extracts.

### What Reported Talk Time Tells Us About Receipt

Under **47 U.S.C. § 227(c)(5)**, a private claimant must have **"received"** the violating calls. The master log's reported **27 seconds** of `TALK TIME` (`0:00:27`) on CALL ID `470708` shows that the call connected and maintained an open audio path—distinguishing it from unanswered or failed attempts with `0:00:00` talk time (such as unresolved master-matched calls `478760` and `480579`). However, 27 seconds of talk time alone does **not** prove live receipt by a residential telephone subscriber: `470708` carries `DISPOSITION = No Disposition`, `RING TIME = 0:00:00`, and no audio recording (`RECORDINGS` blank). A 27-second audio duration is equally consistent with reaching a voicemail/answering machine greeting, automated intercept, business receptionist, or wrong party, and reveals nothing about whether the call conveyed a telephone solicitation.

### Applicable TCPA Law and Reserve Ceilings

Under **47 C.F.R. § 64.1200(c)(1)** (promulgated under **47 U.S.C. § 227(c)**), no person or entity may initiate a telephone solicitation to a residential telephone subscriber before **8:00 a.m. (`08:00`)** or after **9:00 p.m.** local time at the called party's location. Under **47 U.S.C. § 227(c)(5)**, a private right of action belongs to a person who has **received more than one telephone call (at least 2 calls) within any 12-month period** by or on behalf of the same entity in violation of those regulations (subject to the four-year federal statute of limitations in **28 U.S.C. § 1658(a)**). Where there is no actual monetary loss, statutory damages are up to **$500** per violation (**47 U.S.C. § 227(c)(5)(B)**), and if the court finds the violation was **willful or knowing**, the court may increase the award to not more than **3 times** that amount—up to **$1,500** per violation inclusive of the base award (**47 U.S.C. § 227(c)(5)**).

**Reserve planning scenario:** Solely for reserve planning—assuming each corroborated early call in the reviewed extracts (`470708`, 1 call) independently satisfies all remaining elements of a § 227(c)(5) claim and entails no actual monetary loss—the statutory exposure ceilings attributable to that call alone are:

| Exposure Tier | Maximum Statutory Ceiling (USD) |
| --- | --- |
| Ordinary | $500.00 |
| Enhanced | $1,500.00 |

### Gaps in Proof and Records to Request Before Assigning Balances

Assessed on the **actual record**, the production does **not** prove any individual consumer's TCPA claim, and the aggregate amount actually owed to individuals is **indeterminate** from these exhibits:

1. **Statutory frequency threshold unmet:** Only **1** corroborated early call (`470708`) appears in the extracts, whereas **47 U.S.C. § 227(c)(5)** requires at least **2** violating calls to the same person within a **12-month** period.
2. **No claimant identity or contact data:** For `470708`, `salesforce_id`, `CUSTOMER NAME`, `DNIS`, `Lead ID`, `Signed Date`, and `RECORDINGS` are all blank (and `DNIS`, `RECORDINGS`, `Lead ID`, and `Signed Date` are blank across all 467 July 2019 `OB_Manual` master rows, while extract ANIs are synthetic `(555) 010-xxxx` placeholders). We cannot identify who was called, list a creditor name/address, or link multiple calls to one subscriber.
3. **Unresolved population:** 38 of the 39 reviewed calls lack master confirmation (15) or call-level CRM time zones (23), and the extracts are only a subset of the full dialer population.
4. **Unproven substantive TCPA elements and defenses:** The record lacks proof of residential-subscriber status (**47 C.F.R. § 64.1200(c)(1)**), actual physical location at the time of the call, live receipt, solicitation purpose (**47 U.S.C. § 227(a)(4)**; **47 C.F.R. § 64.1200(f)(15)**), absence of prior express invitation/permission or an established business relationship (**47 C.F.R. § 64.1200(f)(5)**), rebuttal of the reasonable-procedures safe harbor (**47 U.S.C. § 227(c)(5)**), willfulness/knowledge for treble enhancement, and actual monetary loss.

**Before assigning any consumer balances, request:** (1) from the **dialer/telephony team**, complete master dialer logs for July 15–16, 2019 (covering all 15 `missing_master_ids`) and the entire relevant 12-month period, unredacted called-party numbers (`DNIS`), carrier call-detail/termination records, dispositions, and call recordings/scripts; (2) from the **CRM team**, call-level time-zone and subscriber enrichment for all 23 `missing_zone_ids` and `470708`, complete customer contact and residential/business line records, 12-month subscriber call histories, written consent/lead-intake records (`Signed Date`, `Lead Source`), EBR transaction/inquiry histories, and calling-hours compliance/DNC policies; and (3) from **defense counsel**, the operative complaint, any class/claimant rosters or demand letters, and any documentation of actual monetary loss.
