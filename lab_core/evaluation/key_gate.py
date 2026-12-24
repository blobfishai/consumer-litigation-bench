"""Post-redaction answer-key verification gate (K2) and cross-model consensus hold (K3).

K2 (`check_task_key`) inspects a single task folder (either benchmark vault layout or
Harbor 1.0 layout) after any redaction or document rewrite and reports:
  - FAIL:      concrete broken key (missing cited/referenced file, broken locator or
               quote, quote/anchor landing on redacted text or destroyed filter target,
               unsupported PROVEN label, or value absent from its pinned exhibit).
  - CANT_TELL: no redaction/citation breakage found, but one or more graded items
               require outside law, counsel opinion without a ruling, or a date/exhibit
               that cannot be verified mechanically from the redacted files alone.
  - PASS:      every citation, gold anchor, label, and graded item is consistent with
               intact, unredacted evidence in the task's own documents.

K3 (`evaluate_rollout_consensus`) reads finished rollout submissions across models,
excludes errored, timed-out, or unsubmitted runs, and holds any task where every model
with at least one finished run gives the same canonical value that differs from the key.

Diagnostics never echo secrets or raw PII values.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, field
from datetime import date, datetime
from decimal import Decimal
import json
from pathlib import Path
import re
from typing import Any

from openpyxl import load_workbook

from lab_core.evaluation.deterministic import canonical, compare_value, normalize
from lab_core.paths import read_json
from lab_core.schema import DeterministicCheck, TaskSpec, Verdict
from lab_core.tools import locate, spans
from lab_core.tools.filesystem import files as scan_files

# Exhibit prefix extraction in check names (e.g. ex04_, ex_02_, esi_01_) and filenames.
KEY_EXHIBIT_RE = re.compile(r"(?:^|[._-])((?:ex|esi))_?0*(\d+)(?=[._-]|$)", re.I)
FILE_EXHIBIT_RE = re.compile(r"(?i)(?:^|/|[^a-z0-9])(ex|esi)_?0*(\d+)(?=[_.\-]|$)")

# Redaction and anonymization tokens inserted by the redaction pipeline.
REDACTED_BRACKET_RE = re.compile(
    r"\[(?:"
    r"REDACTED[^\]]*|ADDRESS-REDACTED|DOB-REDACTED|SSN-REDACTED|EIN-REDACTED|"
    r"ZIP-REDACTED|BAR-NO-REDACTED|VENDOR-ID-REDACTED|CARD-REDACTED|URL-REDACTED|"
    r"UUID-REDACTED|MATTER-REDACTED|ID-REDACTED|NOTARY-[^\]]*|"
    r"EXHIBIT WITHHELD[^\]]*|Page \d+\s*[—-]\s*text unavailable[^\]]*"
    r")\]",
    re.I,
)
SURROGATE_TOKEN_RE = re.compile(
    r"\b(?:Party|Entity|Business|City|Rep)-[0-9A-F]{4}\b"
    r"|\bref-u-[0-9a-zA-Z]+\b",
    re.I,
)
ANY_REDACTION_RE = re.compile(
    REDACTED_BRACKET_RE.pattern + "|" + SURROGATE_TOKEN_RE.pattern + r"|\b00000\b",
    re.I,
)
WIPED_PDF_MARKER_RE = re.compile(
    r"text unavailable after visual pii redaction|exhibit withheld|redacted in full",
    re.I,
)
REDACTED_RECORD_HEADER_RE = re.compile(
    r"^\s*(?:[^\n|]+\|\s*Redacted Text Record\s*\|\s*Page \d+ of \d+|"
    r"PURE-TEXT REDACTED RECORD[^\n]*|REDACTION NOTICE:[^\n]*|-{10,})\s*$",
    re.I | re.M,
)

# Keywords indicating a check explicitly asks about already-redacted/withheld exhibits.
REDACTION_CLAIM_RE = re.compile(
    r"(?i)redacted_|withheld|unreadable|audio_transcript_gap|security_qa|credit_data|surrogate"
)
CREDENTIAL_CLAIM_RE = re.compile(r"(?i)plaintext_.*credential|credential_exposure|shared_credential")
UNREDACTED_PII_CLAIM_RE = re.compile(r"(?i)pii_redaction_required")

# Ordered Precedence caveat/defect indicators that disqualify overall_status == PROVEN.
# Note: use non-letter boundaries rather than \b because enum/id_set tokens use underscores.
PROVEN_DISQUALIFIER_RE = re.compile(
    r"(?i)(?:^|[^a-z])(DEFICIENT|OBJECTION|CONFLICT|UNTRACKED|MISSING|INCOMPLETE|NONCOMPLIANCE|"
    r"PLACEHOLDER|DISPUTE|CAVEAT|DEFENSE|OFFSET|SPLIT|PARTIAL|BOILERPLATE|INCOMPETENCE|"
    r"UNREFLECTED|UNVERIFIED|SHORTFALL|VIOLATION|DEFECT)(?:[^a-z]|$)"
)
PRECEDENCE_PROVEN_RE = re.compile(
    r"(?i)PROVEN.{0,120}(?:zero|only|clean|one-sided|no\s+(?:split|caveat|defense))"
)

# Page-number words in check keys (e.g. page_three_total_...).
PAGE_WORDS: dict[str, int] = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
    "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
}
PAGE_REF_IN_KEY_RE = re.compile(
    r"(?:^|[._-])page_?(one|two|three|four|five|six|seven|eight|nine|ten|\d+)(?=[._-]|$)",
    re.I,
)

# Scalar literal figure keywords that must appear in a pinned redacted/OCR exhibit.
PINNED_SCALAR_KEY_RE = re.compile(
    r"(?i)(?:^|[._-])(?:advertised|headline|option_funding|stated_limit|policy_limit)(?=[._-]|$)"
)
# Derived/computed date keys whose values are calculated rather than printed verbatim.
DERIVED_DATE_KEY_RE = re.compile(
    r"(?i)(?:due_date|deadline|hypothetical|period_start|period_end|authority_end|"
    r"expiration|cutoff|announce_date|corroborated_|_plus_|refresh_signing|week_end|latest_payment)"
)
COMPARISON_KEY_RE = re.compile(
    r"(?i)(?:^|[._-])(?:drop|change|delta|diff|avg|average|comparison|variance|spread)(?=[._-]|$)"
)
SIDE_SPLIT_RE = re.compile(r"(?i)_(?:to|vs|minus|plus|against|over)_")

# Known city tokens that can appear as structured filter criteria in check keys.
CITY_FILTER_PATTERNS: tuple[tuple[str, str], ...] = (
    ("los_angeles", "los angeles"),
    ("new_york", "new york"),
    ("san_francisco", "san francisco"),
    ("san_diego", "san diego"),
    ("las_vegas", "las vegas"),
    ("chicago", "chicago"),
    ("miami", "miami"),
    ("houston", "houston"),
    ("dallas", "dallas"),
    ("atlanta", "atlanta"),
    ("seattle", "seattle"),
    ("boston", "boston"),
    ("philadelphia", "philadelphia"),
    ("harrisburg", "harrisburg"),
    ("aiken", "aiken"),
)

CITY_FILTER_TOKENS: frozenset[str] = frozenset(
    tok for city_key, _ in CITY_FILTER_PATTERNS for tok in city_key.split("_")
)

# Generic English, legal, accounting, spreadsheet, and schema vocabulary used to distinguish
# ordinary descriptor tokens in check keys from proper-name / rep identifiers without keeping
# any list of personal names. Never add a person or company name from task files here.
GENERIC_KEY_VOCAB: frozenset[str] = frozenset({
    # Function words, connectors, prepositions, quantifiers
    "above", "across", "after", "against", "all", "alone", "along", "also", "among", "and",
    "any", "are", "around", "assuming", "before", "below", "between", "beyond", "both", "but",
    "each", "either", "every", "except", "excluding", "for", "from", "given", "has", "have",
    "including", "inside", "into", "less", "many", "minus", "more", "most", "much", "neither",
    "next", "non", "not", "off", "once", "only", "other", "out", "outside", "over", "own",
    "per", "plus", "same", "several", "since", "some", "such", "than", "that", "the", "their",
    "them", "then", "there", "these", "they", "this", "those", "through", "under", "until",
    "upon", "versus", "via", "was", "were", "what", "when", "where", "which", "while", "who",
    "whose", "with", "within", "without", "yet",
    # Numbers, ordinals, calendar
    "zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
    "eleven", "twelve", "first", "second", "third", "fourth", "fifth", "sixth", "seventh",
    "eighth", "ninth", "tenth", "single", "double", "triple", "half", "quarter", "twice",
    "jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "sept", "oct", "nov", "dec",
    "january", "february", "march", "april", "june", "july", "august", "september", "october",
    "november", "december", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday",
    "sunday",
    # Units, abbreviations, legal/finance/tech acronyms
    "abs", "ada", "ahi", "amt", "api", "aus", "avg", "bal", "bps", "ccp", "ceo", "cfo", "cio",
    "cli", "col", "cols", "coo", "cpp", "crm", "cst", "cto", "csv", "dob", "doc", "docx", "ecr",
    "ein", "eml", "erp", "esi", "est", "fcra", "fdcpa", "flsa", "fmla", "frcp", "fre", "ftc",
    "fte", "hipaa", "ids", "iof", "irs", "lpoa", "max", "mca", "min", "msa", "mst", "mtd", "nda",
    "num", "ocr", "pct", "pdf", "pii", "pmk", "pnl", "ppc", "ppt", "pptx", "pst", "qtd", "qty",
    "ref", "rep", "reps", "rfa", "rfp", "rfps", "rog", "roi", "row", "rows", "sec", "sla", "sop",
    "sow", "sql", "ssn", "std", "sub", "sum", "tab", "tabs", "tcpa", "ucc", "url", "urls", "usa",
    "usd", "utc", "utpcpl", "xls", "xlsx", "ytd", "zip", "zips",
    # Surrogate prefixes & structural tokens
    "business", "city", "entity", "party", "payee",
    # Generic English, legal, accounting, spreadsheet, and operations roots
    "absent", "absolute", "accept", "account", "accrual", "accrue", "action", "active", "actual",
    "add", "additional", "address", "adjust", "admin", "admission", "admit", "adverse",
    "advertised", "advice", "advise", "affiliate", "affirm", "affirmative", "age", "agency",
    "agent", "aggregate", "agree", "agreement", "alert", "allow", "allowance", "alter", "amend",
    "amendment", "amount", "analysis", "analyze", "announce", "annual", "answer", "appeal",
    "appear", "application", "apply", "approval", "approve", "arbitrate", "archive", "area",
    "assert", "assess", "asset", "assign", "assist", "assume", "attach", "attempt", "attest",
    "attorney", "audit", "authority", "authorize", "auto", "automated", "available", "average",
    "award", "back", "background", "bad", "balance", "ball", "bank", "banking", "bankruptcy",
    "bar", "base", "basic", "basis", "batch", "bates", "begin", "benefit", "best", "bid", "bill",
    "bind", "blank", "block", "board", "body", "bond", "bonus", "book", "borrow", "bottom",
    "bound", "box", "branch", "breach", "break", "breakdown", "brief", "broker", "budget",
    "build", "bulk", "bundle", "burst", "buy", "buyer", "cadence", "calculate", "calendar",
    "call", "campaign", "cancel", "cap", "capital", "card", "carrier", "case", "cash", "catch",
    "catchup", "category", "cause", "caveat", "ceiling", "cell", "cent", "center", "central",
    "certain", "certify", "chain", "change", "channel", "charge", "chart", "check", "chief",
    "chronology", "civil", "claim", "class", "clause", "clean", "clear", "clerk", "client",
    "close", "code", "cohort", "collect", "collection", "column", "combine", "commence",
    "commercial", "commingle", "commission", "commit", "common", "communicate", "company",
    "comparator", "compare", "compel", "compensate", "complaint", "complete", "compliance",
    "comply", "compute", "conclude", "condition", "conduct", "confirm", "conflict", "consecutive",
    "consent", "consist", "consistent", "consolidate", "construct", "consult", "consumer",
    "contact", "contain", "contempt", "content", "contest", "continue", "contract", "contribute",
    "control", "conversion", "convert", "copy", "core", "corporate", "correct", "correspond",
    "corroborate", "cost", "counsel", "count", "counter", "counterclaim", "counterparty",
    "county", "court", "covenant", "cover", "coverage", "covid", "create", "credit", "cross",
    "cumulative", "current", "custodian", "custom", "customer", "cut", "cutoff", "cycle",
    "daily", "damage", "dashboard", "data", "date", "day", "dead", "deadline", "deal", "debit",
    "debt", "decide", "decision", "declare", "decline", "deduct", "deduplicate", "deduplication",
    "default", "defect", "defend", "defense", "defer", "deficiency", "deficient", "define",
    "delay", "delete", "deliver", "delta", "demand", "denial", "deny", "depart", "department",
    "deposit", "deposition", "derive", "describe", "design", "designate", "detail", "detect",
    "determine", "device", "dialer", "diff", "differ", "difference", "direct", "director",
    "disaggregate", "disallow", "disburse", "discharge", "disclaim", "disclose", "disclosure",
    "discount", "discover", "discovery", "discrepancy", "dishonest", "dismiss", "dispatch",
    "disperse", "display", "dispose", "disposition", "dispute", "distinct", "distribute",
    "district", "divide", "divider", "division", "docket", "document", "dollar", "domestic",
    "down", "draft", "draw", "driver", "drop", "dual", "due", "duplicate", "duration", "duty",
    "earliest", "early", "earn", "economic", "edit", "effect", "effective", "elapsed",
    "electronic", "element", "eligible", "email", "embed", "embedded", "employ", "employee",
    "employer", "empty", "enable", "end", "enforce", "engage", "enotice", "enroll", "enter",
    "entry", "envelope", "equal", "equity", "error", "escrow", "establish", "estate", "estimate",
    "event", "evidence", "evidentiary", "exact", "examine", "example", "exceed", "excess",
    "exchange", "exclude", "exclusive", "execute", "executive", "exempt", "exercise", "exhibit",
    "exist", "exit", "expect", "expense", "expire", "explicit", "expose", "exposure", "express",
    "extend", "external", "extra", "extract", "face", "facility", "fact", "factor", "fail",
    "fair", "fall", "false", "fee", "feed", "fiduciary", "field", "figure", "file", "fill",
    "filter", "final", "finance", "financial", "find", "finding", "fine", "firm", "fiscal",
    "fix", "flag", "flat", "floor", "flow", "focus", "folder", "follow", "footer", "force",
    "forecast", "foreign", "forfeit", "form", "formal", "format", "formula", "forward", "found",
    "fraction", "frame", "fraud", "free", "frequent", "front", "full", "fund", "funnel",
    "future", "gag", "gain", "gap", "general", "generate", "generic", "global", "goal", "gold",
    "good", "govern", "grade", "grant", "grid", "gross", "ground", "group", "growth",
    "guarantee", "guide", "hand", "handle", "handoff", "hard", "head", "headcount", "header",
    "headline", "hear", "hearing", "help", "high", "hire", "historical", "history", "hold",
    "holder", "hour", "hourly", "hypothetical", "identify", "identity", "ignore", "image",
    "impact", "imply", "import", "impose", "improper", "improve", "inactive", "inbound",
    "incentive", "incident", "include", "inclusive", "income", "incompetent", "incomplete",
    "increase", "incur", "indemnity", "independent", "index", "indicate", "indirect",
    "individual", "induce", "industry", "infer", "inflow", "info", "inform", "initial",
    "initiate", "injunction", "inquire", "inquiry", "insert", "inspect", "install", "instance",
    "instant", "instruct", "instrument", "insurance", "insure", "insurer", "intact", "intake",
    "intent", "inter", "interest", "interim", "internal", "interpret", "interrogatory",
    "interval", "invalid", "inventory", "invest", "investigate", "invite", "invoice", "involve",
    "issue", "issuer", "item", "itemized", "job", "join", "joint", "judge", "judgment", "jump",
    "jurisdiction", "jury", "keep", "key", "kind", "kiting", "know", "knowledge", "label",
    "labor", "lack", "lag", "land", "language", "large", "last", "late", "latest", "launch",
    "law", "lawful", "lay", "layer", "lead", "leader", "leak", "lease", "least", "leave",
    "ledger", "left", "legal", "lend", "lender", "length", "letter", "level", "levy",
    "liability", "liable", "license", "licensure", "lien", "life", "lifetime", "lift", "limit",
    "line", "link", "liquid", "liquidate", "list", "litigate", "litigation", "live", "loan",
    "local", "locate", "locator", "lock", "log", "logged", "logic", "login", "long", "look",
    "loss", "low", "lower", "mail", "mailbox", "mailboxes", "main", "maintain", "major", "make",
    "manage", "manager", "mandate", "manifest", "manual", "map", "margin", "marginal", "mark",
    "market", "master", "match", "material", "matrix", "matter", "maximum", "mean", "measure",
    "mechanic", "media", "median", "mediate", "mediation", "meet", "member", "memo", "mention",
    "merchant", "merge", "merit", "message", "meta", "metadata", "method", "metric", "middle",
    "midpoint", "minimum", "minor", "minute", "misrepresent", "miss", "mismatch", "missing",
    "mix", "mixed", "mobile", "mock", "mode", "model", "modify", "money", "monitor", "month",
    "monthly", "motion", "move", "multi", "multiple", "mutual", "name", "named", "narrative",
    "native", "nature", "near", "need", "negative", "negotiate", "negotiator", "net", "network",
    "neutral", "new", "noise", "nominal", "none", "nonrepeat", "norm", "normal", "normalize",
    "notary", "note", "notice", "notify", "null", "number", "numeric", "object", "objection",
    "obligate", "observe", "obtain", "occur", "offer", "office", "officer", "official", "offset",
    "old", "omit", "omitted", "open", "operate", "opinion", "opportunities", "opportunity",
    "oppose", "option", "oral", "order", "ordinary", "origin", "original", "originate",
    "outbound", "outcome", "outer", "outlier", "output", "outstanding", "overall", "overdue",
    "overlap", "overpaid", "override", "oversee", "overstate", "overtime", "overview", "owe",
    "owner", "pack", "packet", "page", "paid", "pair", "panel", "paper", "paragraph", "parallel",
    "parent", "part", "partial", "participate", "particular", "pass", "password", "past",
    "patch", "path", "pattern", "pause", "pay", "payable", "payer", "payment", "payout",
    "payroll", "peak", "penalty", "pend", "pending", "people", "percent", "perform", "period",
    "perjury", "permit", "person", "personal", "personnel", "petition", "phase", "phone",
    "photo", "phrase", "physical", "pick", "pilot", "pin", "pipeline", "place", "placeholder",
    "plain", "plaintext", "plaintiff", "plan", "platform", "plead", "pledge", "point", "policy",
    "pool", "populate", "population", "portal", "portion", "position", "positive", "possess",
    "possible", "post", "postal", "posture", "potential", "power", "practice", "pre", "precede",
    "precedence", "predict", "prefer", "preliminary", "premise", "premium", "prepare", "present",
    "preserve", "preside", "pretense", "pretrial", "prevail", "prevent", "previous", "price",
    "pricing", "primary", "prime", "principal", "print", "prior", "private", "privilege", "pro",
    "probable", "probative", "procedure", "proceed", "process", "produce", "product", "profile",
    "profit", "program", "prohibit", "project", "promise", "promote", "prompt", "proof",
    "proper", "property", "proposal", "propose", "proprietary", "prospect", "protect", "prove",
    "proven", "provide", "provider", "provision", "proxy", "public", "publish", "pull",
    "purchase", "pure", "purge", "purpose", "push", "put", "qualify", "qualifying", "quality",
    "quantify", "quantity", "query", "question", "questionnaire", "queue", "quick", "quota",
    "quote", "raise", "range", "rank", "rate", "ratio", "raw", "reach", "read", "ready", "real",
    "reason", "rebuttal", "recall", "receipt", "receive", "recent", "recipient", "reclaim",
    "recognize", "recommend", "recompute", "recon", "reconcile", "reconsider", "reconstruct",
    "record", "recoup", "recover", "recruit", "recur", "redact", "redacted", "redaction",
    "reduce", "refer", "reference", "referral", "reflect", "refresh", "refund", "refuse",
    "refute", "regard", "region", "register", "registry", "regular", "regulate", "reimburse",
    "reject", "relate", "release", "relevant", "relief", "rely", "remain", "remedy", "remind",
    "reminder", "remit", "remote", "remove", "renegotiate", "renew", "rent", "repay", "repeat",
    "replace", "reply", "report", "represent", "reprice", "reproduce", "request", "require",
    "research", "reserve", "reside", "residual", "resign", "resolve", "resource", "respect",
    "respective", "respond", "response", "responsible", "responsive", "rest", "restitute",
    "restrict", "result", "retain", "retainer", "retaliate", "retention", "retro", "return",
    "reveal", "revenue", "reverse", "reversion", "review", "revise", "revision", "revoke",
    "reward", "right", "risk", "role", "roll", "rollout", "root", "round", "route", "routine",
    "rule", "run", "sabotage", "safe", "salary", "sale", "sales", "sample", "sanction",
    "satisfy", "save", "saving", "scale", "scan", "scenario", "schedule", "scheme", "scienter",
    "scope", "score", "screen", "script", "seal", "search", "secondary", "secret", "section",
    "secure", "security", "seed", "seek", "segment", "select", "self", "sell", "send", "senior",
    "sent", "separate", "sequence", "series", "serious", "serve", "service", "session", "set",
    "setoff", "settle", "severe", "severance", "shard", "share", "shared", "sheet", "shift",
    "ship", "short", "shortfall", "show", "side", "sign", "signal", "signature", "silent",
    "simple", "site", "size", "skill", "skip", "slide", "small", "snapshot", "social",
    "software", "sole", "solicitation", "solve", "sort", "source", "span", "speak", "speaker",
    "special", "specialist", "specific", "specify", "spend", "split", "spoliation", "spot",
    "spread", "spreadsheet", "staff", "stage", "stale", "stamp", "stand", "standard", "start",
    "state", "stated", "static", "statute", "statutory", "stay", "step", "stipulate", "stock",
    "stop", "store", "strategy", "strict", "strike", "string", "strip", "strong", "structure",
    "stub", "style", "subject", "submit", "subpart", "subsequent", "subsidiary", "substance",
    "substantial", "substantiate", "substitute", "subtotal", "subtract", "succeed", "success",
    "sue", "suffer", "sufficient", "suffix", "suggest", "suit", "suite", "summary", "summons",
    "super", "superior", "supplement", "supply", "support", "suppress", "surety", "surface",
    "surplus", "surrogate", "survey", "survive", "suspend", "sustain", "swap", "switch", "sworn",
    "sync", "synthetic", "system", "table", "tag", "tagged", "tail", "take", "tamper", "target",
    "task", "tax", "team", "tech", "technical", "telemarketing", "telephone", "template",
    "temporary", "tenure", "term", "terminate", "test", "testify", "testimony", "text",
    "threshold", "ticket", "tier", "time", "timeline", "timestamp", "title", "token",
    "tolerance", "toll", "tool", "top", "total", "touch", "trace", "track", "trade", "trail",
    "train", "transact", "transcript", "transfer", "transmit", "treat", "tree", "trial",
    "trigger", "trim", "truck", "true", "trust", "turn", "turnover", "type", "ultimate",
    "unable", "unanimous", "unassigned", "unauthorized", "unbilled", "uncollected",
    "unconfirmed", "uncovered", "undated", "undercut", "underlying", "underpaid", "understate",
    "undertake", "underwrite", "undisclosed", "undocumented", "unearned", "unethical",
    "unexecuted", "unfilled", "uniform", "unilateral", "union", "unique", "unit", "unity",
    "unjust", "unknown", "unlawful", "unless", "unmatched", "unnamed", "unpaid", "unproven",
    "unreadable", "unreconciled", "unrecorded", "unredacted", "unreflected", "unrelated",
    "unresolved", "unsigned", "unsubstantiated", "unsworn", "untagged", "untimely", "untracked",
    "untrusted", "unusual", "unverified", "update", "upload", "upper", "usage", "use", "user",
    "usual", "usurp", "utilize", "vacate", "vacation", "valid", "value", "variable", "variance",
    "vary", "vault", "vendor", "venue", "verbal", "verbatim", "verdict", "verify", "version",
    "vet", "video", "view", "violate", "violation", "virtual", "visible", "visual", "voice",
    "void", "volume", "voluntary", "wage", "waive", "waiver", "warn", "warrant", "watch", "way",
    "weak", "web", "website", "week", "weekly", "weight", "welcome", "whole", "wide", "will",
    "willful", "win", "window", "wing", "wipe", "wire", "withdraw", "withhold", "witness",
    "word", "work", "workbook", "worker", "workflow", "worksheet", "world", "worth", "write",
    "written", "wrong", "wrongful", "year", "yearly", "yes", "yield",
})

UNAMBIGUOUS_NON_NAME_SUFFIXES: tuple[str, ...] = (
    "tion", "sion", "ment", "ness", "ity", "ance", "ence", "able", "ible",
    "ious", "eous", "tive", "sive", "ify", "ize", "ise", "ship", "less", "ward", "wise",
)
GENERIC_KEY_PREFIXES: tuple[str, ...] = (
    "counter", "inter", "multi", "under", "auto", "over", "post", "dis", "mis", "non",
    "out", "pre", "sub", "re", "un",
)


def _is_generic_key_token(tok: str) -> bool:
    """Return True if `tok` is an ordinary English/schema descriptor rather than a name filter."""
    t = tok.lower()
    if len(t) < 3 or not t.isalpha():
        return True
    if t in GENERIC_KEY_VOCAB or t in CITY_FILTER_TOKENS:
        return True

    # Check unambiguous English abstract/adjectival suffixes (including plural forms).
    base_candidates = [t]
    if t.endswith("s") and len(t) > 4:
        base_candidates.append(t[:-1])
    if t.endswith("ies") and len(t) > 5:
        base_candidates.append(t[:-3] + "y")
    for cand in base_candidates:
        for suf in UNAMBIGUOUS_NON_NAME_SUFFIXES:
            if cand.endswith(suf) and len(cand) - len(suf) >= 4:
                return True

    def _matches_vocab_with_inflection(word: str) -> bool:
        if word in GENERIC_KEY_VOCAB:
            return True
        for suf in ("ies", "ied"):
            if word.endswith(suf) and len(word) > 4 and (word[:-3] + "y") in GENERIC_KEY_VOCAB:
                return True
        for suf in ("ers", "est", "ing", "es", "ed", "er", "ly", "s", "d"):
            if word.endswith(suf) and len(word) - len(suf) >= 3:
                stem = word[:-len(suf)]
                if stem in GENERIC_KEY_VOCAB or (stem + "e") in GENERIC_KEY_VOCAB:
                    return True
                if len(stem) >= 4 and stem[-1] == stem[-2] and stem[:-1] in GENERIC_KEY_VOCAB:
                    return True
        return False

    if _matches_vocab_with_inflection(t):
        return True

    for pref in GENERIC_KEY_PREFIXES:
        if t.startswith(pref) and len(t) - len(pref) >= 3:
            if _matches_vocab_with_inflection(t[len(pref):]):
                return True

    # Compound English words built from two >=4-char generic roots (e.g. placeholder, timestamp).
    if len(t) >= 8:
        for split in range(4, len(t) - 3):
            if t[:split] in GENERIC_KEY_VOCAB and _matches_vocab_with_inflection(t[split:]):
                return True
    return False

# Outside-law and opinion-without-ruling indicators for CANT_TELL (K1 proof rule).
OUTSIDE_LAW_KEY_RE = re.compile(
    r"(?i)(?:frcp_?33|frcp_?34|frcp_?37e|fre_?408|fre_?602|fre_?701|"
    r"acp_waived|subject_matter_waiver|controlling_withholding_authority|"
    r"privilege_and_disclosure_posture|document_dispositions|"
    r"pre_may_2024_b2b_exemption_rule|ftc_sec5_applies_regardless|"
    r"limitations_period_rule\.(?:statute|statute_nature)|"
    r"tcpa_statutory_exposure|atds_liability_risk_posture|"
    r"control_person_liability_conclusion|duties_salary_posture|"
    r"primary_class_exposure_driver|ex03_rule34_compliance_posture|"
    r"ordinary_allowance)"
)
OUTSIDE_LAW_VALUE_RE = re.compile(
    r"(?i)(?:WITHHOLD_ACP|WITHHOLD_WP|WITHHOLD_MEDIATION|PRIVILEGED_WORK_PRODUCT|"
    r"FRCP_34_|FRE_602|FRE_701|MISSING_RULE34_WITHHOLDING|EXEMPT_THRESHOLD_SHORTFALL|"
    r"EXEMPT_CLASSIFICATION_AND_SIGNING_RISK|CD_CAL_LR_16_15_8|"
    r"STATUTE_OF_LIMITATIONS_3YR|HIGH_RISK_AUTOMATED_BURST_CADENCE|"
    r"CONTROL_SHOWN_PRIMARY_VIOLATION)"
)
OPINION_KEY_RE = re.compile(
    r"(?i)(?:exhibit_responsiveness_matrix|recommended_discovery_remedy|"
    r"primary_discovery_remedy|required_remediation_actions|"
    r"advertising_substantiation_posture|primary_scienter_and_fiduciary_exposure|"
    r"primary_evidentiary_defect|credit_card_disclosure_posture)"
)
OPINION_VALUE_RE = re.compile(
    r"(?i)(?:UNSUBSTANTIATED_AGGREGATE_FUNDING_CLAIMS|UNSUBSTANTIATED_HEADLINE_FUNDING_CLAIMS|"
    r"DEMAND_NATIVE_PST_REPRODUCTION|COMPEL_NATIVE_REPRODUCTION|"
    r"RESPONSIVE_PRODUCE|NON_RESPONSIVE_WITHHOLD)"
)


@dataclass(frozen=True)
class TaskLayout:
    task_id: str
    task_dir: Path
    view: str
    is_harbor: bool
    spec_path: Path
    oracle_dir: Path
    docs_dir: Path
    instruction_path: Path | None
    docs_map: dict[str, Path]


@dataclass(frozen=True)
class KeyIssue:
    code: str
    severity: str  # "FAIL" | "CANT_TELL"
    rule: str      # "missing_file" | "broken_locator_or_quote" | "quote_on_redacted_text" | "unsupported_value_or_label" | "cant_tell"
    item: str
    file: str = ""
    locator: str = ""
    message: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class KeyCheckResult:
    task_id: str
    task_dir: str
    view: str
    status: str  # "PASS" | "FAIL" | "CANT_TELL"
    checked_items: int
    issues: list[KeyIssue] = field(default_factory=list)

    @property
    def failed_count(self) -> int:
        return sum(1 for i in self.issues if i.severity == "FAIL")

    @property
    def cant_tell_count(self) -> int:
        return sum(1 for i in self.issues if i.severity == "CANT_TELL")

    @property
    def ok(self) -> bool:
        return self.status == "PASS"

    @property
    def hard_fail(self) -> bool:
        return self.status == "FAIL"

    def to_dict(self) -> dict[str, Any]:
        return {
            "task_id": self.task_id,
            "task_dir": self.task_dir,
            "view": self.view,
            "status": self.status,
            "checked_items": self.checked_items,
            "failed_count": self.failed_count,
            "cant_tell_count": self.cant_tell_count,
            "issues": [i.to_dict() for i in self.issues],
        }


@dataclass(frozen=True)
class ConsensusHold:
    task_id: str
    item: str
    key_value: Any
    models_value: Any
    models_agreeing: int
    models_total: int
    runs_agreeing: int
    runs_total: int
    per_model_runs: dict[str, int]
    excluded_runs: int
    evidence: list[dict[str, Any]]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class ConsensusResult:
    task_id: str
    held: bool
    models_with_finished_runs: int
    finished_runs: int
    excluded_runs: int
    holds: list[ConsensusHold] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "task_id": self.task_id,
            "held": self.held,
            "models_with_finished_runs": self.models_with_finished_runs,
            "finished_runs": self.finished_runs,
            "excluded_runs": self.excluded_runs,
            "holds": [h.to_dict() for h in self.holds],
        }


def resolve_task_layout(task_path: Path | str, view: str = "view_a_base") -> TaskLayout:
    """Resolve either a Harbor 1.0 task folder or a benchmark vault task folder."""
    root = Path(task_path).resolve()
    if (root / "tests" / "task.json").is_file():
        is_harbor = True
        spec_path = root / "tests" / "task.json"
        base_docs_dir = root / "environment" / "documents"
        oracle_base = root / "tests" / "oracle"
        views_root = root / "tests" / "views"
        instruction_path = root / "instruction.md" if (root / "instruction.md").is_file() else None
    elif (root / "task.json").is_file():
        is_harbor = False
        spec_path = root / "task.json"
        base_docs_dir = root / "documents"
        oracle_base = root / "oracle"
        views_root = root / "views"
        instruction_path = root / "instruction.md" if (root / "instruction.md").is_file() else None
    else:
        raise FileNotFoundError(f"No task.json found under {root}")

    cfg = TaskSpec.model_validate_json(spec_path.read_bytes())
    docs_map = scan_files(base_docs_dir) if base_docs_dir.is_dir() else {}

    if view == "view_a_base":
        odir = oracle_base
    elif cfg.counterfactual and view == cfg.counterfactual.view_id:
        odir = views_root / view / "oracle"
        vdocs = views_root / view / "documents"
        extra = scan_files(vdocs) if vdocs.is_dir() else {}
        for name in cfg.counterfactual.withhold:
            docs_map.pop(name, None)
        docs_map = docs_map | extra
    else:
        raise ValueError(f"Unavailable view {view!r} for task {cfg.task_id}")

    return TaskLayout(
        task_id=cfg.task_id,
        task_dir=root,
        view=view,
        is_harbor=is_harbor,
        spec_path=spec_path,
        oracle_dir=odir,
        docs_dir=base_docs_dir,
        instruction_path=instruction_path,
        docs_map=docs_map,
    )


def _flatten_checks(
    checks: list[DeterministicCheck], findings: dict[str, Any], prefix: str = ""
) -> list[tuple[str, DeterministicCheck, Any]]:
    out: list[tuple[str, DeterministicCheck, Any]] = []
    for c in checks:
        path = f"{prefix}.{c.key}" if prefix else c.key
        val = findings.get(c.key) if isinstance(findings, dict) else None
        if c.kind == "object":
            out.extend(_flatten_checks(list(c.fields.values()), val if isinstance(val, dict) else {}, path))
        else:
            out.append((path, c, val))
    return out


def _resolve_locator_text(path: Path, locator: str, spans_cache: dict[Path, dict[str, str]]) -> str:
    """Resolve a locator via lab_core.tools.locate, with safe fallback for >25-cell XLSX ranges."""
    try:
        text = locate(path, locator)
        if text:
            return text
    except Exception:
        pass
    # Gold evidence targets occasionally specify a wide XLSX range (e.g. A1:G40) exceeding
    # the 25-cell interactive agent cap in xlsx_eval.cell_range(). Validate and read it directly.
    if locator.startswith("sheet:") and "!" in locator and ":" in locator and path.suffix.lower() in {".xlsx", ".xlsm"}:
        sheet_name, cell_rng = locator[6:].split("!", 1)
        m = re.fullmatch(r"([A-Za-z]+)(\d+):([A-Za-z]+)(\d+)", cell_rng.strip())
        if not m:
            return ""
        try:
            wb_val = load_workbook(path, data_only=True, read_only=True)
            try:
                if sheet_name not in wb_val.sheetnames:
                    return ""
                ws = wb_val[sheet_name]
                parts: list[str] = []
                for row in ws[cell_rng.strip()]:
                    cells = row if isinstance(row, tuple) else (row,)
                    for cell in cells:
                        if cell.value is not None:
                            parts.append(str(cell.value))
                return " ".join(parts)
            finally:
                wb_val.close()
        except Exception:
            return ""
    return ""


def _cached_spans(path: Path, spans_cache: dict[Path, dict[str, str]]) -> dict[str, str]:
    if path not in spans_cache:
        try:
            spans_cache[path] = spans(path)
        except Exception:
            spans_cache[path] = {}
    return spans_cache[path]


def _doc_full_text(path: Path, spans_cache: dict[Path, dict[str, str]]) -> str:
    sp = _cached_spans(path, spans_cache)
    return "\n".join(sp.values())


def _pdf_body_metrics(page_text: str) -> dict[str, int]:
    """Strip standard redaction header lines and measure surviving informative PDF page content."""
    body = REDACTED_RECORD_HEADER_RE.sub("", page_text)
    # Remove trailing page numbers / boilerplate labels like "Confidential 4"
    body_clean = re.sub(r"(?i)\bconfidential\b", " ", body)
    alpha_words = re.findall(r"[A-Za-z]{2,}", body_clean)
    # Multi-digit numbers (excluding standalone 1-digit page numbers)
    multi_nums = re.findall(r"\$?\d[\d,]*(?:\.\d+)?", body_clean)
    substantive_nums = [n for n in multi_nums if len(re.sub(r"[^\d]", "", n)) >= 2 or "$" in n]
    dollar_nums = re.findall(r"\$\s*\d[\d,]*(?:\.\d+)?", body_clean)
    dates = re.findall(
        r"\b(?:\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|\d{4}-\d{2}-\d{2}|"
        r"(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\s+\d{1,2},?\s+\d{2,4}|"
        r"\d{1,2}\s*(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)\s*\d{2,4})\b",
        body_clean,
        re.I,
    )
    return {
        "words": len(alpha_words),
        "substantive_nums": len(substantive_nums),
        "dollar_nums": len(dollar_nums),
        "dates": len(dates),
    }


def _date_in_text(iso_date: str, text: str) -> bool:
    """Return True if an ISO YYYY-MM-DD date appears in `text` in any common calendar format."""
    try:
        dt = datetime.strptime(iso_date, "%Y-%m-%d")
    except ValueError:
        return iso_date.lower() in text.lower()
    y, m, d = dt.year, dt.month, dt.day
    y2 = y % 100
    month_full = dt.strftime("%B")
    month_abbr = dt.strftime("%b")
    patterns = [
        rf"\b{y:04d}[-/]{m:02d}[-/]{d:02d}\b",
        rf"\b0?{m}[-/]0?{d}[-/](?:{y:04d}|{y2:02d})\b",
        rf"\b{month_full}\s+0?{d}(?:st|nd|rd|th)?(?:,|\s+of)?\s+{y:04d}\b",
        rf"\b{month_abbr}\.?\s+0?{d}(?:st|nd|rd|th)?(?:,|\s+of)?\s+{y:04d}\b",
        rf"\b0?{d}(?:st|nd|rd|th)?\s+(?:of\s+)?{month_full},?\s+{y:04d}\b",
        rf"\b0?{d}(?:st|nd|rd|th)?\s*(?:of\s+)?{month_abbr}\.?,?\s*{y:04d}\b",
        rf"\b0?{d}{month_abbr.upper()}{y:04d}\b",
    ]
    return any(re.search(pat, text, re.I) for pat in patterns)


_DATE_EXTRACT_PATTERNS: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"\b(\d{4})[-/](\d{1,2})[-/](\d{1,2})\b"), "ymd"),
    (re.compile(r"\b(\d{1,2})[-/](\d{1,2})[-/](\d{4}|\d{2})\b"), "mdy"),
    (
        re.compile(
            r"\b(jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|jul(?:y)?|"
            r"aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)"
            r"\.?\s+(\d{1,2})(?:st|nd|rd|th)?(?:,|\s+of)?\s+(\d{4})\b",
            re.I,
        ),
        "mon_d_y",
    ),
    (
        re.compile(
            r"\b(\d{1,2})(?:st|nd|rd|th)?\s+(?:of\s+)?(jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|"
            r"apr(?:il)?|may|jun(?:e)?|jul(?:y)?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|"
            r"nov(?:ember)?|dec(?:ember)?)\.?,?\s+(\d{4})\b",
            re.I,
        ),
        "d_mon_y",
    ),
)
_MONTH_MAP: dict[str, int] = {
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6,
    "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12,
}


def _extract_dates(text: str) -> set[date]:
    """Extract explicit calendar dates appearing in `text` in common numeric or month-name forms."""
    found: set[date] = set()
    for pat, fmt in _DATE_EXTRACT_PATTERNS:
        for m in pat.finditer(text):
            try:
                if fmt == "ymd":
                    y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
                elif fmt == "mdy":
                    mo, d, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
                    if y < 100:
                        y += 2000 if y < 70 else 1900
                elif fmt == "mon_d_y":
                    mo = _MONTH_MAP[m.group(1)[:3].lower()]
                    d, y = int(m.group(2)), int(m.group(3))
                else:
                    d = int(m.group(1))
                    mo = _MONTH_MAP[m.group(2)[:3].lower()]
                    y = int(m.group(3))
                if 1900 <= y <= 2100:
                    found.add(date(y, mo, d))
            except ValueError:
                pass
    return found


def _present_exhibits_prove_elapsed_days(
    top_key: str,
    check: DeterministicCheck,
    val: Any,
    present_ref_tuples: list[tuple[str, int]],
    docs_map: dict[str, Path],
    gold: dict[str, list[dict[str, Any]]],
    spans_cache: dict[Path, dict[str, str]],
) -> bool:
    """Return True iff anchored spans on present referenced exhibit(s) prove an elapsed-days integer."""
    if check.kind != "integer" or not isinstance(val, int) or isinstance(val, bool) or val <= 0:
        return False
    if not re.search(r"(?:^|_)days(?:_|$)", check.key, re.I):
        return False
    present_files = _exhibit_files_for_refs(present_ref_tuples, docs_map)
    if not present_files:
        return False
    present_names = {fn for fn, _ in present_files}

    gold_dates: set[date] = set()
    span_dates: set[date] = set()
    for tgt in gold.get(top_key) or []:
        fn = tgt.get("file", "")
        if fn not in present_names or fn not in docs_map:
            continue
        p = docs_map[fn]
        loc_texts = [_resolve_locator_text(p, loc, spans_cache) for loc in tgt.get("locators") or []]
        joined = "\n".join(t for t in loc_texts if t)
        if not joined:
            continue
        joined_norm = normalize(joined)
        for ph in tgt.get("must_contain_any") or []:
            if normalize(ph) in joined_norm:
                gold_dates.update(_extract_dates(ph))
        span_dates.update(_extract_dates(joined))

    def _has_diff(dates: set[date]) -> bool:
        ordered = sorted(dates)
        return any(
            abs((ordered[j] - ordered[i]).days) == val
            for i in range(len(ordered))
            for j in range(i + 1, len(ordered))
        )

    if len(gold_dates) >= 2 and _has_diff(gold_dates):
        return True
    if 2 <= len(span_dates) <= 6 and _has_diff(span_dates):
        return True
    return False


def _number_in_text(val: int | float, text: str) -> bool:
    """Return True if a literal numeric value appears in `text` (including comma or $k/$M notation)."""
    if isinstance(val, bool):
        return False
    d = Decimal(str(val)).normalize()
    s = format(d, "f")
    cands = {s}
    if float(val).is_integer():
        iv = int(round(float(val)))
        cands.add(str(iv))
        cands.add(f"{iv:,}")
        if iv >= 1000 and iv % 1000 == 0:
            cands.add(f"{iv // 1000}k")
            cands.add(f"{iv // 1000:,}k")
    else:
        f = float(val)
        cands.add(f"{f:,.2f}")
        cands.add(f"{f:.2f}")
    norm_txt = text.lower()
    for cand in cands:
        c_low = cand.lower()
        if re.search(rf"(?<![0-9.]){re.escape(c_low)}(?![0-9])", norm_txt):
            return True
    return False


def _extract_surrogate_ids_in_key(key: str) -> set[str]:
    """Return normalized surrogate tokens explicitly named in a check key (e.g. party_9487 -> party-9487)."""
    out: set[str] = set()
    for m in re.finditer(r"(?i)\b(party|entity|business|city|rep)[_-]([0-9a-f]{4})\b", key):
        out.add(f"{m.group(1).lower()}-{m.group(2).lower()}")
    return out


def _exhibit_files_for_refs(refs: list[tuple[str, int]], docs_map: dict[str, Path]) -> list[tuple[str, Path]]:
    ref_set = set(refs)
    matched: list[tuple[str, Path]] = []
    for fname, p in sorted(docs_map.items()):
        for m in FILE_EXHIBIT_RE.finditer(fname):
            if (m.group(1).lower(), int(m.group(2))) in ref_set:
                matched.append((fname, p))
                break
    return matched


def _xlsx_workbook_structure(path: Path) -> dict[str, Any]:
    """Inspect sheet names, header cells, zip columns, URL columns, and anonymized tokens in an XLSX."""
    info: dict[str, Any] = {
        "sheetnames": [],
        "anonymized_sheets": 0,
        "anonymized_headers": 0,
        "has_business_tokens": False,
        "has_city_tokens": False,
        "has_party_or_rep_tokens": False,
        "has_ref_u_urls": False,
        "has_real_http_urls": False,
        "zip_values": set(),
        "zip_zero_count": 0,
        "all_text_lower": "",
    }
    text_parts: list[str] = []
    try:
        wb = load_workbook(path, data_only=True, read_only=True)
    except Exception:
        return info
    try:
        info["sheetnames"] = list(wb.sheetnames)
        for sname in wb.sheetnames:
            text_parts.append(sname)
            if re.fullmatch(r"(?:Rep|Party)-[0-9A-F]{4}", sname.strip(), re.I):
                info["anonymized_sheets"] += 1
        for ws in wb.worksheets:
            zip_cols: set[int] = set()
            url_cols: set[int] = set()
            for r_idx, row in enumerate(ws.iter_rows(max_row=2000, values_only=True)):
                for c_idx, val in enumerate(row):
                    if val is None:
                        continue
                    s = str(val).strip()
                    if not s:
                        continue
                    text_parts.append(s)
                    if r_idx == 0:
                        if re.fullmatch(r"(?:Party|Rep|Entity)-[0-9A-F]{4}", s, re.I):
                            info["anonymized_headers"] += 1
                    if r_idx < 10:
                        s_low = s.lower()
                        if re.search(r"\b(?:zip|postal)\b", s_low):
                            zip_cols.add(c_idx)
                        if re.search(r"\b(?:url|link|website|opportunity\s*link)\b", s_low):
                            url_cols.add(c_idx)
                    if re.search(r"\bBusiness-[0-9A-F]{4}\b", s, re.I):
                        info["has_business_tokens"] = True
                        if re.fullmatch(r"Business-[0-9A-F]{4}", s, re.I):
                            info["bare_business_tokens"] = info.get("bare_business_tokens", 0) + 1
                    if re.search(r"\bCity-[0-9A-F]{4}\b", s, re.I):
                        info["has_city_tokens"] = True
                    if re.search(r"\b(?:Party|Rep)-[0-9A-F]{4}\b", s, re.I):
                        info["has_party_or_rep_tokens"] = True
                    if re.search(r"\bref-u-[0-9a-zA-Z]+\b|\[URL-REDACTED\]", s, re.I):
                        info["has_ref_u_urls"] = True
                    elif re.search(r"https?://(?!example\.|redacted)", s, re.I) and "ref-u-" not in s.lower():
                        info["has_real_http_urls"] = True
                    if r_idx > 0 and c_idx in zip_cols:
                        z = re.sub(r"\.0$", "", s)
                        if re.fullmatch(r"\d{5}(?:-\d{4})?", z):
                            info["zip_values"].add(z)
                            if z == "00000":
                                info["zip_zero_count"] += 1
    finally:
        wb.close()
    info["all_text_lower"] = "\n".join(text_parts).lower()
    return info


def _count_unredacted_named_invoices(docs_map: dict[str, Path], spans_cache: dict[Path, dict[str, str]], key_path: str) -> tuple[int, int]:
    """Count invoice PDFs that still display an unredacted client/company name (never logging names)."""
    # Restrict to state-prefixed invoice PDFs when the check key starts with a 2-letter state prefix (e.g. pa_).
    m_st = re.match(r"^([a-z]{2})_", key_path.split(".")[-1].lower())
    state_prefix = m_st.group(1).upper() if m_st else ""
    inv_pdfs = [
        (fname, p)
        for fname, p in sorted(docs_map.items())
        if p.suffix.lower() == ".pdf" and re.search(r"(?i)(?:^|/)inv[-_]", fname)
    ]
    if state_prefix:
        st_pdfs = [x for x in inv_pdfs if re.search(rf"(?i)(?:^|/)inv[-_]{state_prefix}[-_]", x[0])]
        if st_pdfs:
            inv_pdfs = st_pdfs
    if not inv_pdfs:
        return 0, 0

    named_count = 0
    for _fname, p in inv_pdfs:
        txt = _cached_spans(p, spans_cache).get("page:1", "")
        if not txt:
            continue
        lines = [ln.strip() for ln in txt.splitlines() if ln.strip()]
        has_name = False
        # Format A: Invoice with client "Attention: <Company/Person>" (skipping blank, bare LLC/Inc, or Account Receivables)
        for idx, ln in enumerate(lines[:15]):
            m_att = re.match(r"^Attention:\s*(.*)$", ln)
            if m_att:
                rest = m_att.group(1).strip()
                if rest and not re.fullmatch(
                    r"(?:Account(?:\s+Receivables)?|Receivables|LLC|Inc\.?|L\.L\.C\.?|[A-Z]{2}|\[REDACTED[^\]]*\])",
                    rest,
                    re.I,
                ):
                    cleaned = re.sub(
                        r"\b(?:LLC|Inc|Account|Receivables|Customer|Invoice|Payment|Advice)\b",
                        "",
                        rest,
                        flags=re.I,
                    )
                    if re.search(r"[A-Za-z]{3,}", cleaned):
                        has_name = True
                        break
            # Format B: Payment Advice with standalone "Customer" followed by client line
            if ln == "Customer" and idx + 1 < len(lines):
                nxt = lines[idx + 1]
                if (
                    not re.match(
                        r"^(?:Invoice|Payment|Reference|Date|Amount|Total|Page|USD|LLC|Inc\.?|CA|PA|GA|To:|Attention:|\[REDACTED|CN-|INV-|\d)",
                        nxt,
                        re.I,
                    )
                    and len(re.findall(r"[A-Za-z]{2,}", nxt)) >= 2
                ):
                    has_name = True
                    break
        if has_name:
            named_count += 1
    return named_count, len(inv_pdfs)


def _pptx_table_groups(path: Path, spans_cache: dict[Path, dict[str, str]]) -> list[tuple[str, str, int]]:
    """Group PPTX table rows by `slide:N:table:T` with lowercase text and distinct Party-/Rep- count."""
    sp = _cached_spans(path, spans_cache)
    groups: dict[str, list[str]] = {}
    for loc, txt in sp.items():
        m = re.match(r"^(slide:\d+:table:\d+):row:\d+$", loc)
        if m:
            groups.setdefault(m.group(1), []).append(txt)
    out: list[tuple[str, str, int]] = []
    for tid, rows in groups.items():
        joined = "\n".join(rows)
        pr_tokens = {m.group(0).upper() for m in re.finditer(r"\b(?:Party|Rep)-[0-9A-F]{4}\b", joined, re.I)}
        out.append((tid, joined.lower(), len(pr_tokens)))
    return out


def check_task_key(task_path: Path | str, view: str = "view_a_base") -> KeyCheckResult:
    """Run K2 post-redaction answer-key verification on one task folder."""
    layout = resolve_task_layout(task_path, view=view)
    cfg = TaskSpec.model_validate_json(layout.spec_path.read_bytes())
    contract = cfg.view_contracts[view]
    verdict_path = layout.oracle_dir / "verdict.json"
    gold_path = layout.oracle_dir / "gold_evidence.json"

    issues: list[KeyIssue] = []
    if not verdict_path.is_file():
        issues.append(KeyIssue("MISSING_ORACLE_VERDICT", "FAIL", "missing_file", "overall_status", str(verdict_path.name), "", "Oracle verdict.json is missing."))
        return KeyCheckResult(layout.task_id, layout.task_dir.name, view, "FAIL", 0, issues)

    verdict_raw = read_json(verdict_path)
    verdict = Verdict.model_validate(verdict_raw)
    gold: dict[str, list[dict[str, Any]]] = read_json(gold_path) if gold_path.is_file() else {}
    leaves = _flatten_checks(contract.deterministic_checks, verdict_raw.get("findings", {}))
    checked_items = 1 + len(leaves)
    docs_map = layout.docs_map
    spans_cache: dict[Path, dict[str, str]] = {}

    # ------------------------------------------------------------------
    # Rule 1: Missing cited files, inventory mismatches, or missing exhibits
    # ------------------------------------------------------------------
    if view == "view_a_base":
        expected_docs = set(cfg.documents)
        actual_docs = set(docs_map)
        for missing_doc in sorted(expected_docs - actual_docs):
            issues.append(KeyIssue(
                "MISSING_DOCUMENT_IN_FOLDER", "FAIL", "missing_file", "documents",
                missing_doc, "", f"Document {missing_doc} is listed in task.json but missing from documents/."
            ))

    for cit in verdict.citations:
        if cit.file not in docs_map:
            issues.append(KeyIssue(
                "MISSING_CITED_FILE", "FAIL", "missing_file", cit.claim_key,
                cit.file, cit.locator, f"Oracle citation for {cit.claim_key} cites missing file {cit.file}."
            ))

    for ck, targets in gold.items():
        for tgt in targets:
            fn = tgt.get("file", "")
            if fn not in docs_map:
                issues.append(KeyIssue(
                    "MISSING_GOLD_FILE", "FAIL", "missing_file", ck,
                    fn, ",".join(tgt.get("locators", [])),
                    f"gold_evidence.json for {ck} cites missing file {fn}."
                ))

    present_exhibits: set[tuple[str, int]] = set()
    for fname in docs_map:
        for m in FILE_EXHIBIT_RE.finditer(fname):
            present_exhibits.add((m.group(1).lower(), int(m.group(2))))

    missing_referenced_exhibits: set[str] = set()
    for item_path, check, val in leaves:
        refs = [(m.group(1).lower(), int(m.group(2))) for m in KEY_EXHIBIT_RE.finditer(item_path)]
        if not refs:
            continue
        missing_refs = sorted({f"{p.upper()}_{n:02d}" for p, n in refs if (p, n) not in present_exhibits})
        present_ref_tuples = [(p, n) for p, n in refs if (p, n) in present_exhibits]
        present_refs = sorted({f"{p.upper()}_{n:02d}" for p, n in present_ref_tuples})
        if not missing_refs:
            continue
        # If the key compares or computes an interval between two sides (e.g. ex06_..._to_ex01_...),
        # check whether an entire side of the interval/comparison lacks any present exhibit.
        side_completely_missing = False
        for seg in SIDE_SPLIT_RE.split(check.key):
            seg_refs = [(m.group(1).lower(), int(m.group(2))) for m in KEY_EXHIBIT_RE.finditer(seg)]
            if seg_refs and not any(r in present_exhibits for r in seg_refs):
                side_completely_missing = True
                break
        if not present_refs or side_completely_missing or check.kind in {"enum", "boolean", "id_set"}:
            missing_referenced_exhibits.update(missing_refs)
            issues.append(KeyIssue(
                "MISSING_REFERENCED_EXHIBIT", "FAIL", "missing_file", item_path,
                ",".join(missing_refs), "",
                f"Graded item {item_path} depends on exhibit(s) {', '.join(missing_refs)}, which are absent from documents/."
            ))
        elif _present_exhibits_prove_elapsed_days(
            item_path.split(".")[0], check, val, present_ref_tuples, docs_map, gold, spans_cache
        ):
            # Present referenced exhibit(s) alone contain both anchored dates proving this interval.
            continue
        else:
            missing_referenced_exhibits.update(missing_refs)
            issues.append(KeyIssue(
                "PARTIALLY_MISSING_REFERENCED_EXHIBIT", "CANT_TELL", "cant_tell", item_path,
                ",".join(missing_refs), "",
                f"Graded item {item_path} names absent exhibit(s) {', '.join(missing_refs)} alongside present exhibit(s) {', '.join(present_refs)}; cannot mechanically confirm whether absent exhibit was required."
            ))

    # ------------------------------------------------------------------
    # Rule 2: Broken locators or non-matching quotes in verdict / gold_evidence
    # ------------------------------------------------------------------
    cit_spans_by_claim: dict[str, list[tuple[str, str, str, str]]] = defaultdict(list)
    for cit in verdict.citations:
        if cit.file not in docs_map:
            continue
        span_text = _resolve_locator_text(docs_map[cit.file], cit.locator, spans_cache)
        if not span_text:
            issues.append(KeyIssue(
                "BROKEN_CITATION_LOCATOR", "FAIL", "broken_locator_or_quote", cit.claim_key,
                cit.file, cit.locator,
                f"Oracle citation locator {cit.file} @ {cit.locator} returned empty text or could not be resolved."
            ))
            continue
        if normalize(cit.quote) not in normalize(span_text):
            issues.append(KeyIssue(
                "CITATION_QUOTE_MISMATCH", "FAIL", "broken_locator_or_quote", cit.claim_key,
                cit.file, cit.locator,
                f"Oracle citation quote for {cit.claim_key} no longer matches {cit.file} @ {cit.locator}."
            ))
        cit_spans_by_claim[cit.claim_key].append((cit.file, cit.locator, cit.quote, span_text))

    # Check gold_evidence.json locators and phrases (group by claim_key + file for match check)
    gold_file_hits: dict[tuple[str, str], bool] = defaultdict(bool)
    gold_target_analysis: list[tuple[str, dict[str, Any], list[str], list[str], str]] = []
    for ck, targets in gold.items():
        for tgt in targets:
            fn = tgt.get("file", "")
            if fn not in docs_map:
                continue
            p = docs_map[fn]
            loc_texts: list[str] = []
            for loc in tgt.get("locators", []):
                txt = _resolve_locator_text(p, loc, spans_cache)
                if not txt:
                    issues.append(KeyIssue(
                        "BROKEN_GOLD_LOCATOR", "FAIL", "broken_locator_or_quote", ck,
                        fn, loc,
                        f"gold_evidence.json locator {fn} @ {loc} could not be resolved or is empty."
                    ))
                else:
                    loc_texts.append(txt)
            joined_norm = normalize("\n".join(loc_texts))
            phrases = list(tgt.get("must_contain_any") or [])
            matched_ph = [ph for ph in phrases if normalize(ph) in joined_norm]
            missed_ph = [ph for ph in phrases if normalize(ph) not in joined_norm]
            if matched_ph:
                gold_file_hits[(ck, fn)] = True
            gold_target_analysis.append((ck, tgt, matched_ph, missed_ph, "\n".join(loc_texts)))

    for (ck, fn), hit in gold_file_hits.items():
        if not hit:
            issues.append(KeyIssue(
                "GOLD_ANCHOR_PHRASE_MISS", "FAIL", "broken_locator_or_quote", ck,
                fn, "",
                f"No gold_evidence.json phrase for {ck} matches {fn} at its listed locators."
            ))
    # Also catch any (ck, fn) that never had a True entry in gold_file_hits
    seen_gold_pairs = {(ck, tgt.get("file", "")) for ck, targets in gold.items() for tgt in targets if tgt.get("file", "") in docs_map}
    for ck, fn in sorted(seen_gold_pairs):
        if not gold_file_hits.get((ck, fn), False):
            issues.append(KeyIssue(
                "GOLD_ANCHOR_PHRASE_MISS", "FAIL", "broken_locator_or_quote", ck,
                fn, "",
                f"No gold_evidence.json phrase for {ck} matches {fn} at its listed locators."
            ))

    # ------------------------------------------------------------------
    # Rule 3: Quotes/spans landing on redacted text & redaction-destroyed targets
    # ------------------------------------------------------------------
    findings_top = verdict_raw.get("findings", {})

    def _claim_allows_redaction(ck: str) -> bool:
        val_str = json.dumps(findings_top.get(ck, ""), ensure_ascii=False)
        if CREDENTIAL_CLAIM_RE.search(val_str) or UNREDACTED_PII_CLAIM_RE.search(val_str):
            return False
        return bool(REDACTION_CLAIM_RE.search(ck) or REDACTION_CLAIM_RE.search(val_str))

    # 3a. Gold anchors re-anchored to redacted text after original phrase disappeared
    for ck, tgt, matched_ph, missed_ph, _joined in gold_target_analysis:
        if not matched_ph:
            continue
        surrogates_in_key = _extract_surrogate_ids_in_key(ck)
        if _claim_allows_redaction(ck):
            continue
        def _is_redacted_phrase(ph: str) -> bool:
            if REDACTED_BRACKET_RE.search(ph):
                return True
            for sm in SURROGATE_TOKEN_RE.finditer(ph):
                if sm.group(0).lower() not in surrogates_in_key:
                    return True
            return bool(re.fullmatch(r"\s*00000\s*", ph))

        non_red_matched = [ph for ph in matched_ph if not _is_redacted_phrase(ph)]
        non_red_missed = [ph for ph in missed_ph if not _is_redacted_phrase(ph)]
        if not non_red_matched and non_red_missed:
            issues.append(KeyIssue(
                "GOLD_REANCHORED_TO_REDACTED_TEXT", "FAIL", "quote_on_redacted_text", ck,
                tgt.get("file", ""), ",".join(tgt.get("locators", [])[:2]),
                f"Original unredacted gold phrase(s) vanished from {tgt.get('file', '')}; only redacted/anonymized placeholder phrases still match."
            ))

    # 3a-ii. Oracle citation quote itself collapsed solely to redacted/anonymized placeholders
    for cit in verdict.citations:
        if cit.file not in docs_map:
            continue
        if _claim_allows_redaction(cit.claim_key):
            continue
        surrogates_in_key = _extract_surrogate_ids_in_key(cit.claim_key)
        has_red_tok = bool(REDACTED_BRACKET_RE.search(cit.quote)) or any(
            sm.group(0).lower() not in surrogates_in_key for sm in SURROGATE_TOKEN_RE.finditer(cit.quote)
        )
        if has_red_tok:
            stripped = ANY_REDACTION_RE.sub(" ", cit.quote)
            rem_words = re.findall(r"[A-Za-z]{2,}", stripped)
            if len(rem_words) < 2:
                issues.append(KeyIssue(
                    "QUOTE_LANDED_ON_REDACTED_PLACEHOLDER", "FAIL", "quote_on_redacted_text",
                    cit.claim_key, cit.file, cit.locator,
                    f"Oracle citation quote at {cit.file} @ {cit.locator} lands directly on redacted/anonymized placeholder text with no surviving proof."
                ))

    # 3b. Redaction directly contradicts key claims (plaintext credentials exposed, PII redaction required)
    for item_path, check, val in leaves:
        val_str = json.dumps(val, ensure_ascii=False)
        top_key = item_path.split(".")[0]
        if CREDENTIAL_CLAIM_RE.search(val_str):
            # Inspect cited files or pinned exhibit for redacted password/username tags
            refs = [(m.group(1).lower(), int(m.group(2))) for m in KEY_EXHIBIT_RE.finditer(item_path)]
            target_files = _exhibit_files_for_refs(refs, docs_map) if refs else [
                (fn, docs_map[fn]) for fn, _, _, _ in cit_spans_by_claim.get(top_key, []) if fn in docs_map
            ]
            if not target_files:
                target_files = list(docs_map.items())
            for fn, p in target_files:
                ftxt = _doc_full_text(p, spans_cache)
                if re.search(r"\[REDACTED-(?:PASSWORD|USERNAME|CREDENTIAL)\]", ftxt, re.I):
                    issues.append(KeyIssue(
                        "REDACTION_CONTRADICTS_CREDENTIAL_CLAIM", "FAIL", "quote_on_redacted_text",
                        item_path, fn, "",
                        f"Key asserts plaintext/shared credential exposure, but {fn} has credentials replaced with redaction placeholders."
                    ))
                    break

    # Precompute full document texts and XLSX structures lazily
    xlsx_cache: dict[Path, dict[str, Any]] = {}

    def _get_xlsx(p: Path) -> dict[str, Any]:
        if p not in xlsx_cache:
            xlsx_cache[p] = _xlsx_workbook_structure(p)
        return xlsx_cache[p]

    # 3c. Wiped PDF pages / exhibits after redaction
    # Check both whole-exhibit wipes (L-43 EX_03) and page-specific/comparison wipes (L-25 EX_04 p.3, L-40 EX_08 p.4).
    for ck, tgt, _matched_ph, missed_ph, _joined in gold_target_analysis:
        fn = tgt.get("file", "")
        if fn not in docs_map or docs_map[fn].suffix.lower() != ".pdf":
            continue
        p = docs_map[fn]
        sp = _cached_spans(p, spans_cache)
        page_items = [(k, v) for k, v in sp.items() if k.startswith("page:")]
        if not page_items:
            continue
        is_redacted_pdf = any(REDACTED_RECORD_HEADER_RE.search(v) or WIPED_PDF_MARKER_RE.search(v) for _, v in page_items)
        if not is_redacted_pdf:
            continue
        # Count substantive missed phrases (len >= 2 words, not redacted)
        substantive_missed = [ph for ph in missed_ph if len(re.findall(r"[A-Za-z0-9]{2,}", ph)) >= 2 and not ANY_REDACTION_RE.search(ph)]
        avg_words = sum(_pdf_body_metrics(v)["words"] for _, v in page_items) / len(page_items)
        if avg_words < 20 and len(substantive_missed) >= 2:
            issues.append(KeyIssue(
                "REDACTION_WIPED_PDF_EXHIBIT", "FAIL", "quote_on_redacted_text", ck,
                fn, ",".join(tgt.get("locators", [])[:2]),
                f"Redacted PDF {fn} averages only {avg_words:.1f} non-header words/page and lost {len(substantive_missed)} original gold evidence phrase(s)."
            ))

    for item_path, check, val in leaves:
        top_key = item_path.split(".")[0]
        refs = [(m.group(1).lower(), int(m.group(2))) for m in KEY_EXHIBIT_RE.finditer(item_path)]
        pinned_files = _exhibit_files_for_refs(refs, docs_map)

        # Explicitly named page number in key (e.g. page_three_total_...)
        m_pg = PAGE_REF_IN_KEY_RE.search(item_path)
        if m_pg and check.kind in {"number", "integer"}:
            pg_tok = m_pg.group(1).lower()
            pg_num = PAGE_WORDS.get(pg_tok) or (int(pg_tok) if pg_tok.isdigit() else None)
            if pg_num is not None:
                cand_pdfs = [(fn, p) for fn, p in pinned_files if p.suffix.lower() == ".pdf"]
                if not cand_pdfs:
                    cand_pdfs = [(fn, docs_map[fn]) for fn, _, _, _ in cit_spans_by_claim.get(top_key, []) if fn in docs_map and docs_map[fn].suffix.lower() == ".pdf"]
                for fn, p in cand_pdfs:
                    sp = _cached_spans(p, spans_cache)
                    pg_txt = sp.get(f"page:{pg_num}", "")
                    if pg_txt and (REDACTED_RECORD_HEADER_RE.search(pg_txt) or WIPED_PDF_MARKER_RE.search(pg_txt)):
                        met = _pdf_body_metrics(pg_txt)
                        if met["words"] < 15 and met["substantive_nums"] == 0:
                            issues.append(KeyIssue(
                                "REDACTION_WIPED_PDF_PAGE", "FAIL", "quote_on_redacted_text",
                                item_path, fn, f"page:{pg_num}",
                                f"Key grades numeric value from {fn} page:{pg_num}, but redaction left zero numeric figures on that page."
                            ))

        # Single-exhibit PDF wiped of dates/numbers needed by a pinned date/amount check
        leaf_refs = [(m.group(1).lower(), int(m.group(2))) for m in KEY_EXHIBIT_RE.finditer(check.key)]
        if len(leaf_refs) == 1:
            leaf_files = _exhibit_files_for_refs(leaf_refs, docs_map)
            for fn, p in leaf_files:
                if p.suffix.lower() != ".pdf":
                    continue
                sp = _cached_spans(p, spans_cache)
                page_items = sorted(
                    ((int(k.split(":")[1]), v) for k, v in sp.items() if k.startswith("page:") and k.split(":")[1].isdigit()),
                    key=lambda kv: kv[0],
                )
                if not page_items:
                    continue
                is_red_pdf = any(REDACTED_RECORD_HEADER_RE.search(v) or WIPED_PDF_MARKER_RE.search(v) for _, v in page_items)
                if not is_red_pdf:
                    continue
                # Comparison / drop / average check on a redacted PDF deck where a page immediately
                # following a data-rich page (or a cited page) was wiped of numeric content.
                if check.kind in {"number", "integer"} and COMPARISON_KEY_RE.search(check.key):
                    full_pdf = "\n".join(v for _, v in page_items)
                    if not _number_in_text(val, full_pdf):
                        metrics_by_pg = {pnum: _pdf_body_metrics(ptxt) for pnum, ptxt in page_items}
                        data_rich_pgs = {
                            pnum for pnum, m in metrics_by_pg.items()
                            if m["dollar_nums"] >= 3 or m["substantive_nums"] >= 8
                        }
                        watch_pgs = {n + 1 for n in data_rich_pgs}
                        for pnum, _ptxt in page_items:
                            if pnum not in watch_pgs:
                                continue
                            met = metrics_by_pg[pnum]
                            if met["words"] < 12 and met["substantive_nums"] == 0:
                                issues.append(KeyIssue(
                                    "REDACTION_WIPED_COMPARISON_PAGE", "FAIL", "quote_on_redacted_text",
                                    item_path, fn, f"page:{pnum}",
                                    f"Key computes {check.key} from redacted PDF {fn}, but comparison page:{pnum} following data page:{pnum - 1} was wiped of numeric data."
                                ))
                                break

    # Precompute concatenated corpus text (used by Rules 3d and 4b)
    all_docs_text = "\n".join(_doc_full_text(p, spans_cache) for p in docs_map.values())
    all_docs_lower = all_docs_text.lower()

    # 3d. Systematically anonymized structured-data filter targets (ZIPs, URLs, suffixes, cities, reps, unredacted counts)
    for item_path, check, val in leaves:
        low_path = item_path.lower()
        low_key = check.key.lower()
        refs = [(m.group(1).lower(), int(m.group(2))) for m in KEY_EXHIBIT_RE.finditer(item_path)]
        leaf_refs = [(m.group(1).lower(), int(m.group(2))) for m in KEY_EXHIBIT_RE.finditer(check.key)]
        target_refs = leaf_refs or refs
        target_files = _exhibit_files_for_refs(target_refs, docs_map) if target_refs else []
        xlsx_targets = [(fn, p) for fn, p in target_files if p.suffix.lower() in {".xlsx", ".xlsm"}]

        # (i) Zeroed ZIP codes (e.g. distinct_zips > 1 when all zips are 00000)
        if re.search(r"distinct_zips|unique_zips|zip_count", low_key) and isinstance(val, int) and val > 1:
            for fn, p in xlsx_targets:
                xinfo = _get_xlsx(p)
                if xinfo["zip_zero_count"] > 0 and len(xinfo["zip_values"]) < val:
                    issues.append(KeyIssue(
                        "REDACTION_DESTROYED_ZIP_CODES", "FAIL", "quote_on_redacted_text",
                        item_path, fn, "",
                        f"Key expects {val} distinct ZIP codes from {fn}, but redaction replaced ZIP values with 00000 ({len(xinfo['zip_values'])} distinct remaining)."
                    ))

        # (ii) Opaque anonymized URLs (e.g. url_mismatches when URLs are ref-u-*)
        if re.search(r"url_mismatch|url_match", low_path):
            for fn, p in xlsx_targets:
                xinfo = _get_xlsx(p)
                if xinfo["has_ref_u_urls"] and not xinfo["has_real_http_urls"]:
                    issues.append(KeyIssue(
                        "REDACTION_DESTROYED_URLS", "FAIL", "quote_on_redacted_text",
                        item_path, fn, "",
                        f"Key filters by URL mismatch in {fn}, but redaction replaced URLs with opaque ref-u-* placeholders."
                    ))

        # (iii) Stripped business-name suffix (e.g. business_name_coll_suffix when Business-XXXX replaced names)
        m_suf = re.search(r"business_name_([a-z0-9]+)_suffix", low_path)
        if m_suf:
            suffix_tok = m_suf.group(1).lower()
            for fn, p in xlsx_targets:
                xinfo = _get_xlsx(p)
                if xinfo["has_business_tokens"] and (
                    xinfo.get("bare_business_tokens", 0) > 0
                    or not re.search(rf"\b{re.escape(suffix_tok)}\b|\({re.escape(suffix_tok)}\)", xinfo["all_text_lower"])
                ):
                    issues.append(KeyIssue(
                        "REDACTION_DESTROYED_BUSINESS_SUFFIX", "FAIL", "quote_on_redacted_text",
                        item_path, fn, "",
                        f"Key filters business names by '{suffix_tok}' suffix in {fn}, but redaction replaced business names with bare Business-XXXX tokens."
                    ))

        # (iv) Anonymized city filter (e.g. los_angeles when City-XXXX replaced city names)
        for city_key, city_phrase in CITY_FILTER_PATTERNS:
            if re.search(rf"(?:^|_){re.escape(city_key)}(?:_|$)", low_key):
                for fn, p in xlsx_targets:
                    xinfo = _get_xlsx(p)
                    if xinfo["has_city_tokens"] and city_phrase not in xinfo["all_text_lower"]:
                        issues.append(KeyIssue(
                            "REDACTION_DESTROYED_CITY_FILTER", "FAIL", "quote_on_redacted_text",
                            item_path, fn, "",
                            f"Key filters rows by city '{city_phrase}' in {fn}, but redaction replaced cities with City-XXXX tokens."
                        ))

        # (v) Named person/rep filter without any name list:
        # Flag non-generic key tokens missing after Party-/Rep- surrogate anonymization.
        if target_refs and check.kind in {"integer", "number"}:
            raw_toks = [t.lower() for t in re.split(r"[_.\-]+", check.key) if t and t.isalpha()]
            cand_tokens = list(dict.fromkeys(t for t in raw_toks if not _is_generic_key_token(t)))
            if cand_tokens:
                # (a) Any cited exhibit holds Party-/Rep- surrogates and a token appears in NO task document.
                pr_files = [
                    fn for fn, p in target_files
                    if re.search(r"\b(?:Party|Rep)-[0-9A-F]{4}\b", _doc_full_text(p, spans_cache), re.I)
                ]
                flagged_named = False
                if pr_files:
                    absent_all = [tok for tok in cand_tokens if not re.search(rf"\b{re.escape(tok)}\b", all_docs_lower)]
                    if absent_all:
                        issues.append(KeyIssue(
                            "REDACTION_DESTROYED_NAMED_FILTER", "FAIL", "quote_on_redacted_text",
                            item_path, ",".join(pr_files[:3]), "",
                            f"Key filters exhibit(s) holding Party-/Rep- surrogates by {len(absent_all)} identifier token(s) absent from every task document."
                        ))
                        flagged_named = True

                # (b) Cited XLSX with anonymized row-1 headers or worksheet tabs missing a filter token.
                if not flagged_named:
                    for fn, p in xlsx_targets:
                        xinfo = _get_xlsx(p)
                        if xinfo["anonymized_headers"] >= 2 or xinfo["anonymized_sheets"] >= 2:
                            missing_xlsx = [
                                tok for tok in cand_tokens
                                if not re.search(rf"\b{re.escape(tok)}\b", xinfo["all_text_lower"])
                            ]
                            if missing_xlsx:
                                issues.append(KeyIssue(
                                    "REDACTION_DESTROYED_NAMED_FILTER", "FAIL", "quote_on_redacted_text",
                                    item_path, fn, "",
                                    f"Key filters {fn} by {len(missing_xlsx)} identifier token(s) absent from the workbook after headers or worksheet tabs were anonymized to Party-/Rep- tokens."
                                ))
                                flagged_named = True

                # (c) Cited PPTX with anonymized slide table(s) (>=2 distinct Party-/Rep- tokens):
                #     flag when a token is absent from the deck, or absent from every metric-matching table.
                if not flagged_named:
                    pptx_targets = [(fn, p) for fn, p in target_files if p.suffix.lower() == ".pptx"]
                    cand_set = set(cand_tokens)
                    key_metric_words = {
                        t for t in raw_toks
                        if len(t) >= 3
                        and t not in cand_set
                        and t not in {"and", "the", "for", "from", "with", "total", "per", "new"}
                    }
                    for fn, p in pptx_targets:
                        tbl_groups = _pptx_table_groups(p, spans_cache)
                        anon_tbls = [(tid, tlow) for tid, tlow, pr_cnt in tbl_groups if pr_cnt >= 2]
                        if not anon_tbls:
                            continue
                        ftxt_low = _doc_full_text(p, spans_cache).lower()
                        missing_deck = [tok for tok in cand_tokens if not re.search(rf"\b{re.escape(tok)}\b", ftxt_low)]
                        if missing_deck:
                            issues.append(KeyIssue(
                                "REDACTION_DESTROYED_NAMED_FILTER", "FAIL", "quote_on_redacted_text",
                                item_path, fn, "",
                                f"Key filters {fn} by {len(missing_deck)} identifier token(s) absent from the deck while its slide tables hold Party-/Rep- surrogate tokens."
                            ))
                            continue
                        metric_tbls: list[tuple[str, str]] = []
                        metric_anon_tbls: list[tuple[str, str]] = []
                        for tid, tlow, pr_cnt in tbl_groups:
                            hdr = tlow.splitlines()[0] if tlow else ""
                            hdr_words = set(re.findall(r"[a-z]{3,}", hdr))
                            if len(key_metric_words & hdr_words) >= 2:
                                metric_tbls.append((tid, tlow))
                                if pr_cnt >= 2:
                                    metric_anon_tbls.append((tid, tlow))
                        if metric_anon_tbls:
                            joined_metric = "\n".join(tlow for _, tlow in metric_tbls)
                            missing_tbl = [
                                tok for tok in cand_tokens
                                if not re.search(rf"\b{re.escape(tok)}\b", joined_metric)
                            ]
                            if missing_tbl:
                                issues.append(KeyIssue(
                                    "REDACTION_DESTROYED_NAMED_FILTER", "FAIL", "quote_on_redacted_text",
                                    item_path, fn, metric_anon_tbls[0][0],
                                    f"Key filters {fn} @ {metric_anon_tbls[0][0]} by {len(missing_tbl)} identifier token(s) absent from the anonymized slide table holding Party-/Rep- surrogate tokens."
                                ))

        # (vi) Unredacted named client count vs surviving unredacted invoices
        if re.search(r"unredacted_named_.*_count", low_key) and isinstance(val, int):
            observed_named, total_inv = _count_unredacted_named_invoices(docs_map, spans_cache, item_path)
            if total_inv > 0 and observed_named < val:
                issues.append(KeyIssue(
                    "REDACTION_CHANGED_UNREDACTED_COUNT", "FAIL", "quote_on_redacted_text",
                    item_path, "billing/", "",
                    f"Key expects {val} unredacted named clients, but only {observed_named} of {total_inv} invoice PDFs retain an unredacted client name after redaction."
                ))

    # ------------------------------------------------------------------
    # Rule 4: Unsupported value, label, or amount (+ CANT_TELL fallback)
    # ------------------------------------------------------------------
    # 4a. Ordered Precedence check on overall_status == PROVEN
    if verdict.overall_status == "PROVEN":
        inst_text = layout.instruction_path.read_text(encoding="utf-8", errors="ignore") if layout.instruction_path else cfg.instructions
        enforces_strict_proven = bool(PRECEDENCE_PROVEN_RE.search(inst_text)) or not layout.instruction_path
        all_findings_str = json.dumps(verdict_raw.get("findings", {}), ensure_ascii=False)
        disqualifiers = sorted(set(PROVEN_DISQUALIFIER_RE.findall(all_findings_str)))
        if enforces_strict_proven and (missing_referenced_exhibits or disqualifiers):
            reasons = []
            if missing_referenced_exhibits:
                reasons.append(f"missing exhibit(s): {', '.join(sorted(missing_referenced_exhibits))}")
            if disqualifiers:
                reasons.append(f"caveat/defect findings ({', '.join(disqualifiers[:4])})")
            issues.append(KeyIssue(
                "UNSUPPORTED_PROVEN_LABEL", "FAIL", "unsupported_value_or_label", "overall_status",
                "", "",
                f"overall_status is PROVEN despite {'; '.join(reasons)}, violating the Ordered Precedence rule reserving PROVEN for zero caveats or split dispositions."
            ))

    # 4b. Single-exhibit direct date / literal number / statutory subsection support
    for item_path, check, val in leaves:
        leaf_refs = [(m.group(1).lower(), int(m.group(2))) for m in KEY_EXHIBIT_RE.finditer(check.key)]

        # Date checks (skip computed/derived deadlines and period boundaries)
        if check.kind == "date" and isinstance(val, str) and not DERIVED_DATE_KEY_RE.search(check.key):
            if len(leaf_refs) == 1:
                leaf_files = _exhibit_files_for_refs(leaf_refs, docs_map)
                if leaf_files and not any(_date_in_text(val, _doc_full_text(p, spans_cache)) for _, p in leaf_files):
                    fn = leaf_files[0][0]
                    issues.append(KeyIssue(
                        "VALUE_ABSENT_FROM_PINNED_EXHIBIT", "FAIL", "unsupported_value_or_label",
                        item_path, fn, "",
                        f"Graded date {val} pinned to {fn} does not appear anywhere in that exhibit."
                    ))
            elif not _date_in_text(val, all_docs_text):
                issues.append(KeyIssue(
                    "DATE_NOT_IN_DOCUMENTS", "CANT_TELL", "cant_tell",
                    item_path, "", "",
                    f"Graded date {val} does not appear in any redacted document in documents/."
                ))

        # Explicitly stated scalar headline/advertised/option-funding figure pinned to a single exhibit
        if check.kind in {"number", "integer"} and isinstance(val, (int, float)) and not isinstance(val, bool):
            if len(leaf_refs) == 1 and PINNED_SCALAR_KEY_RE.search(check.key):
                leaf_files = _exhibit_files_for_refs(leaf_refs, docs_map)
                if leaf_files and not any(_number_in_text(val, _doc_full_text(p, spans_cache)) for _, p in leaf_files):
                    fn = leaf_files[0][0]
                    issues.append(KeyIssue(
                        "VALUE_ABSENT_FROM_PINNED_EXHIBIT", "FAIL", "unsupported_value_or_label",
                        item_path, fn, "",
                        f"Graded scalar figure {val} pinned to {fn} does not appear anywhere in that exhibit."
                    ))

        # Statutory subsection IDs (e.g. utpcpl_subsection_ids -> UTPCPL_201_2_4_III)
        if check.kind == "id_set" and check.key.endswith("_subsection_ids") and isinstance(val, list):
            present_subs = []
            missing_subs = []
            for code in val:
                if not isinstance(code, str):
                    continue
                tail = code.split("_")[-1].lower()
                # Check literal "(iii)" or "-iii" or subsection token near statute section
                if re.search(rf"\({re.escape(tail)}\)", all_docs_text, re.I):
                    present_subs.append(code)
                else:
                    missing_subs.append(code)
            if present_subs and missing_subs:
                issues.append(KeyIssue(
                    "MISSING_STATUTE_SUBSECTION", "FAIL", "unsupported_value_or_label",
                    item_path, "", "",
                    f"Graded statutory subsection(s) {', '.join(missing_subs)} do not appear in the documents (unlike {', '.join(present_subs)})."
                ))

        # 4c. Outside-law / opinion-without-ruling -> CANT_TELL (never silently PASS!)
        val_str = json.dumps(val, ensure_ascii=False)
        if OUTSIDE_LAW_KEY_RE.search(item_path) or OUTSIDE_LAW_VALUE_RE.search(val_str):
            # Confirm the external statute/rule is not literally printed as the answer in documents
            is_literally_cited = False
            if check.kind == "string" and isinstance(val, str) and len(val) >= 5:
                if normalize(val) in normalize(all_docs_text):
                    is_literally_cited = True
            if not is_literally_cited:
                issues.append(KeyIssue(
                    "NEEDS_OUTSIDE_LAW", "CANT_TELL", "cant_tell",
                    item_path, "", "",
                    f"Graded item {item_path} depends on outside statutory, regulatory, or procedural law not proved solely by the task documents."
                ))
        elif OPINION_KEY_RE.search(item_path) or OPINION_VALUE_RE.search(val_str):
            issues.append(KeyIssue(
                "OPINION_WITHOUT_RULING", "CANT_TELL", "cant_tell",
                item_path, "", "",
                f"Graded item {item_path} requires counsel judgment or a discovery/litigation remedy not established by a ruling or request in the documents."
            ))

    # Deduplicate identical issues while preserving order
    deduped: list[KeyIssue] = []
    seen_issues: set[tuple[str, str, str, str]] = set()
    for iss in issues:
        k = (iss.code, iss.item, iss.file, iss.locator)
        if k not in seen_issues:
            seen_issues.add(k)
            deduped.append(iss)

    if any(i.severity == "FAIL" for i in deduped):
        status = "FAIL"
    elif any(i.severity == "CANT_TELL" for i in deduped):
        status = "CANT_TELL"
    else:
        status = "PASS"

    return KeyCheckResult(
        task_id=layout.task_id,
        task_dir=layout.task_dir.name,
        view=view,
        status=status,
        checked_items=checked_items,
        issues=deduped,
    )


# ----------------------------------------------------------------------
# K3: Cross-model unanimous consensus hold
# ----------------------------------------------------------------------

def _get_nested_value(d: dict[str, Any], path: str) -> tuple[Any, bool]:
    cur: Any = d
    for part in path.split("."):
        if not isinstance(cur, dict) or part not in cur:
            return None, False
        cur = cur[part]
    return cur, True


def _canonical_group_key(val: Any, check: DeterministicCheck | None) -> Any:
    """Build a deterministic hashable key for comparing submitted model values."""
    if check is None:  # overall_status
        return ("status", str(val).strip().upper()) if isinstance(val, str) else ("missing",)
    if val is None:
        return ("missing",)
    kind = check.kind
    if kind == "boolean":
        return ("bool", val) if isinstance(val, bool) else ("bad", repr(val))
    if kind == "integer":
        return ("int", val) if isinstance(val, int) and not isinstance(val, bool) else ("bad", repr(val))
    if kind == "number":
        if isinstance(val, (int, float)) and not isinstance(val, bool):
            return ("num", Decimal(str(val)).normalize())
        return ("bad", repr(val))
    if kind == "date":
        return ("date", canonical(val, "date")) if isinstance(val, str) else ("bad", repr(val))
    if kind == "id_set":
        if not isinstance(val, list):
            return ("bad", repr(val))
        item_type = int if check.item_kind == "integer" else str
        if any(not isinstance(a, item_type) or (item_type is int and isinstance(a, bool)) for a in val):
            return ("bad", repr(val))
        extras = {canonical(v, check.key) if item_type is str else v for v in check.allowed_extra_ids}
        normed = frozenset((canonical(v, check.key) if item_type is str else v) for v in val) - extras
        return ("id_set", tuple(sorted(normed)))
    return ("str", canonical(val, check.key)) if isinstance(val, str) else ("bad", repr(val))


def _is_finished_run(res: dict[str, Any] | None, sub_path: Path) -> bool:
    """Return True iff a rollout run finished cleanly with a submitted verdict (excluding errors/timeouts)."""
    if not sub_path.is_file():
        return False
    if res is not None:
        if res.get("counted") is False:
            return False
        if res.get("answer_submitted") is False:
            return False
        outcome = str(res.get("outcome") or "").lower()
        if outcome in {"excluded", "error", "timeout", "timed_out", "failed_infra", "aborted"}:
            return False
        if res.get("error") or res.get("timeout"):
            return False
        fc = str(res.get("failure_classification") or "").upper()
        if "HARNESS_OR_PROVIDER_ERROR" in fc or "TIMEOUT" in fc:
            return False
    return True


def _extract_verdict_from_submission(raw: Any) -> dict[str, Any] | None:
    if not isinstance(raw, dict):
        return None
    verdict = raw.get("verdict") if "verdict" in raw and isinstance(raw["verdict"], dict) else raw
    if not isinstance(verdict, dict):
        return None
    if not isinstance(verdict.get("overall_status"), str) or not isinstance(verdict.get("findings"), dict):
        return None
    return verdict


def evaluate_rollout_consensus(
    task_path: Path | str,
    rollouts_dir: Path | str | None = None,
    view: str = "view_a_base",
) -> ConsensusResult:
    """Run K3 cross-model consensus check on a task's finished rollout submissions.

    Holds the task when every model with at least one finished run gives the exact same
    canonical value for a graded item, and that value differs from the key.
    """
    layout = resolve_task_layout(task_path, view=view)
    cfg = TaskSpec.model_validate_json(layout.spec_path.read_bytes())
    contract = cfg.view_contracts[view]
    oracle_raw = read_json(layout.oracle_dir / "verdict.json")
    leaves = _flatten_checks(contract.deterministic_checks, oracle_raw.get("findings", {}))

    rroot = Path(rollouts_dir).resolve() if rollouts_dir else (layout.task_dir / "rollouts")
    if not rroot.is_dir():
        return ConsensusResult(layout.task_id, False, 0, 0, 0, [])

    # Collect finished runs per model directory (e.g. rollouts/<model>/run-*/)
    model_runs: dict[str, list[tuple[str, dict[str, Any]]]] = defaultdict(list)
    finished_runs = 0
    excluded_runs = 0

    for model_dir in sorted(rroot.iterdir()):
        if not model_dir.is_dir():
            continue
        model_name = model_dir.name
        for run_dir in sorted(model_dir.glob("run-*")):
            if not run_dir.is_dir():
                continue
            res_path = run_dir / "result.json"
            sub_path = run_dir / "submitted-answer.json"
            res_obj = read_json(res_path) if res_path.is_file() else None
            if not _is_finished_run(res_obj, sub_path):
                excluded_runs += 1
                continue
            try:
                sub_raw = read_json(sub_path)
            except Exception:
                excluded_runs += 1
                continue
            verdict = _extract_verdict_from_submission(sub_raw)
            if verdict is None:
                excluded_runs += 1
                continue
            finished_runs += 1
            model_runs[model_name].append((run_dir.name, verdict))

    active_models = {m: runs for m, runs in model_runs.items() if runs}
    if not active_models:
        return ConsensusResult(layout.task_id, False, 0, 0, excluded_runs, [])

    items: list[tuple[str, DeterministicCheck | None, Any]] = [
        ("overall_status", None, oracle_raw.get("overall_status")),
        *leaves,
    ]
    holds: list[ConsensusHold] = []

    for item_path, check, key_val in items:
        all_keys: list[Any] = []
        all_raws: list[Any] = []
        per_model_counts: dict[str, int] = {}
        ev_rows: list[dict[str, Any]] = []

        for mname, runs in sorted(active_models.items()):
            per_model_counts[mname] = len(runs)
            m_vals: list[Any] = []
            for run_id, verdict in runs:
                if item_path == "overall_status":
                    av, ok = verdict.get("overall_status"), True
                else:
                    av, ok = _get_nested_value(verdict.get("findings", {}), item_path)
                val = av if ok else None
                all_raws.append(val)
                all_keys.append(_canonical_group_key(val, check))
                m_vals.append(val)
            ev_rows.append({
                "model": mname,
                "finished_runs": len(runs),
                "runs_agreeing": len(runs),
                "value": m_vals[0] if m_vals else None,
            })

        if any(k == ("missing",) or (isinstance(k, tuple) and k[0] == "bad") for k in all_keys):
            continue

        # Check whether every finished run across every active model agrees on the same value
        if check is not None and check.kind == "number" and check.tolerance > 0:
            if not all(type(rv) in (int, float) for rv in all_raws):
                continue
            d0 = Decimal(str(all_raws[0]))
            unanimous = all(abs(Decimal(str(rv)) - d0) <= Decimal(str(check.tolerance)) for rv in all_raws)
        else:
            unanimous = len(set(all_keys)) == 1

        if not unanimous:
            continue

        # Choose the modal raw value as the representative submitted value
        sample_val = all_raws[0]
        if check is None:
            matches_key = str(sample_val).strip().upper() == str(key_val).strip().upper()
        else:
            matches_key = compare_value(sample_val, key_val, check, {}, item_path)

        if not matches_key:
            holds.append(ConsensusHold(
                task_id=layout.task_id,
                item=item_path,
                key_value=key_val,
                models_value=sample_val,
                models_agreeing=len(active_models),
                models_total=len(active_models),
                runs_agreeing=len(all_raws),
                runs_total=len(all_raws),
                per_model_runs=per_model_counts,
                excluded_runs=excluded_runs,
                evidence=ev_rows,
            ))

    return ConsensusResult(
        task_id=layout.task_id,
        held=bool(holds),
        models_with_finished_runs=len(active_models),
        finished_runs=finished_runs,
        excluded_runs=excluded_runs,
        holds=holds,
    )


def audit_task(
    task_path: Path | str,
    rollouts_dir: Path | str | None = None,
    view: str = "view_a_base",
    include_rollouts: bool = True,
) -> dict[str, Any]:
    """Run both K2 (post-redaction key check) and K3 (cross-model consensus) on one task."""
    k2 = check_task_key(task_path, view=view)
    k3 = evaluate_rollout_consensus(task_path, rollouts_dir=rollouts_dir, view=view) if include_rollouts else None
    held = k2.hard_fail or bool(k3 and k3.held)
    return {
        "task_id": k2.task_id,
        "held": held,
        "k2": k2.to_dict(),
        "k3": k3.to_dict() if k3 is not None else None,
    }


def discover_task_dirs(root: Path | str) -> list[Path]:
    """Discover task directories under either a Harbor tasks/ root or a benchmark tasks/ tree."""
    base = Path(root).resolve()
    if (base / "tests" / "task.json").is_file() or (base / "task.json").is_file():
        return [base]
    harbor = sorted(p.parent.parent for p in base.glob("*/tests/task.json"))
    if harbor:
        return harbor
    vault = sorted(p.parent for p in base.glob("*/*/*/task.json"))
    if vault:
        return vault
    return sorted(p.parent for p in base.rglob("task.json"))


def audit_suite(
    tasks_root: Path | str,
    view: str = "view_a_base",
    include_rollouts: bool = True,
) -> dict[str, Any]:
    """Run K2 and K3 across every task under `tasks_root` and build a hold manifest."""
    task_paths = discover_task_dirs(tasks_root)
    results = [audit_task(tp, view=view, include_rollouts=include_rollouts) for tp in task_paths]
    k2_counts = Counter(r["k2"]["status"] for r in results)
    k3_holds = [h for r in results if r["k3"] for h in r["k3"]["holds"]]
    held_tasks = [r["task_id"] for r in results if r["held"]]
    return {
        "tasks_checked": len(results),
        "held_task_count": len(held_tasks),
        "held_task_ids": held_tasks,
        "k2_summary": {
            "PASS": k2_counts.get("PASS", 0),
            "CANT_TELL": k2_counts.get("CANT_TELL", 0),
            "FAIL": k2_counts.get("FAIL", 0),
        },
        "k3_hold_count": len(k3_holds),
        "k3_holds": k3_holds,
        "tasks": results,
    }


def load_held_task_ids(holds_path: Path | str | None) -> set[str]:
    """Load task IDs held by a previously generated holds.json file."""
    if not holds_path:
        return set()
    p = Path(holds_path)
    if not p.is_file():
        return set()
    data = read_json(p)
    ids: set[str] = set()
    if isinstance(data, dict):
        for tid in data.get("held_task_ids") or []:
            ids.add(str(tid))
        for h in data.get("k3_holds") or []:
            if isinstance(h, dict) and h.get("task_id"):
                ids.add(str(h["task_id"]))
    return ids


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Post-redaction answer-key gate (K2) and rollout consensus hold (K3).")
    parser.add_argument("path", type=Path, help="Single task directory or tasks/ root directory.")
    parser.add_argument("--view", default="view_a_base")
    parser.add_argument("--no-rollouts", action="store_true", help="Skip K3 rollout consensus checks.")
    parser.add_argument("--strict-cant-tell", action="store_true", help="Exit non-zero on CANT_TELL as well as FAIL/holds.")
    parser.add_argument("--out", type=Path, default=None, help="Optional JSON path to write full audit/holds output.")
    args = parser.parse_args(argv)

    summary = audit_suite(args.path, view=args.view, include_rollouts=not args.no_rollouts)
    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(
        f"tasks={summary['tasks_checked']} "
        f"k2_pass={summary['k2_summary']['PASS']} "
        f"k2_cant_tell={summary['k2_summary']['CANT_TELL']} "
        f"k2_fail={summary['k2_summary']['FAIL']} "
        f"k3_holds={summary['k3_hold_count']} "
        f"held_tasks={summary['held_task_count']}"
    )
    if summary["held_task_count"] > 0:
        return 1
    if args.strict_cant_tell and summary["k2_summary"]["CANT_TELL"] > 0:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
