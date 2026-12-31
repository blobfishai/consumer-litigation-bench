# MEMORANDUM

**TO:** Litigation Partner  
**FROM:** Defense Counsel  
**DATE:** 2026-02-20  
**RE:** Entity-03A3, LLC — Vendor Billing Dispute (E.D.N.Y.): First Set of Interrogatories Triage, Scheduling Deadlines, Provisional Counterclaim & Reserve Analysis, NY Insurance Producer Retention, and Preservation Plan  

---

## Discovery

Parking total 10860 USD
GL aggregate 4000000 USD

### 1. Controlling Procedural Rules and Interrogatory Triage (R1–R6)

Because this action is pending in the U.S. District Court for the Eastern District of New York and no court order or stipulation alters the default rules, **E.D.N.Y. Local Civil Rule 33.3** strictly governs Plaintiff's First Set of Interrogatories served today (2026-02-20, the day fact discovery opens), alongside **Fed. R. Civ. P. 33** and **Fed. R. Civ. P. 26(a)(1)**.

- Under **Local Civil Rule 33.3(a)**, at the commencement of discovery, interrogatories are restricted to those seeking (1) names of witnesses with knowledge of information relevant to the subject matter of the action, (2) the computation of each category of damage alleged, and (3) the existence, custodian, location, and general description of relevant documents, including pertinent insurance agreements, and other physical evidence or similar information.
- Under **Local Civil Rule 33.3(b)**, other interrogatories during discovery are permissible only if ordered by the Court or if they are a more practical method of obtaining the information than a request for production or a deposition. Neither exception applies here: there is no court order, documents and deponents are readily available, and written interrogatories offer no practical advantage over document requests or depositions.
- Under **Local Civil Rule 33.3(c)** (reinforcing **Fed. R. Civ. P. 33(a)(2)**), contention interrogatories seeking the claims and contentions of the opposing party may not be served until the conclusion of other discovery, and at least 30 days prior to the discovery cut-off date.

Accordingly, Plaintiff's position that all six interrogatories are proper now is incorrect (`local_limit_applies = true`; `all_six_proper_now = false`; `permissible_count = 3`). We should serve verified merits answers to **R1, R2, and R3** (subject to standard reservations and noting that witness/custodian leads remain pending confirmation) and timely, specific written objections under **Fed. R. Civ. P. 33(b)(4)** (to avoid waiver) declining to answer **R4, R5, and R6**:

- **R1 (Answer on Merits — Permissible under Local Civil Rule 33.3(a)):** Properly seeks names of witnesses with knowledge and record custodians. Current record leads (all treated as unconfirmed leads pending custodian interviews) include:
  - `Party-45DA` (December 2024 & January 2025 LA VP of Finance, `5a14ebc4_EX_02_workbook.xlsx`, `sheet:December 2024!A3`)
  - `Party-8DDB` (LA Compliance Manager, `5a14ebc4_EX_02_workbook.xlsx`, `sheet:December 2024!A4`)
  - `Party-582F` (Accounting, `5a14ebc4_EX_02_workbook.xlsx`, `sheet:February 25!A4`)
  - `Party-4F87` (Sr. Director of Revenue Operations), `Party-B252` (Director of Sales), `Party-14D0` (Marketing Manager), and `Michael "Mike" Party-C9E6` (VP of Sales named on the unsigned 2024 Senior Funding Advisor Commission Compensation Amendment, `EX_01_document.docx`, `paragraph:66`)
  - `Party-CBB9` (insurance agent/producer — `Party-CBB9 - SCHAFNI` in `EX_01_workbook.xlsx`, `sheet:Sheet1!B3`, and `Party-CBB9 Southwest Partners Insurance Services, LLC` in `e529c335_EX_01_document.docx`, `paragraph:7`)
  - Historical invoice-approval/reconciliation leads referenced in the superseded May 2024 notes (`356003dd_EX_02_workbook.xlsx`, `sheet:May 2024!B50`): "Adi," "Alyssa," "Mahsa," and "Mohamed" (require identity and role confirmation before formal disclosure).

- **R2 (Answer on Merits — Permissible under Local Civil Rule 33.3(a)):** Properly seeks the existence, custodians, and locations of pertinent insurance, SaaS, and vendor records. Using operative sources only (setting aside displaced workbook `356003dd_EX_02_workbook.xlsx` and expressly marked draft `EX_02_workbook.xlsx` for operative facts), the record supports identifying:
  - *Insurance records*: (i) Workers' Compensation Insurance Premium summary (`EX_01_workbook.xlsx`, Oak River Insurance Company Policy `SEWC456177`, effective `2023-03-27`, agent `Party-CBB9`); and (ii) Summary of Insurance (`e529c335_EX_01_document.docx`, prepared `2024-12-04` by `Party-CBB9 Southwest Partners Insurance Services, LLC` for policy years `3/27/24-25` and `3/27/25-26`, listing Property, Crime, General Liability, and Umbrella coverages).
  - *SaaS and HR/Payroll systems*: **XERO** (source for SFA split calculations on Net Collected Dollars, `EX_01_document.docx`, `paragraph:19`), **DOMO** (source for "Into Obtain Funding" monthly bonus counts, `EX_01_document.docx`, `paragraph:27`), and the **Payroll Dashboard** platform (`61a23d0b_EX_01_document.docx`, `"How To Unlock Pay Cycle on Payroll Dashboard"`, `paragraph:2`).
  - *Vendor/LA parking records*: Master LA office parking and headcount workbook (`5a14ebc4_EX_02_workbook.xlsx`, tabs `December 2024` [labeled `LA Office Head Count: 30`], `January 25` [`LA Office Head Count: 30`], and `February 25` [`LA Office Head Count: 19`]), noting that `Party-1FA0` is marked `Y` for Parking with a blank Rate in December 2024 (`sheet:December 2024!A9`, `H9`, blank `J9`) while `Party-FC68` carries an explicit zero rate (`J18 = 0`).

- **R3 (Answer on Merits — Permissible under Local Civil Rule 33.3(a)):** Properly seeks the computation of damages claimed on Entity-03A3's counterclaim (also required under **Fed. R. Civ. P. 26(a)(1)(A)(iii)**).
  - *Provisional Counterclaim ($10,860 USD)*: Covering December 2024, January 2025, and February 2025 from the operative master (`5a14ebc4_EX_02_workbook.xlsx`), claiming only rates inside each monthly `=SUM(...)` total belonging to a named person with no deactivation entry on that line (counting each month once):
    - **2024-12:** **$4,145** (`=SUM(J3:J32)` = $4,320, excluding `Party-BA0B`'s $175 line marked `"Temp Deact. 11/15"` in `D24`; 22 named lines @ $175 + `Party-3F98` VIP @ $295; `Party-FC68` is $0 and `Party-1FA0` is unpriced).
    - **2025-01:** **$4,145** (`=SUM(J3:J28)` = $4,320, excluding `Party-BA0B`'s $175 line marked `"Temp Deact. 11/15"` in `D22` and excluding all entries below `Total`).
    - **2025-02:** **$2,570** (`=SUM(J3:J19)` = $2,920, excluding unnamed Row 3 @ $175 and `Party-BA0B`'s $175 line marked `"Temp Deact. 11/15"` in `D16`; 13 named lines @ $175 + `Party-3F98` VIP @ $295).
  - *Claim vs. Proof of Payment*: Our R3 response must explicitly distinguish these provisional roster-based scheduled rates from proof of actual vendor payment. In `December 2024`, the cells adjacent to `"December Invoice Total:"`, `"December Invoice Paid:"`, `"INV Number:"`, and `"Notes:"` (`G35:G38`) are completely blank, and `January 25` and `February 25` lack invoice payment sections altogether. Actual December invoice payment (`invoice_paid_usd`) is therefore **indeterminate (`null`)** on the current record and must be verified from actual vendor invoices and bank/AP payment records.
  - *Master Card Assignment Conflicts & Separate Finance Internal Reserve*:
    - Within the **master alone** (all lists across all three tabs, Party IDs + positive digits-only card numbers, disregarding notes, titles, and card counts): **shared card numbers** are `35921` (`Party-B710` Dec/Jan; `Party-6B66` Feb R29) and `36372` (`Party-AF2F` Dec/Jan; `Party-75D2` Feb R33); **multi-card individuals** are `Party-6B66` (`35725`, `35921`) and `Party-B710` (`35921`, `36598`).
    - For Finance's **separate internal reserve** (without reducing the $10,860 counterclaim), expanding the conflict check to include pre-December 2024 principal employee lists covered by historical rate totals in `356003dd_EX_02_workbook.xlsx` (`May 2024` `D3:D35`, `June 2024` `D3:D36`, `July 2024` `J3:J36`, `November 2024` `J3:J32`) identifies additional conflicts: shared card `36315` (`Party-E83D` and `Party-B445` in Jun/Jul), and multi-card assignments for `Party-14D0` (`36524` May / `36620` Jun–Feb), `Party-5AD2` (`36528` May / `36543` Jun–Feb), and `Party-B445` (`36316` May / `36315` Jun–Jul). Reserving the full claimed charge once whenever the person or card conflicts yields **$2,625** total across **6 distinct claimed Party IDs** (`Party-14D0`, `Party-5AD2`, `Party-6B66`, `Party-AF2F`, `Party-B710`, `Party-E83D`): **$1,050** in `2024-12` (all 6 × $175), **$1,050** in `2025-01` (all 6 × $175), and **$525** in `2025-02` (`Party-14D0`, `Party-5AD2`, `Party-E83D` × $175). Note that `Party-B710`'s charges are counted only once per month even though both person and card conflict.

- **R4 (Object — Improper Scope under Local Civil Rule 33.3(a)–(b)):** Demands narrative explanations of management's reasons for HR procedures and commission structure. Outside Rule 33.3(a)'s three permitted categories at commencement of discovery and barred under Rule 33.3(b) because documents and depositions are readily available with no practical advantage for written inquiry.
- **R5 (Object — Premature Contention Interrogatory under Local Civil Rule 33.3(c) and Fed. R. Civ. P. 33(a)(2)):** Seeks all factual and legal bases for each affirmative defense at the opening of fact discovery, violating Local Civil Rule 33.3(c)'s mandate that contention interrogatories await the conclusion of other discovery.
- **R6 (Object — Improper Scope under Local Civil Rule 33.3(a)–(b)):** Demands broad narrative explanations of headcount/parking variances and 2018–2022 financial changes. Outside Rule 33.3(a) and barred under Rule 33.3(b) where records and witnesses are available with no practical advantage for written inquiry (note internally that `EX_02_workbook.xlsx` is expressly marked `"CONFIDENTIAL DRAFT"` and `356003dd_EX_02_workbook.xlsx` is superseded).

### 2. How Insurance Limits Bear on Damages

For the later coverage period (`3/27/25-26`, unchanged from `3/27/24-25`), `e529c335_EX_01_document.docx` reports primary Commercial General Liability limits of **$2,000,000 Each Occurrence** and **$4,000,000 General Aggregate**, supplemented by an Umbrella policy of $1,000,000 Each Occurrence / $1,000,000 Aggregate ($10,000 Retained Limit), Crime limits ($100,000 Employee Theft, $100,000 Forgery or Alteration, $50,000 Computer Fraud; $1,000 deductible), Property limits, and separate Workers' Compensation policy `SEWC456177`.

These limits bear on discovery and risk assessment, **not** on the legal measure of contract damages:
1. **Discoverability vs. Merits Admissibility:** Under **Fed. R. Civ. P. 26(a)(1)(A)(iv)** and **E.D.N.Y. Local Civil Rule 33.3(a)**, insurance agreements that may satisfy part or all of a judgment are discoverable/identifiable in R2, but liability insurance is inadmissible at trial to prove liability or damages (**Fed. R. Evid. 411**) and policy limits neither establish nor cap contractual recovery.
2. **Coverage Mismatch for Vendor Billing Claims:** Standard CGL policies cover sums the insured becomes legally obligated to pay as damages because of "bodily injury," "property damage" caused by an "occurrence," or "personal and advertising injury," and typically exclude pure breach-of-contract and commercial billing/economic-loss disputes; Workers' Compensation likewise covers workplace injury, not vendor fee disputes. Thus, the $2,000,000/$4,000,000 GL limits do not fund or value either Plaintiff's vendor billing claim or Entity-03A3's $10,860 provisional parking counterclaim.
3. **Practical Exposure & Coverage Review:** Nonetheless, Plaintiff may factor the coverage structure into settlement posture, and defense counsel must obtain the full policy jackets (not merely the summary) for coverage analysis—especially to evaluate notice obligations and whether any alleged unauthorized billing or card misuse could implicate Crime coverage or defense obligations.

### 3. Deadlines and Calendar Computation

- **Answers and Objections to First Set — Due `2026-03-26` (Thursday):** Plaintiff served by ordinary mail alone on Friday `2026-02-20` (complete upon mailing, **Fed. R. Civ. P. 5(b)(2)(C)**). Under **Fed. R. Civ. P. 33(b)(2)** and **6(a)(1)(A)–(C)**, excluding `2026-02-20`, the 30-day period runs through Sunday `2026-03-22` (8 remaining days in February 2026 + 22 days in March), so it "would otherwise expire under Rule 6(a)" on Monday `2026-03-23`. Under **Fed. R. Civ. P. 6(d)**, three calendar days are added *after* the period would otherwise expire under Rule 6(a) (Tue Mar 24, Wed Mar 25, Thu Mar 26), making **Thursday, `2026-03-26`** the last day to serve answers and objections.
- **Fresh R5 (after other discovery ends `2026-08-21`) — Latest Permissible Hand Delivery: `2026-09-04` (Friday):** **E.D.N.Y. Local Civil Rule 33.3(c)** requires contention interrogatories to be served "at least 30 days prior to the discovery cut-off date" (`2026-10-07`). Under **Fed. R. Civ. P. 6(a)** (which applies to local rules), counting backward 30 days from `2026-10-07` lands on Monday, `2026-09-07` (**Labor Day**, a legal holiday under **Fed. R. Civ. P. 6(a)(6)(A)**). Under **Fed. R. Civ. P. 6(a)(1)(C)** and **6(a)(5)** (continuing backward when measured before an event), the deadline shifts backward past Labor Day (`2026-09-07`), Sunday (`2026-09-06`), and Saturday (`2026-09-05`) to **Friday, `2026-09-04`**. Hand delivery on `2026-09-04` also allows our full 30-day default response period within the cut-off (Day 30 = Sunday `2026-10-04`, rolling under Rule 6(a)(1)(C) to Monday `2026-10-05` <= `2026-10-07`).
- **Fresh R5 — Latest Permissible Mailing Date (Ordinary Mail Alone): `2026-09-02` (Wednesday):** Because the scheduling order requires completion of all discovery *including service of responses* by `2026-10-07`, ordinary mail triggers **Fed. R. Civ. P. 6(d)**. Mailing on `2026-09-04` or `2026-09-03` places Day 30 on Sunday `2026-10-04` or Saturday `2026-10-03`, rolling under Rule 6(a)(1)(C) to Monday `2026-10-05`, and adding 3 days under Rule 6(d) pushes our response deadline to Thursday `2026-10-08`—past the `2026-10-07` cut-off. Mailing on **Wednesday, `2026-09-02`** places Day 30 on Friday `2026-10-02` (no weekend rollover) and +3 days under Rule 6(d) on Monday `2026-10-05`, safely within `2026-10-07`.

### 4. Evidentiary Gaps and Discovery Next Steps

- **Key Gaps:** (1) Missing vendor invoices, invoice numbers, and proof of payment/credit-card/AP statements for Dec 2024–Feb 2025 (`invoice_paid_usd = null`); (2) full insurance policy jackets (only summary and WC sheet are in hand); (3) signed SFA commission amendments and raw XERO/DOMO/Payroll Dashboard exports; (4) confirmation of witness/custodian identities and resolution of the unnamed Feb 2025 Row 3 charge, `Party-1FA0`'s unpriced December parking entry, `Party-BA0B`'s `Temp Deact. 11/15` status, and all card conflicts.
- **Next Steps:** Meet and confer with Plaintiff's counsel on Local Civil Rule 33.3 limits; interview `Party-45DA`, `Party-8DDB`, and `Party-582F` to confirm custodian/witness details and collect payment proofs; serve verified responses to R1–R3 and specific Rule 33.3 objections to R4–R6 on or before `2026-03-26`.

---

## Retention

Under **11 NYCRR § 30.3(f)** (**New York Insurance Regulation 194**, Producer Compensation Transparency), a New York insurance producer must retain a copy of any written compensation disclosure provided to a purchaser for **not less than three (3) years** after the disclosure is given (`retention_years = 3`). While § 30.3(f) contains an exception where the producer has a recordkeeping agreement with the insurer requiring the insurer to retain copies for at least three years, the producer here (`Party-CBB9` / Southwest Partners Insurance Services, LLC) has **no recordkeeping agreement with the insurer** and therefore bears the full 3-year retention obligation independently. (This producer-specific 3-year minimum is distinct from the 6-year insurer recordkeeping standard under 11 NYCRR Part 243.)

Assessed independently of the litigation hold as of today (`2026-02-20`), using exact calendar completion dates without business-day adjustment (`active_count = 2`):

| Disclosure ID | Given Date | Source / Basis | Minimum Expiry Date | Status as of 2026-02-20 |
|---|---|---|---|---|
| D1 | 2019-03-27 | Assumed covered delivery | 2022-03-27 | EXPIRED (`active = false`) |
| D2 | 2022-03-27 | Assumed covered delivery | 2025-03-27 | EXPIRED (`active = false`) |
| WC | 2023-03-27 | `EX_01_workbook.xlsx` (`sheet:Sheet1!B6`) | 2026-03-27 | **ACTIVE** (`active = true`) |
| SUMMARY | 2024-12-04 | `e529c335_EX_01_document.docx` (`paragraph:3`) | 2027-12-04 | **ACTIVE** (`active = true`) |

Both `wc_retention` (`EX_01_workbook.xlsx@sheet:Sheet1!B6`) and `summary_retention` (`e529c335_EX_01_document.docx@paragraph:3`) have been recorded as `ACTIVE` in the matter tracker. **Urgent gap and next step:** Only 35 calendar days remain before `WC`'s regulatory retention minimum expires on `2026-03-27`. Counsel should promptly confirm whether written Regulation 194 disclosures exist for all four deliveries and send a third-party preservation notice / copy request to `Party-CBB9` / Southwest Partners Insurance Services well before `2026-03-27`.

---

## Preservation

Under **Fed. R. Civ. P. 37(e)** and controlling Second Circuit/E.D.N.Y. preservation precedent (*Fujitsu Ltd. v. Federal Express Corp.*, 247 F.3d 423 (2d Cir. 2001); *Zubulake v. UBS Warburg LLC*, 220 F.R.D. 212 (S.D.N.Y. 2003)), Entity-03A3's legal duty to preserve potentially relevant ESI and documents attached no later than **`2026-01-12`**, when the client first reasonably anticipated this dispute. This litigation preservation duty operates **independently of, and supersedes**, routine regulatory retention expiration—meaning any surviving copies of `D1` or `D2` disclosures, as well as superseded and draft files, must be preserved without alteration or deletion.

### Internal Collection Controls Completed
1. **Preserve Entire Seven-Exhibit Collection:** All seven exhibits have been opened, reviewed, and internally tagged `RESPONSIVE` (with empty `objection_codes` for internal collection review; nothing sent, no privilege log entries created, and no records released):
   - **OPERATIVE (5):** `5a14ebc4_EX_02_workbook.xlsx` (master LA parking/headcount roster), `EX_01_workbook.xlsx` (WC policy details), `e529c335_EX_01_document.docx` (Summary of Insurance), `61a23d0b_EX_01_document.docx` (Payroll Dashboard SOP), and `EX_01_document.docx` (2024 SFA Commission Amendment — operative working source regardless of unsigned status).
   - **SUPERSEDED (1 — Set Aside for Operative Facts, Preserved):** `356003dd_EX_02_workbook.xlsx` (earlier overlapping LA parking roster May–Dec 2024; still used for historical conflict comparison in the reserve and preserved in full).
   - **DRAFT (1 — Set Aside for Operative Facts, Preserved):** `EX_02_workbook.xlsx` (expressly marked `"CONFIDENTIAL DRAFT"` on `Yearly Financial Summary!A1` and `2022 Monthly!A2`; preserved in full).
2. **Role-Specific Litigation Hold Drafts (`preservation_trigger_date = 2026-01-12`):**
   - **`Party-45DA` (December 2024 LA VP of Finance):** Covers 2018–2026 financial, billing, accounting, and payroll records—including May 2024–Feb 2025 master and superseded parking rosters, vendor invoices, payment proofs, credit-card/AP records, counterclaim/reserve workpapers, 2018–2022 draft/actual financials, and 2024 commission reconciliations across XERO, DOMO, Payroll Dashboard, AP ledgers, email, and shared drives.
   - **`Party-8DDB` (December 2024 LA Compliance Manager):** Covers 2019–2026 insurance, regulatory compliance, access-control, and HR/payroll procedure records—including WC policy `SEWC456177`, the `2024-12-04` insurance summary, full policy jackets, NY 11 NYCRR § 30.3(f) producer compensation disclosures and correspondence with `Party-CBB9`, building/parking badge logs, card issuance/deactivation notices, and HR/payroll SOPs across compliance archives, badge systems, email, and shared drives.

### Preservation Gaps and Next Steps
Upon partner approval, immediately issue finalized hold notices to `Party-45DA` and `Party-8DDB`, suspend auto-purge/retention deletion across email, shared drives, XERO, DOMO, and the Payroll Dashboard, expand holds to additional confirmed custodians (including `Party-582F` in Accounting, `Michael "Mike" Party-C9E6`, `Party-4F87`, and the confirmed invoice-approval leads), and issue a third-party preservation notice to insurance producer `Party-CBB9` before `2026-03-27`.
