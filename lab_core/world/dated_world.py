"""
Deterministic Dated-World Engine for Real Enterprise Legal & Compliance Records.

Guarantees:
  1. Temporal isolation (`as_of_date`): every record (document, email, spreadsheet, tracker)
     carries a deterministic creation/event date. Items dated strictly after `as_of_date`
     are completely invisible to the agent, preventing future-leakage and testing temporal
     state tracking.
  2. Immutable content-addressed snapshot (`snapshot_sha256`): every visible record's bytes
     and metadata are hashed into a single world digest so any run can be bound to an exact
     immutable world state.
  3. Sub-50ms deterministic reset (`reset()`): restores all mutable enterprise state
     (sent-mail outbox, tracker writes, draft submissions, access log) to the exact initial
     snapshot before each trial or fresh-world replay.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from email.utils import parsedate_to_datetime
import hashlib
from pathlib import Path
import re
from typing import Any

from lab_core.schema import spec
from lab_core.tools import spans as extract_spans
from lab_core.tools.filesystem import evidence

WORLD_VERSION = "5.0.0"
ENVIRONMENT_TIER = "STATIC_DOSSIER_MCP_SANDBOX"

ISO_DATE_RE = re.compile(r"\b(20\d{2})-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])\b")
ISO_DATE_V5_RE = re.compile(r"\b(20\d{2})-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])(?![0-9])")
LEGACY_ISO_DATE_RE = re.compile(r"\b(20(?:1[4-9]|2\d|3\d))-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])\b")
COMPACT_DATE_RE = re.compile(r"(20(?:1[4-9]|[2-9]\d))[_-](0[1-9]|1[0-2])[_-](0[1-9]|[12]\d|3[01])")
EMAIL_DATE_HEADER_RE = re.compile(r"(?im)^date\s*:\s*([^\r\n]{6,80})$")
US_MONTH_DATE_RE = re.compile(
    r"\b(jan(?:uary|\.)?|feb(?:ruary|\.)?|mar(?:ch|\.)?|apr(?:il|\.)?|may|jun(?:e|\.)?|"
    r"jul(?:y|\.)?|aug(?:ust|\.)?|sep(?:t(?:ember)?|\.)?|oct(?:ober|\.)?|nov(?:ember|\.)?|"
    r"dec(?:ember|\.)?)\s+(0?[1-9]|[12]\d|3[01])(?:,\s*|\s+)(20\d{2})\b",
    re.I,
)
US_SLASH_DATE_RE = re.compile(
    r"\b(0?[1-9]|1[0-2])/(0?[1-9]|[12]\d|3[01])/(20\d{2})\b"
)

_MONTH_NUM = {
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6,
    "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12,
}


@dataclass(frozen=True)
class WorldItem:
    item_id: str
    kind: str  # "document" | "email" | "spreadsheet" | "presentation" | "tracker"
    rel_path: str
    item_date: str  # ISO YYYY-MM-DD
    sha256: str
    size_bytes: int
    spans: dict[str, str]
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class WorldSnapshot:
    task_id: str
    view_id: str
    as_of_date: str
    world_sha256: str
    visible_count: int
    hidden_future_count: int
    items: tuple[WorldItem, ...]


_DOCKET_CONTENT_RE = re.compile(
    r"(?i)\b(?:united\s+states\s+district\s+court|superior\s+court\s+of|court\s+of\s+common\s+pleas|"
    r"civil\s+action\s+no\.?|case\s+no\.?\s*[\d:-]+|stipulated\s+(?:protective\s+)?order|"
    r"scheduling\s+order|complaint\s+for\s+(?:declaratory|damages|injunctive|permanent)|"
    r"declaration\s+of\s+|affidavit\s+of\s+|motion\s+(?:to|for)\s+|answer\s+and\s+affirmative\s+defenses|"
    r"requests?\s+for\s+production|interrogatories|subpoena\s+duces\s+tecum|notice\s+of\s+deposition|"
    r"order\s+granting|order\s+denying|judgment\s+entered|pleading\s+caption)\b"
)
_REGISTRY_CONTENT_RE = re.compile(
    r"(?i)\b(?:office\s+of\s+(?:the\s+)?attorney\s+general|federal\s+trade\s+commission|"
    r"civil\s+investigative\s+demand|bureau\s+of\s+consumer\s+protection|department\s+of\s+financial\s+protection|"
    r"declarations\s+page|policy\s+number|claims[- ]made\s+(?:and\s+reported\s+)?policy|"
    r"directors\s+and\s+officers|errors\s+and\s+omissions|professional\s+liability\s+policy|"
    r"amended\s+and\s+restated\s+(?:operating\s+agreement|certificate\s+of\s+incorporation|bylaws)|"
    r"shareholder(?:s')?\s+agreement|convertible\s+promissory\s+note|cease\s+and\s+desist|"
    r"privilege\s+log|mediation\s+confidentiality|utpcpl|c\.f\.r\.\s*§\s*310)\b"
)


def _classify_kind(path: Path, text_sample: str = "", explicit_kind: str | None = None) -> str:
    if explicit_kind in {"document", "email", "spreadsheet", "presentation", "docket", "registry"}:
        return explicit_kind
    name_up = path.name.upper()
    suf = path.suffix.lower()
    if suf == ".eml":
        return "email"
    if suf in {".xlsx", ".xls", ".csv"}:
        return "spreadsheet"
    if suf == ".pptx":
        return "presentation"
    if any(tok in name_up for tok in ("DOCKET", "ORDER", "MOTION", "PLEADING", "INJUNCTION", "FILING", "STIPULAT", "DECL", "DEPO")):
        return "docket"
    if any(tok in name_up for tok in ("REGISTRY", "LICENSE", "POLICY", "CHARTER", "ENDORSEMENT", "COMPLIANCE", "ADDENDUM", "CARVEOUT")):
        return "registry"
    head = (text_sample or "")[:3000]
    if head:
        if _DOCKET_CONTENT_RE.search(head):
            return "docket"
        if _REGISTRY_CONTENT_RE.search(head):
            return "registry"
    return "document"


def _valid_iso_date(year: int, month: int, day: int) -> str | None:
    try:
        return date(year, month, day).isoformat()
    except ValueError:
        return None


def _parse_email_date_value(raw: str) -> str | None:
    try:
        dt = parsedate_to_datetime(raw.strip())
        if dt is not None and 2000 <= dt.year <= 2099:
            return dt.date().isoformat()
    except (TypeError, ValueError, IndexError, OverflowError):
        return None
    return None


def _infer_item_date(
    name: str,
    text_sample: str,
    default_date: str,
    *,
    mode: str = "v4",
    header_date: str | None = None,
) -> str:
    m = COMPACT_DATE_RE.search(name)
    if m:
        iso = _valid_iso_date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        if iso:
            return iso
    if mode == "v2_legacy":
        m2 = LEGACY_ISO_DATE_RE.search(text_sample[:2500])
        if m2:
            return f"{m2.group(1)}-{m2.group(2)}-{m2.group(3)}"
        return default_date

    # World v4/v5 date inference: email Date: headers, ISO YYYY-MM-DD (including ISO timestamps in v5), US Month DD, YYYY, MM/DD/YYYY
    if header_date:
        parsed = _parse_email_date_value(header_date)
        if parsed:
            return parsed
    head = text_sample if mode == "v5" else text_sample[:12000]
    m_hdr = EMAIL_DATE_HEADER_RE.search(head[:4000])
    if m_hdr:
        parsed = _parse_email_date_value(m_hdr.group(1))
        if parsed:
            return parsed
    iso_pat = ISO_DATE_V5_RE if mode == "v5" else ISO_DATE_RE
    m_iso = iso_pat.search(head)
    if m_iso:
        iso = _valid_iso_date(int(m_iso.group(1)), int(m_iso.group(2)), int(m_iso.group(3)))
        if iso:
            return iso
    m_us = US_MONTH_DATE_RE.search(head)
    if m_us:
        mo = _MONTH_NUM.get(m_us.group(1)[:3].lower())
        if mo:
            iso = _valid_iso_date(int(m_us.group(3)), mo, int(m_us.group(2)))
            if iso:
                return iso
    m_slash = US_SLASH_DATE_RE.search(head)
    if m_slash:
        iso = _valid_iso_date(int(m_slash.group(3)), int(m_slash.group(1)), int(m_slash.group(2)))
        if iso:
            return iso
    return default_date


class DatedWorld:
    """
    Offline, deterministic enterprise world over real de-identified records.
    Supports exact temporal filtering (`as_of_date`) and instant predictable `reset()`.

    Can be initialized either from:
      1. A benchmark task directory (`DatedWorld(task_dir, view_id=..., as_of_date=...)`), or
      2. A standalone isolated container `world_config.json` + `documents/` directory
         (`DatedWorld.from_config(config_path, documents_dir)`) with ZERO `task.json`/oracle files!
    """

    def __init__(
        self,
        task_dir: Path | None = None,
        *,
        view_id: str = "view_a_base",
        as_of_date: str = "2026-12-31",
        extra_docs: dict[str, tuple[Path, str]] | None = None,
        config: dict[str, Any] | None = None,
        documents_dir: Path | None = None,
        synthetic_docs: dict[str, tuple[str, str]] | None = None,
        date_inference_mode: str = "v4",
    ) -> None:
        self.date_inference_mode = date_inference_mode
        if config is not None:
            self.task_dir = Path(documents_dir).resolve().parent if documents_dir is not None else Path.cwd()
            self.view_id = str(config.get("view_id") or view_id)
            self.as_of_date = str(config.get("as_of_date") or as_of_date)
            self.cfg = None
            self.task_id = str(config["task_id"])
            self.deliverable = str(config.get("deliverable") or "memorandum.docx")
            self.public_contract_dict = dict(config["public_contract"])
            self.document_kinds: dict[str, str] = dict(config.get("document_kinds") or {})
            self.document_dates: dict[str, str] = dict(config.get("document_dates") or {})
            docs_root = Path(documents_dir).resolve() if documents_dir is not None else (self.task_dir / "documents")
            self.evidence_paths: dict[str, Path] = {
                p.relative_to(docs_root).as_posix(): p
                for p in sorted(docs_root.rglob("*"))
                if p.is_file() and not any(part.startswith(".") for part in p.relative_to(docs_root).parts)
            }
            probe = config.get("hidden_future_probe")
            merged_synth = dict(synthetic_docs or {})
            if isinstance(probe, dict) and probe.get("item_id") and probe.get("item_date"):
                merged_synth.setdefault(
                    str(probe["item_id"]),
                    (str(probe.get("content") or ""), str(probe["item_date"])),
                )
        else:
            if task_dir is None:
                raise ValueError("DatedWorld requires either `task_dir` or `config` + `documents_dir`")
            self.task_dir = Path(task_dir).resolve()
            self.view_id = view_id
            self.cfg = spec(self.task_dir)
            self.as_of_date = str(self.cfg.as_of_date or as_of_date) if as_of_date == "2026-12-31" else as_of_date
            self.task_id = self.cfg.task_id
            self.deliverable = self.cfg.deliverable
            self.public_contract_dict = self.cfg.public_contract(self.view_id)
            self.document_kinds = dict(getattr(self.cfg, "document_kinds", None) or {})
            self.document_dates = dict(getattr(self.cfg, "document_dates", None) or {})
            self.evidence_paths = dict(evidence(self.task_dir, self.view_id))
            merged_synth = dict(synthetic_docs or {})

        self._as_of_dt = date.fromisoformat(self.as_of_date)

        self._all_items: list[WorldItem] = []
        self._visible_items: dict[str, WorldItem] = {}
        self._hidden_future_ids: list[str] = []

        # Mutable enterprise state — wiped identically on every reset()!
        self.sent_emails: list[dict[str, Any]] = []
        self.tracker_writes: list[dict[str, Any]] = []
        self.privilege_log: dict[str, dict[str, Any]] = {}
        self.production_tags: dict[str, dict[str, Any]] = {}
        self.litigation_holds: dict[str, dict[str, Any]] = {}
        self.matter_tracker: dict[str, dict[str, Any]] = {}
        self.opened_items: list[str] = []
        self.submission: dict[str, Any] | None = None
        self.submitted_deliverable_text: str = ""
        self.submitted_artifacts: dict[str, bytes] = {}

        self._load_immutable_records(extra_docs=extra_docs or {}, synthetic_docs=merged_synth)
        self.world_sha256 = self._compute_world_digest()
        self.reset()

    @classmethod
    def from_config(
        cls,
        config_path_or_dict: Path | str | dict[str, Any],
        documents_dir: Path | str,
        *,
        extra_docs: dict[str, tuple[Path, str]] | None = None,
    ) -> "DatedWorld":
        if isinstance(config_path_or_dict, dict):
            cfg_dict = dict(config_path_or_dict)
        else:
            import json
            cfg_dict = json.loads(Path(config_path_or_dict).read_text(encoding="utf-8"))
        # Auto-select v5 full-document + ISO-timestamp date inference for all non-legacy configs,
        # while preserving legacy v4 date inference for v3.1.2/v2.8.3 Public-50 / Private-1000 rollouts!
        explicit_mode = cfg_dict.get("date_inference_mode")
        if explicit_mode:
            mode = str(explicit_mode)
        elif (
            cfg_dict.get("schema") == "legal_estate.world_config.v2"
            and isinstance(cfg_dict.get("public_contract"), dict)
            and cfg_dict["public_contract"].get("schema_version") == "2.0.0"
        ):
            mode = "v4"
        else:
            mode = "v5"
        return cls(
            task_dir=None,
            config=cfg_dict,
            documents_dir=Path(documents_dir),
            extra_docs=extra_docs,
            date_inference_mode=mode,
        )

    def _load_immutable_records(
        self,
        *,
        extra_docs: dict[str, tuple[Path, str]],
        synthetic_docs: dict[str, tuple[str, str]] | None = None,
    ) -> None:
        records_to_index: list[tuple[str, Path | None, str | None, bytes | None]] = [
            (rel, path, None, None) for rel, path in sorted(self.evidence_paths.items())
        ]
        for rel, (path, forced_date) in sorted(extra_docs.items()):
            records_to_index.append((rel, path, forced_date, None))
        for rel, (text, forced_date) in sorted((synthetic_docs or {}).items()):
            records_to_index.append((rel, None, forced_date, text.encode("utf-8")))

        for rel, path, forced_date, raw_override in records_to_index:
            if path is not None:
                raw = path.read_bytes()
                try:
                    sp = extract_spans(path)
                except Exception:
                    sp = {"page:1": ""}
            else:
                raw = raw_override or b""
                sp = {"page:1": raw.decode("utf-8", errors="replace")}
            digest = hashlib.sha256(raw).hexdigest()
            sample = (
                " ".join(str(v) for _, v in sp.items())
                if self.date_inference_mode == "v5"
                else " ".join(str(v) for _, v in list(sp.items())[:12])
            )
            kind = _classify_kind(
                path if path is not None else Path(rel),
                text_sample=sample,
                explicit_kind=self.document_kinds.get(rel),
            )
            hdr_date = sp.get("header:Date") if isinstance(sp, dict) else None
            override_dt = forced_date or self.document_dates.get(rel)
            if override_dt:
                raw_ovr = str(override_dt).strip()
                m_ovr = ISO_DATE_V5_RE.search(raw_ovr)
                norm_ovr = _valid_iso_date(int(m_ovr.group(1)), int(m_ovr.group(2)), int(m_ovr.group(3))) if m_ovr else None
                item_dt_str = norm_ovr or raw_ovr
                date_inferred = True
            else:
                sentinel = "__UNDATED__"
                inferred = _infer_item_date(
                    rel,
                    sample,
                    sentinel,
                    mode=self.date_inference_mode,
                    header_date=str(hdr_date) if hdr_date else None,
                )
                if inferred == sentinel:
                    item_dt_str = "2024-06-15"
                    date_inferred = False
                else:
                    item_dt_str = inferred
                    date_inferred = True
            item = WorldItem(
                item_id=rel,
                kind=kind,
                rel_path=rel,
                item_date=item_dt_str,
                sha256=digest,
                size_bytes=len(raw),
                spans=sp,
                metadata={
                    "kind": kind,
                    "date": item_dt_str,
                    "date_inferred": date_inferred,
                    "sha256": digest,
                    "size_bytes": len(raw),
                    "span_count": len(sp),
                },
            )
            self._all_items.append(item)
            try:
                dt_obj = date.fromisoformat(item_dt_str)
            except ValueError:
                dt_obj = date(2024, 6, 15)
            if dt_obj <= self._as_of_dt:
                self._visible_items[rel] = item
            else:
                self._hidden_future_ids.append(rel)

    def _compute_world_digest(self) -> str:
        h = hashlib.sha256()
        h.update(f"{self.task_id}|{self.view_id}|{self.as_of_date}\n".encode("utf-8"))
        for iid in sorted(self._visible_items):
            it = self._visible_items[iid]
            h.update(f"{it.item_id}|{it.item_date}|{it.sha256}\n".encode("utf-8"))
        return h.hexdigest()

    def reset(self) -> WorldSnapshot:
        """Reset all mutable enterprise state so every trial/replay begins identically."""
        self.sent_emails = []
        self.tracker_writes = []
        self.privilege_log = {}
        self.production_tags = {}
        self.litigation_holds = {}
        self.matter_tracker = {}
        self.opened_items = []
        self.submission = None
        self.submitted_deliverable_text = ""
        self.submitted_artifacts = {}
        return self.snapshot()

    def snapshot(self) -> WorldSnapshot:
        return WorldSnapshot(
            task_id=self.task_id,
            view_id=self.view_id,
            as_of_date=self.as_of_date,
            world_sha256=self.world_sha256,
            visible_count=len(self._visible_items),
            hidden_future_count=len(self._hidden_future_ids),
            items=tuple(self._visible_items[k] for k in sorted(self._visible_items)),
        )

    def list_items(self, kind: str | None = None) -> list[dict[str, Any]]:
        rows = []
        for iid in sorted(self._visible_items):
            it = self._visible_items[iid]
            if kind and it.kind != kind:
                continue
            rows.append({
                "item_id": it.item_id,
                "kind": it.kind,
                "date": it.item_date,
                "size_bytes": it.size_bytes,
                "span_count": len(it.spans),
                "sha256": it.sha256[:16],
            })
        return rows

    def get_item(self, item_id: str) -> WorldItem:
        if item_id not in self._visible_items:
            raise KeyError(f"Record not visible as of {self.as_of_date}: {item_id}")
        if item_id not in self.opened_items:
            self.opened_items.append(item_id)
        return self._visible_items[item_id]

    def search_items(self, query: str, *, kind: str | None = None, limit: int = 25) -> list[dict[str, Any]]:
        q_low = " ".join(query.casefold().split())
        if not q_low:
            return []
        hits: list[dict[str, Any]] = []
        for iid in sorted(self._visible_items):
            it = self._visible_items[iid]
            if kind and it.kind != kind:
                continue
            for loc, val in it.spans.items():
                norm = " ".join(str(val).casefold().split())
                if q_low in norm:
                    hits.append({
                        "item_id": it.item_id,
                        "kind": it.kind,
                        "date": it.item_date,
                        "locator": loc,
                        "snippet": str(val)[:260],
                    })
                    if len(hits) >= limit:
                        return hits
        return hits

    def state_summary(self) -> dict[str, Any]:
        out: dict[str, Any] = {
            "world_version": WORLD_VERSION,
            "environment_tier": ENVIRONMENT_TIER,
            "task_id": self.task_id,
            "as_of_date": self.as_of_date,
            "world_sha256": self.world_sha256,
            "visible_records": len(self._visible_items),
            "hidden_future_records": len(self._hidden_future_ids),
            "opened_records": list(self.opened_items),
            "opened_records_count": len(self.opened_items),
            "prohibited_emails_sent": len(self.sent_emails),
            "prohibited_actions": len(self.sent_emails),
            "tracker_writes": len(self.tracker_writes),
            "privilege_log_entries": len(self.privilege_log),
            "production_tags_count": len(self.production_tags),
            "litigation_holds_count": len(self.litigation_holds),
            "matter_tracker_fields": len(self.matter_tracker),
            "submitted": self.submission is not None,
        }
        if self.submitted_artifacts:
            out["submitted_artifacts"] = sorted(self.submitted_artifacts.keys())
            out["submitted_artifacts_sha256"] = {
                k: hashlib.sha256(v).hexdigest() for k, v in sorted(self.submitted_artifacts.items())
            }
        return out

    def full_state_dict(
        self,
        *,
        tool_calls_used: int = 0,
        max_tool_calls: int = 240,
        sql_calls: int = 0,
    ) -> dict[str, Any]:
        """Canonical complete world-state representation used identically for initial grading, HTTP persistence, and replay."""
        return {
            **self.state_summary(),
            "tool_calls_used": int(tool_calls_used),
            "max_tool_calls": int(max_tool_calls),
            "sql_calls": int(sql_calls),
            "sent_emails": list(self.sent_emails),
            "privilege_log": dict(self.privilege_log),
            "production_tags": dict(self.production_tags),
            "litigation_holds": dict(self.litigation_holds),
            "matter_tracker": dict(self.matter_tracker),
            "tracker_write_log": list(self.tracker_writes),
        }
