# Memorandum

**To:** Litigation Partner  
**From:** Discovery Associate  
**Date:** February 20, 2026  
**Re:** Motion to Compel Further Responses (`histories` and `approvals`) — Good Cause, Control Evidence, and Filing Readiness  

## Good cause

Under California Code of Civil Procedure section 2031.310(b)(1), a motion to compel further responses to a demand for inspection must set forth specific facts showing good cause justifying the discovery sought. Because the core merits dispute turns on how much operational control management exercised over individual sales files, the existing record supplies concrete, fact-specific good cause for both document demands—file-level redistribution histories for the REM reporting week (`histories`) and supervisory approvals during the May 11, 2024 sales shift (`approvals`).

First, `EX_10_document.docx` (SFA Pipeline Process) establishes a formal, time-bounded supervision and file-reassignment regime. Under the **PA to Offer Sent** protocol, SFAs have a daily goal of 5–6 pitches (`paragraph:4`) and face two mandatory intervals governing client follow-up and reassignment (`paragraph:5`–`paragraph:6`):

| Policy Event | Hours |
| --- | --- |
| Follow-up | 48 |
| Noncontact | 72 |

Specifically, once a file is pitched, the client must either sign or the SFA must walk the client through the FEA and schedule a hard follow-up within 48 hours (`paragraph:5`), and redistribution comes into play if the SFA fails to reach the client within 72 hours or fails to leave sufficient notes with a hard follow-up (`paragraph:6`). Additional rules in `EX_10_document.docx` underscore active managerial policing and expose an internal timing discrepancy that only file-level discovery can resolve: under **Redistribution Daily Strategy**, active files under Agreement `Party-E083` or Pending Signature exceeding 48 business hours (2 business days) without a sufficient note and hard follow-up schedule are subject to removal and redistribution (`paragraph:16`); REM must audit the Agreement `Party-E083`, Pending Signature, and No LPOA buckets three times daily at 9:00 a.m., 12:00 p.m., and 4:00 p.m. and issue reminders and redistribution eligibility times (`paragraph:17`); unresponsive clients under **Signed to LPOA** are transferred via OTT after 24 hours (`paragraph:11`); and send-back files not called within 6 business hours may be redistributed by REM (`paragraph:19`).

Second, `32019dbf_EX_02_workbook.xlsx` (`Sheet3`, REM Performance Report) confirms that redistributions occurred during the five-day reporting week of January 9–13, 2023, while demonstrating why the summary workbook cannot substitute for file-level histories. Reconciling the raw daily entries (`Sheet3!B15:H17`, extracted in `activity.csv`):

- **2023-01-09:** 2 redistribution attempts, 2 pitched, 2 signed.
- **2023-01-10:** 1 redistribution attempt, 1 pitched, 0 signed (a recorded zero, not a missing observation).
- **2023-01-11, 2023-01-12, and 2023-01-13:** All three redistribution metrics—and all other raw daily input rows on the sheet—are completely blank.

Reconciling the partial week (January 9–10 only) yields **3** redistribution attempts, **3** redistributions pitched, and **2** redistributions signed (alongside 68 PAs, 26 signed contracts, 6 OTT attempts / 3 OTT pitched / 0 OTT signed, and 9 SM attempts / 8 SM pitched / 5 SM sold). Crucially, the workbook's built-in summary formulas are systematically corrupted by a two-row downward offset: `I15` (Redistro Attempts Total) uses `=SUM(D17:H17)` (summing Redistro Signed = 2 rather than Attempts = 3); `I16` uses `=SUM(D18:H18)` (pointing to Redisto Revenue); `I17` uses `=SUM(D19:H19)` (pointing to Redisto Opportunity); `D18:H18` multiplies `D19:H19` by 3,500 instead of row 17; and other summary rows contain the same two-row shift (`I3`, `I7`) or circular references (`F13:H13`, `D30:H30`). Even if corrected, this aggregate report omits file identifiers, timestamps, transferor/transferee SFAs, REM/manager actors, and trigger grounds, and leaves three of five reporting days blank so we cannot distinguish unlogged activity from zero activity. Those concrete evidentiary gaps establish good cause under section 2031.310(b)(1) for `histories`.

Good cause likewise supports `approvals`. As detailed below, `EX_05_workbook.xlsx` ties the scheduled floor manager's shift target directly to the five SFAs' combined commitment on May 11, 2024, establishing structured supervisory oversight, yet provides zero record of actual deals closed or management approvals exercised. Compelling supervisory approval records for that shift is directly material to test whether scheduled oversight translated into file-level control.

## Control evidence

Reviewing `EX_05_workbook.xlsx` (`sheet:11May2024`) alongside the three contextual exhibits (`EX_07_document.docx`, `EX_02_workbook.xlsx`, and `EX_12_workbook.xlsx`) shows strict limits on what management conduct can presently be attributed to anyone on the May 11, 2024 shift.

On `sheet:11May2024`, only one manager is listed with scheduled shift hours: **`Party-19D1`**, scheduled from **7:45am to 4:15pm** (`11May2024!L1:N3`). That shift brackets the five scheduled SFAs—`Party-5AD2` (commitment 2), `Party-86B8` (1), `Party-93F2` (1), `Party-5EDA` (1), and `Party-BF71` (2), all scheduled 8:00 a.m. to 4:00 p.m. (`11May2024!G3:J7`)—while beginning 45 minutes after the fifteen Funding Advisors scheduled 7:00 a.m. to 4:00 p.m. (`A3:E17`, reconciling to 29 PA commits and 15 signed commits, despite circular total formulas `=SUM(D3:D19)` and `=SUM(E3:E19)` in `D18:E18`). Reconciling the SFA section gives an exact aggregate SFA commitment of **7 units** (`2 + 1 + 1 + 1 + 2 = 7`, matching `J16 = SUM(J3:J15)`). `Party-19D1`'s commitment cell (`O3`) is populated by the formula `=J16` (7 units), mirrored in `O16` (`=SUM(O3:O15)`). Importantly, `Party-E422` in `L16` (as well as `G16`, `A18`, and the bottom summary row of every Saturday sheet from `11May2024` through `29June2024`) has no scheduled start or end times and sits next to `=SUM(...)` formulas; it is a redacted total/summary label, not a second manager.

**Evidentiary limits on attributable management conduct:** On the present record, **no actual supervisory approval, deal sign-off, file intervention, or confirmed attendance** can be attributed to `Party-19D1` or any other supervisor on May 11, 2024. The `11May2024` tab tracks only pre-shift staffing and unit commitments; unlike later Saturday tabs beginning `25May2024`, it does not even include `Actual` columns for FAs or SFAs, and none of the tabs log transaction approvals or managerial actions. Accordingly, the true number of transactions management actually approved on May 11, 2024 is **indeterminate (`null`)** from the record.

The remaining three exhibits supply only background context and do not cure that evidentiary gap:

- `EX_07_document.docx` (`Entity-03A3 2017 Sales Contract`) is a 2017 sales-rep monthly promotion and contest plan (Campaigns, Power Week, Consistency Awards, Club 10/12/15, and a management-selected luxury watch prize). Critically, `paragraph:3`–`paragraph:4` define `"Approved Signed Contracts"` as contracts *"confirmed by Client Services as able to make their required pay-downs"*—indicating that "approval" terminology may reflect Client Services confirmation rather than sales-manager sign-off, and underscoring the need to clarify who actually approved May 11, 2024 transactions.
- `EX_02_workbook.xlsx` (`Funnel Economics` and `Ful. Strategy & Initiatives` tabs) contains company-wide January 2024 actuals, 2024 budget targets, a $12mm EBITDA path, headcount/productivity benchmarks, and largely blank strategic templates mentioning Salesforce and Xero. Its `"PreApproval"` rows measure customer underwriting funnel conversions rather than supervisory approvals, and it contains no May 11, 2024 shift data.
- `EX_12_workbook.xlsx` (`Template (FA)`) is an individual FA production and commission goal template for `Party-BE61` with placeholder targets (`OVERALL GOAL - PHP XXK - X Signed + X Reviews a week`) and no REM redistribution or May 11, 2024 approval data.

## Filing readiness

As of February 20, 2026, **we cannot finalize the meet-and-confer declaration** on the present information. Limiting our procedural analysis to statewide California Code of Civil Procedure requirements:

1. **Good cause (`CCP § 2031.310(b)(1)`):** The moving papers must set forth specific facts showing good cause justifying each demand. We have those specific facts from `EX_10_document.docx`, `32019dbf_EX_02_workbook.xlsx`, and `EX_05_workbook.xlsx`, which should be authenticated and explained in a supporting declaration.
2. **Meet-and-confer declaration (`CCP § 2031.310(b)(2)` & `CCP § 2016.040`):** Section 2031.310(b)(2) requires a meet-and-confer declaration complying with section 2016.040, which imposes two distinct mandatory duties as of February 20, 2026:
   - **Discovery disputes (`CCP § 2016.040(a)`):** Covering both `histories` and `approvals`, the declaration must state facts showing a reasonable and good faith attempt at an informal resolution of each issue presented by the motion. Counsel confirms unsuccessful good-faith telephone negotiations over both demands, so this subject has been conferred upon, though the declaration must recite concrete facts (dates, participants, positions exchanged, and impasse) rather than conclusions.
   - **Informal discovery conference (`CCP § 2016.040(b)`):** Covering the motion as a whole, the declaration must address whether counsel discussed an informal discovery conference (IDC) (a mandatory disclosure subject rather than a requirement to prove a qualifying attempt to hold an IDC). Because counsel supplied no other conference history, whether an IDC was discussed is currently indeterminate.

### Concrete next steps

1. **Cure declaration readiness before filing:** Confirm with counsel whether an informal discovery conference (IDC) was discussed during the telephone meet-and-confer; if not, confer promptly with opposing counsel regarding an IDC (or document the accurate factual statement required under `CCP § 2016.040(b)`), and obtain detailed dates, participants, and demand-by-demand impasse facts to substantiate `CCP § 2016.040(a)`.
2. **Target missing records for `histories` (January 9–13, 2023):** Compel (a) native CRM/Salesforce file-level redistribution logs showing file IDs, timestamps, prior and receiving SFA IDs, REM/manager actors, 9:00 a.m./12:00 p.m./4:00 p.m. bucket-audit logs, reminders, and stated triggers (48-hour follow-up lapse, 72-hour noncontact, 48-business-hour rule, 6-business-hour send-back, or 24-hour OTT); (b) a complete, formula-corrected REM performance report resolving the blank entries on `2023-01-11`, `2023-01-12`, and `2023-01-13`; and (c) confirmation of whether the 72-hour or 48-business-hour standard governed in January 2023.
3. **Target missing records for `approvals` (May 11, 2024):** Compel (a) timekeeping, badge/VPN, and CRM login records confirming whether `Party-19D1` (or any unscheduled supervisor) actually worked on May 11, 2024; (b) actual shift production outcomes and CRM/Salesforce approval audit trails, exception sign-offs, and manager-SFA communications for May 11, 2024; and (c) records distinguishing sales-management approvals from Client Services pay-down confirmations (`EX_07_document.docx`) and customer pre-approvals (`EX_02_workbook.xlsx`).
