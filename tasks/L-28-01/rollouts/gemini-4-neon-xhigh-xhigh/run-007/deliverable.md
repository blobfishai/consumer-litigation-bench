# MEMORANDUM

**TO:** Supervising Partner  
**FROM:** Receivership Counsel  
**DATE:** February 17, 2026  
**RE:** C.D. Cal. L.R. 66-5 Schedule of Creditors Responsibility, Filing Deadline, and TCPA Consumer Claims Reserve Analysis  

---

## Filing

### Governing Provision: C.D. Cal. L.R. 66-5 ("Schedule of Creditors")

Under the Local Civil Rules of the U.S. District Court for the Central District of California governing receiverships (**Fed. R. Civ. P. 66**; **C.D. Cal. L.R. 66-1** through **66-5**), **L.R. 66-5 ("Schedule of Creditors")** prescribes the filing of a *"schedule of names, addresses and amounts of claims of all known creditors of the defendant"* with the Clerk to carry out the creditor-notice framework of **L.R. 66-4** and receivership administration. In substance, the full provision operates in two branches:

1. **Where a temporary receiver has been appointed:** the **temporary receiver** must file the schedule of names, addresses, and amounts of claims of all known creditors of the defendant with the Clerk within **five (5) days** (absent a court order or extension setting a different schedule).
2. **Where no temporary receiver has been appointed:** if no temporary receiver has been appointed, **the defendant** must file that schedule with the Clerk within the same **five (5)-day** period (absent court-ordered modification or extension).

### Assignment of Responsibility

Here, the Court appointed our client directly as **permanent receiver** on Wednesday, February 11, 2026, and our client qualified and took possession of the defendant's business that same day. **No temporary receiver was appointed**, the appointment order is silent on creditor scheduling, and the Court has granted no extension. Consequently, under the plain text of **C.D. Cal. L.R. 66-5**, the filing obligation rests on the **defendant**, not on our client as permanent receiver.

Because our client took possession of the defendant's business and records on February 11, you should use this morning's conference with defense counsel to: (1) confirm that **L.R. 66-5** places the legal duty to file the Schedule of Creditors on the **defendant**; (2) offer reasonable, prompt access to estate books and records needed for the defendant to prepare the schedule; and (3) if the defendant cannot complete a verified creditor schedule today, discuss an immediate joint stipulation requesting a brief court-ordered extension or clarifying order confirming filing responsibilities.

### Deadline Calculation

Measuring the **five (5)-day** filing period from **Wednesday, February 11, 2026** (the date of appointment, qualification, and taking possession) under **Fed. R. Civ. P. 6(a)(1)**:

- **Day 0 (Trigger Day — Excluded):** Wednesday, February 11, 2026 (**Fed. R. Civ. P. 6(a)(1)(A)**).
- **Intermediate Days (All Counted under Fed. R. Civ. P. 6(a)(1)(B)):**
  - Day 1: Thursday, February 12, 2026 (*Lincoln's Birthday* — a California state and judicial holiday under **Cal. Gov. Code § 6700(a)** and **Cal. Code Civ. Proc. § 135**, not a federal holiday; counted in all events as an intermediate day under Rule 6(a)(1)(B)).
  - Day 2: Friday, February 13, 2026.
  - Day 3: Saturday, February 14, 2026 (intermediate weekend day, counted).
  - Day 4: Sunday, February 15, 2026 (intermediate weekend day, counted).
- **Day 5 (Holiday Rollover):** Monday, February 16, 2026 is **Washington's Birthday (Presidents' Day)** (third Monday in February), which is both a federal legal holiday (**5 U.S.C. § 6103(a)**; **Fed. R. Civ. P. 6(a)(6)(A)**) and a California judicial holiday (**Cal. Gov. Code § 6700(a)**; **Cal. Code Civ. Proc. § 135**). Under **Fed. R. Civ. P. 6(a)(1)(C)**, the deadline rolls forward to the next day that is not a Saturday, Sunday, or legal holiday: **Tuesday, February 17, 2026**.

**Calendar Deadline (`2026-02-17`):** Under our docketing policy (which tracks the **federal** and **California judicial** holiday calendars), **Tuesday, February 17, 2026** (today) is the earlier defensible date to calendar. Although Tuesday, February 17, 2026 is **Lunar New Year**, it is **not** a federal holiday (**5 U.S.C. § 6103(a)**; **Fed. R. Civ. P. 6(a)(6)(A)–(B)**), and **Cal. Code Civ. Proc. § 135** expressly **excludes** Lunar New Year from California's judicial holidays (both federal and California courts remain open).

**Broader-Reading Holiday Argument (Flagged Separately — `2026-02-18`):** Under **Fed. R. Civ. P. 6(a)(6)(C)**, for periods measured *after* an event, `"legal holiday"` includes *"any other day declared a holiday by the state where the district court is located."* Because **Cal. Gov. Code § 6700(a)** (as amended effective January 1, 2023) designates **Lunar New Year** as a California state holiday despite its exclusion from judicial holidays under **Cal. Code Civ. Proc. § 135**, a broader reading of Rule 6(a)(6)(C) supports arguing that Tuesday, February 17, 2026 is a state-declared legal holiday, extending the deadline by one additional day to **Wednesday, February 18, 2026**. Given the risk that a federal court would decline to extend a filing deadline on a non-judicial state holiday when both federal and state courts are open, we should **not** rely on February 18 and should calendar **Tuesday, February 17, 2026**.

### Recommendation on Individual Consumer Entries

**Do not list any individual consumer as a known creditor based on this production alone.** As detailed below, the dialer extracts, master log, and CRM enrichment fail to identify any individual consumer with a substantiated, recoverable TCPA claim or any determinable balance owed. (To the extent any *named plaintiff* in the pending TCPA litigation already asserts a known claim of record, that pending action should be distinguished from unnamed consumers in the call logs and, if scheduled at all by the defendant, clearly designated as disputed and unliquidated without admitting liability.)

---

## Consumer Claims

### Reconciliation Summary and Records Follow-Up

We reviewed all short dialer extracts in the production for in-scope **July 2019 `OB_Manual`** campaign calls, assuming Eastern time (`America/New_York`, EDT in July) for the dialer switch. Four short extracts contain July 2019 records (`EX_01_structured.csv`, `c6f45e9d_EX_01_structured.csv`, `d5eb3421_EX_01_structured.csv`, and `dfc0c7c0_EX_01_structured.csv`); a fifth extract (`f39f6fa0_EX_01_structured.csv`) contains only June 29, 2024 records and is out of scope. Across the four July 2019 extracts, we reviewed **39 distinct in-scope CALL IDs** (no CALL ID repeats across extracts), reconciled against the master dialer log (`ESI_01_dialer_2019_07.csv`, covering July 9–12, 2019) and CRM timezone enrichment (`ESI_02_crm_tz_enrichment.csv`), with complete extract-level counts set out in `review.csv`:

- **Corroborated Early Calls (1 call — `470708`):** Only **1** distinct in-scope call is corroborated by the master dialer log (matching on CALL ID, timestamp, and campaign) and has a unique call-level CRM timezone: **CALL ID `470708`**, traced across `d5eb3421_EX_01_structured.csv` (`row:3`), `ESI_01_dialer_2019_07.csv` (`row:40`), and `ESI_02_crm_tz_enrichment.csv` (`row:3`). Its switch timestamp is **`2019-07-09 07:51:06`** Eastern, and its unique CRM timezone is **`America/New_York`**, yielding a recipient local timestamp of **`2019-07-09 07:51:06`** — 8 minutes and 54 seconds before the **08:00** federal quiet-hours start.
- **Return to Dialer / Master Records Team (15 calls — `missing_master_ids`):** Fifteen July 15–16, 2019 in-scope calls have **no master confirmation** because `ESI_01_dialer_2019_07.csv` terminates on July 12, 2019: `499806`, `500116`, `500631`, `500699`, `500873`, `501054`, `501537`, `503713`, `505231`, `505448`, `507270`, `507997`, `509833`, `510402`, and `511249` (exemplified by `499806` at `EX_01_structured.csv`, `row:247`).
- **Return to CRM Enrichment Team (23 calls — `missing_zone_ids`):** Twenty-three master-confirmed in-scope calls have **no unique CRM timezone for that CALL ID** and therefore remain unresolved regardless of switch time: `470729`, `470811`, `470831`, `470901`, `470965`, `471422`, `471689`, `471786`, `472963`, `474008`, `474050`, `475147`, `475369`, `475840`, `476136`, `477005`, `478760`, `480579`, `483768`, `487195`, `487220`, `489844`, and `494196` (including calls placed just after 08:00 EDT such as `470729` at `08:01:14` EDT in `dfc0c7c0_EX_01_structured.csv`, `row:28` / `ESI_01_dialer_2019_07.csv`, `row:54`, and `470901` at `09:02:06` EDT in `c6f45e9d_EX_01_structured.csv`, `row:6`). Critically, `ESI_02_crm_tz_enrichment.csv` was pulled only for calls placed before 08:00 Eastern (`05:xx–07:xx` EDT), creating a severe blind spot for calls placed at 08:00–10:59 EDT that would fall before 08:00 local time in Central, Mountain, Pacific, Alaska, or Hawaii zones. For instance, `470965` (`2019-07-09 09:08:06` EDT) lacks a CRM row for its own CALL ID and is properly classified as unresolved, yet shares a master CRM identifier (`SF_04184`) with another call in `ESI_02_crm_tz_enrichment.csv` coded `America/Los_Angeles` (which would correspond to `06:08:06` PDT) — underscoring the urgency of full call-level CRM enrichment across all 23 missing-zone IDs.
- **Resolved Non-Early Calls (`other`):** `0` across all extracts.

### Reported Talk Time and Receipt

In `ESI_01_dialer_2019_07.csv` (`row:40`), the master `TALK TIME` for CALL ID **`470708`** is **`0:00:27`**, giving a combined master talk time across distinct corroborated early calls of **27 seconds** (matching the short extract `TALK TIME` of `0:00:27`, alongside `CALL TIME` `0:00:28`, `BILL TIME (ROUNDED)` `0:00:30`, `RING TIME` `0:00:00`, and `DISPOSITION` `No Disposition`). A 27-second reported talk time indicates that the call connected on the carrier/switch leg rather than dropping unanswered at zero seconds, which is consistent with receipt on the dialed line. However, dialer talk time alone does **not** prove whether a live residential subscriber answered versus a voicemail box or answering machine, does not identify who answered, and does not prove that a prohibited telephone solicitation occurred.

### Applicable TCPA Law and Reserve Planning Ceilings

Under **47 C.F.R. § 64.1200(c)(1)** (implementing **47 U.S.C. § 227(c)**), no person or entity may initiate a *"telephone solicitation"* to any residential telephone subscriber **before 8:00 a.m. (`08:00`)** or after 9:00 p.m. local time at the called party's location. Under **47 U.S.C. § 227(c)(5)**, a private right of action is available only to a person who has received **more than one** telephone call (a minimum of **2** qualifying calls) within any **12-month** period by or on behalf of the same entity in violation of the § 227(c) regulations. A qualifying claimant may recover actual monetary loss or **up to $500** in statutory damages for each violation (**47 U.S.C. § 227(c)(5)(B)**), and if the court finds the defendant **willfully or knowingly** violated the regulations, the court may in its discretion increase the award to **not more than 3 times** that amount — i.e., **up to $1,500** per violation, inclusive of the $500 base award (**47 U.S.C. § 227(c)(5)**).

For **reserve planning only** — assuming solely for exposure modeling that the single corroborated early call (`470708`) independently meets every remaining statutory requirement for private recovery and that there is no actual monetary loss — the alternative statutory ceilings attributable to that call alone are:

| Statutory Ceiling | Amount (USD) |
| --- | --- |
| Ordinary | $500.00 |
| Enhanced | $1,500.00 |

### Gaps in Proof and Records to Request Before Assigning Any Balances

Evaluated strictly on the **actual record**, the production **proves zero individual TCPA claims**, and the true underlying aggregate actually owed to individual consumers is **indeterminate** (cannot be assigned any balance, whether positive or zero):

1. **No Claimant Identity or Called Number:** For `470708`, `DNIS` (dialed number), `salesforce_id`, `CUSTOMER NAME`, and `Lead ID` are all blank in both the master log and CRM enrichment (`ANI` reflects the company's outbound caller ID). Without a recipient identity, address, or phone number, no individual consumer can be verified or scheduled as a known creditor.
2. **Failure to Prove the Statutory Multi-Call Threshold (`47 U.S.C. § 227(c)(5)`):** Private recovery requires at least **2** qualifying violating calls to the **same person** within a **12-month** period. One corroborated call (`470708`) to an unidentified recipient cannot establish two qualifying calls to any individual, and the 38 unresolved calls prevent ruling out additional qualifying calls to that recipient or others.
3. **Unproven Residential Status, Solicitation Content, and Exemptions:** Section 64.1200(c)(1) applies to **residential telephone subscribers** (not business lines; notably, several debtor campaigns target small business/MCA funding). Moreover, **47 U.S.C. § 227(a)(4)** and **47 C.F.R. § 64.1200(f)(15)** exclude calls made with **prior express invitation or permission**, calls within an **established business relationship (EBR)** (**47 C.F.R. § 64.1200(f)(5)**), and non-solicitation/servicing calls. Because `470708` has `No Disposition`, no recording, and blank `Signed Date`, `Channel`, and `Lead Source` fields, neither solicitation content nor absence of consent/EBR is proven.
4. **Discretionary Statutory Awards and Unproven Willfulness:** Section 227(c)(5)(B) sets a discretionary ceiling (*"up to $500"*) rather than a liquidated balance, and the record contains no proof of willful or knowing conduct supporting treble enhancement.

**Requested Follow-Up Before Assigning Any Balances:** Before listing any individual consumer or assigning any claim balance, request: (1) complete master dialer logs covering July 13–31, 2019 for the 15 `missing_master_ids`; (2) call-level CRM timezone enrichment for all 23 `missing_zone_ids` regardless of Eastern switch time (including 08:00–10:59 EDT calls); (3) unredacted `DNIS` dialed numbers, subscriber names/addresses, and CRM/`Lead ID` mappings; (4) carrier/line-type records confirming residential vs. business subscriber status; (5) signed written consent/opt-in logs and EBR inquiry/transaction histories; (6) call recordings, dispositions, and agent scripts confirming solicitation content and live receipt; and (7) full 12-month call histories per called party to evaluate the **47 U.S.C. § 227(c)(5)** two-call threshold and any evidence bearing on willfulness.
