# MEMORANDUM

**TO:** M&A Partner; General Counsel  
**FROM:** Deal Counsel  
**DATE:** February 15, 2026  
**RE:** Meridian Capital Advisory, LLC — Pre-Closing Capitalization, Financing, and State Reserve Review

---

## Closing

### 1. Executive Conclusion on Capitalization Sign-Off

**We cannot sign off on the capitalization of Meridian Capital Advisory, LLC (the "Company") as of February 15, 2026.** Although the managers' conversion action (`CORP_02.docx`, `conversion`) and the Amended and Restated Limited Liability Company Agreement (`CORP_04.docx`, `issued_classes`) reconcile on an aggregate issuance of **1,476,019 Class I-A Units**, the closing file suffers from severe holder-level misallocations (**516,177 Class I-A Units** unmatched by printed holder label, plus a **3,062,500-unit Class I swap**), unexecuted corporate and purchase instruments, missing subscription and joinder documentation for **13 of 15** converted notes (**1,301,030 Class I-A Units**), an undocumented 134-day post-maturity interest gap, zero executed spousal consents (with a substantively defective individual spousal consent form), and a failed Funding Round 2 operational milestone without a written waiver on file. Under the Delaware Limited Liability Company Act (**6 Del. C. § 18-101 et seq.**, including **6 Del. C. § 18-301**, **6 Del. C. § 18-402**, and **6 Del. C. § 18-404(d)**), valid member admission and unit issuance require compliance with the limited liability company agreement and authorizing resolutions.

---

### 2. Chronology and Instrument Date Reconciliation

Reconciling the governing dates across the closing record reveals both alignment on the nominal closing date and critical interest-accrual and metadata anomalies:

- **Bridge Model Effective and Maturity Dates (`CORP_01.xlsx`, `bridge`):** The bridge convertible note model (`Cap Table!C12:C13`, `Investors!B12:B13`) sets an 18-month term at 7.5% simple annual interest (365-day basis) commencing **`2016-02-03`** and maturing **`2017-08-03`**. As stated in the model footnote (`bridge`), the bridge investment amount includes interest converted at full term at `8/3/17`.
- **Managers' Conversion Action (`CORP_02.docx`, `conversion_effective`):** Although the file index carries a `2015-02-20` metadata date (referencing the Original Operating Agreement in `paragraph:5`), the Board's Action by Written Consent is expressly executed and effective as of **`2017-12-15`** (`paragraph:20`). It references an Amended and Restated Convertible Promissory Note Purchase Agreement dated `2017-03-11` (`paragraph:6`), even though notes were funded between `2016-02-03` and `2017-08-03` (and the trust's `$25,000` bridge note shows cash receipt on `2017-08-21` in `CORP_01.xlsx` `Investors!G29`, after maturity, with `$0.00` interest).
- **Restatement, Purchase Files, and Employment Amendment (`CORP_04.docx`, `CORP_06.docx`, `CORP_07.docx`, `CORP_03.docx`):** The Restated LLC Agreement (`CORP_04.docx`, `parties`), both standalone Class I-A Unit Purchase Agreements and accompanying Joinder Agreements (`CORP_06.docx` `paragraph:4`, `paragraph:57`; `CORP_07.docx` `paragraph:4`, `paragraph:57`), and Amendment #1 to the Executive's Employment Agreement (`CORP_03.docx`, `paragraph:4`, amending the `2015-02-20` Employment Agreement and ratifying prior compensation in `paragraph:14` and `CORP_02.docx` `paragraph:15`) are all dated as of **`2017-12-15`**.
- **Unresolved 134-Day Post-Maturity Interest Gap:** Both `CORP_06.docx` (`paragraph:5`) and `CORP_07.docx` (`paragraph:5`) recite accrued interest "as of the Effective Date" (`2017-12-15`) of `$5,486.30` and `$3,945.21`, respectively. Those figures reflect interest accrued only through **`2017-08-03`** (`CORP_01.xlsx` `Investors!I19:I20`, `CORP_02.docx` `table:1`). No waiver, standstill, or interest-cutoff amendment covers the 134 days between `2017-08-03` and `2017-12-15`.

---

### 3. Capitalization Reconciliation and Quantified Discrepancies

#### A. Bridge Model (`CORP_01.xlsx`) vs. Managers' Conversion Schedule (`CORP_02.docx`)

| Metric | Bridge Model (`CORP_01.xlsx`) | Managers' Schedule (`CORP_02.docx`) | Variance |
|---|---:|---:|---:|
| Aggregate Bridge Principal | $850,000.00 | $875,000.00 | +$25,000.00 |
| Aggregate Interest (at 8/3/17) | $47,368.15 | $48,046.24 | +$678.09 |
| Total Conversion Consideration | $897,368.15 | $923,046.24 | +$25,678.09 |
| Implied Conversion Price / Unit | $0.622809 | $0.625362 | +$0.002553 |
| Class I-A Units Issued | 1,440,839.31 | 1,476,019 | +35,179.69 |

The **`$25,000.00` principal** and **`$678.09` interest** variances arise almost entirely from a single `$25,000` note funded on `2017-03-24`: `CORP_01.xlsx` (`Cap Table!A29`, `Investors!G26:K26`, `receivership_note`) zeroes out `Entity-2106 LLC` because it entered receivership and took a `$25,755.58` settlement payout, whereas `CORP_02.docx` Exhibit A includes `Alpine Ridge Holdings LLC` for `$25,000.00` principal plus `$678.08` interest (`$25,678.08` total, `41,061` Class I-A Units, also funded `3/24/17`), with the remaining `$0.01` interest variance attributable to rounding individual holder rows (`$47,368.16` summed vs. `$47,368.1507` unrounded in `CORP_01.xlsx`). In addition, the model uses a `$5,250,000` pre-money valuation plus `$850,000` principal divided by `9,794,330` pre-conversion units (`$0.622809`/unit), whereas `CORP_02.docx` (`conversion`) converts `$923,046.24` at `$0.625362`/unit into `1,476,019` whole Class I-A Units.

#### B. Holder-Level Discrepancies Between Managers' Exhibit A (`CORP_02.docx`) and Restated Exhibit A (`CORP_04.docx`)

Even though aggregate Class I-A Units equal **1,476,019** in both exhibits, **516,177 Class I-A Units** (`34.97%` of the class) is the minimum number of units that must change printed holder labels to reconcile `CORP_02.docx` Exhibit A (combining `Entity-0F66 LLC`'s three lines of `167,957 + 83,207 + 88,940 = 340,104` units) with `CORP_04.docx` Exhibit A:

1. **Cyclic Shift Among the Three Initial Class I Members (`300,127` minimum units moving):**
   - `Entity-0F66 LLC`: `340,104` in `CORP_02.docx` vs. `41,521` in `CORP_04.docx` (`-298,583` units).
   - `Entity-DFFD LLC`: `41,521` in `CORP_02.docx` vs. `39,977` in `CORP_04.docx` (`-1,544` units).
   - `Alder Family Trust`: `39,977` in `CORP_02.docx` vs. `340,104` in `CORP_04.docx` (`+300,127` units).
2. **Name and Capacity Consolidation (`174,989` units):** `CORP_02.docx` lists `88,727` Class I-A Units for the individual Class I-A purchaser (`CORP_06.docx`, `individual_units`) and `86,262` Class I-A Units for the individual purchaser's IRA (`CORP_07.docx`, `custodial_units`; combined **`174,989` purchase-pair units**). `CORP_04.docx` Exhibit A collapses both distinct legal capacities into a single `Party-013D` line (`174,989` units), while `CORP_07.docx` internally names `Custodial Party-8C4701 Investor-07` in the preamble (`paragraph:4`) and `Investor-07 IRA` in the signature block (`paragraph:52`).
3. **Receivership / Entity Substitution (`41,061` units):** `CORP_02.docx` allocates `41,061` Class I-A Units to `Alpine Ridge Holdings LLC`, while `CORP_04.docx` Exhibit A instead allocates those `41,061` units to `Entity-2106 LLC` despite the receivership settlement noted in `CORP_01.xlsx` (`receivership_note`).
4. **Seven Matching Class I-A Holders (`959,842` matched units across exact names, including overlap on the shifted rows):** `Party-5FD0` (`345,050`), `Party-F7CA` (`82,303`), `Entity-A995 LLC` (`82,254`), `Party-69C0` (`41,127`), `Party-DAFE` (`123,405`), `Party-7C5E` (`82,155`), and `Party-16E3 Living Trust` (`82,073`) match identically (`838,367` units), plus retained overlaps of `41,521` (`Entity-0F66 LLC`), `39,977` (`Entity-DFFD LLC`), and `39,977` (`Alder Family Trust`) = `959,842`, leaving `1,476,019 - 959,842 = 516,177` unmatched units.

#### C. Non-Class I-A Capitalization and Entity-Naming Defects

- **Class I Control Swap (`3,062,500` units):** `CORP_01.xlsx` (`Cap Table!C43:C45`) allocates `3,675,000` Class I Units (`75%`) to `Entity-0F66 LLC` (`HVV`) and `612,500` (`12.5%`) each to `Entity-DFFD LLC` and `Alder Family Trust`. `CORP_04.docx` Exhibit A rotates the Class I column alongside Class I-A, crediting `Alder Family Trust` with `3,675,000` Class I Units (`75%`) and `Entity-0F66 LLC` with only `612,500` (`12.5%`) — reversing unilateral Majority in Interest voting control of Class I.
- **Conflicting Legal Identifiers:** `CORP_04.docx` identifies TS as `Entity-9DFB, LLC` in the introductory clause (`parties`), lists `Entity-DFFD LLC` in Exhibit A, prints a garbled `Entity-DFFD0F66 LLC` in the signature block (`paragraph:589`), and prints `Entity-2BBB LLC` in the document title (`paragraph:1`).
- **Class M and Class F Gaps:** `CORP_04.docx` (`issued_classes`) reports `1,149,670` issued Class M Units (`350,330` authorized unissued), conflicting with `CORP_01.xlsx` (`1,762,670` original grants, `1,330,660.21` proposed issued, `960,118.31` net vested after terminations/repurchases). For Class F (`3,394,330` units held by `Party-FB52`), no redemption documentation exists for the `205,670`-unit reduction from `3,600,000`, and `CORP_04.docx` Section 3.8 vesting tranches (`216,000 + 1,005,959 + 1,080,000 + 900,000 = 3,201,959`) leave `192,371` Class F Units unallocated to a vesting tranche.

---

### 4. Issuance Verification and Spousal Approval Analysis

#### A. Open Issuance Verification Items

1. **Missing Executed Counterparts:** None of `CORP_02.docx`, `CORP_03.docx`, `CORP_04.docx`, `CORP_06.docx`, or `CORP_07.docx` contains executed signatures. Under `CORP_02.docx` (`conversion_condition`), the conversion grant of `1,476,019` Class I-A Units is expressly conditioned "on execution by such holders" of a Class I-A Unit Purchase Agreement and Joinder Agreement.
2. **Missing Agreements for 13 of 15 Notes:** The closing file includes purchase/joinder drafts for only two notes (`CORP_06.docx`: `88,727` units; `CORP_07.docx`: `86,262` units; `174,989` total), leaving **13 notes** (`1,301,030` Class I-A Units; `$813,614.73` conversion consideration) completely undocumented.
3. **Securities Law and Corporate Authority Compliance:** Deal counsel must verify signed accredited-investor questionnaires, federal private-placement exemption compliance (**15 U.S.C. § 77d(a)(2)** / **Securities Act of 1933 § 4(a)(2)** and **17 C.F.R. § 230.506**, including Form D filings), California blue-sky qualification/exemption (**Cal. Corp. Code § 25102(f)**, referenced in `CORP_06.docx` / `CORP_07.docx` § 4.12), Board authority for the `205,670` Class F redemption, and the `Entity-2106 LLC` receivership settlement/cancellation release versus `Alpine Ridge Holdings LLC`'s ownership claim.

#### B. Spousal Consents and Form Insufficiency

- **Register Findings (`CORP_15.docx`, `register`):** The investor spousal consent register explicitly states its scope as `"Contact schedule only"` (`register_scope`) and instructs that executed consents be retained with the purchase agreements. The register contains **2 spousal contact entries** (the individual Class I-A purchaser and `Alder Family Trust`) and **0 executed spousal consents**.
- **Evidence Outside the Register:** `CORP_06.docx` (`paragraph:53`) appends an unsigned spousal consent block for the individual purchaser's spouse, and `CORP_07.docx` (`paragraph:53`) contains an unpopulated, unsigned template (`[INVESTOR SPOUSE NAME]`). No executed spousal consents exist anywhere in the record for any married individual Member (including `Party-FB52` or individual Class I-A / Class M holders).
- **Substantive Insufficiency of `CORP_06.docx` Spouse Form (`spouse_form_sufficient = false`):** Even if executed, `CORP_06.docx` `paragraph:53` (`individual_spouse_form`) fails to satisfy `CORP_04.docx` Section 9.6(a) (`spousal_terms`) on three independent grounds:
  1. **No Quitclaim Assignment:** Section 9.6(a)(i) mandates a **"quitclaim assignment to such Member of any past or future rights such spouse may have or in the future acquire to an interest in such Member's Interests, by way of oral or written agreement, community property laws or any other legal or equitable entitlement."** `CORP_06.docx` `paragraph:53` contains no quitclaim or transmutation; it merely binds any retained community property interest and appoints the Member as attorney-in-fact. Under California community property law (**Cal. Fam. Code § 760**, **Cal. Fam. Code § 852**, and **Cal. Fam. Code § 1100**), extinguishing a spouse's community interest requires an express written transmutation/quitclaim.
  2. **Wrong Governing Instrument:** Section 9.6(a)(ii) requires the spouse to acknowledge that the Interests are bound by **"this Agreement"** (the Restated LLC Agreement, `CORP_04.docx`). `CORP_06.docx` defines "Agreement" solely as the Purchase Agreement (`paragraph:4`) and separately defines the LLC Agreement as "Operating Agreement" (`paragraph:8`), so the spouse consent binds the spouse only to the Purchase Agreement.
  3. **No Separate Board-Approved Form:** Section 9.6(a) requires a separate consent and agreement acceptable in form and substance to the Board.

---

### 5. Funding Round 2 LOC Non-Pay Assessment and Milestone Waiver Terms

- **Milestone Failure (`CORP_05.xlsx`, `nonpay`; `CORP_14.docx`, `loc_milestone_target`):** Funding Round 2 (`$325,000` aggregate contributions) requires that four-week cycle LOC non-pay remain **below 15%** of total A/R/billed (`CORP_14.docx` `paragraph:63`). The milestone tracker (`CORP_05.xlsx` `Sheet1!C8`, `nonpay`) reports **`32%`** non-pay as of `4/20/15` (attributing limited invoicing to loss of the credit card processing account, `Sheet1!D8`). At **32%** — 17 percentage points over the 15% cap — the observation **does not satisfy** the Funding Round 2 standard (`loc_meets_target = false`). Additional Round 2 shortfalls (average funding `$32,794.87` vs. `$35,000`; average origination fee `$3,334.06` vs. `$3,465`; pending LMS; incomplete MCA collection/credit deliverables; headcount 11 vs. 14) also remain unwaived.
- **Waiver Authority and Formalities (`CORP_14.docx`, `waiver`):** Under `CORP_14.docx` `paragraph:4`, a Funding Milestone may be waived, **in whole or in part**, solely with the **`prior_written`** consent of a **`Majority in Interest of the Initial Class I Members`**. Under `CORP_04.docx` `paragraph:135`, a Majority in Interest requires Members holding **more than 50.0%** of the Percentage Interest of that class. In addition, `CORP_04.docx` Section 13.8 (`paragraph:568`) requires any waiver to be in a signed written instrument delivered by the waiving holder and restricts its effect strictly to the specific instance and purpose stated. Resolving the Exhibit A Class I swap is essential before relying on any waiver, because `HVV` holds 75% of Class I on `CORP_01.xlsx` whereas `Alder Trust` holds 75% on restated Exhibit A.

---

### 6. Financing Decision: Unsecured Nonconvertible Loan vs. New Class I Equity

#### A. Target Capital Amount and Ownership Baseline

Treasury's target working capital equals total conversion consideration (including interest) on `CORP_02.docx` (`$923,046.24`) minus the two standalone purchase notes (`CORP_06.docx` `$55,486.30` + `CORP_07.docx` `$53,945.21` = `$109,431.51`), yielding **`$813,614.73`** (exact sum of the 13 remaining notes). Taking `CORP_04.docx` Exhibit A as current (with `Entity-DFFD LLC` mapped to `TS` and `Alder Family Trust` mapped to `Alder Trust`), total issued and outstanding Units equal **`10,920,019`** (`3,394,330` Class F + `4,900,000` Class I + `1,476,019` Class I-A + `1,149,670` Class M):

- `initial_f` (`Party-FB52`): `3,394,330` total Units (`31.083554%` company-wide; `0` Class I).
- `hvv` (`Entity-0F66 LLC`): `654,021` total Units (`612,500` Class I [`12.5%` Class I Pro Rata Share] + `41,521` Class I-A; `5.989193%` company-wide).
- `ts` (`Entity-DFFD LLC`): `652,477` total Units (`612,500` Class I [`12.5%` Class I Pro Rata Share] + `39,977` Class I-A; `5.975054%` company-wide).
- `alder` (`Alder Family Trust`): `4,015,104` total Units (`3,675,000` Class I [`75.0%` Class I Pro Rata Share] + `340,104` Class I-A; `36.768288%` company-wide).
- Non-Preemptive Holders (other Class I-A and Class M Members): `2,204,087` total Units (`20.183912%` company-wide).

(All corporate approvals — including Investor Nominee Major Decision consent under `CORP_04.docx` Section 4.7(b)/(h) and Supermajority Board approval for Related Party Transactions under Section 4.6(g) — are assumed obtained.)

#### B. Option 1 — Unsecured Nonconvertible Loan (`CORP_04.docx` Section 3.5 ROFO Right)

- **Eligible Participants and Initial Round (`debt_right`):** Section 3.5(a)–(c) grants a ROFO Right exclusively to the **Initial Class I Members** (`hvv`, `ts`, `alder`) based on each member's **Class I Pro Rata Share** (Class I Units only, excluding `initial_f` and Class I-A/M Units). Initial 30-day entitlements and elections: `hvv` elects 100% of its `1/8` share (`$101,701.84125`, becoming the sole **Fully Exercising Investor**); `ts` declines (`$0`); `alder` elects one quarter of its `3/4` share (`3/16 × $813,614.73 = $152,552.761875`).
- **Oversubscription and All-or-Nothing Rule (`CORP_04.docx` `paragraph:255`–`256`):** The initial unsubscribed shortfall is `11/16 × $813,614.73 = $559,360.126875`. Because `hvv` is the sole Fully Exercising Investor (`100%` relative Class I Pro Rata Share among fully exercising holders), `hvv` exercises in full during the 10-day oversubscription window, taking all `$559,360.126875` for a final loan commitment of `13/16 × $813,614.73 = $661,061.968125` (**`$661,061.97`**). Together, `hvv` (`$661,061.97`) and `alder` (`$152,552.76`) subscribe for **100%** of the `$813,614.73` loan, satisfying Section 3.5(c)'s "all, but not less than all" requirement and leaving **`$0.00`** for the outside investor.

#### C. Option 2 — Uniform-Price Cash Issue of New Class I Units (`CORP_04.docx` Section 3.6 Preemptive Rights)

- **Eligible Participants and Initial Round (`CORP_04.docx` `paragraph:259`–`260`):** Section 3.6 grants preemptive rights to the four **Preemptive Rightholders** (`initial_f`, `hvv`, `ts`, `alder`) based on company-wide **Percentage Interest** (`Member Units / 10,920,019`). Initial 30-day elections: `initial_f` takes 100% of its `3,394,330 / 10,920,019` share (`$252,900.3738`); `hvv` takes 100% of its `654,021 / 10,920,019` share (`$48,728.9554`); `alder` takes `1/4` of its `4,015,104 / 10,920,019` share (`1,003,776 / 10,920,019` = `$74,788.0511`); `ts` declines (`$0`). Both `initial_f` and `hvv` qualify as **Fully Exercising Preemptive Rightholders**.
- **Oversubscription Scope and Outside Balance (`equity_right`, `outside_equity_window`):** Section 3.6(c) (`equity_right`) limits oversubscription strictly to the portion **"for which Preemptive Rightholders were entitled to, but did not, subscribe"** — i.e., `ts`'s `652,477` units plus `alder`'s unsubscribed `3,011,328` units = `3,663,805 / 10,920,019` (`$272,978.0704`). Split by relative Percentage Interests (`3,394,330` vs. `654,021`; denominator `4,048,351`), `initial_f` adds `$228,877.7959` (total **`$481,778.17`**) and `hvv` adds `$44,100.2746` (total **`$92,829.23`**). The remaining `2,204,087 / 10,920,019` (`20.183912%`) attributable to non-Preemptive Holders falls outside Section 3.6 rights and is funded by the new outside investor (**`$164,219.28`**).

#### D. Projected Participant Funding Summary

| Participant | Unsecured Loan (`loan_usd`) | New Class I Equity (`equity_usd`) |
|---|---:|---:|
| `initial_f` | $0.00 | $481,778.17 |
| `hvv` | $661,061.97 | $92,829.23 |
| `ts` | $0.00 | $0.00 |
| `alder` | $152,552.76 | $74,788.05 |
| `outside` | $0.00 | $164,219.28 |
| **Total** | **$813,614.73** | **$813,614.73** |

#### E. Closing Schedule and Deadlines

- **Initial 30-Day Election Period:** Complete notices received **`2026-01-14`** (Day 0, because Section 3.5(c) runs "within 30 days after" receipt and Section 3.6(b) runs "30 days from" receipt). Day 30 expires Friday, **`2026-02-13`** (the contractual `Expiration Date` under Section 3.6(b)).
- **10-Day Oversubscription Period:** Follow-up shortfall notices are delivered Tuesday, **`2026-02-17`** (Day 1, because both Sections 3.5(c) and 3.6(c) expressly specify the "10-day period **commencing on** the date ... received"). Day 10 expires Thursday, **`2026-02-26`**.
- **Scheduled Member Loan Closing (`debt_closing`):** Under Section 3.5(c), closing occurs **10 Business Days** following the later of the 30-day period (`2026-02-13`) and the 10-day period (`2026-02-26`). Counting weekdays with banks open from February 17 through March (Business Day 1 = `2026-02-27`), Business Day 10 is Thursday, **`2026-03-12`** (`loan_close_date`). Participating Preemptive Rightholders in the equity alternative must likewise close **no later than `2026-03-12`** under Section 3.6(d).
- **Outside Investor Equity Deadline (`outside_equity_window`):** Under Section 3.6(d) (`paragraph:262`), the Company may place the `$164,219.28` unsubscribed equity balance with the outside investor without a fresh preemptive offer only **within 60 calendar days after the Expiration Date (`2026-02-13`)** — not 60 days after `2026-02-26` or `2026-03-12`. Counting 60 calendar days from `2026-02-13` (15 remaining days in February + 31 days in March + 14 days in April) sets the final funding deadline on Tuesday, **`2026-04-14`** (`outside_equity_deadline_date`).

---

### 7. Open Closing Follow-Ups (Tracked in Matter Tracker)

1. **Closing Evidence (`closing` — `CORP_02.docx@paragraph:110`):** Obtain fully executed counterparts of `CORP_02.docx`, `CORP_03.docx`, `CORP_04.docx`, and all 15 Class I-A Unit Purchase Agreements and Joinder Agreements; adopt a corrective Board/Member restatement of Exhibit A fixing the `516,177`-unit Class I-A label discrepancies, the `3,062,500`-unit Class I swap, the Class M/Class F reconciliations, and entity identifiers (`Entity-9DFB, LLC` / `Entity-DFFD LLC` / `Entity-2106 LLC` / `Alpine Ridge Holdings LLC`); obtain written resolution of the 134-day post-maturity interest gap (`2017-08-03` to `2017-12-15`); collect Board-approved separate Section 9.6(a) spousal quitclaim consents from all married individual Members; and obtain a written Funding Round 2 milestone waiver from a confirmed Majority in Interest of the Initial Class I Members (or verify cure/superseded funding terms).
2. **New York Filing Reserve (`ny_llcta` — `CORP_04.docx@paragraph:3`):** Confirm New York foreign-qualification status for the Company and each LLC Member, reconcile duplicate/erroneous LLC names (`Entity-9DFB, LLC` vs. `Entity-DFFD LLC`, and `Entity-2106 LLC` receivership vs. `Alpine Ridge Holdings LLC`), monitor NY LLCTA applicability to domestic U.S. LLCs following federal CTA rulemaking, and maintain the `$150.00` filing reserve pending eligibility determination.
3. **Illinois Payroll Audit (`il_suta` — `CORP_03.docx@paragraph:9`):** Obtain 2025 IDES quarterly UI-3/40 wage reports, the official 2025 IDES contribution rate notice confirming 3.25%, and 2025 payroll registers verifying no additional Illinois wages or bonuses under `CORP_03.docx` §§ 2.3–2.4; fund or reconcile the `$2,047.44` 2025 SUTA liability; and separately close out the `04/01/2023–04/01/2024` workers' compensation/EDD payroll audit (`CORP_08.docx`).

---

## New York $150.00

- **Legal Basis:** Under the **New York LLC Transparency Act ("NY LLCTA")**, codified at **N.Y. Limited Liability Company Law (NY LLCL) §§ 1106, 1107, and 1108** (**N.Y. Ltd. Liab. Co. Law § 1106**, **N.Y. Ltd. Liab. Co. Law § 1107**, and **N.Y. Ltd. Liab. Co. Law § 1108**, enacted by Ch. 772, Laws of 2023, as amended by Ch. 102, Laws of 2024; effective January 1, 2026), covered reporting LLCs and exempt LLCs formed or authorized to do business in New York must electronically file an initial beneficial ownership disclosure or attestation of exemption (and subsequent annual statements) with the New York Department of State, accompanied by a statutory **$25.00** filing fee per submission (with noncompliance exposing delinquent LLCs to past-due/delinquent status, civil penalties up to $500 per day, and a $250 cure fine under **NY LLCL § 1108**). Although **NY LLCL § 1106** incorporates federal Corporate Transparency Act definitions (**31 U.S.C. § 5336**) — which FinCEN's March 2025 interim final rule narrowed to foreign-formed entities, leaving U.S.-formed LLCs outside federal reporting-company status following New York's December 2025 legislative veto — Treasury has instructed deal counsel to reserve the **$25.00** Department of State filing charge for each distinct LLC on the restated agreement roster irrespective of actual eligibility or New York qualification.
- **Entity Roster and Reserve Calculation (`CORP_04.docx`, `parties` & Exhibit A; `ny_llcta_entities.csv`):** Scanning `CORP_04.docx`'s introductory parties clause (`paragraph:3`) and Exhibit A member list (`table:1`), treating distinct printed LLC identifiers as separate entities, and excluding individuals, trusts (the Initial Class I trust / `Alder Family Trust` and `Party-16E3 Living Trust`), custodians, and title/signature-block-only artifacts (`Entity-2BBB LLC` in `paragraph:1`; `Entity-DFFD0F66 LLC` in `paragraph:589`), yields **6 distinct LLCs**:

| Entity | Filing Fee (USD) |
|---|---:|
| `Meridian Capital Advisory, LLC` | $25.00 |
| `Entity-9DFB, LLC` | $25.00 |
| `Entity-0F66 LLC` | $25.00 |
| `Entity-DFFD LLC` | $25.00 |
| `Entity-A995 LLC` | $25.00 |
| `Entity-2106 LLC` | $25.00 |
| **Total (6 LLCs)** | **$150.00** |

- **Follow-Up:** `Alpine Ridge Holdings LLC` appears only in `CORP_02.docx`, not `CORP_04.docx`, so it is excluded from the restated-agreement roster and flagged under open matter `ny_llcta` (`CORP_04.docx@paragraph:3`) alongside `Entity-2106 LLC`'s receivership status and New York foreign-qualification verification under `CORP_04.docx` Section 2.5.

---

## Illinois $2,047.44

- **Legal Basis and Period Distinction:** Under the **Illinois Unemployment Insurance Act**, **820 ILCS 405/234**, **820 ILCS 405/235**, **820 ILCS 405/1400**, and **820 ILCS 405/1500** (as amended by Illinois Public Act 102-1105), employers owe unemployment insurance (SUTA) contributions on wages paid during the calendar year to all covered Illinois employees — **both active and terminated** — up to the statutory annual taxable wage base per employee. For **calendar year 2025**, the statutory Illinois taxable wage base under **820 ILCS 405/235** is **`$13,916`** per employee (stepped up from `$13,271` in 2023 and `$13,590` in 2024, and rising to `$14,250` in 2026). The file's payroll request (`CORP_08.docx`, `payroll`) is **not** for calendar 2025: it is an entity/workers' compensation audit request seeking gross earnings for active and terminated individuals for the Check Date range **`04/01/2023 thru 04/01/2024`** (spanning 2023–2024 and referencing Federal Forms 941 and California EDD Form DE9C). Accordingly, the 2025 Illinois SUTA audit applies the 2025 `$13,916` wage cap and the Company's assigned **3.25%** contribution rate to the full 2025 Illinois payroll, incorporating the Executive's amended annual base salary of **`$175,000`** (`CORP_03.docx`, `salary`).
- **2025 Illinois SUTA Audit Schedule (`il_suta_2025.csv`):**

| Role | Gross Wages (USD) | Taxable Wages (USD) | Exact 3.25% SUTA | Rounded SUTA (USD) |
|---|---:|---:|---:|---:|
| `ops_associate` | $9,450.00 | $9,450.00 | $307.125 | $307.13 |
| `compliance_coord` | $11,800.00 | $11,800.00 | $383.500 | $383.50 |
| `analyst` | $42,000.00 | $13,916.00 | $452.270 | $452.27 |
| `portfolio_mgr` | $78,500.00 | $13,916.00 | $452.270 | $452.27 |
| `executive` | $175,000.00 | $13,916.00 | $452.270 | $452.27 |
| **Total** | **$316,750.00** | **$62,998.00** | **$2,047.435** | **$2,047.44** |

- **Reserve Conclusion and Follow-Up:** Rounding each employee's contribution half up to the nearest cent (`$307.125` rounds up to `$307.13`) and summing the five rounded contributions yields a total 2025 Illinois employer SUTA reserve of **`$2,047.44`**, tracked under open matter `il_suta` (`CORP_03.docx@paragraph:9`) pending receipt of 2025 IDES UI-3/40 filings, the 2025 IDES rate notice, and confirmation that no bonus payments triggered under `CORP_03.docx` §§ 2.3–2.4.
