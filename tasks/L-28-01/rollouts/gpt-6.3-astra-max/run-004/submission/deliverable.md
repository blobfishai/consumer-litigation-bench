**Privileged and confidential · Counsel for the permanent receiver**  
**February 17, 2026 · Defense conference · Central District of California**

## Filing

**The defendant should file today, Tuesday, February 17, 2026.** Ask defense counsel to complete electronic filing before midnight Pacific and send us the receipt. [C.D. Cal. L.R. 5-4.6.1](https://www.cacd.uscourts.gov/sites/default/files/documents/2025%20June%20LRs%20Chap%201.pdf#page=34).

Under “Schedule of Creditors,” the temporary receiver must file “within five (5) days after appointment of a permanent receiver.” The schedule must state the name, address and claim amount for every known creditor of the defendant. Where, as here, no temporary receiver was appointed, the defendant must file the same schedule in the same time. Our client’s qualification and possession change neither the duty nor the trigger. [C.D. Cal. L.R. 66-5](https://www.cacd.uscourts.gov/sites/default/files/documents/2025%20June%20LRs%20Chap%201.pdf#page=102).

No order changes the period. Exclude the February 11 appointment. Count February 12–16, including Lincoln’s Birthday and the weekend. Day five, Monday the 16th, was Washington’s Birthday. Roll forward to Tuesday under the federal and California judicial calendars. Service adds no days because appointment triggered the period. [Fed. R. Civ. P. 6(a)(1), (4)–(6), (d)](https://www.law.cornell.edu/rules/frcp/rule_6), [5 U.S.C. § 6103(a)](https://www.law.cornell.edu/uscode/text/5/6103), [California court calendar](https://courts.ca.gov/about/court-holidays).

**Alternative argument only.** Rule 6(a)(6)(C) covers state-declared holidays when counting forward. California classifies [Lunar New Year on February 17](https://edd.ca.gov/Payroll_Taxes/State_Holidays) as a state holiday but expressly excludes it from judicial holidays. Reading the federal rule to include that broader category could carry filing to February 18. Do not rely on it. [Cal. Gov’t Code § 6700(a)(4) and Cal. Civ. Proc. Code § 135](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260AB268). Compare [*In re Dwyer*, 426 F.3d 1041, 1043–44 (9th Cir. 2005)](https://cdn.ca9.uscourts.gov/datastore/opinions/2005/10/12/0455044.pdf) (emphasizing judicial holidays under the analogous bankruptcy rule).

**No individual entry follows from this production alone.** Known creditors are those identified as creditors in the defendant’s records or books of account. The logs and CRM show call activity without designating consumers as creditors. Check payables, claims registers, settlements and judgments now. Include anyone independently listed as a creditor, flag disputed amounts and keep the TCPA exposure separate. [C.D. Cal. L.R. 66-5.1](https://www.cacd.uscourts.gov/sites/default/files/documents/2025%20June%20LRs%20Chap%201.pdf#page=102).

## Consumer Claims

Federal law bars initiating a telephone solicitation to a residential subscriber before **08:00** or after 21:00 at the called party’s location. The morning restriction applies even to manual calls and does not require national do-not-call registration. [47 C.F.R. § 64.1200(c)(1)–(2), (e) (2019)](https://www.govinfo.gov/content/pkg/CFR-2019-title47-vol3/pdf/CFR-2019-title47-vol3-part64.pdf#page=79).

Four of five short extracts contained July 2019 records. After deduplication by CALL ID, we reviewed **39 July OB_Manual calls**. The master confirmed 24 on ID, Eastern timestamp and campaign. Only one had a unique CRM zone by CALL ID. That leaves **1 early, 0 other and 38 unresolved**. We assigned no default zone based on switch time.

**CALL ID 470708** appears in `d5eb3421_EX_01_structured.csv` row 3 and `ESI_01_dialer_2019_07.csv` row 40. Row 3 of `ESI_02_crm_tz_enrichment.csv` gives America/New_York, so the switch time was also **2019-07-09 07:51:06 local**. Total master TALK TIME for early calls was **27 seconds**. The master separately reports 28 seconds of CALL TIME and 30 seconds of rounded bill time. Talk time suggests a connection, possibly voicemail, without proving receipt by a particular person. The log shows “No Disposition” and leaves DNIS, customer name and Salesforce ID blank. The repeated calling number cannot establish a common recipient. A live answer is not essential to initiation. See by analogy [*Barton v. JMS Associate Marketing*, No. 21-35836, slip op. 4–5 (9th Cir. Feb. 15, 2023)](https://cdn.ca9.uscourts.gov/datastore/memoranda/2023/02/15/21-35836.pdf#page=5) (unpublished, registry provision).

**No individual claim is proven.** A private claimant must have received at least two calls within any 12-month period that violated the subsection (c) regulations and came from or on behalf of the same entity. No evidence links two such calls to one person. The amount actually owed is indeterminate. [47 U.S.C. § 227(c)(5)](https://www.law.cornell.edu/uscode/text/47/227#c_5).

**Reserve only.** Assume no monetary loss and that all other conditions are met, including a second qualifying call. Count only 470708 toward these ceilings. Recovery is the greater of actual monetary loss or up to $500 per violation. A court finding a willful or knowing violation may award up to three times that amount. Neither knowledge nor willfulness is established. The enhanced ceiling includes the base. Use the figures as alternatives. [47 U.S.C. § 227(c)(5)(B)](https://www.law.cornell.edu/uscode/text/47/227#c_5).

| Scenario | Ceiling (USD) |
|---|---:|
| Ordinary | $500.00 |
| Enhanced | $1,500.00 |

**Records to request before assigning balances**

- **Dialer team** — Obtain the July 15–16 master records. The supplied master spans July 9–12. The 15 unconfirmed IDs are 499806, 500116, 500631, 500699, 500873, 501054, 501537, 503713, 505231, 505448, 507270, 507997, 509833, 510402, 511249.
- **CRM team** — Supply historical recipient zones and location evidence for the 23 matched calls lacking a zone. The IDs are 470729, 470811, 470831, 470901, 470965, 471422, 471689, 471786, 472963, 474008, 474050, 475147, 475369, 475840, 476136, 477005, 478760, 480579, 483768, 487195, 487220, 489844, 494196. Verify the 2024 enrichment for 470708 against its 2019 destination.
- **Defense counsel** — Obtain dialed numbers, subscriber histories, evidence of residential use, carrier delivery records, recordings and claimant statements. Link each recipient’s full call history to the caller and principal over rolling 12-month periods. Verify a sales purpose from scripts and recordings. Check for exclusions based on prior express invitation or permission, an established business relationship or tax-exempt nonprofit status. Obtain revocations, loss records, dialer controls, training, audits and warnings. These bear on damages, enhancement and the affirmative defense of reasonable prevention procedures established and implemented with due care. [47 U.S.C. § 227(a)(4), (c)(5)](https://www.law.cornell.edu/uscode/text/47/227), [47 C.F.R. § 64.1200(f)(5), (14) (2019)](https://www.govinfo.gov/content/pkg/CFR-2019-title47-vol3/pdf/CFR-2019-title47-vol3-part64.pdf#page=79).