# Restitution Fund | Appellate attorney fees

**Privileged and confidential • Memorandum to the appellate partner • February 28, 2026**

Ask the Eighth Circuit to allow **$104,738.67** and deny any excess. The order awards 8% of cash collected on claims both issued and fully settled in 2022. Neither proposed accounting measure isolates those collections.

## Timing

**Objections were due Thursday, March 6, 2025, before midnight Central Time.** The December 31, 2022 balance sheet bears the print date 02/27/25 (`EX_01_record.pdf`, p. 1, heading). Movant filed on that print date, February 27, 2025. The CM/ECF notice to our registered counsel completed service the same day. [Fed. R. App. P. 25(b), (c)(2)(A), (c)(4)](https://www.law.cornell.edu/rules/frap/rule_25) and [8th Cir. R. 25A(e), (g)](https://www.ca8.uscourts.gov/sites/ca8/files/Eighth%20Circuit%20Local%20Rules%206.17.24.pdf#page=13).

[8th Cir. R. 47C(a)](https://www.ca8.uscourts.gov/sites/ca8/files/Eighth%20Circuit%20Local%20Rules%206.17.24.pdf#page=36) gives the fund 7 days after service to object. The 14 days after judgment apply to the fee motion itself. Rule 47C(a) shortens the ordinary 10-day response period under [Fed. R. App. P. 27(a)(3)(A)](https://www.law.cornell.edu/rules/frap/rule_27). Exclude February 27, count February 28 as day one and include the March 1–2 weekend. Day seven fell on March 6, a regular court day. Electronic service adds zero days because the three-day provision in Rule 26(c) excludes it. [Fed. R. App. P. 26(a)(1), (a)(4)(B), (c)](https://www.law.cornell.edu/rules/frap/rule_26). The exhibits do not establish whether we objected. If we missed the deadline, seek leave on a supported showing of good cause under Rule 26(b).

## Fee analysis

| Fee | Award (USD) |
| --- | ---: |
| Allowed fee | $104,738.67 |
| Net income fee | $228,372.28 |
| Operating cash flow fee | $136,314.33 |

**Reconciliation.** We checked `DateString` and `FullyPaidOnDate` for all 1,200 entries in `EX_01_structured.csv` (header at row 1, data at rows 2–1201). Of 200 claims issued in 2022, 23 lack a final-payment date (e.g., row 120), one closed in 2021 (row 701) and ten closed in 2023 (e.g., row 88). That leaves **166 qualifying claims**. As a cross-check, 169 claims settled in 2022, but three originated in 2021 (e.g., row 208).

We counted each row separately, including rows 864–865 despite their shared invoice number. We used both dates as printed, even where payment precedes issue (row 38). All 166 show PAID in `Status_1` and zero `AmountDue`. Each `Total` equals `AmountPaid` plus `AmountCredited`. For example, row 159 closed a $7,994.58 claim with $7,399.58 in cash and a $595.00 credit. Deducting $13,960.00 in noncash credits on 14 claims from $1,323,193.37 in face value leaves **$1,309,233.37 in cash**. The accompanying `collections.csv` groups the entries by issue month.

We applied 8% to each aggregate base and rounded each award half up to cents before subtracting the allowed fee. Concede the cash-based fee in full. Contest only the excess under whichever alternative movant presses.

- **Net income.** Contest **$123,633.61**. The 2022 profit and loss statement reports $2,854,653.53 in accrual earnings, including $910,267.00 of forgiveness income. That measure cannot establish cash receipts on qualifying claims (`2d740238_EX_01_record.pdf`, p. 1, Other Income - Forgiveness and Net Income).
- **Operating cash flow.** Contest **$31,575.66**. The 2022 cash flow statement nets operating inflows and outflows across the fund. Its $1,703,929.14 operating subtotal does not isolate receipts by issue and settlement year (`6c3f2eb8_EX_01_record.pdf`, p. 1, Net cash provided by Operating Activities).

The cash flow statement also reports $2,057,543.51 in ending cash, exceeding the balance sheet’s $1,238,223.44 in total assets (each p. 1). The exhibits do not explain this discrepancy. It does not affect the ledger calculation.

## Production

Federal common law governs this federal-question matter under [Fed. R. Evid. 501](https://www.law.cornell.edu/rules/fre/rule_501). **Withhold the covering request as privileged.** As described, the fund sought legal advice in confidence solely from trial and appellate counsel representing the same client. Including both lawyers preserved confidentiality. [United States v. Ivers, 967 F.3d 709, 715–16 (8th Cir. 2020)](https://ecf.ca8.uscourts.gov/opndir/20/07/191563P.pdf#page=7).

**None of the six attachments is privileged.** All six were ordinary business records before the fund sought advice. The underlying facts remain discoverable, and forwarding independently producible records to counsel adds no protection. [Upjohn Co. v. United States, 449 U.S. 383, 395–96 (1981)](https://supreme.justia.com/cases/federal/us/449/383/) and [Fisher v. United States, 425 U.S. 391, 403–04 (1976)](https://supreme.justia.com/cases/federal/us/425/391/).

We staged four files in full under FUND without objections. The demand covers the entire ledger, including claims excluded from the fee calculation, and all three 2022 statements identified above. The 2023 balance sheet (`EX_02_record.pdf`, p. 1) and 2023 profit and loss statement (`cd38d767_EX_02_record.pdf`, p. 1) remain untagged solely because they fall outside the requested reporting year. Nothing was sent.