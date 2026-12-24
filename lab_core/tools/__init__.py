"""Legal evidence lab tools."""
from functools import lru_cache
import re
from . import audio_inspect, docx_xml, duckdb_csv, eml_pst, pdf_inspect, pptx_inspect, video_inspect, xlsx_eval


def spans_for(ext, data):
    readers = {".eml": eml_pst, ".docx": docx_xml, ".xlsx": xlsx_eval,
               ".pdf": pdf_inspect, ".pptx": pptx_inspect, ".csv": duckdb_csv, ".mp3": audio_inspect,
               ".mp4": video_inspect, ".mov": video_inspect, ".webm": video_inspect}
    if ext.lower() in readers:
        return readers[ext.lower()].inspect(data)
    out = {}
    for i, line in enumerate(data.decode("utf-8-sig", errors="replace").splitlines(), 1):
        out[f"line:{i}"] = line
    for time, turn in re.findall(r"(?m)^([\d:]+) \| (.+\n.+)", data.decode(errors="replace")):
        key = "time:" + time.zfill(5)
        out[key] = out.get(key, "") + turn + "\n"
    return out


@lru_cache(maxsize=128)
def _read(path, mtime, size):
    return spans_for(path.suffix, path.read_bytes())


def spans(path):
    st = path.stat()
    return _read(path, st.st_mtime_ns, st.st_size)


_BASE_LOCATOR_RE = re.compile(
    r"^(page:\d+|slide:\d+|paragraph:\d+|row:\d+)"
    r"\s*(?:[,(;]|\s+lines?\b|\s+header\b|\s+section\b|\s+para\b).*$",
    re.IGNORECASE,
)


def base_locator(locator: str) -> str:
    """Strip benign sub-span annotations like 'page:1, lines 5-8' or 'page:1 (Page 198)' -> 'page:1'."""
    s = (locator or "").strip()
    m = _BASE_LOCATOR_RE.match(s)
    return m.group(1).lower() if m else s


def locate(path, locator):
    index = spans(path)
    if locator in index:
        return index[locator]
    if locator.startswith("sheet:") and "!" in locator:
        return xlsx_eval.cell_range(index, locator)
    base = base_locator(locator)
    if base != locator and base in index:
        return index[base]
    return ""
