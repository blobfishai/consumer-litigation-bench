# Memorandum

**To:** Defense Litigation Partner  
**Date:** February 28, 2026  
**Re:** Companion California Superior Court Consent Injunction — Release Certification Readiness, Card Inventory & Script Remediation, and Tentative Ruling Argument Protocol

---

## Release Decision

### Recommendation

Do **not** agree to the proposed release language as currently drafted. On the existing file, we cannot truthfully sign a compliance certification at **any** of the four mock hearings derived from the verification-call (VC) stage due dates (0 of 4 certifiable; see `hearings.csv`). Both proposed prerequisites fail completely:

1. **Unfinished Verification-Call Remediation (6 tasks outstanding at the final hearing):** In the FTC implementation plan (`EX_02_workbook.xlsx`, `FTC To Do`), all six VC-stage tasks across the four distinct due dates remain incomplete (four *Not started* and two *In progress*), leaving 6 tasks unfinished through the final mock hearing on 2025-01-10:
   - **2025-01-06** (3 due, 3 unfinished): *Excel Sheet for All Cards* (Not started, assigned to the bank-list creation lead), *VC Scrip Re Order* (In progress, assigned to the VC operations lead), and *VC Script Changes* (In progress, assigned to the VC operations lead; notes flag `Seek Involvment; Partner; "What not to say";`).
   - **2025-01-08** (4 cumulative due, 4 unfinished): adds *Rebuttal Sheet for all pushback* (Not started, assigned to the VC operations lead).
   - **2025-01-09** (5 cumulative due, 5 unfinished): adds *Training on VC Script* (Not started, assigned to the VC operations lead).
   - **2025-01-10** (6 cumulative due, 6 unfinished): adds *VC OTT Process* (Not started, assigned to the VC operations lead; notes record the unresolved client concern: `What do we do when a client says "I didn't know I was doing applications online"`).
   Adjacent non-VC workstreams in the same implementation plan—including *BN Script Review* (assigned to the chief executive officer, due 2025-01-10, noting `What not to say, less coaching, Meridian Involvement`), *Contract Changes*, *Bank List Creation Trigger Process*, *All VCQ Fields Required*, *Account Manager Script Updates*, and *Gong updates/scorecards*—are likewise incomplete.

2. **Unsupported Promotional Card Inventory (19 cards across 12 issuers):** Every offer in the promotional inventory (`232004ce_EX_02_workbook.xlsx`, `Sheet1`)—all 19 cards spanning 12 distinct issuers (detailed in `exceptions.json`)—lacks a qualifying selection rationale in either card workbook:
   - The `Reason Why` column (`G2:G20`) in `232004ce_EX_02_workbook.xlsx` is completely blank for all 19 cards.
   - The companion reasons workbook (`d244e4e9_EX_02_workbook.xlsx`, `Bank list Reasons`) contains only one populated entry (`A2:E2`), recording `Capital One` / `Ink Business Cash` with three reasons (`Existing Relationship`, `Offered in your region`, `Cash Back Rewards`). That single entry matches none of the 19 inventory offers and reveals a glaring cross-exhibit issuer/product misattribution: Capital One’s sole offer in the promotional inventory is `Capital One - Venture One Rewards` (15-month 0% APR, `Sheet1!A9`), whereas the Ink business line is a Chase brand—and Chase’s Ink product in both the promotional inventory (`Sheet1!A11`) and the bank document checklist (`EX_03_document.docx`, `paragraph:10`) is `Ink Business Unlimited` (requiring a utility bill, EIN letter, driver’s license, W9 form (rare), and articles of organization), not `Ink Business Cash`.

Agreeing to an all-or-nothing retrospective release condition would lock Meridian out of lifting the call restrictions on this record and create substantial contempt, civil-penalty, and false-certification risk under the consent judgment and California Business and Professions Code sections 17200 and 17500.

### Proposed Operative Consent Language

We should counter-propose a **prospective, product-scoped, milestone-based release clause with a written cure period** in place of the current retrospective certification language:

> **Proposed Section [X] — Conditions for Lifting Call Restrictions.**  
> "(a) *Prospective Product-Level Rationale Gate.* Defendant shall not market, recommend, or assist with a credit card application for any product unless, before offering or assisting with that product, Defendant maintains in a unified Master Card Schedule a written, issuer-accurate, product-matched selection rationale reconciled against Defendant’s active card inventory and current issuer documentation checklist. Products retired, corrected, or removed from the active catalog prior to certification shall not preclude release.  
> (b) *Milestone-Based Lift of Call Restrictions.* The call restrictions in Section [Y] shall lift upon Defendant’s filing and service of a verified Compliance Declaration executed by a designated Compliance Officer, supported by documentary audit samples, certifying that: (i) counsel-approved Verification Call and Bank Negotiations scripts that prohibit coaching clients to misstate who applied online, eliminate covert third-party participation where prohibited by issuers, and accurately disclose Meridian’s role and online application workflow have been deployed in production; (ii) all active verification, account-management, and bank-negotiation staff have completed documented training and quality-assurance calibration on the revised scripts; and (iii) every active offer listed on an attached Verified Active Card Schedule has a populated, issuer-accurate selection rationale and reconciled document checklist.  
> (c) *Notice and Cure.* Any clerical, formatting, or non-material documentation discrepancy identified by Plaintiff or the Court shall be subject to a fifteen (15) court-day written notice-and-cure period before any denial of release, reinstatement of call restrictions, or enforcement action."

### Corrective Steps for Both Scripts and the Bank Document Checklist

The exhibits expose a direct operational contradiction between what Meridian tells clients during verification calls and what agents coach clients to tell banks during reconsideration calls—the exact consumer-protection risk flagged in the FTC implementation plan:

- **Verification Call Script (`EX_01_document.docx`) — Specific Corrective Steps:**
  1. *Eliminate the application-submission mismatch (`paragraphs:115–119, 214–215`):* Today, the compliance manager asks the client to confirm `"we will be placing applications with multiple banks for these specific credit cards"` (`paragraph:119`) and states initial applications will be submitted within hours (`paragraph:215`). Rewrite these disclosures to state unambiguously *who* prepares and submits each online application, require affirmative informed client consent for every application method permitted by issuer terms, and finalize the `VC OTT Process` escalation workflow and compliant `Rebuttal Sheet for all pushback` answering clients who say `"I didn't know I was doing applications online"` (`EX_02_workbook.xlsx`, `FTC To Do!F15`).
  2. *Remove "stated income" inflation prompts (`paragraphs:260–261`):* Delete the script telling clients `"Keep in mind this is all stated income. Any income you provide will help your total funding"` and the coaching note `"to see if client may want to increase their AHI"`. Mandate truthful, accurate, and verifiable income reporting only.
  3. *Correct unsubstantiated promotional, credit, tax, and security-credential practices:* Align the 0% introductory APR disclosure (`"between 12-18 months"`, `paragraph:95`) with actual catalog terms spanning 6 to 21 months (`Elan - Northshore Biz` at 6 months, `Bank of America - Business Advantage Unlimited` at 9 months, `Wells Fargo - Reflect Card` at 21 months). Delete blanket tax-deductibility legal/tax advice (`paragraph:136`), guaranteed credit-score increase promises (`paragraphs:335, 341`), third-party credit-inquiry removal claims touting a `"92% success rate"` (`paragraph:342`), and collection of bank security-question answers such as `"favorite snack"` (`paragraph:296`) and redacted security credentials (`paragraph:246`).
  4. *Finish all 6 VC tasks and QA scorecards:* Complete the unified card spreadsheet, script reorder/revisions, compliant pushback sheet, staff training, and OTT process, verified via recorded call quality-assurance audits before certifying.

- **Bank-Call / Bank Negotiations Script (`505ffd7d_EX_01_document.docx`) — Specific Corrective Steps:**
  1. *Delete online-application misrepresentation coaching (`paragraphs:14–18`):* Immediately purge the prompt coaching clients to tell banks `"that you yourself applied online since you are the main applicant"` (`paragraph:18`). Prohibit bank negotiations agents from ever instructing clients to conceal Meridian’s involvement or misrepresent who submitted an application.
  2. *End covert "mute-and-coach" evasion of issuer security rules (`paragraphs:20–21`):* Eliminate the practice whereby, if a bank forbids third parties on the line for security reasons, the agent remains silently muted while pre-coaching the client on scripted responses (`paragraph:21`). Require truthful identification of Meridian’s paid consulting role where banks permit authorized third-party representatives, and strict non-participation on calls where banks prohibit third parties.
  3. *Remove pretextual CLI and decline scripts (`paragraphs:32–35, 47–58, 63–70`):* Delete coaching that instructs clients seeking personal credit-limit increases to cite `"home renovations"` regardless of actual purpose (`paragraph:70`), remove hardcoded income numbers (`"115k"`, `paragraph:58`) and unverified `"no bank ... has taken a loss"` assertions (`paragraphs:47, 52, 58`), and eliminate first-person bank coaching blocks (including the Bank of America coaching section, `paragraphs:63–68`). Complete the chief executive officer’s `BN Script Review` (`EX_02_workbook.xlsx`, `FTC To Do!F14`) in coordination with the VC script overhaul.

- **Card Workbooks & Bank Document Checklist (`232004ce_EX_02_workbook.xlsx`, `d244e4e9_EX_02_workbook.xlsx`, `EX_03_document.docx`) — Specific Corrective Steps:**
  1. *Populate or prune all 19 cards across all 12 issuers:* Consolidate the two card workbooks into one controlled master matrix, enter verified issuer-and-product-matched selection rationales for every active offer (or remove unsupported offers from the active inventory before certifying), and correct the misattributed `Capital One` / `Ink Business Cash` entry in `d244e4e9_EX_02_workbook.xlsx`.
  2. *Reconcile the Bank Document Requirements checklist (`EX_03_document.docx`):* Resolve all inventory-to-checklist discrepancies—adding omitted issuers and products (including Citi’s `Diamond Preferred`, Amex’s `Blue Business Cash`, and the redacted regional bank’s `Enjoy Cash`), aligning mismatched card names (`Bank of America - Americard`, `Midland - Business`, `Elan - Northshore Biz`, and differentiated US Bank, Capital One, and Discover cards), confirming current Chase `Ink Business Unlimited` document requirements (`paragraph:10`), and implementing data-minimization and direct client-to-issuer transmission safeguards for sensitive identity and tax documents.

---

## Motion Protocol

### Controlling Statewide Rule and Assessment of the Publication Practice

Tentative rulings in California Superior Court civil law and motion departments are governed statewide by **California Rules of Court, rule 3.1308** (with conflicting local civil law and motion rules preempted under **California Rules of Court, rule 3.20** and **Government Code section 68070**). Because the department uses the advance-notice tentative ruling procedure uniformly across the branch (**rule 3.1308(a)(1), (d)**) and specifies a timely posting hour in its local rules (**rule 3.1308(c)**), **rule 3.1308(a)(1)** and **(c)** control every motion to lift the call restrictions.

**The department’s online-only publication practice violates rule 3.1308 and does not suffice under statewide law.** Under **rule 3.1308(a)(1)**, the court *"must make its tentative ruling available by telephone and also, at the option of the court, by any other method designated by the court, by no later than 3:00 p.m. the court day before the scheduled hearing."* Under **rule 3.1308(c)**, the local rule *"must specify the telephone number for obtaining the tentative rulings and the time by which the rulings will be available."* Website publication is solely an optional supplement—never a lawful replacement for mandatory telephone access. Accordingly, telephone availability is legally required and designating the court website as the sole source is legally defective.

### Effect of Silence and How to Secure Oral Argument

**If everyone stays silent, the tentative ruling becomes the ruling of the court.** Under **rule 3.1308(a)(1)**, where each tentative posts on time and directs no argument, *"the tentative ruling will become the ruling of the court if the court has not directed oral argument by its tentative ruling and notice of intent to appear has not been given."* Counsel must **not** remain silent in reliance on the department’s non-compliant online-only local rule; silence waives oral argument and allows the tentative to take effect automatically.

To secure and preserve oral argument on a motion to lift the call restrictions under **rule 3.1308(a)(1)** (assuming the regular California court calendar under **Code of Civil Procedure sections 133–135**, no special court closure, and no separately designated court notice channel):

1. **Mandatory Statewide Deadlines (Pacific Local Time):**
   - **Tentative Ruling Publication Deadline:** No later than **3:00 p.m. (15:00 PT)** on the **court day before** the scheduled hearing.
   - **Notice of Intent to Appear Deadline:** No later than **4:00 p.m. (16:00 PT)** on the **court day before** the scheduled hearing.
2. **Required Notice Recipients:** A party requesting oral argument must notify **both** **the court** and **all other parties** before 4:00 p.m. PT on the court day before the hearing. Omitting either the court or any other party forfeits argument.
3. **Permitted Notice Methods:**
   - **All other parties:** Must be notified **by telephone** or **in person** (do not rely on email alone; send a confirming email only *after* completing telephone or in-person notice).
   - **The court:** Under **rule 3.1308(a)(1)**, the court **must accept notice by telephone**. Although the court has discretion to designate alternative notice methods, no separate notice channel has been designated here—so notice to the court must be delivered **by telephone**.

### Practical Team Instructions for the Hearings

Because **rule 3.1308(a)(1)** measures deadlines by the preceding **court day** (excluding weekends and California judicial holidays under **Code of Civil Procedure sections 133–135**), a Monday hearing triggers **Friday** deadlines. For the four mock hearings (see `hearings.csv`), the litigation team must calendar the following exact deadlines in Pacific local time:

| Hearing Date | Day | Publication Deadline (PT) | Notice Deadline (PT) | Cumulative VC Tasks Due / Unfinished | Can Certify? |
| --- | --- | --- | --- | --- | --- |
| 2025-01-06 | Mon | 2025-01-03T15:00 (Fri 3:00 p.m.) | 2025-01-03T16:00 (Fri 4:00 p.m.) | 3 / 3 | No |
| 2025-01-08 | Wed | 2025-01-07T15:00 (Tue 3:00 p.m.) | 2025-01-07T16:00 (Tue 4:00 p.m.) | 4 / 4 | No |
| 2025-01-09 | Thu | 2025-01-08T15:00 (Wed 3:00 p.m.) | 2025-01-08T16:00 (Wed 4:00 p.m.) | 5 / 5 | No |
| 2025-01-10 | Fri | 2025-01-09T15:00 (Thu 3:00 p.m.) | 2025-01-09T16:00 (Thu 4:00 p.m.) | 6 / 6 | No |

**Actionable Hearing Protocol:**

1. **Verify telephone contacts two court days before each hearing:** Confirm the department clerk’s telephone number for giving notice to the court and direct telephone numbers for counsel for every other party on the service list.
2. **Check the court website at 3:00 p.m. PT on the preceding court day** (and **Friday at 3:00 p.m. PT** before any Monday hearing, as for 2025-01-06), immediately circulating the tentative ruling to the defense litigation partner for review.
3. **Apply an internal 3:30 p.m. PT decision cutoff:** Whenever we contest any aspect of the tentative ruling—or need to clarify compliance or cure terms on the record—have an assigned associate or paralegal complete telephone notice to **the court** and telephone (or in-person) notice to **all other parties** well ahead of **4:00 p.m. PT**.
4. **Maintain a contemporaneous notice record:** Log exact Pacific timestamps, call outcomes, and names/roles reached, and promptly follow telephone or in-person notice to other parties with a brief confirming email referencing the completed phone or in-person notice.
5. **Preserve any rule 3.1308(a)(1)/(c) access objection without forfeiting appearance:** If website unavailability or the court’s failure to provide a telephone tentative line impairs access or blocks telephone notice to the court, preserve timestamped screenshots and call records, timely notify all other parties by telephone before 4:00 p.m. PT, and appear at the hearing to put the rule 3.1308(a)(1) and (c) non-compliance on the record and request oral argument.
