"""Read native paragraphs, tables, tracked changes, and margin comments in document order.

Includes Harvey LAB's `word/comments.xml` range-passage extraction and `pandoc --track-changes=all`
support so contract-redline and consent-order deliverables are graded with full revision visibility.
"""
from dataclasses import dataclass
from io import BytesIO
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
COMMENT_PASSAGE_MAX_CHARS = 240
PANDOC_COMMENT_START_RE = re.compile(r'\{\.comment-start id="([^"]*)"')


@dataclass(frozen=True)
class DocxComment:
    comment_id: str
    author: str
    text: str
    passage: str | None


def render(node, revisions=True):
    tag = node.tag.removeprefix(W)
    if tag in {"t", "delText"}:
        return node.text or ""
    if tag in {"tab", "br", "cr"}:
        return " "
    if tag == "del" and not revisions:
        return ""
    text = "".join(render(c, revisions) for c in node)
    if tag in {"del", "ins"} and revisions:
        marker = f"[-{text}-]" if tag == "del" else f"{{+{text}+}}"
        return marker + f"[{node.get(W+'author', '')}|{node.get(W+'date', '')}]"
    return text


def _comment_passages(document_root: ET.Element) -> dict[str, str]:
    """Map each Word comment id to the accepted text enclosed in its commentRange."""
    removed_text = {
        run_text
        for tag in ("del", "moveFrom")
        for container in document_root.iter(f"{W}{tag}")
        for run_text in container.iter(f"{W}t")
    }
    open_ids: set[str] = set()
    chunks: dict[str, list[str]] = {}
    for el in document_root.iter():
        cid = el.get(f"{W}id")
        if el.tag == f"{W}commentRangeStart" and cid is not None:
            open_ids.add(cid)
            chunks.setdefault(cid, [])
        elif el.tag == f"{W}commentRangeEnd":
            open_ids.discard(cid or "")
        elif el.tag == f"{W}t" and el not in removed_text:
            for oid in open_ids:
                chunks[oid].append(el.text or "")
        elif el.tag in (f"{W}p", f"{W}tab", f"{W}br", f"{W}cr"):
            for oid in open_ids:
                chunks[oid].append(" ")
    passages: dict[str, str] = {}
    for cid, parts in chunks.items():
        passage = " ".join("".join(parts).split())
        if len(passage) > COMMENT_PASSAGE_MAX_CHARS:
            passage = passage[:COMMENT_PASSAGE_MAX_CHARS].rstrip() + "..."
        passages[cid] = passage
    return passages


def read_docx_comments(data: bytes) -> list[DocxComment]:
    """Extract referenced Word margin comments with exact commented text passages."""
    try:
        with ZipFile(BytesIO(data)) as z:
            names = z.namelist()
            if "word/comments.xml" not in names or "word/document.xml" not in names:
                return []
            comments_root = ET.fromstring(z.read("word/comments.xml"))
            document_root = ET.fromstring(z.read("word/document.xml"))
    except Exception:
        return []
    passages = _comment_passages(document_root)
    referenced_ids = {
        ref.get(f"{W}id") for ref in document_root.iter(f"{W}commentReference")
    }
    out: list[DocxComment] = []
    for comment in comments_root.iter(f"{W}comment"):
        cid = comment.get(f"{W}id")
        if cid is None or cid not in referenced_ids:
            continue
        paras = (
            "".join(rt.text or "" for rt in p.iter(f"{W}t"))
            for p in comment.iter(f"{W}p")
        )
        text = " ".join(" ".join(paras).split())
        if not text:
            continue
        author = (comment.get(f"{W}author") or "").strip()
        out.append(DocxComment(comment_id=cid, author=author, text=text, passage=passages.get(cid)))
    return out


def format_docx_comments(comments: list[DocxComment]) -> str:
    if not comments:
        return ""
    lines = []
    for c in comments:
        author = f"[{c.author}] " if c.author else ""
        passage = f'on "{c.passage}": ' if c.passage else ""
        lines.append(f"- {author}{passage}{c.text}")
    return "\n\n## Margin comments\n\n" + "\n".join(lines)


def render_with_track_changes(data: bytes, *, prefer_pandoc: bool = True) -> str:
    """Render .docx body with inline tracked changes and appended Word margin comments."""
    comments = read_docx_comments(data)
    if prefer_pandoc and shutil.which("pandoc"):
        with tempfile.NamedTemporaryFile(suffix=".docx", delete=True) as tmp:
            Path(tmp.name).write_bytes(data)
            res = subprocess.run(
                ["pandoc", tmp.name, "-t", "markdown", "--wrap=none", "--track-changes=all"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=30,
                check=False,
            )
            if res.returncode == 0:
                printed = set(PANDOC_COMMENT_START_RE.findall(res.stdout))
                remaining = [c for c in comments if c.comment_id not in printed]
                return res.stdout + format_docx_comments(remaining)
    with ZipFile(BytesIO(data)) as z:
        body = ET.fromstring(z.read("word/document.xml")).find(W + "body")
    if body is None:
        return ""
    blocks = []
    for node in body:
        if node.tag == W + "p":
            txt = render(node, revisions=True).strip()
            if txt:
                blocks.append(txt)
        elif node.tag == W + "tbl":
            for row in node.findall(W + "tr"):
                cells = [" ".join(render(p, revisions=True) for p in c.iter(W + "p")).strip()
                         for c in row.findall(W + "tc")]
                if any(cells):
                    blocks.append("| " + " | ".join(cells) + " |")
    return "\n\n".join(blocks) + format_docx_comments(comments)


def inspect(data):
    with ZipFile(BytesIO(data)) as z:
        body = ET.fromstring(z.read("word/document.xml"))
        out = {"revisions": " ".join(f"w:{key}={len(list(body.iter(W+key)))}"
                                     for key in ("ins", "del"))}
        for n, p in enumerate(body.iter(W+"p"), 1):
            out[f"paragraph:{n}"] = render(p)
        for i, table in enumerate(body.iter(W+"tbl"), 1):
            for j, row in enumerate(table.findall(W+"tr"), 1):
                cells = [" ".join(render(p) for p in cell.iter(W+"p"))
                         for cell in row.findall(W+"tc")]
                out[f"table:{i}:row:{j}"] = " | ".join(cells)
        for name in z.namelist():
            if name.startswith(("word/comments", "word/header", "word/footer")) and name.endswith(".xml"):
                out[name] = " ".join(ET.fromstring(z.read(name)).itertext())
        for c in read_docx_comments(data):
            out[f"comment:{c.comment_id}"] = (
                f"[{c.author}] " if c.author else ""
            ) + (f'on "{c.passage}": ' if c.passage else "") + c.text
        return out


def work_product(data):
    """Return accepted text once per body block, plus genuine table dimensions."""
    with ZipFile(BytesIO(data)) as z:
        body = ET.fromstring(z.read("word/document.xml")).find(W+"body")
    if body is None:
        raise ValueError("No Word body")
    paragraphs, tables = [], []
    for node in body:
        if node.tag == W+"p":
            paragraphs.append(render(node, False))
        elif node.tag == W+"tbl":
            rows = []
            for row in node.findall(W+"tr"):
                cells = [" ".join(render(p, False) for p in c.iter(W+"p"))
                         for c in row.findall(W+"tc")]
                if sum(bool(c.strip()) for c in cells) >= 2:
                    rows.append(" | ".join(cells))
            if len(rows) >= 2:
                tables.append(rows)
    return paragraphs, tables
