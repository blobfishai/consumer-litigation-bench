"""Inspect native OOXML PowerPoint (.pptx) decks with slide, table, and speaker-notes locators."""
from io import BytesIO
import re
from xml.etree import ElementTree as ET
from zipfile import ZipFile

A_NS = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
SLIDE_RE = re.compile(r"^ppt/slides/slide(\d+)\.xml$")
NOTES_RE = re.compile(r"^ppt/notesSlides/notesSlide(\d+)\.xml$")


def _para_text(elem: ET.Element) -> str:
    return "".join(t.text or "" for t in elem.iter(f"{A_NS}t")).strip()


def inspect(data: bytes) -> dict[str, str]:
    out: dict[str, str] = {}
    with ZipFile(BytesIO(data)) as z:
        slides = []
        notes = []
        for name in z.namelist():
            m = SLIDE_RE.match(name)
            if m:
                slides.append((int(m.group(1)), name))
            else:
                nm = NOTES_RE.match(name)
                if nm:
                    notes.append((int(nm.group(1)), name))
        slides.sort()
        notes.sort()

        for num, name in slides:
            root = ET.fromstring(z.read(name))
            lines = []
            for p in root.iter(f"{A_NS}p"):
                txt = _para_text(p)
                if txt:
                    lines.append(txt)
            if lines:
                out[f"slide:{num}"] = "\n".join(lines)
            for t_idx, tbl in enumerate(root.iter(f"{A_NS}tbl"), 1):
                for r_idx, row in enumerate(tbl.findall(f"{A_NS}tr"), 1):
                    cells = [
                        " ".join(_para_text(p) for p in tc.iter(f"{A_NS}p") if _para_text(p))
                        for tc in row.findall(f"{A_NS}tc")
                    ]
                    if any(cells):
                        out[f"slide:{num}:table:{t_idx}:row:{r_idx}"] = " | ".join(cells)

        for num, name in notes:
            root = ET.fromstring(z.read(name))
            n_lines = [_para_text(p) for p in root.iter(f"{A_NS}p") if _para_text(p)]
            if n_lines:
                out[f"slide:{num}:notes"] = "\n".join(n_lines)
    return out
