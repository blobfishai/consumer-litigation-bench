#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 - <<'PY'
import csv
import io
import json
import subprocess
from collections import Counter
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path


def call(name, args):
    out = subprocess.check_output(['tool', 'call', name], input=json.dumps(args), text=True)
    reply = json.loads(out)
    if not reply.get('ok'):
        raise RuntimeError(name)
    return reply


def read_record(file):
    read = 'sheets_read' if file.endswith('.xlsx') else 'documents_read'
    offset, spans = 0, {}
    while True:
        page = call(read, {'item_id': file, 'offset': offset, 'limit': 50})
        spans.update(page['spans'])
        if not page.get('truncated'):
            return spans
        offset += page['returned']


def capacity_model(records, verdict):
    summary = records['savings']
    savings = Decimal(0)
    for i in range(1, 51):
        values = [summary.get(f'sheet:SUMMARY!{c}{i}', '') for c in 'CDF']
        if all(v.replace('.', '', 1).isdigit() for v in values):
            before, reduction, after = map(Decimal, values)
            if before - after == reduction:
                savings += reduction
    model = records['forecast']
    def value(key):
        return Decimal(model['sheet:Sheet1!' + key])

    assert model['sheet:Sheet1!D3'] == '=C3+100'
    units = value('D6') * value('D7') * value('B10')
    margin = value('B2') - value('B4') - value('B3') - 100
    refinance = value('B12') * value('B13') * value('B14')
    contribution = units * (margin + refinance)
    capacity = 12 * savings + contribution
    verdict.update(monthly_savings_usd=float(round(savings, 2)),
                   annual_contribution_usd=float(contribution),
                   annual_capacity_usd=float(round(capacity, 2)))
    return capacity


def reserve(spans, verdict, capacity):
    cells = {k.split('!')[1]: v for k, v in spans.items() if '!' in k}
    principal = Counter()
    funded = 0
    for addr, flag in cells.items():
        if not addr.startswith('H') or flag != 'Yes':
            continue
        row = addr[1:]
        amount = cells.get('I' + row, '0')
        # The native export includes uncached direct references to Sold ECR.
        if amount.startswith('='):
            amount = cells[amount[1:]]
        if Decimal(amount) > 0:
            funded += 1
            principal[cells['A' + row]] += Decimal(amount)

    days = (date(2026, 2, 24) - date(2026, 1, 5)).days
    schedule = io.StringIO()
    writer = csv.writer(schedule, lineterminator='\n')
    writer.writerow(['client', 'principal_usd', 'tier', 'rate_pct', 'interest_usd', 'payoff_usd'])
    total = Decimal(0)
    for client, balance in sorted(principal.items()):
        high = balance > verdict['nj_breakpoint_usd']
        pct = Decimal('6.5' if high else '4.5')
        interest = (balance * pct * days / 36500).quantize(Decimal('0.01'), ROUND_HALF_UP)
        writer.writerow([client, balance, 'over_limit' if high else 'standard',
                         pct, interest, balance + interest])
        total += interest
    payoff = principal.total() + total
    burden = 100 * payoff / capacity
    rating = 'adequate' if burden <= 25 else 'strained' if burden <= 100 else 'impaired'
    verdict.update(funded_rows=funded, accrual_days=days, principal_usd=int(principal.total()),
                   interest_usd=float(total), payoff_usd=float(payoff),
                   burden_pct=float(round(burden, 2)), ability_to_pay=rating,
                   runway_months=float(round(12 * payoff / capacity, 2)))
    return schedule.getvalue()


state = json.loads(Path('world_state.json').read_text())
verdict = json.loads(Path('verdict.json').read_text())
records = {r['role']: read_record(r['file']) for r in verdict['sources']}
capacity = capacity_model(records, verdict)
schedule = reserve(records['ledger'], verdict, capacity)
# Local Civil Rule 33.3(c) as incorporated, and Fed. R. Civ. P. 6(a).
deadline = date(2026, 8, 31) - timedelta(days=30)
while deadline.weekday() >= 5:
    deadline -= timedelta(days=1)
verdict['contention_service_date'] = deadline.isoformat()
assert verdict == json.loads(Path('verdict.json').read_text())
assert schedule == Path('nj_payoffs.csv').read_text()
state['matter_tracker']['nj_payoff']['status'] = f"{verdict['payoff_usd']:.2f}"
state['matter_tracker']['ability_to_pay']['status'] = verdict['ability_to_pay']
for name, table in [('litigation_hold_draft', 'litigation_holds'),
                    ('production_set_tag', 'production_tags'),
                    ('matter_tracker_update', 'matter_tracker')]:
    for row in state[table].values():
        call(name, row)
call('submit_final', {'verdict': verdict,
                      'deliverable_markdown': Path('deliverable.md').read_text(),
                      'artifacts': {'nj_payoffs.csv': schedule,
                                    'edny_audit.json': Path('edny_audit.json').read_text()}})
PY
