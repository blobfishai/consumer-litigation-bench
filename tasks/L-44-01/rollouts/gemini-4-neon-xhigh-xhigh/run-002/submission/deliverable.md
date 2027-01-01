# Memorandum

**To:** Partner  
**From:** Discovery Counsel  
**Date:** February 20, 2026  
**Re:** Sales Supervision Discovery — Good Cause, Shift Control Evidence, and Meet-and-Confer Declaration Readiness  

## Good cause

Under California Code of Civil Procedure section 2031.310(b)(1), a motion to compel further responses to inspection demands must set forth specific facts showing good cause justifying the discovery sought. The six exhibits establish concrete, non-speculative good cause for both the file-level redistribution histories demand (`histories`) and the May 11, 2024 supervisory approvals demand (`approvals`), because each directly tests the disputed degree of managerial control over individual sales files.

First, `EX_10_document.docx` sets out formal PA-to-offer timing rules governing when a Senior Funding Advisor (SFA) must schedule follow-up after a pitch and when management may strip and redistribute an active file for noncontact:

| PA-to-Offer Trigger | Interval (Hours) |
| --- | --- |
| Follow-up | 48 |
| Noncontact | 72 |

Under `PA to Offer Sent`, once a file is pitched the client either signs or the SFA walks the client through the FEA and must schedule a hard follow-up within 48 hours (`EX_10_document.docx`, `paragraph:5`), and redistribution comes into play if the SFA fails to reach the client within 72 hours or fails to leave sufficient notes with a hard follow-up (`paragraph:6`). Party-E9B7's `Redistribution Daily Strategy` adds further active managerial oversight: any active file under `Agreement Party-E083` or `Pending Signature` open more than 48 business hours (2 business days) is subject to removal and redistribution unless sufficient notes and a hard follow-up schedule are on file (`paragraph:16`); REM audits the `Agreement Party-E083`, `Pending Signature`, and `No LPOA` buckets three times daily at 9AM, 12PM, and 4PM to identify eligible files and issue reminders to SFAs (`paragraph:17`); send-backs must be called within 6 business hours or REM may redistribute (`paragraph:19`); and under `Signed to LPOA`, unresponsive files within 24 hours are routed for OTT assistance by another SFA (`paragraph:11`).

Second, `32019dbf_EX_02_workbook.xlsx` (`Sheet3`, REM Performance Report for January 9–13, 2023) demonstrates that REM actively enforced and tracked redistributions in practice rather than leaving the policy unimplemented. Reconciling the raw daily figures on the two populated dates:

- **2023-01-09:** 2 Redistro Attempts, 2 Redistro Pitched, and 2 Redistro Signed (out of 35 PAs and 12 total signings; alongside 3 OTT Attempts / 1 Pitched / 0 Signed, and 5 SM Attempts / 4 Pitched / 2 Sold).
- **2023-01-10:** 1 Redistro Attempt, 1 Redistro Pitched, and 0 Redistro Signed (an explicitly recorded zero, out of 33 PAs and 14 total signings; alongside 3 OTT Attempts / 2 Pitched / 0 Signed, and 4 SM Attempts / 4 Pitched / 3 Sold).
- **Reconciled two-day redistribution totals:** 3 attempts, 3 pitches, and 2 signings across the two recorded dates (68 PAs and 26 total signings combined).

Two major deficiencies in `Sheet3` reinforce good cause for compelling file-level `histories`. First, three of the five REM reporting dates—**2023-01-11**, **2023-01-12**, and **2023-01-13**—are completely blank across all three redistribution measures (and across every other daily metric), reflecting missing observations rather than recorded zeros. Second, the workbook's `Total` formulas in Column I are corrupted by a two-row downward shift (`I15` sums `D17:H17`, `I16` sums `D18:H18`, and `I17` sums `D19:H19`, with similar +2 to +4 row shifts corrupting revenue and summary rows across `Sheet3`), making the spreadsheet's built-in totals unreliable. Even on the two populated dates, aggregate counts omit file identifiers, timestamps, original and receiving SFAs, the specific triggering rule, and which REM or manager authorized each removal.

Third, `EX_05_workbook.xlsx` (`sheet:11May2024`) establishes good cause for the `approvals` demand: management scheduled floor supervision (`Party-19D1`) covering the full May 11, 2024 shift and tied the manager's commitment cell directly to the team's aggregate SFA commitment (`O3 = =J16`, or 7 units), yet the schedule captures zero information about actual transaction approvals, overrides, or outcomes during the shift.

## Control evidence

Reviewing all six exhibits sharply limits what management conduct can presently be attributed to anyone on the May 11, 2024 sales shift.

In `EX_05_workbook.xlsx` (`sheet:11May2024`), exactly **one** manager has scheduled shift hours: **`Party-19D1`** (`L1:N3`), scheduled from **7:45am to 4:15pm** (straddling the five SFAs' 8am–4pm shift by 15 minutes on each end and overlapping the fifteen Funding Advisors' 7am–4pm shift). Reconciling every shift figure on `11May2024`:

- **SFAs (`G3:J7`):** Five SFAs were scheduled from 8am to 4pm—`Party-5AD2` (2), `Party-86B8` (1), `Party-93F2` (1), `Party-5EDA` (1), and `Party-BF71` (2)—reconciling to an exact aggregate SFA commitment of **7 units** (`J16 = =SUM(J3:J15)`).
- **Manager (`L3:O3`):** `Party-19D1`'s commitment cell (`O3`) references `=J16`, mirroring the **7-unit** aggregate SFA commitment.
- **Funding Advisors (`A3:E17`):** Fifteen FAs were scheduled from 7am to 4pm (`Party-C4E5D017` committing 1 PA and 1 Signed; fourteen other FAs each committing 2 PAs and 1 Signed), reconciling to **29** PA commits and **15** Signed commits. (Note that `D18 = =SUM(D3:D19)` and `E18 = =SUM(E3:E19)` contain circular self-references to row 18.)
- **Redacted total-row label (`Party-E422`):** `Party-E422` appears in `A18`, `G16`, and `L16`—and identically in the total rows of all three staffing tables across all eight Saturday sheets of `EX_05_workbook.xlsx`—with no start time, no end time, and `=SUM(...)` formulas (`D18`, `E18`, `J16`, `O16`). `Party-E422` is a redacted summary/total label, not a second scheduled manager.

**Evidentiary limits:** On the present record, we can attribute only scheduled supervisory coverage and shared commitment-target tracking to `Party-19D1`. We **cannot** attribute any actual transaction approvals, file interventions, or overrides on May 11, 2024 to `Party-19D1` or anyone else. Unlike later tabs starting `25May2024`, `11May2024` lacks even an `Actual` column, and no sheet in `EX_05_workbook.xlsx` logs deal-level approvals or actual attendance. The number of transactions management actually approved on May 11, 2024 is therefore **indeterminate** from the record.

The three background (`context`) exhibits do not establish supervisory approvals on the shift:

- `EX_07_document.docx` (`Entity-03A3 2017 Sales Contract` / `Sales Rep Monthly Promotion`) is a 2017 promotional awards sheet based on "Approved Signed Contracts," which `paragraph:4` specifically defines as confirmed by **Client Services** as able to make required pay-downs—not sales-floor managerial approvals during a May 2024 shift.
- `EX_02_workbook.xlsx` (`Funnel Economics` and `Ful. Strategy & Initiatives` — `Path to $12mm EBITDA`) is an enterprise-level financial and headcount model comparing January actuals, 2024 budget, and EBITDA targets; its "PreApprovals" rows track aggregate funnel conversions rather than file-level supervisory sign-offs.
- `EX_12_workbook.xlsx` (`Template (FA)`) is an individual Funding Advisor goal and commission projection template for `Party-BE61` across daily through yearly horizons, offering no evidence of May 11, 2024 supervisory control.

## Filing readiness

Limiting the procedural analysis strictly to California's statewide statutory good cause and meet-and-confer declaration requirements as of February 20, 2026:

1. **Good cause (`Code Civ. Proc., § 2031.310(b)(1)`):** The moving papers can establish specific facts showing good cause for both `histories` and `approvals` based on the written redistribution and monitoring controls (`EX_10_document.docx`), the partial and formula-corrupted REM log (`32019dbf_EX_02_workbook.xlsx`), and the May 11, 2024 staffing sheet linking `Party-19D1` to the 7-unit SFA commitment without any approval log (`EX_05_workbook.xlsx`).
2. **Meet-and-confer declaration (`Code Civ. Proc., §§ 2031.310(b)(2), 2016.040`):** Section 2031.310(b)(2) requires an accompanying meet-and-confer declaration under section 2016.040, which governs two mandatory subjects:
   - **Discovery disputes (`§ 2016.040(a)`):** Covering both `histories` and `approvals`, the declaration must state specific facts showing a reasonable and good faith attempt at an informal resolution of each issue presented by the motion. Counsel confirms unsuccessful good-faith telephone negotiations over both demands, though the declaration must set out the concrete facts of those discussions (dates, participants, positions exchanged, and impasse) rather than conclusory assertions.
   - **Informal discovery conference (`§ 2016.040(b)`):** Covering the motion as a whole, the declaration must also address an informal discovery conference (IDC)—stating whether counsel discussed an IDC, without imposing § 2016.040(a)'s separate factual showing of a qualifying effort. Because counsel supplied no conference history beyond the unsuccessful telephone negotiations over both demands, whether counsel discussed an IDC is **indeterminate** on the current record.

**Readiness conclusion:** We **cannot finalize** the meet-and-confer declaration on the present information.

**Concrete next steps — what to obtain next:**

1. **Cure the § 2016.040 declaration gap:** Obtain confirmation from counsel on whether an informal discovery conference (IDC) was discussed during the telephone conference—and, if not, confer with opposing counsel about requesting an IDC so § 2016.040(b) can be accurately addressed—together with the exact dates, participants, and substance of the unsuccessful telephone negotiations on `histories` and `approvals` to substantiate § 2016.040(a).
2. **Compel and obtain for `histories`:** File-level CRM and pipeline redistribution audit logs for the full `2023-01-09` through `2023-01-13` reporting week (file IDs, timestamps, original and receiving SFAs, the specific trigger—48-hour follow-up, 72-hour noncontact, 48-business-hour bucket removal, 6-business-hour send-back, or 24-hour OTT—and the authorizing REM or manager), plus complete, uncorrupted REM daily reports filling the `2023-01-11`–`2023-01-13` blanks and correcting Column I's shifted `Total` formulas.
3. **Compel and obtain for `approvals`:** All May 11, 2024 supervisory approval and override records, CRM workflow sign-off audit trails, messages or emails between `Party-19D1` and the scheduled SFAs/FAs, actual May 11, 2024 shift production records, and timekeeping or login logs verifying `Party-19D1`'s actual presence and transaction-level conduct—followed if needed by depositions of `Party-19D1` and the scheduled SFAs (`Party-5AD2`, `Party-86B8`, `Party-93F2`, `Party-5EDA`, `Party-BF71`).
