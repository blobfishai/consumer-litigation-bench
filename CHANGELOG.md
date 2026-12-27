# Changelog

All notable changes to **Blobfish Legal Estate** and `lab-core` are documented here. Changes that alter task packaging, exhibits, contracts, or scoring rules are explicitly noted so benchmark scores remain comparable across releases.

## [v3.1.2] — 2026-12-26

### World v5.0.0, Grader v3.1.2, Dual-Judge Rubrics & External HMAC Zero-PII Release
- **Pinned Grader v3.1.2 (`grader_sha256: 21605caf37d8be3f...`) & World v5.0.0:** Shipped hardened anti-exploit deterministic grading (blocking absurd/off-topic/gardening memos, self-disavowals, and irrelevant-quote stuffing across 50/50 tasks while normalizing curly quotes, float-integers, and OCR-confusable statute citations) alongside Stateful Legal World v5.0.0 (`docket_list`, `registry_list`, `mail_search`, Excel + CSV DuckDB SQL, `calculator`, `check_submission` preflight, and hidden future-dated decoy enforcement).
- **Fail-Closed Privacy Hardening (`0` Leaks Across 50 Public Tasks + 200 Rollouts):** Enforced external 32-byte HMAC-SHA256 entity/person/company denylist scanning (`26,942` hashes), MIME-aware `.eml` attachment scrubbing, formula-preserving OOXML/XLSX (`sharedStrings`, `t="str"` caches, `pivotCache`, DOCX `<w:delText>`) scrubbing, `privacy_audit_gate` (`0` findings), `intent_drift_gate` (`50/50` clean), and removal of docket specimen PNGs and stale clearance labels.
- **200/200 Verified 4-Lab Canonical World Rollouts + Stage-2 Dual-Judge Rubrics:** Re-executed and deterministically replayed `200/200` runs (`50` Public tasks × `4` frontier models: Gemini 4 Neon XHigh, GPT-6.3 Astra XHigh, Claude Opus 5.5 High, Grok 4.7 XHigh) with `0` crashes, `0` replay mismatches, `0` contract/world drift, and `200/200` cross-lab evidence-grounded dual-judge rubric evaluations.

## [v2.1.0] — 2026-12-21

### Native Harbor 1.0 Format & Editorial Specification
- **Native Harbor 1.0 On-Disk Layout (`tasks/L-01-01`..`tasks/L-50-01`):** Shipped all 50 Public Benchmark tasks directly in Harbor 1.0 format (`task.toml`, `instruction.md`, `environment/Dockerfile`, `environment/documents/`, `solution/solve.sh`, `tests/test.sh`, `tests/documents_sha256.json`) backed by shared offline base image `docker/Dockerfile.base` (`legal-estate-python:3.12`) so `harbor run -p tasks/L-02-01 -a oracle` and `harbor run -d tasks` work directly from a fresh clone with zero 50× code duplication.
- **Tamper-Proof Harbor Verifier:** `tests/test.sh` clears any pre-existing `/logs/verifier/reward.txt`, verifies SHA-256 of every file in `/app/documents/` against `/tests/documents_sha256.json`, and scores `/app/output/` strictly offline using pure code (`lab_core.evaluation.scoring`).
- **Dual-Layout `lab_core` Support:** `lab_core.paths`, `schema`, `filesystem`, `deterministic`, `mutations`, and `calibration` resolve both native Harbor 1.0 (`tasks/L-XX-01/`) and 3-level vault layouts transparently.
- **Per-File Cryptographic Digest & Visual Documentation:** Added `SHA256SUMS.manifest.json`, 10-step pipeline and DatedWorld replay SVG diagrams, and radical-honesty failure & limitations documentation.
- **Permanent Cloud Credential Gate:** Added `cloud_secret` detection rules (AWS keys, GitHub/Stripe/Google/Slack tokens, PEM private keys) to `lab_core/pii_gate.py`.

## [v2.0.0] — 2026-12-21

### Initial Public 50-Task Benchmark Release
- Released 50 Public Benchmark tasks (`L-01-01`..`L-50-01`), `184` authentic black-box-redacted PDFs, `lab-core` v2.0.0 wheel, 250 adversarial negative controls, 3 bidirectional View A/B counterfactuals, and 1,200 closed-book `k=8` frontier evaluation runs.
