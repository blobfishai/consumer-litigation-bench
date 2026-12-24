# Changelog

All notable changes to **Blobfish Legal Estate** and `lab-core` are documented here. Changes that alter task packaging, exhibits, contracts, or scoring rules are explicitly noted so benchmark scores remain comparable across releases.

## [v2.1.0] — 2026-12-21

### Native Harbor 1.0 Format & Editorial Specification
- **Native Harbor 1.0 On-Disk Layout (`tasks/L-01-01`..`tasks/L-50-01`):** Shipped all 50 Public Benchmark tasks directly in Harbor 1.0 format (`task.toml`, `instruction.md`, `environment/Dockerfile`, `environment/documents/`, `solution/solve.sh`, `tests/test.sh`, `tests/documents_sha256.json`) backed by shared offline base image `docker/Dockerfile.base` (`legal-estate-python:3.12`) so `harbor run -p tasks/L-02-01 -a oracle` and `harbor run -d tasks` work directly from a fresh clone with zero 50× code duplication.
- **Tamper-Proof Harbor Verifier:** `tests/test.sh` clears any pre-existing `/logs/verifier/reward.txt`, verifies SHA-256 of every file in `/app/documents/` against `/tests/documents_sha256.json`, and scores `/app/output/` strictly offline using pure code (`lab_core.evaluation.scoring`).
- **Dual-Layout `lab_core` Support:** `lab_core.paths`, `schema`, `filesystem`, `deterministic`, `mutations`, and `calibration` resolve both native Harbor 1.0 (`tasks/L-XX-01/`) and 3-level vault layouts transparently.
- **Per-File Cryptographic Digest & Visual Documentation:** Added `SHA256SUMS.manifest.json`, 10-step pipeline and DatedWorld replay SVG diagrams, authentic black-box-redacted exhibit page renders (`docs/assets/specimen-*.png`), and radical-honesty failure & limitations documentation.
- **Permanent Cloud Credential Gate:** Added `cloud_secret` detection rules (AWS keys, GitHub/Stripe/Google/Slack tokens, PEM private keys) to `lab_core/pii_gate.py`.

## [v2.0.0] — 2026-12-21

### Initial Public 50-Task Benchmark Release
- Released 50 Public Benchmark tasks (`L-01-01`..`L-50-01`), `184` authentic black-box-redacted PDFs, `lab-core` v2.0.0 wheel, 250 adversarial negative controls, 3 bidirectional View A/B counterfactuals, and 1,200 closed-book `k=8` frontier evaluation runs.
