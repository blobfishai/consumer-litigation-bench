import csv
import json
import re
import sys
from dataclasses import replace
from decimal import Decimal
from pathlib import Path

from lab_core.evaluation.custom_verifier_sdk import (
    CheckResult, VerifierContext, check_csv_rows, check_date_equiv, check_decimal_close,
    check_docx_work_product, check_pinpoint_citations, check_world_state,
    run_harbor_verifier,
)


def obj(x):
    return x if isinstance(x, dict) else {}


def same(x, y):
    if isinstance(y, list):
        return isinstance(x, list) and len(x) == len(y) and all(i in x for i in y)
    return type(x) is type(y) and x == y


def clean(x):
    return x.strip(' `*\n\t') if isinstance(x, str) else ''


def in_bounds(loc, sheets):
    if not sheets:
        return bool(re.fullmatch(r'(?:page|paragraph):[1-9][0-9]{0,2}', loc))
    sheet, _, area = loc.removeprefix('sheet:').partition('!')
    if not loc.startswith('sheet:') or sheet not in sheets:
        return False
    col, row = sheets[sheet]
    cells = area.split(':')
    return len(cells) <= 2 and all(re.fullmatch(r'[A-Z][1-9][0-9]{0,2}', c)
        and c[0] <= col and int(c[1:]) <= row for c in cells)


def headlines(title, value, words):
    forms = [w for z in (words, words.replace('hundred ', 'hundred and '))
             for w in (z, z.replace('-', ' '))]
    for cent in (0, -1, 1):
        n = Decimal(str(value)) + Decimal(cent)/100
        forms.extend([f'{n:,.2f}', f'{n:.2f}'])
    return [title + sep + pre + amount for amount in forms
            for sep in (' ', ' - ', ': ', ' | ', ' (', '–', '** ', '**: ', ' **', ' - **', ': **', '` ')
            for pre in ('$', '', 'USD ', 'USD $', '**$', '$ ', '`$', '*$')]


def grade_task(ctx: VerifierContext):
    checks = []
    v = ctx.read_submission_json()
    ws = ctx.world_state

    def gold(name):
        return json.loads((ctx.oracle_dir / (name + '.json')).read_text())

    g, policy = gold('verdict'), gold('controls')

    def test(i, name, errors):
        checks.append(CheckResult(name, f'IC{i}', not errors,
                                  got_summary=', '.join(errors) or 'ok',
                                  failure_category='mismatch' if errors else ''))

    for i, keys in {
        1: 'sources conflict_file funded_rows loan_fee_usd consulting_fee_usd monthly_savings_usd annual_contribution_usd',
        2: 'nj_rule nj_breakpoint_usd accrual_days principal_usd interest_usd payoff_usd',
        3: 'edny_limited answer_now',
        5: 'capacity_files annual_capacity_usd burden_pct runway_months ability_to_pay'
    }.items():
        for key in keys.split():
            x, y = v.get(key), g[key]
            if key.endswith(('_usd', '_pct', '_months')):
                tol = 0 if key == 'nj_breakpoint_usd' else Decimal('0.01')
                checks.append(check_decimal_close(key, f'IC{i}', x, y, abs_tol=tol))
            else:
                test(i, key, [] if same(x, y) else ['missing or incorrect ' + key])

    date_key = 'contention_service_date'
    checks.append(check_date_equiv(date_key, 'IC3', v.get(date_key), g[date_key]))

    path = ctx.submission_file('nj_payoffs.csv')
    pay, prices, errors = gold('payoffs'), {}, []
    try:
        with path.open(encoding='utf-8-sig', newline='') as fh:
            reader = csv.DictReader(fh)
            reader.fieldnames = [h.strip() for h in reader.fieldnames or []]
            rows = [r for r in reader if any(str(t or '').strip() for t in r.values())]
        if set(reader.fieldnames) != {'client', *next(iter(pay.values()))}:
            errors.append('payoff headers')
        prices = {(r.get('client') or '').strip(): r for r in rows}
        if len(rows) != len(pay) or prices.keys() != pay.keys():
            errors.append('client roster')
        amounts = {k: {a: v for a, v in r.items() if a.endswith('_usd')} for k, r in pay.items()}
        result = check_csv_rows('amounts', 'IC2', path, 'client', amounts)
        if not result.passed:
            errors.append(result.failure_category)
            errors.extend(m['row_key'] + '/' + m.get('col','missing') for m in result.details.get('mismatches', []))
    except Exception as exc:
        errors = [f'{type(exc).__name__}: {path.name}']
    test(2, 'client_schedule', errors)
    for client, row in pay.items():
        r = prices.get(client, {})
        errors = [] if (r.get('tier') or '').strip() == row['tier'] else ['tier']
        if not check_decimal_close('rate', 'IC2', r.get('rate_pct'), row['rate_pct'], abs_tol=0).passed:
            errors.append('rate_pct')
        test(2, 'pricing_' + client, errors)

    def unique(pairs):
        if len(dict(pairs)) != len(pairs):
            raise ValueError('duplicate JSON key')
        return dict(pairs)

    path = ctx.submission_file('edny_audit.json')
    try:
        audit = obj(json.loads(path.read_text(encoding='utf-8-sig'), object_pairs_hook=unique))
        errors = []
    except Exception as exc:
        audit, errors = {}, [f'{type(exc).__name__}: {path.name}']
    expected = gold('edny_audit')
    if audit.keys() != expected.keys():
        errors.append('request IDs')
    test(3, 'audit', errors)
    for k, row in expected.items():
        test(3, 'audit_' + k, [a for a, b in row.items() if not same(obj(audit.get(k)).get(a), b)])

    raw = v.get('citations')
    cites, refs, errors = [], {}, []
    files = {r['role']: r['file'] for r in g['sources']}
    for j, row in enumerate(raw if isinstance(raw, list) else []):
        c = obj(row)
        k, f, loc = (clean(c.get(t)) for t in ('claim_key', 'file', 'locator'))
        if not k or k in refs or f not in files.values():
            errors.append(f'citation {j+1} key/file')
            continue
        if not in_bounds(loc, policy['bounds'].get(f)):
            errors.append(k + '/locator')
            continue
        refs[k] = f + '@' + loc
        q = c.get('quote') if isinstance(c.get('quote'), str) else ''
        cites.append(dict(claim_key=k, file=f, locator=loc, quote=q))
        quote = ' '.join(q.casefold().split())
        if k in files and (f != files[k] or not all(t in quote for t in policy['tokens'][k])):
            errors.append(k + '/source or quotation')
    test(6, 'claim_links', errors + sorted(files.keys() - refs.keys()))
    grounded, _ = check_pinpoint_citations('pinpoints', 'IC6', cites, ctx.docs_dir,
        required_claims=set(files) | set(refs), opened_records=ctx.opened_records,
        enforce_claim_relevance=False, min_grounded=len(files))
    bad = grounded.details.get('bad_required', [])
    if bad:
        grounded = replace(grounded, got_summary=grounded.got_summary + ' ' + ', '.join(bad[:5]))
    checks.append(grounded)

    tags, links = policy['tags'], policy['tracker']
    checks.append(check_world_state('actions', 'IC4', ws, required_production_tag_ids=tags,
        required_hold_custodians=tags, required_tracker_fields=links))
    errors, scopes = [], set()
    for table, keys in [('production_tags', tags), ('litigation_holds', tags), ('matter_tracker', links)]:
        if not keys.keys() <= obj(ws.get(table)).keys():  # no tool removes an extra entry
            errors.append(table + ' IDs')
    test(4, 'tags_holds', errors)
    for role, f in files.items():
        applied = obj(obj(ws.get('production_tags')).get(f))
        errors = [a for a, b in tags[f].items() if not same(applied.get(a), b)]
        hold = obj(obj(ws.get('litigation_holds')).get(f))
        if hold.get('custodian_id') != f or hold.get('preservation_trigger_date') != '2026-01-05':
            errors.append(f + '/hold ID or date')
        s = hold.get('scope_summary')
        s = ' '.join(s.casefold().split()) if isinstance(s, str) else ''
        if len(s) < 15 or s in scopes:
            errors.append(f + '/scope length or uniqueness')
        scopes.add(s)
        test(4, 'handling_' + role, errors)
    statuses = dict(initial_answers=','.join(g['answer_now']), preservation='drafted',
                    ability_to_pay=g['ability_to_pay'])
    errors = []
    for key, role in links.items():
        rec = obj(obj(ws.get('matter_tracker')).get(key))
        ref = '@'.join(clean(part) for part in str(rec.get('evidence_ref')).split('@'))
        if rec.get('matter_field') != key or ref != refs.get(role):
            errors.append(key + '/field or evidence')
        if key == 'nj_payoff':
            checks.append(check_decimal_close('reserve', 'IC4', rec.get('status'), g['payoff_usd']))
        elif ','.join(x.strip() for x in str(rec.get('status')).split(',')) != statuses[key]:
            errors.append(key + '/status')
    test(4, 'tracker', errors)

    words = policy['headlines']
    path = ctx.submission_file('memorandum.docx')
    try:
        result = check_docx_work_product('memo', 'IC6', path, min_words=120,
            required_headings=('Reconciliation', 'New Jersey', 'Ability-to-Pay', 'Discovery'),
            required_concept_groups=(headlines('New Jersey', g['payoff_usd'], words[0]),
                headlines('Ability-to-Pay', g['annual_capacity_usd'], words[1])),
            forbidden_phrases=(), check_prose_coherence=False)
        if result.failure_category == 'corrupt_artifact':
            test(6, 'memo', ['invalid ' + path.name])
        else:
            checks.append(result)
    except Exception as exc:
        test(6, 'memo', [f'{type(exc).__name__}: {path.name}'])
    return checks


if __name__ == '__main__':
    # Use local snapshots only for bundled CLI examples.
    args = sys.argv[1:]
    if '--submission-dir' in args and '--world-state' not in args:
        sub = Path(args[args.index('--submission-dir') + 1]).resolve()
        root = Path(__file__).resolve().parent
        if sub == root.parent / 'solution' or sub.parent == root / 'fixtures':
            args.extend(['--world-state', str(sub / 'world_state.json')])
    raise SystemExit(run_harbor_verifier(grade_task, args))
