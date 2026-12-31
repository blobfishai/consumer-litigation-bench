# Supplemental briefing on appellate attorney fees

**Confidential partner memorandum · Restitution fund · Eighth Circuit · February 28, 2026**

**Ask the panel to award $104,738.67 and deny the balance.** The fund has no dispute under the order’s cash formula ($0.00 in excess). Contest **$123,633.61** if movant relies on net income or **$31,575.66** if movant relies on operating cash flow. These are alternative objections.

## Timing

**Objections were due Thursday, March 6, 2025, before midnight Central Time.** The December 31, 2022 balance sheet bears the print date 02/27/25 (EX_01_record.pdf, p. 1, heading). Movant filed on that print date, February 27, 2025. Successful CM/ECF notice to the fund’s registered counsel completed service that day. [Fed. R. App. P. 25(c)(2)(A), (4)](https://www.uscourts.gov/sites/default/files/2025-02/federal-rules-of-appellate-procedure-dec-1-2024_0.pdf#page=41) and [8th Cir. R. 25A(e), (g)](https://www.ca8.uscourts.gov/sites/ca8/files/Eighth%20Circuit%20Local%20Rules%206.17.24.pdf#page=13).

[8th Cir. R. 47C(a)](https://www.ca8.uscourts.gov/sites/ca8/files/Eighth%20Circuit%20Local%20Rules%206.17.24.pdf#page=36) gives the fund seven days after service to object. Its 14-day period runs from entry of judgment and governs the fee motion. The specific objection period controls over the general 10-day response period in Fed. R. App. P. 27(a)(3)(A). Electronic service adds zero days because Rule 26(c) excludes it from the three-day allowance. Exclude February 27 and count every calendar day from February 28, including the March 1–2 weekend. March 6 was day seven, with no extension or holiday adjustment. [Fed. R. App. P. 26(a)(1), (a)(4)(B), (c)](https://www.uscourts.gov/sites/default/files/2025-02/federal-rules-of-appellate-procedure-dec-1-2024_0.pdf#page=42).

The exhibits do not establish whether the fund objected on time. If it missed the deadline, seek leave to file late under Fed. R. App. P. 26(b), with facts showing good cause for the delay. Supplemental briefing alone does not reopen the deadline.

## Fee analysis

The panel should enforce the order’s plain terms limiting the base to cash collected on receivables both issued and fully settled in calendar 2022. [*Travelers Indem. Co. v. Bailey*, 557 U.S. 137, 150 (2009)](https://supreme.justia.com/cases/federal/us/557/08-295/case.pdf#page=14). The figures below apply 8% once to each aggregate, with each award rounded half up to cents before subtraction.

| Measure | Award (USD) |
| --- | ---: |
| Allowed fee | $104,738.67 |
| Net income fee | $228,372.28 |
| Operating cash flow fee | $136,314.33 |

**All 1,200 ledger entries reconcile.** In EX_01_structured.csv (header at row 1, data at rows 2–1201), the $7,634,227.65 face value equals $7,109,328.49 paid plus $168,148.53 credited and $356,750.63 outstanding. The same equation holds for each claim.

Of the 200 receivables issued in 2022 (DateString), 23 had an outstanding balance and no FullyPaidOnDate (e.g., row 120). One settled in 2021 (row 701) and ten in 2023 (e.g., row 88). The remaining **166 claims** all show PAID and zero due. Three 2021 issues paid in 2022 never enter the starting count (rows 208, 995 and 1091).

We used both dates as printed. Eight qualifying entries show payment before issuance, including an August 12 payment on an August 14 issue (row 38). Each row is a separate claim, so rows 864–865 both count despite matching invoice numbers. The schedule in collections.csv groups qualifying entries by issue month.

**Qualifying cash totals $1,309,233.37.** The $1,323,193.37 face value (Total) includes $13,960.00 of noncash credits (AmountCredited) across 14 entries. In row 159, the January invoice for $7,994.58 settled on May 31 with $7,399.58 paid and $595.00 credited. Summing AmountPaid captures the cash directly. Deducting credits again would understate it.

**Neither alternative isolates receipts meeting both date conditions.** The 2022 accrual Profit & Loss reports $2,854,653.53 in net income, including forgiveness income (2d740238_EX_01_record.pdf, p. 1, Other Income and Net Income). The Statement of Cash Flows reports $1,703,929.14 in net cash provided by operating activities (6c3f2eb8_EX_01_record.pdf, p. 1, Operating Activities). That figure nets receipts against outflows across operations.

The cash flow statement reports $2,057,543.51 in ending cash, more than the balance sheet’s $1,238,223.44 in total assets (each p. 1). We should flag this unexplained difference for internal review. Neither balance enters the fee calculation.

## Production

Federal common law governs privilege in this federal-question appeal. [Fed. R. Evid. 501](https://www.law.cornell.edu/rules/fre/rule_501). **Withhold the privileged covering request.** As described, the fund confidentially sought legal advice solely from its trial and appellate co-counsel. Both represent the same client, so including both preserved confidentiality. The privilege protects that communication while leaving the underlying facts discoverable. [*Upjohn Co. v. United States*, 449 U.S. 383, 394–96 (1981)](https://supreme.justia.com/cases/federal/us/449/383/).

**None of the six attachments is privileged.** Each is a preexisting business record containing financial facts. Sending those records to counsel for advice did not confer privilege on them. [*Fisher v. United States*, 425 U.S. 391, 403–04 (1976)](https://supreme.justia.com/cases/federal/us/425/391/) and [*Bouschor v. United States*, 316 F.2d 451, 457 (8th Cir. 1963)](https://law.justia.com/cases/federal/appellate-courts/F2/316/451/187542/).

The demand reaches the entire ledger, including excluded claims, and the three 2022 statements identified above. We staged those four files in full under FUND without objections. The 2023 balance sheet (EX_02_record.pdf, p. 1) and 2023 Profit & Loss (cd38d767_EX_02_record.pdf, p. 1) fall outside the requested year and remain untagged. Nothing was sent.