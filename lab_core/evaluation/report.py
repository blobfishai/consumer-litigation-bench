"""Small static reports, safe to open without a server."""
from html import escape


def cell(value):
    if type(value) is bool:
        label = "Pass" if value else "Fail"
        return f'<span class="{label}">{label}</span>'
    if value is None:
        return "—"
    return escape(str(value))


def table(title, rows):
    if not rows:
        return ""
    cols = list(rows[0])
    header = "".join(f"<th>{escape(k.replace('_',' ').title())}</th>" for k in cols)
    body = "".join("<tr>" + "".join(f"<td>{cell(row[c])}</td>" for c in cols) + "</tr>" for row in rows)
    return f"<h2>{escape(title)}</h2><table><thead><tr>{header}</tr></thead><tbody>{body}</tbody></table>"


def render(path, title, details):
    if "groups" in details:
        body = "".join(table(title, details[key]) for title, key in [
            ("Model averages", "models"), ("Task and view", "groups"), ("All attempts", "attempts")])
    else:
        body = table("Evaluation", [{k: details.get(k) for k in (
            "evaluation_mode", "deterministic_score", "grounding_score", "work_product_structural_ok",
            "rubric_score", "overall_score", "all_pass")}])
        body += table("Checks", [dict(check=k, passed=v) for k, v in details["checks"].items()])
        body += table("Citation audit", details["citation_audit"])
        votes = (details.get("rubric") or {}).get("votes", {})
        body += table("Judge votes", [dict(criterion=k, **vote) for k, pair in votes.items() for vote in pair])
    path.write_text(f"""<!doctype html><html lang="en"><meta charset="utf-8">
<title>{escape(title)}</title><style>
body{{margin:3rem auto;padding:0 2rem;max-width:78rem;font:16px/1.45 system-ui;color:#183247}}
table{{width:100%;border-collapse:collapse}}td,th{{padding:.7rem;text-align:left;overflow-wrap:anywhere}}
th{{background:#15394b;color:white}}tr:nth-child(even){{background:#edf4f7}}
span{{font-weight:600;border-radius:1rem;padding:.2rem .6rem}}.Pass{{background:#cdeedd;color:#16553b}}
.Fail{{background:#ffded5;color:#7a210a}}h2{{margin-top:2rem}}</style>
<main><h1>{escape(title)}</h1>{body}</main></html>""", encoding="utf-8")
