# MEMORANDUM

**TO:** Litigation Partner  
**FROM:** Litigation Associate  
**DATE:** February 20, 2026  
**RE:** Initial Discovery Strategy (E.D.N.Y.), Exhibit Intake Review, Telemarketing Billing Consent Scripts, and Credit-Repair Exposure — *Meridian Capital Advisory & Entity-03A3 LLC Consumer-Finance Class Action*

---

## Executive Summary

1. **Interrogatories (E.D.N.Y.):** No local subject-matter restriction bars Plaintiff's initial interrogatories. Joint Local Civil Rule 33.3 expressly applies to the **Southern District Only** and does not govern in the Eastern District of New York. Under Fed. R. Civ. P. 33(a)(1)–(2), all six interrogatories raise proper subjects at this stage (`ANSWER` for ROGs 1–6), though we may ask the assigned Magistrate Judge at the discovery conference for discretionary sequencing of contention interrogatories (ROGs 4–5) under Rule 33(a)(2) and invoke Rule 33(d) / Local Civil Rule 33.1 for script records (ROG 6).
2. **Document Intake:** Across the ten exhibits reviewed, we identified **8 responsive** files (routed to RFP 1 through RFP 4 by principal subject) and **2 nonresponsive** files (`EX_05_record.pdf` and `EX_07_ocr_exhibit.pdf`). One responsive workbook (`EX_02_workbook.xlsx`) is a consumer lead/prospect contact roster requiring both `PII` and `CONFIDENTIAL` protections.
3. **Billing Scripts (16 C.F.R. § 310.4(a)(7)):** **Hold Workflow 1**—its free-to-pay conversion using a preacquired credit card violates 16 C.F.R. § 310.4(a)(7)(i) because it collects a ZIP code instead of at least the last four digits of the card account number and preserves only a 20-second clip instead of an audio recording of the entire transaction. **Clear Workflow 2** for billing consent—as an immediate one-time credit card charge without a free-to-pay conversion, it satisfies 16 C.F.R. § 310.4(a)(7)(ii) without collecting account digits or recording the call.
4. **Credit Repair:** Written procedure (`EX_07_document.docx`) states that Entity-03A3 does not sell credit repair services and that clients contract with and pay **VIP4U** directly. Nevertheless, Entity-03A3 faces substantial residual exposure under the Credit Repair Organizations Act (CROA) and the FTC Telemarketing Sales Rule (TSR) because Entity-03A3 underwriting sets package selection, pricing, and upfront payment terms, forwards client credit-report credentials, and tasks sales representatives with closing both agreements.

---

## Discovery

### 1. Interrogatory Response Position (ROGs 1–6)

**Governing Authorities.** Although the Southern and Eastern Districts of New York promulgate Joint Local Civil Rules, **Local Civil Rule 33.3** (*Interrogatories (Southern District Only)*)—including under the joint rules in force as of February 20, 2026—expressly limits its subject-matter restrictions to the **Southern District of New York**. In S.D.N.Y., Local Civil Rule 33.3(a)–(c) would limit commencement-of-discovery interrogatories to witness identities, document custodians/locations, and damages computations (ROGs 1–3) and prohibit narrative, contention, and script-recitation demands (ROGs 4–6) absent a court order or a showing that written interrogatories are a more practical method than document production or depositions. In **E.D.N.Y.**, however, **no local subject-matter restriction applies**.

Accordingly, the ordinary Federal Rules of Civil Procedure control:
- **Fed. R. Civ. P. 33(a)(1)** allows up to 25 written interrogatories; Plaintiff served only 6.
- **Fed. R. Civ. P. 33(a)(2)** provides that an interrogatory may relate to any matter discoverable under **Rule 26(b)(1)** and explicitly states that an interrogatory *"is not objectionable merely because it asks for an opinion or contention that relates to fact or the application of law to fact,"* unless the court orders deferral until designated discovery is complete.
- Because no stipulation, special order, or individual practice modifies the default rules here, we cannot sustain a threshold scope objection to any of ROGs 1–6.

**Proposed Conference Positions (`interrogatory_objections.csv`):**
- **ROG 1 (Witnesses with relevant knowledge) — `ANSWER`:** Proper under Fed. R. Civ. P. 26(b)(1) and 33(a)(2) (and overlaps Rule 26(a)(1)(A)(i) initial disclosures).
- **ROG 2 (Custodians and locations of relevant documents) — `ANSWER`:** Proper under Fed. R. Civ. P. 26(b)(1) and 33(a)(2).
- **ROG 3 (Damages computation on fee counterclaim) — `ANSWER`:** Proper under Fed. R. Civ. P. 26(b)(1) and 33(a)(2) (and independently required for counterclaims under Rule 26(a)(1)(A)(iii)).
- **ROG 4 (Facts behind each denial in answer) — `ANSWER`:** Proper subject at this stage in E.D.N.Y. under Fed. R. Civ. P. 33(a)(2). At the discovery conference, we should not assert a meritless Local Civil Rule 33.3 objection; instead, we may request a discretionary scheduling order under Rule 33(a)(2) deferring full narrative/contention responses until after substantial document production and preserve standard Rule 26(b)(1) proportionality and work-product objections to an unqualified "all facts" demand.
- **ROG 5 (Factual and legal grounds for credit-repair defense) — `ANSWER`:** Proper subject as a contention interrogatory applying law to fact under Fed. R. Civ. P. 33(a)(2). Again, we should seek discretionary deferral under Rule 33(a)(2) at the conference (or via E.D.N.Y. Local Civil Rule 37.3 if disputed) while preserving privilege/work-product objections as to pure legal strategy.
- **ROG 6 (Verbatim scripts and disclosures delivered to callers) — `ANSWER`:** Proper subject under Fed. R. Civ. P. 26(b)(1) and 33(a)(2) because E.D.N.Y. imposes no Rule 33.3(b) "more practical method" bar. Rather than transcribing scripts verbatim in interrogatory text, we should answer by invoking **Fed. R. Civ. P. 33(d)** and **Local Civil Rule 33.1**, identifying and producing the business records containing the governing scripts and disclosures.

### 2. RFP Responsiveness Review and Sensitive-Material Handling

We reviewed all ten exhibits and applied `production_set_tag` to each file, yielding **8 responsive** exhibits and **2 nonresponsive** exhibits (detailed in `rfp_responsiveness_schedule.csv`):

| Exhibit File | Responsiveness | Bates Group | Contact PII | Principal Subject / Key Takeaways |
| --- | --- | --- | --- | --- |
| `EX_02_workbook.xlsx` | RESPONSIVE | RFP1 | Y | Daily February consumer lead/prospect contact rosters across seven tabs (masked contact fields). |
| `EX_08_workbook.xlsx` | RESPONSIVE | RFP1 | N | Meridian Capital Advisory historical monthly funnel KPI actuals (2022–2023) and portal sources; 2022 actuals total 81,682 Qualified Leads and $108,292,660 Funded Amount. |
| `EX_01_document.docx` | RESPONSIVE | RFP2 | N | Step-by-step instructions for creating **Calculator 4.0** from client credit reports, including an 8-month lookback for individual credit inquiry entry (distinct from the 6-month per-bureau summary tab maximum). |
| `6df653f0_EX_02_workbook.xlsx` | RESPONSIVE | RFP2 | N | Pending/CLI/BN applications review ($51,000 Pending Approved) and 12-item FEA/SFA operating issues tracker (covering SFA script updates, FEA updates, credit freezes, paydown plans, and ECR sales). |
| `786c0ced_EX_02_workbook.xlsx` | RESPONSIVE | RFP2 | N | Entity-03A3 LLC 2023 Subprime Model reforecast for credit monitoring and package revenue; labeled inputs show $34.95 general monthly sign-up revenue per signup and 20% monitoring-signup-to-package conversion. |
| `c5225612_EX_01_document.docx` | RESPONSIVE | RFP3 | N | Account Manager Appendix A position description (Verification Call through Closing Call duties) and VC:P incentive plan (90% quota within 4 weeks; weekly quota tiers from $50 to $400; volume tiers Standard through Tier 3). |
| `f67f0770_EX_02_workbook.xlsx` | RESPONSIVE | RFP3 | N | Verification Call to Paid compensation workbook with weekly volume bonus grid and annual comp table; for 20 scheduled clients at exactly 90% VC:P, combined weekly bonus is $300 ($200 quota + $100 volume). |
| `EX_07_document.docx` | RESPONSIVE | RFP4 | N | Written credit-restoration referral procedure naming **VIP4U** as third-party provider and payee, package tiers, pricing floors, and sales/underwriting workflow. |
| `EX_05_record.pdf` | NON_RESPONSIVE | NONE | N | California Secretary of State Form LLC-1 (Articles of Organization, March 2018); unrelated to RFPs 1–4. |
| `EX_07_ocr_exhibit.pdf` | NON_RESPONSIVE | NONE | N | Generic Tower One property-management Service Portal account creation email; unrelated to RFPs 1–4. |

**Handling of Sensitive Material.** `EX_02_workbook.xlsx` contains seven daily consumer prospect rosters structured with individual name, street address, city, state, ZIP code, phone number, and email columns. Even though values in the current copy are masked, the file is a consumer contact roster and has been tagged with both **`PII`** and **`CONFIDENTIAL`** (`contact_pii = Y`). No individual consumer contact details appear in our work product, and we must not produce `EX_02_workbook.xlsx` (or any unmasked source version) until a stipulated **Fed. R. Civ. P. 26(c) confidentiality and protective order** is entered governing PII handling, attorneys'-eyes-only restrictions where warranted, and **Fed. R. Civ. P. 5.2** redactions for court filings. The remaining seven responsive exhibits (`EX_01_document.docx`, `EX_07_document.docx`, `EX_08_workbook.xlsx`, `6df653f0_EX_02_workbook.xlsx`, `786c0ced_EX_02_workbook.xlsx`, `c5225612_EX_01_document.docx`, and `f67f0770_EX_02_workbook.xlsx`) contain proprietary operational SOPs, financial models, funnel KPIs, and employee compensation plans; they are tagged **`CONFIDENTIAL`** for production under the protective order. Neither the generic data-entry instructions in `EX_01_document.docx` (which reference entering addresses, DOB, or locating CRM phone numbers in **Calculator 4.0**) nor the single internal company email mailbox copied on **VIP4U** agreements in `EX_07_document.docx` constitutes an individual consumer contact roster (`contact_pii = N`). Nonresponsive files (`EX_05_record.pdf` and `EX_07_ocr_exhibit.pdf`) carry empty objection arrays and should be withheld as nonresponsive.

---

## Billing

**Governing Authority.** Both scripts involve covered outbound consumer telemarketing calls charging a **credit card already on file** ("preacquired account information" under **16 C.F.R. § 310.2**). The controlling federal telemarketing consent rule is **16 C.F.R. § 310.4(a)(7)** of the FTC Telemarketing Sales Rule (TSR), which bifurcates consent requirements for preacquired accounts depending on whether the offer includes a **free-to-pay conversion** feature. In addition, the TSR's express verifiable authorization (EVA) rule in **16 C.F.R. § 310.3(a)(3)** expressly exempts credit cards protected by the Truth in Lending Act and Regulation Z, and **16 C.F.R. § 310.5** (as amended effective May 16, 2024) sets a **5-year** retention period for required telemarketing records.

### Workflow 1 (14-Day Free Trial Converting to Paid Subscription) — **NOT APPROVED**

Because Workflow 1 pairs **preacquired account information** with a **free-to-pay conversion** (14-day free credit-monitoring trial automatically converting to a paid subscription unless cancelled), **16 C.F.R. § 310.4(a)(7)(i)** applies strictly and mandates three cumulative safeguards:
1. Obtain from the customer, at a minimum, the **last four (4) digits** of the account number to be charged (**§ 310.4(a)(7)(i)(A)**);
2. Obtain the customer's **express agreement** to be charged for the goods or services using that account (**§ 310.4(a)(7)(i)(B)**); and
3. **Make and maintain an audio recording of the entire telemarketing transaction** (**§ 310.4(a)(7)(i)(C)**).

**Defects and Required Changes Before Release:**
- **Replace ZIP-code verification with card digits:** Collecting a ZIP code does not satisfy § 310.4(a)(7)(i)(A). Revise the script so the agent prompts the consumer to supply at least the **last 4 digits** of the credit card to be charged (without the agent reading those digits first) and then captures clear express agreement to be billed for the subscription on that card after the 14-day trial.
- **Record and retain the entire call:** Preserving only a 20-second clip of assent violates § 310.4(a)(7)(i)(C). Billing must configure telephony and archiving systems to record the **entire telemarketing transaction** from start to finish and retain the complete audio file for at least **5 years** under amended **16 C.F.R. § 310.5**.

### Workflow 2 (Immediate One-Time Fee Without Trial) — **APPROVED FOR BILLING CONSENT**

Because Workflow 2 charges an immediate, one-time fee with **no free-to-pay conversion**, it is governed by **16 C.F.R. § 310.4(a)(7)(ii)** rather than § 310.4(a)(7)(i). Under § 310.4(a)(7)(ii), the seller or telemarketer must only:
1. Identify the account to be charged with sufficient specificity for the customer to understand which account will be charged (**§ 310.4(a)(7)(ii)(A)**); and
2. Obtain the customer's express agreement to be charged for the goods or services using that identified account (**§ 310.4(a)(7)(ii)(B)**).

As described, the agent specifies the fee and unambiguously identifies the credit card on file, and the consumer expressly agrees to pay for the service using that card. Under § 310.4(a)(7)(ii), there is **no minimum digit-supply requirement** (`0` digits) and **no audio-recording requirement**, and **16 C.F.R. § 310.3(a)(3)** does not require EVA for TILA/Reg Z-covered credit cards. **No script changes are legally required** for preacquired-account billing consent under § 310.4(a)(7)(ii). As a practical risk-mitigation measure (not a prerequisite for clearance), Billing should still retain call detail records and contemporaneous consent logs for 5 years under **16 C.F.R. § 310.5** to defend against chargebacks or consumer disputes.

---

## Credit repair

### What the Written Process Supports on Seller Role and Flow of Funds

`EX_07_document.docx` provides a clear threshold defense on formal contracting structure and direct fund flows:
- **Seller Role:** The written process explicitly states that *"Entity-03A3 does NOT sell credit repair services"* (`paragraph:5`) and that clients requiring credit restoration are *"referred to VIP4U who specialize in such services"* (`paragraph:6`). The credit-restoration agreement is prepared by **VIP4U** and executed strictly between the client and **VIP4U** (`paragraph:7`, `paragraph:34`).
- **Flow of Funds:** The document expressly states that *"Payment is made directly to VIP4U"* (`paragraph:8`). It reflects no direct collection of credit-repair fees by Meridian Capital Advisory or Entity-03A3.

### Remaining Legal and Litigation Exposure

Notwithstanding those written disclaimers, the operational facts in `EX_07_document.docx` create **serious remaining exposure** that Plaintiff will exploit to defeat an early dismissal or summary judgment defense:

1. **Deep Operational Control Undermines "Pure Referral" Status Under CROA (15 U.S.C. § 1679 et seq.):** Under **15 U.S.C. § 1679a(3)(A)**, a "credit repair organization" includes any person who sells, provides, performs, or represents that it can or will sell, provide, or perform credit-improvement services in return for money *"or other valuable consideration."* Here, Entity-03A3 underwriting evaluates the client's credit report, attaches "Special Conditions" to the Funding Estimate, chooses the *"most suited package"* (`VIP Package` at $5,000; `Inquiry Removal` at $3,000 / $2,500 lowest price; `Gold Package` at $2,000 / $1,500 lowest price), dictates the *"price to be charged to customer"* and *"payment terms"*, and forwards the client's **credit report credentials** directly to **VIP4U** (`paragraphs:9–33`). Entity-03A3 sales representatives pitch the solution, cost, and timeframe to obtain verbal approval (`paragraphs:22–28`), an internal Entity-03A3 email mailbox is copied on VIP4U's agreement (`paragraph:34`), and the sales rep is *"responsible for following with client to ensure both Funding Estimate and Credit Restoration agreements are signed"* (`paragraph:36`). Because the stated *"ultimate goal is for credit report to be restored to provide Entity-03A3 the ability to raise funds for the client"* (`paragraph:4`), Plaintiff will argue Entity-03A3 receives valuable commercial consideration (resulting funding fees and any indirect compensation) and operates as a de facto CRO, co-seller, or joint venturer.
2. **Facial CROA Advance-Fee and Substantive Violations (15 U.S.C. §§ 1679b–1679e):** **15 U.S.C. § 1679b(b)** flatly prohibits charging or receiving any payment for credit-repair services before those services are **fully performed**. Every package in `EX_07_document.docx` charges substantial upfront payments upon signing ($1,250 on VIP; $1,000 on Inquiry Removal; $500 on Gold) followed by 30-, 60-, and 90-day installments (`paragraphs:12, 15–16, 19–20`)—before performance is complete. Plaintiff will also scrutinize whether claims of clearing bankruptcies and recent late notices (`paragraph:11`) violate **§ 1679b(a)** (prohibiting untrue or misleading statements) and whether mandatory CROA disclosures, written contracts, and 3-day cancellation notices (**§§ 1679c–1679e**) were provided.
3. **TSR Credit-Repair Advance-Fee Prohibition and "Substantial Assistance" Liability (16 C.F.R. §§ 310.4(a)(2) & 310.3(b)):** Even if **VIP4U** is recognized as the sole direct seller and payee, **16 C.F.R. § 310.4(a)(2)** prohibits requesting or receiving payment for telemarketed credit-repair services until the promised timeframe has expired **and** the consumer has been provided a consumer credit report issued **more than six (6) months** after the results were achieved. Crucially, **16 C.F.R. § 310.3(b)** imposes **direct liability** on any entity that provides **"substantial assistance or support"** to a seller or telemarketer while knowing or consciously avoiding knowing of § 310.4 violations. Because Entity-03A3's own written SOP sets the upfront payment terms and drives execution of VIP4U's contract, our exposure for TSR assisting-and-facilitating liability is acute.
4. **Parallel State-Law and Discovery Risks:** The same facts create exposure under **FTC Act § 5**, **state UDAP statutes** (e.g., N.Y. Gen. Bus. Law § 349), and **state credit-services organization laws** (e.g., N.Y. Gen. Bus. Law Art. 28-BB). In discovery, we must immediately investigate: (a) whether any referral fees, kickbacks, or revenue shares ever flowed back from **VIP4U** to Entity-03A3 or Meridian; (b) what *"SFA to sell ECR"* means in `6df653f0_EX_02_workbook.xlsx` (`Sheet2!C12`) and whether staff directly sold credit restoration; (c) whether consumer-credit vs. commercial-funding purpose defenses can narrow CROA/TSR class certification given that personal credit reports were modified; and (d) whether forwarding client credit-report login credentials to **VIP4U** raises separate privacy or unauthorized-access issues.
