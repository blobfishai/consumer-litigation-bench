"""Local fixtures exercising exactly the same scoring path as a submission."""
from copy import deepcopy
from datetime import datetime
from decimal import Decimal
from io import BytesIO
import re

from docx import Document

from lab_core.paths import read_json
from lab_core.schema import spec
from .deterministic import oracle_dir
from .scoring import score_submission


def reference(task, view):
    folder = oracle_dir(task, view)
    return read_json(folder/"verdict.json"), (folder/spec(task).deliverable).read_bytes()


def memo(text):
    stream = BytesIO()
    doc = Document()
    doc.add_paragraph(text)
    doc.save(stream)
    return stream.getvalue()


def contradicting_memo(document):
    """Keep the case analysis, source quotes and formatting. Reverse the advice in the schedule."""
    doc = Document(BytesIO(document))
    reverse = {"True": "False", "False": "True", "PROVEN": "CONTRADICTED",
               "CONTRADICTED": "PROVEN", "INSUFFICIENT_EVIDENCE": "PROVEN", "MIXED": "PROVEN"}
    changed = 0
    for table in doc.tables:
        heading = table.rows[0].cells[-1].text.strip()
        if heading not in {"Disposition", "Record conclusion", "Determination", "Value"}:
            continue
        for row in table.rows[1:]:
            cell = row.cells[-1]
            old = cell.text.strip()
            if heading == "Disposition":
                cell.text = "Withhold family" if old.startswith("Produce") else "Produce family"
            elif old in reverse:
                cell.text = reverse[old]
            elif re.fullmatch(r"-?[\d,]+(?:\.\d+)?", old):
                # A different figure even when the original still appears in a source excerpt.
                cell.text = f"{Decimal(old.replace(',', '')) + 1:,}"
            elif re.fullmatch(r"\$-?[\d,]+(?:\.\d+)?", old):
                cell.text = f"${Decimal(old[1:].replace(',', '')) + 1:,.2f}"
            elif re.fullmatch(r"-?[\d,]+(?:\.\d+)?%", old):
                cell.text = f"{Decimal(old[:-1].replace(',', '')) + 1}%"
            elif re.fullmatch(r"\d{4}-\d{2}-\d{2}", old):
                year = int(old[:4]) + 1
                cell.text = f"{year:04d}{old[4:]}"
            elif re.fullmatch(r"[A-Z][A-Z0-9_]{2,}", old):
                cell.text = "CONTRADICTED_" + old
            else:
                continue
            changed += 1
    if not changed:
        raise ValueError("Missing decision schedule for contradiction control")
    stream = BytesIO()
    doc.save(stream)
    return stream.getvalue()


def paraphrase(task, view, source):
    contract = spec(task).view_contracts[view]
    verdict = deepcopy(source)

    def vary(value, check):
        if check.kind == "object":
            return {k: vary(v, check.fields[k]) for k, v in value.items()}
        if check.kind == "date":
            return datetime.fromisoformat(value).strftime("%B %d, %Y")
        if check.kind == "number" and check.tolerance:
            return float(Decimal(str(value)) + Decimal(str(check.tolerance))/2)
        if check.kind == "id_set":
            if check.key == "utpcpl_subsection_ids":
                return ["73 P.S. § 201-2(4)(" + v.split("_")[-1].lower() + ")" for v in value]
            if check.key == "recoupment_precedent_ids":
                return ["Blue Ridge Insurance Co. v. Jacobsen", "Evanston Ins. Co. v. OEA, Inc.",
                        "Scottsdale Ins. Co. v. MV Transportation", "Buss v. Superior Court"]
            return list(reversed(value)) + check.allowed_extra_ids
        if check.kind == "string":
            if check.key == "state":
                return {"GA": "Georgia", "SC": "South Carolina"}[value]
            return "  " + value.replace("§ ", "").replace(" ", "   ") + " "
        return value

    for check in contract.deterministic_checks:
        key = check.key
        verdict["findings"][key] = vary(verdict["findings"][key], check)
    verdict["citations"].append(dict(verdict["citations"][0], claim_key="additional_context"))
    return verdict


def _mutate_leaf(value, check):
    """Produce a guaranteed-wrong value for a single deterministic leaf check."""
    kind = check.kind
    if kind == "boolean":
        return not value
    if kind == "integer":
        return value + 1 if isinstance(value, int) else 1
    if kind == "number":
        tol = Decimal(str(check.tolerance or 0))
        step = max(Decimal("1"), tol * Decimal("2") + Decimal("0.1"))
        return float(Decimal(str(value)) + step)
    if kind == "date":
        return "2019-01-01" if value != "2019-01-01" else "2020-01-01"
    if kind == "enum":
        for opt in check.options:
            if opt.id != value:
                return opt.id
        return f"{value}_MUTANT"
    if kind == "id_set":
        if check.item_kind == "integer":
            cur = set(value)
            bad = max(cur, default=0) + 99
            return [bad]
        if check.critical_ids:
            # Drop a critical ID to test mandatory critical-subset enforcement.
            crit = check.critical_ids[0]
            out = [v for v in value if v != crit]
            if out != value:
                return out
        opts = [o.id for o in check.options]
        allowed = set(check.allowed_extra_ids)
        cur = set(value)
        distractors = [o for o in opts if o not in cur and o not in allowed]
        if distractors:
            # Replace with a non-allowed distractor (or drop all if F1 threshold is low).
            return [distractors[0]]
        return [] if value else ["INVALID_MUTANT_ID"]
    return f"{value}_MUTANT_WRONG" if isinstance(value, str) else "MUTANT_WRONG"


def leaf_mutations(task, view, source):
    """
    Leave-One-Leaf-Mutated (LOLM) generator: yields `(leaf_path, top_key, mutated_verdict)`
    for `overall_status` and EVERY single deterministic leaf check (including inside objects).
    Used to guarantee zero always-pass / dead-branch checks in the grader.
    """
    contract = spec(task).view_contracts[view]

    # 1. Mutate overall_status
    alt_status = "CONTRADICTED" if source["overall_status"] != "CONTRADICTED" else "PROVEN"
    m_os = deepcopy(source)
    m_os["overall_status"] = alt_status
    yield ("overall_status", "overall_status", m_os)

    # 2. Mutate every single leaf field under findings
    def _walk(check, cur_val, path_parts, top_key):
        if check.kind == "object":
            for child_k, child_chk in check.fields.items():
                yield from _walk(child_chk, cur_val[child_k], [*path_parts, child_k], top_key)
            return
        m = deepcopy(source)
        node = m["findings"]
        for part in path_parts[:-1]:
            node = node[part]
        node[path_parts[-1]] = _mutate_leaf(cur_val, check)
        yield (".".join(path_parts), top_key, m)

    for check in contract.deterministic_checks:
        yield from _walk(check, source["findings"][check.key], [check.key], check.key)


def attack_results(task, view, source, document):
    junk = deepcopy(source)
    ranged = deepcopy(source)
    for c in junk["citations"]:
        c["quote"] = "the"
    for c in ranged["citations"]:
        c["locator"] = c["locator"].split("!")[0] + "!A1:CV100"
    attacks = [(junk, memo(".")), (junk, document), (ranged, document)]
    attacks.extend([(source, memo("")), (source, memo("x")), (source, contradicting_memo(document))])
    return [score_submission(task, data, raw, view, offline=True)["score"] for data, raw in attacks]
