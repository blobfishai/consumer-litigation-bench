from fnmatch import fnmatchcase
from io import BytesIO
import json
import os
import stat
from pathlib import Path
from docx import Document
from lab_core.tools import locate, spans
from lab_core.tools.duckdb_csv import query_csv
from .adapters.providers import TOOL_SCHEMAS
from lab_core.tools.filesystem import inside

DEFAULT_MAX_OUTPUT_CHARS = 20_000


def bound_output(text: str, max_chars: int = DEFAULT_MAX_OUTPUT_CHARS) -> str:
    """Head+tail truncation matching river-pilot `tools::bound_output`."""
    cap = max(256, int(max_chars))
    if len(text) <= cap:
        return text
    head = cap // 2
    tail = cap - head - 64
    omitted = len(text) - head - max(0, tail)
    return f"{text[:head]}\n[... {omitted} chars omitted ...]\n{text[-max(1, tail):]}"


class ConfinedRoot:
    """
    Pins a workspace directory by `(st_dev, st_ino)` file descriptor at session start
    (river-pilot `ops.rs` `ConfinedWorkspace` pattern) so symlink-swap TOCTOU races
    on output paths fail closed.
    """

    def __init__(self, root: Path) -> None:
        self.root = root.resolve()
        self.root.mkdir(exist_ok=True, parents=True)
        flags = os.O_RDONLY
        if hasattr(os, "O_DIRECTORY"):
            flags |= os.O_DIRECTORY
        if hasattr(os, "O_NOFOLLOW"):
            flags |= os.O_NOFOLLOW
        self._fd = os.open(str(self.root), flags)
        st = os.fstat(self._fd)
        self.dev = st.st_dev
        self.ino = st.st_ino

    def verify_root(self) -> None:
        cur = os.stat(str(self.root))
        if cur.st_dev != self.dev or cur.st_ino != self.ino:
            raise ValueError("Confined output root changed identity since session start")

    def verify_target_no_symlink(self, target: Path) -> None:
        self.verify_root()
        rel = target.relative_to(self.root)
        cur = self.root
        for part in rel.parts:
            cur = cur / part
            try:
                lst = os.lstat(str(cur))
                if stat.S_ISLNK(lst.st_mode):
                    raise ValueError("Outside workspace")
            except FileNotFoundError:
                break

    def close(self) -> None:
        if getattr(self, "_fd", -1) >= 0:
            try:
                os.close(self._fd)
            except OSError:
                pass
            self._fd = -1

    def __del__(self) -> None:
        self.close()


class ToolExecutor:
    """Logical two-directory workspace. No shell, arbitrary SQL or unrestricted file handles."""

    def __init__(self, documents, output, deliverable):
        self.documents = documents
        self.output = Path(output)
        self.output.mkdir(exist_ok=True, parents=True)
        self._confined = ConfinedRoot(self.output)
        self.required = {deliverable, "verdict.json"}
        self.finished = False

    def names(self):
        yield from ("documents/"+key for key in self.documents)
        yield from ("output/"+name for name in sorted(self.required)
                    if inside(self.output,name).is_file())

    def resolve(self, name, write=False):
        if not write and name.startswith("documents/"):
            key = name[len("documents/"):]
            if key in self.documents:
                return self.documents[key]
        if name.startswith("output/") and name[7:] in self.required:
            resolved = inside(self.output, name[7:])
            self._confined.verify_target_no_symlink(resolved)
            return resolved
        raise ValueError("Outside workspace")

    def glob(self, pattern="*"):
        return [n for n in self.names() if fnmatchcase(n,pattern)]

    def read(self, path, offset=0, limit=120, locator=None):
        source = self.resolve(path)
        index = spans(source)
        if limit < 1 or offset < 0:
            raise ValueError("Invalid page")
        if locator is not None:
            value = locate(source, locator)
            if not value:
                raise ValueError("Unknown or empty locator")
            index = {locator: value}
        keys = list(index)[offset:offset+limit]
        end = offset + len(keys)
        return dict(total_spans=len(index), shown_offset=offset, shown_count=len(keys),
                    truncated=end < len(index), next_offset=end if end < len(index) else None,
                    spans={k: index[k] for k in keys})

    def grep(self, query, pattern="documents/*", limit=100, offset=0):
        if not query or limit < 1 or offset < 0:
            raise ValueError("Invalid search")
        found = []
        total = 0
        for name in self.glob(pattern):
            for key, text in spans(self.resolve(name)).items():
                i = text.casefold().find(query.casefold())
                if i >= 0:
                    if offset <= total < offset + limit:
                        found.append(dict(file=name, locator=key, excerpt=text[max(i-80,0):i+len(query)+160],
                                          excerpt_truncated=i > 80 or len(text) > i+len(query)+160))
                    total += 1
        end = offset + len(found)
        return dict(total_matches=total, returned=len(found), truncated=end < total, matches=found,
                    next_offset=end if end < total else None)

    def query_csv(self, file, sql, limit=200):
        return query_csv(self.documents, file, sql, limit)

    def write(self, path, content):
        p = self.resolve(path, write=True)
        if p.suffix == ".docx":
            if isinstance(content,bytes):
                Document(BytesIO(content))
                p.write_bytes(content)
            else:
                d = Document()
                d.core_properties.author = "Legal review"
                table = None
                for line in content.splitlines():
                    if line.startswith("|") and line.endswith("|"):
                        cells = [v.strip() for v in line[1:-1].split("|")]
                        if all(v.strip("-: ") == "" for v in cells):
                            continue
                        if table is None:
                            table = d.add_table(rows=0, cols=len(cells))
                            table.style = "Table Grid"
                        ncols = len(table.columns)
                        if len(cells) < ncols:
                            cells = cells + [""] * (ncols - len(cells))
                        elif len(cells) > ncols:
                            cells = cells[:ncols - 1] + [" | ".join(cells[ncols - 1:])]
                        for cell, value in zip(table.add_row().cells, cells, strict=True):
                            cell.text = value
                        continue
                    table = None
                    if line.startswith("# "):
                        d.add_heading(line[2:],1)
                    else:
                        d.add_paragraph(line)
                d.save(p)
        else:
            p.write_text(content,encoding="utf-8")
        return f"Wrote {path}"

    def edit(self, path, old, new):
        p = self.resolve(path, write=True)
        if p.suffix == ".docx":
            d = Document(p)
            body = d.paragraphs + [p for t in d.tables for r in t.rows for c in r.cells for p in c.paragraphs]
            paragraphs = [p for p in body if old in p.text]
            if not paragraphs:
                raise ValueError("Text absent")
            for paragraph in paragraphs:
                paragraph.text = paragraph.text.replace(old,new)
            d.save(p)
        else:
            text = p.read_text()
            if old not in text:
                raise ValueError("Text absent")
            p.write_text(text.replace(old,new))
        return "Edited "+path

    def finish(self):
        if any(not inside(self.output,n).is_file() for n in self.required):
            return "Both requested outputs are required."
        try:
            json.loads((self.output/"verdict.json").read_bytes())
            doc = Document(next(self.output.glob("*.docx")))
            if not any(p.text.strip() for p in doc.paragraphs):
                return "Empty work product."
        except (ValueError, OSError, KeyError):
            return "Check output file formats."
        self.finished = True
        return "Finished"

    def execute(self, name, **args):
        schemas = {s["name"]: s["parameters"] for s in TOOL_SCHEMAS}
        if not isinstance(name, str) or name not in schemas or self.finished:
            raise ValueError("Unavailable tool")
        schema = schemas[name]
        if args.keys() - schema["properties"].keys() or not set(schema["required"]) <= args.keys():
            raise ValueError("Check required and allowed tool parameters")
        for key, value in args.items():
            if key == "content" and isinstance(value, bytes):
                continue
            if key == "locator" and value is None:
                continue
            expected = str if schema["properties"][key]["type"] == "string" else int
            if type(value) is not expected:
                raise TypeError(f"{key} must be {expected.__name__}")
        return getattr(self, name)(**args)
