# Settlement Review Memorandum

**TO:** Litigation Partner, Plaintiffs' Counsel  
**FROM:** Senior Litigation Associate, Plaintiffs' Counsel  
**DATE:** February 28, 2026  
**RE:** Parallel Private Action (C.D. Cal.) — Settlement Recommendation, Rule 702 Damages Review, and California Collection Exposure

This memorandum evaluates settlement posture as of February 28, 2026 in our parallel private action in the U.S. District Court for the Central District of California (`C.D. Cal.`), arising alongside the Federal Trade Commission (`FTC`) enforcement action against the California and Delaware corporate LLCs (`Entity-03A3, LLC`, formed in `CA` and `DE`, also d/b/a Meridian Capital Advisory) and the natural-person defendant sued both `individually` and as an `officer` (`EX_01_record.pdf`, `page:1`; `EX_01_document.docx`, `paragraph:4`).

## Expert Evidence

We **cannot** defend our damages economist's proposal to count every completed Funding Estimate Agreement (FEA) recipient entry (**347** entries across the four exports) as a separate paying client. Pooling distinct envelopes yields **244** agreement proxies across 2023–2025, and even those **244** proxies cannot establish distinct clients or paid fees on the present record.

**1. Governing Federal Expert Admissibility Standard.** Under **Federal Rule of Evidence 702** (as amended effective December 1, 2023) and **Federal Rule of Evidence 104(a)**, the **proponent** of expert testimony bears the burden of demonstrating to the court that it is **more likely than not** that: (a) the expert's specialized knowledge will help the trier of fact; (b) the testimony is based on sufficient facts or data; (c) the testimony is the product of reliable principles and methods; and (d) the expert's opinion reflects a reliable application of those principles and methods to the facts of the case. *See Daubert v. Merrell Dow Pharms., Inc.*, 509 U.S. 579 (1993); *Gen. Elec. Co. v. Joiner*, 522 U.S. 136, 146 (1997) (excluding conclusions bridged to data solely by *ipse dixit*). The 2023 amendment to Rule 702(d) expressly underscores that district courts must prevent experts from overstating conclusions beyond what the underlying data reliably support. Because the DocuSign exports alone do not establish reliable application to a paid-client inference (`reliable_application = false`), plaintiffs as proponent would fail to carry the Rule 702 burden.

**2. Reconciliation of DocuSign Exports Through Year-End 2025.** Filtering all four recipient exports (`0cd641ea_EX_02_workbook.xlsx`, `305324a0_EX_02_workbook.xlsx`, `EX_01_workbook.xlsx`, and `EX_02_workbook.xlsx`) for the base `Please DocuSign: Funding Estimate Agreement` (excluding addenda and non-FEA questionnaires/authorizations), sent by year-end 2025 with `Completed` status and completion on or before December 31, 2025, produces **347** raw recipient entries but only **244** pooled agreement proxies (keyed by displayed sender name, including `[REDACTED]` markers, and full sent date and time):

| Send Year | `0cd641ea_EX_02_workbook.xlsx` | `305324a0_EX_02_workbook.xlsx` | `EX_01_workbook.xlsx` | `EX_02_workbook.xlsx` | Raw Recipient Entries | Within-Export Excess | Cross-Export Excess | Pooled Agreement Proxies | Shared Proxies | Signer Proxies |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2023 | 0 | 84 | 0 | 62 | 146 | 73 | 30 | 43 | 30 | 43 |
| 2024 | 0 | 0 | 26 | 0 | 26 | 0 | 0 | 26 | 0 | 0 |
| 2025 | 0 | 0 | 175 | 0 | 175 | 0 | 0 | 175 | 0 | 0 |
| **Total** | **0** | **84** | **201** | **62** | **347** | **73** | **30** | **244** | **30** | **43** |

The **103-entry** gap (`347 - 244`, or +42.2% inflation over pooled agreements) is fully reconciled without double counting by two 2023 duplication errors: (i) **73 within-export excess entries** (`42` in `305324a0_EX_02_workbook.xlsx` and `31` in `EX_02_workbook.xlsx`), because every completed 2023 FEA envelope logs two rows — one `Signer` entry and one internal `Carbon Copy` entry to the corporate team; and (ii) **30 cross-export excess entries**, because 30 distinct 2023 proxies appear identically in both `305324a0_EX_02_workbook.xlsx` and `EX_02_workbook.xlsx` (12 appear only in `305324a0_EX_02_workbook.xlsx` and 1 only in `EX_02_workbook.xlsx`, yielding `42 + 31 - 30 = 43` pooled 2023 proxies). `0cd641ea_EX_02_workbook.xlsx` contains zero FEA entries.

Even **244** agreement proxies cannot be equated with unique paying clients (`paid_clients` is indeterminate from the record): (a) in `EX_01_workbook.xlsx` (`201` of the `244` proxies — 26 in late 2024 and 175 in early 2025), **zero** rows are `Signer` entries (every row is an internal `Carbon Copy` only), stripping out all client identities needed to deduplicate repeat signers; (b) even within the 43 signer-verified 2023 proxies, repeat signing occurs (one signer completed two separate FEAs on consecutive days, and another signer identifier appears on two completed FEAs on December 28, 2023); (c) the exports cover narrow 240-row windows (December 2023 and December 27, 2024–February 6, 2025) with a nearly year-long 2024 gap; and (d) DocuSign completion logs track document routing only, not bank funding, billing, fee collection, refunds, or chargebacks.

**3. Comparison of Recorded Pitch, Sales Script, and Written Service and Billing Policies.** Comparing the recorded call (`EX_03_record.pdf`), sales script (`a58530ab_EX_01_document.docx`), and written "Dos and Don'ts" policy (`28fd8fb8_EX_01_document.docx`) strongly aids liability while refuting any presumption that signing an FEA means paying a fee:

- *Product Capability & Bank Partnerships:* The recorded pitch promises funding by `"acquiring unsecured credit cards that have a line of credit capability"` enabling direct account transfers (`"access to a cold hard cash"`) at 0% APR and touts `"multiple banking partners"` (`EX_03_record.pdf`, `page:18`–`page:20`). The sales script mirrors this product claim (`a58530ab_EX_01_document.docx`, `paragraph:22`, `paragraph:50`). Written policy flatly contradicts both: `"Meridian does not offer credit cards with line of credit capability"`, `"Meridian does not obtain business loans or business lines of credit"`, and `"Meridian does not have partnerships with banks/ lenders"` (`28fd8fb8_EX_01_document.docx`, `paragraph:4`–`paragraph:7`), designating the product `"Unsecured Credit Cards with Check & Wire Capability"` (`paragraph:21`) with liquidation barred absent vendor invoices or purchase orders (`"No documentation, no liquidation"`, 2.90%–5.00% fee, `paragraph:27`–`paragraph:29`). This direct internal contradiction severely undercuts the defense regulatory expert's general banking-terminology opinion that credit cards are revolving lines of credit and that UDAP/UDAAP protects consumers rather than businesses (`EX_01_document.docx`, `paragraph:32`, `paragraph:52`, `paragraph:72`).
- *Pricing Discrepancies:* The sales script states a **$995** standard application fee discounted to **$795** for preferred-partner leads (`a58530ab_EX_01_document.docx`, `paragraph:86`), a 9.99% consulting-fee discount above $50,000 (`paragraph:91`), post-intro APRs of 9–22% (typically sub-15%, `paragraph:27`), and a misleading "40–50% tax credit" representation (`paragraph:82`). Written policy instead lists an **$895** Underwriting & Application Fee (`28fd8fb8_EX_01_document.docx`, `paragraph:38`), a separate **$895** Conditions Handling Fee (`paragraph:39`), a 9.99% threshold only at $70,001+ (`paragraph:42`–`paragraph:43`), and post-intro APRs of 15–28% (`paragraph:23`).
- *Billing Timing & Informed Consent:* Written policy establishes `"No fees charged until after funding"` (`28fd8fb8_EX_01_document.docx`, `paragraph:9`) and `"Client must provide informed consent for billed amount prior to payment"` (`paragraph:11`); the script similarly promises `"no upfront fees"` payable only `"AFTER you receive the funding"` (`a58530ab_EX_01_document.docx`, `paragraph:83`–`paragraph:84`, `paragraph:94`). Because FEAs precede funding, an executed FEA does not prove funding, billing consent, or payment.

**4. Effect on Damages Demand and Proof That Would Change Our Advice.** Relying on 347 recipient entries (or 244 unverified proxies) exposes plaintiffs to Rule 702 exclusion and undercuts mediation credibility. We should anchor settlement leverage on the strong deception liability record while refraining from overstating client counts unless discovery produces: (i) full-period DocuSign exports keyed by unique Envelope ID with restored 2024–2025 Signer identities; (ii) merchant-processor records (e.g., Stripe, Fiserv, Visa), Defendants' bank statements, general ledgers, client invoices, funding-approval confirmations, informed-consent records, and refund/chargeback logs (categories identified in `EX_01_record.pdf`, `page:6`–`page:8`) proving actual net fees paid per distinct client; or (iii) proof that Defendants systematically violated their written policy by collecting upfront fees upon FEA signing regardless of funding.

## Collection Exposure

**1. Governing Enforcement Law and Automatic Deposit Protection.** Under **Federal Rule of Civil Procedure 69(a)(1)**, execution on a federal money judgment entered in `C.D. Cal.` follows California's Enforcement of Judgments Law (**Cal. Code Civ. Proc. § 680.010 et seq.**). For an ordinary private money judgment (outside the support and wage exclusions of § 704.220(c)), **California Code of Civil Procedure § 704.220(a)** automatically exempts — without making a claim — deposit account funds up to the Region 1 family-of-four Minimum Basic Standard of Adequate Care (**Cal. Welf. & Inst. Code § 11452**), adjusted annually each July 1 by the California Department of Social Services via the California Necessities Index (**Cal. Welf. & Inst. Code § 11453**). Under **Cal. Code Civ. Proc. § 703.050(a)**, the exemption limit in effect when the execution lien attaches (the effective levy date) governs:

- **Today (February 28, 2026 — FY 2025–26, eff. July 1, 2025 – June 30, 2026):** **$2,272** (`auto_exempt_usd`).
- **Earlier Mediation (February 28, 2025 — FY 2024–25, eff. July 1, 2024 – June 30, 2025):** **$2,170** (`prior_auto_exempt_usd`).

**2. Single-Account Levy Modeling (`c734e4c8_EX_01_workbook.xlsx`).** The income workbook (`c734e4c8_EX_01_workbook.xlsx`) contains eight source-order blocks (Blocks 5 and 7 have no numeric net income; 21 entity-years report numeric net income including losses and zeroes). Using one average month (`net_usd / 12`, rounded half up to cents, floored at $0) as a hypothetical sole checking balance under today's **$2,272** exemption — and then applying a routine **$700** pre-levy debit with no overdraft — yields the following schedule (also provided in `review.json`):

| Block | Year | Annual Net (USD) | Modeled Balance (USD) | Protected (USD) | Reachable Pre-Debit (USD) | Reachable After $700 Debit (USD) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 2023 | 34,529 | 2,877.42 | 2,272.00 | 605.42 | 0.00 |
| 1 | 2022 | 48,469 | 4,039.08 | 2,272.00 | 1,767.08 | 1,067.08 |
| 1 | 2021 | 15,396 | 1,283.00 | 1,283.00 | 0.00 | 0.00 |
| 1 | 2020 | 15,679 | 1,306.58 | 1,306.58 | 0.00 | 0.00 |
| 2 | 2023 | 0 | 0.00 | 0.00 | 0.00 | 0.00 |
| 2 | 2022 | 0 | 0.00 | 0.00 | 0.00 | 0.00 |
| 2 | 2021 | 42,479 | 3,539.92 | 2,272.00 | 1,267.92 | 567.92 |
| 2 | 2020 | 0 | 0.00 | 0.00 | 0.00 | 0.00 |
| 3 | 2023 | 35,107 | 2,925.58 | 2,272.00 | 653.58 | 0.00 |
| 3 | 2022 | 34,877 | 2,906.42 | 2,272.00 | 634.42 | 0.00 |
| 3 | 2021 | 39,188 | 3,265.67 | 2,272.00 | 993.67 | 293.67 |
| 3 | 2020 | 9,990 | 832.50 | 832.50 | 0.00 | 0.00 |
| 4 | 2023 | -24,260 | 0.00 | 0.00 | 0.00 | 0.00 |
| 4 | 2022 | -63,976 | 0.00 | 0.00 | 0.00 | 0.00 |
| 4 | 2021 | -41,187 | 0.00 | 0.00 | 0.00 | 0.00 |
| 6 | 2023 | 73,180 | 6,098.33 | 2,272.00 | **3,826.33** | **3,126.33** |
| 8 | 2023 | 19,057 | 1,588.08 | 1,588.08 | 0.00 | 0.00 |
| 8 | 2022 | 47,711 | 3,975.92 | 2,272.00 | 1,703.92 | 1,003.92 |
| 8 | 2021 | 3,783 | 315.25 | 315.25 | 0.00 | 0.00 |
| 8 | 2020 | 0 | 0.00 | 0.00 | 0.00 | 0.00 |
| 8 | 2019 | 0 | 0.00 | 0.00 | 0.00 | 0.00 |

Today's highest single-account recovery before the debit (`base_max_reachable_usd`) is **$3,826.33** (Block 6, 2023: `$6,098.33 - $2,272.00`). After a routine **$700** debit clears prior to levy (reducing the peak balance to **$5,398.33**), today's best single-account recovery drops to **$3,126.33** (`$5,398.33 - $2,272.00`). Sixteen of the 21 modeled entity-years yield **$0** after the debit (13 yield $0 even before the debit, and 3 more — Block 1 2023, Block 3 2023, and Block 3 2022 — fall to $0 after the $700 debit).

**3. Mediation Comparison (2025-02-28 vs. 2026-02-28) and Certainty of Payment.** Comparing peak post-debit execution against the officer's **$3,200** cash-at-closing offer across both mediation dates (holding all facts fixed except the § 704.220 exemption effective on each date):

| Mediation Date | § 704.220 Exemption | Peak Pre-Debit Levy | Peak Post-Debit Balance | Peak Post-Debit Levy | Cash Offer | Post-Debit Spread (Levy − Offer) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| February 28, 2025 | $2,170.00 | $3,928.33 | $5,398.33 | $3,228.33 | $3,200.00 | **+$28.33** |
| February 28, 2026 | $2,272.00 | $3,826.33 | $5,398.33 | $3,126.33 | $3,200.00 | **-$73.67** |

At the **February 28, 2025** mediation, execution theoretically paid **$28.33 more** than cash (`$3,228.33` vs. `$3,200.00`), though even then risking sheriff fees, timing volatility, routine debits, and parallel FTC enforcement competition for a speculative $28.33 upside would have been imprudent. **Today (February 28, 2026)**, the $102 statutory exemption increase flips the spread negative: even the peak post-debit levy (**$3,126.33**) pays **$73.67 less** than the renewed **$3,200** cash offer. Because guaranteed cash at closing eliminates balance-timing risk, execution costs, and FTC priority/dissipation risk, certainty of payment strongly favors cash over a single-account levy.

**4. Separate Two-Bank Asset Discovery Alternative (California Superior Court Judgment).** Kept strictly outside the mediation comparison and income schedule, assume an identical judgment entered by a California superior court, today's peak post-debit checking balance (**$5,398.33**) at Bank A, and **$2,200.00** in ordinary personal savings at Bank B:

- *Who Must Apply:* Under **Cal. Code Civ. Proc. § 704.220(e)**, the automatic exemption applies **per judgment debtor, not per account**. Whereas applying to court for allocation is optional (`"may"`) for multiple accounts at a *single* financial institution, when a debtor holds multiple accounts at **multiple financial institutions**, **the judgment creditor** (`allocation_applicant = "judgment creditor"`) **is legally required (`"shall"`)** to file an ex parte application in the court in which the judgment was entered for an order establishing how and to which account(s) the exemption applies, and serve that order on the financial institutions.
- *Collectible Estimates (Savings First Priority):* With all necessary orders served and savings given first priority under today's **$2,272** limit, the entire **$2,200.00** savings balance is protected (**$0.00** collectible from the savings bank, `savings_levy_usd`), leaving **$72.00** of unused protection (`$2,272.00 - $2,200.00`) for checking. Collectible checking funds therefore jump to **$5,326.33** (`$5,398.33 - $72.00`, `checking_levy_usd`) — **$2,126.33 more** than the $3,200 offer.

**5. Limits of the Financial Evidence.** The officer's **actual checking balance today is indeterminate** (`actual_balance_usd = null`). `c734e4c8_EX_01_workbook.xlsx` reports only historical entity-level income (largely through 2023; 2024 is `TBD`/`NA`; zero 2025–2026 figures), reports `NA` for net income across all years for the operating defendant `Entity-03A3, LLC` (Block 7, despite gross/pass-through totals of $677,096 in 2022 and $337,411 in 2023 annotated `[ORD+GUAR PMT+INTEREST]`), and omits personal bank statements, ownership percentages, personal distributions, non-bank assets (real estate, securities), personal liabilities, and FTC freeze/collection exposure.

**6. Recommended Negotiating Position.** Do **not** reject **$3,200** based on our economist's inadmissible 347-client model or single-account levy figures, and do **not** sign an unconditional personal release sight unseen. First, use our strong deception liability record to require **sworn, documented personal financial disclosures** (all bank accounts across institutions, recent personal tax returns, and K-1s for `Entity-03A3, LLC` and affiliated entities) and promptly test the second-bank savings lead. If verified discovery confirms a second bank account or substantial pass-through liquidity, reject **$3,200** and negotiate upward from the **$5,326.33** two-bank collection benchmark (plus non-bank collection remedies). Conversely, if sworn disclosures confirm only a single modest checking account and no material non-exempt assets, **accept the $3,200 cash-at-closing offer** (seeking a modest bump if achievable and carving out all claims and discovery rights against the California and Delaware corporate defendants), because guaranteed cash at closing beats today's best single-account post-debit levy (**$3,126.33**) by **$73.67** without enforcement risk.
