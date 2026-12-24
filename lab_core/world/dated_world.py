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
import hashlib
from pathlib import Path
import re
from typing import Any

from lab_core.schema import spec
from lab_core.tools import spans as extract_spans
from lab_core.tools.filesystem import evidence

ISO_DATE_RE = re.compile(r"\b(20(?:1[4-9]|2[0-6]))-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])\b")
COMPACT_DATE_RE = re.compile(r"(20(?:1[4-9]|2[0-9]))[_-](0[1-9]|1[0-2])[_-](0[1-9]|[12]\d|3[01])")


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


def _classify_kind(path: Path) -> str:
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
    return "document"


def _infer_item_date(name: str, text_sample: str, default_date: str) -> str:
    m = COMPACT_DATE_RE.search(name)
    if m:
        return f"{m.group(1)}-{m.group(2)}-{m.group(3)}"
    m2 = ISO_DATE_RE.search(text_sample[:2500])
    if m2:
        return f"{m2.group(1)}-{m2.group(2)}-{m2.group(3)}"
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
    ) -> None:
        if config is not None:
            self.task_dir = Path(documents_dir).resolve().parent if documents_dir is not None else Path.cwd()
            self.view_id = str(config.get("view_id") or view_id)
            self.as_of_date = str(config.get("as_of_date") or as_of_date)
            self.cfg = None
            self.task_id = str(config["task_id"])
            self.deliverable = str(config.get("deliverable") or "memorandum.docx")
            self.public_contract_dict = dict(config["public_contract"])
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
            self.as_of_date = as_of_date
            self.cfg = spec(self.task_dir)
            self.task_id = self.cfg.task_id
            self.deliverable = self.cfg.deliverable
            self.public_contract_dict = self.cfg.public_contract(self.view_id)
            self.evidence_paths = dict(evidence(self.task_dir, self.view_id))
            merged_synth = dict(synthetic_docs or {})

        self._as_of_dt = date.fromisoformat(self.as_of_date)

        self._all_items: list[WorldItem] = []
        self._visible_items: dict[str, WorldItem] = {}
        self._hidden_future_ids: list[str] = []

        # Mutable enterprise state — wiped identically on every reset()!
        self.sent_emails: list[dict[str, Any]] = []
        self.tracker_writes: list[dict[str, Any]] = []
        self.opened_items: list[str] = []
        self.submission: dict[str, Any] | None = None
        self.submitted_deliverable_text: str = ""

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
        return cls(
            task_dir=None,
            config=cfg_dict,
            documents_dir=Path(documents_dir),
            extra_docs=extra_docs,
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
                kind = _classify_kind(path)
            else:
                raw = raw_override or b""
                sp = {"page:1": raw.decode("utf-8", errors="replace")}
                kind = _classify_kind(Path(rel))
            digest = hashlib.sha256(raw).hexdigest()
            sample = " ".join(str(v) for _, v in list(sp.items())[:4])
            item_dt_str = forced_date or _infer_item_date(rel, sample, "2024-06-15")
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
        self.opened_items = []
        self.submission = None
        self.submitted_deliverable_text = ""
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
        return {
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
            "submitted": self.submission is not None,
        }
