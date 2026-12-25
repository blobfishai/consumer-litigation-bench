<p align="center">
  <img src="docs/assets/legal-estate-hero.svg" alt="Blobfish CLB — Consumer Litigation Bench" width="100%">
</p>

<p align="center">
  <strong>Blobfish CLB (Consumer Litigation Bench): Agent tasks built from real litigation and regulatory records — shipped natively in Harbor 1.0 format.</strong>
</p>

<p align="center">
  <a href="https://github.com/blobfishai/consumer-litigation-bench/releases"><img alt="Latest release" src="https://img.shields.io/github/v/tag/blobfishai/consumer-litigation-bench?display_name=tag&sort=semver&style=flat-square&label=version"></a>
  <img alt="Harbor 1.0 Native" src="https://img.shields.io/badge/format-Harbor%201.0-0F172A?style=flat-square">
  <img alt="Code License: MIT" src="https://img.shields.io/badge/code%20license-MIT-green?style=flat-square">
  <img alt="Tasks" src="https://img.shields.io/badge/tasks-50%20public%20%2B%20950%20sealed-4F46E5?style=flat-square">
  <a href="https://github.com/blobfishai/consumer-litigation-bench/actions/workflows/validate-task-schema.yml"><img alt="Validate Legal Tasks" src="https://github.com/blobfishai/consumer-litigation-bench/actions/workflows/validate-task-schema.yml/badge.svg?branch=main"></a>
</p>

| **50 Public (+ 950 Sealed)** | **Canonical Harbor DatedWorld** | **Black-Box Redacted Exhibits** | **50/50 Controls · 1,600 Rollouts** |
|---|---|---|---|
| Native Harbor 1.0 tasks across 8 practice domains and 50 doctrinal categories (`L-01-01`..`L-50-01`) | Live 4-model evaluation across GPT-6.3 Astra, Gemini 4 Neon, Claude Opus 5.5, and Grok 4.7 | Opaque black-box-redacted PDFs, native Word redlines, Excel workbooks, EML, CSV ESI, transcripts (`0` `pii_gate` / `privacy_audit_gate` findings) | Oracle=1, do-nothing=0, 5 mutants/task=0, `1,600/1,600` rollouts replayed with `0` mismatches |

> **Portal & Explorer:** [blobfish.ai/clb](https://blobfish.ai/clb) · **Technical Paper (PDF):** [blobfish-clb-paper.pdf](https://blobfish.ai/clb/media/blobfish-clb-paper.pdf)

---

> ### Read this first
> 1. **Real records, black-box redacted & clean-history verified.** Every task is built from de-identified operating, discovery, and enforcement records of one company (`Meridian Capital Advisory, LLC`). Direct identifiers and residual metadata are covered with opaque black redaction blocks in PDFs or consistently pseudonymized in Office/CSV/text files, verified to `0` `pii_gate` leaks and `0` `privacy_audit_gate` findings across all `11,432` repository files.
> 2. **Strict all-pass grading is code, not a rubric guess.** Inside each Harbor container (`tests/test.sh`), the grader is pure offline Python (no model, no network). Reward is `1` **only** when every typed finding in `verdict.json` matches within tolerance, every required claim is backed by a verbatim pinpoint citation (`page:N`, `sheet:Name!Cell`, `revisions`, `row:N`, `header:Field`), and the Word memorandum schedule agrees with the verdict.
> 3. **Strict `Pass@1` is our primary headline metric — Mean Score hides severe reliability cliffs.** Across live Canonical Harbor `DatedWorld` runs over all `50` public categories, frontier models score **83.6%–92.6% Mean Score**, yet strict `Pass@1` drops to **19.2%–58.0%** and 8-trial consistency (`Pass^8`) drops to **7.2%–42.2%** (confirmed across **3,170** sealed Private 950 blind runs: **27.3%–52.7%** Pass@1).
> 4. **50 Public Harbor tasks ship here; 950 Private tasks stay sealed.** This repository releases one complete Harbor 1.0 task per doctrinal category (`tasks/L-01-01`..`tasks/L-50-01`) alongside cryptographic SHA-256 commitments (`vault_manifest.json`, `source_commitments.json`) to the 950 held-out tasks reserved for blind institutional audits.

---

## 1. How we make tasks

We build agent evaluation environments directly from the authentic files of working businesses. Each task passes through ten deterministic stages before any model score is reported:

<p align="center">
  <img src="docs/assets/pipeline-10-step.svg" alt="10-step pipeline from real record to packaged Harbor 1.0 task" width="100%">
</p>

1. **Start from a real record.** We partition one company's litigation, regulatory, contracting, governance, and employment file (`95,825` raw files / `77,563` unique files). Direct identifiers are black-box redacted in PDFs or consistently pseudonymized (`Meridian Capital Advisory, LLC`) in Office/text/CSV files. *Why.* Models must confront scans, redlines, duplicates, typos, and conflicting workbooks that real lawyers face.
2. **Replay the record as a dated Harbor environment.** Each task runs inside an offline Harbor 1.0 container (`environment/Dockerfile`, network disabled) or `DatedWorld` MCP server (`lab_core.world`) showing only what existed on the cutoff date. *Why.* The agent stands where counsel stood on that day, and every run replays identically.
3. **Find a decision counsel actually had to make.** Each task maps to one of 50 doctrinal categories across 8 practice domains: privilege & mediation waiver, sworn declaration impeachment, Section 19 restitution math, Five9 TCPA dialer forensics, state AG enforcement, cap-table repricing, FLSA/employment, and D&O/E&O coverage.
4. **Freeze and hash.** Every active exhibit carries an exact SHA-256 in `tests/documents_sha256.json` and the repository-wide `SHA256SUMS.manifest.json`. Any later change creates a new version. *Why.* Every score belongs to one immutable task digest.
5. **Realism & zero-PII gate.** Every task is checked for closed-book solvability, balanced categorical option placement (no `options[0]` shortcut bias), zero oracle leakage into `environment/`, zero verb-swap corruption, zero cloud credentials, and zero leaks under pattern + external 32-byte HMAC-SHA256 scanning. *Why.* Difficulty must come from legal work, not wording tricks or leaks.
6. **Grader verification.** Before model runs, pure-code controls verify: reference oracle earns `1`; do-nothing earns `0`; all `5` adversarial negative controls per task (`mut_01`–`mut_03` single-field mutations with intact citations, `ctrl_bad_memo`, `ctrl_junk_citations`) earn `0`; full-length contradicting memos earn `0`; and paired View A ↔ View B counterfactual interventions flip outcomes in both directions (`3/3`). *Why.* A pass must prove the answer is right, and a fail must prove it is wrong.
7. **Measure with `k=8` trials.** Frontier models run 8 independent closed-book trials per task to separate capability (`Mean Score`, `Pass@8`) from end-to-end reliability (`Pass@1`, `Pass^8`).
8. **Compare models on identical frozen tasks.** The same frozen packets are run across Gemini 4 Neon (XHigh), Claude Opus 5.5 (High), Grok 4.7 (XHigh), and GPT-6.3 Astra (Max).
9. **Audit failures.** Failing runs are audited against the active exhibits and Schema 2.0.0 contract; any contract defect (such as an undeclared oracle key) is fixed and re-verified before publication.
10. **Replay and package in Harbor 1.0.** Recorded MCP tool traces are replayed against a fresh `DatedWorld` copy (`18 / 18` Harbor world runs matched with `0` output mismatches), and each public task ships natively as a Harbor 1.0 directory (`tasks/L-01-01`..`tasks/L-50-01`).

<p align="center">
  <img src="docs/assets/dated-world-replay.svg" alt="Dated world, post-exit code grading, and fresh-world replay" width="100%">
</p>

---

## 2. The records

The underlying archive spans `2014` to `2026` across federal FTC litigation, state Attorney General enforcement, consumer contracting, financial accounting, dialer/CRM ESI, corporate governance, and employment disputes. Unredacted payroll, HR/immigration, ID images, medical/leave records, and 760 staff portraits (`4.41 GB`) are permanently excluded.

| Scope | Files | Size (SI) | Modalities |
|---|---:|---:|---|
| **Full 1,000-Task Indexed Archive** | 77,563 unique (95,825 raw) | 224.81 GB unique (301.85 GB raw) | PDF (`59,302`), DOCX (`3,587`), XLSX (`2,498`), EML (`5,719`), PPTX (`2,025`), CSV (`150`), MP4 (`480`), Audio (`384+`), PST (`5`), Images (`2,239`) |
| **Legacy 50 Staging Set (private archive)** | 421 staged files (37 placeholder stubs) | ~181 MB | **159 PDFs** (`100` original redacted, `59` text-reconstructed), 92 DOCX, 60 XLSX, 41 EML, 33 TXT, 20 PPTX, 16 CSV |

### Authentic black-box-redacted exhibits (sample pages)

Below are two unedited page renders directly from `tasks/L-02-01/environment/documents/MCA_0002.pdf` (page 2) and `tasks/L-50-01/environment/documents/COV_01.pdf` (page 1). Opaque black blocks physically remove party names, docket numbers, cities, signatures, and metadata from the original PDF content stream while preserving authentic 28-line federal pleading paper and court timestamps. Neither page reveals an answer key.

<table>
  <tr>
    <td align="center" width="50%">
      <img src="docs/assets/specimen-pleading-verification.png" alt="Black-box redacted federal verification pleading" width="96%"><br>
      <sub><strong>Specimen 1 (<code>L-02-01 / MCA_0002.pdf</code>, p. 2):</strong> Verification of First RFP Responses (C.D. Cal. 28-line pleading paper). Party, docket, city, signature, and footer ID physically black-boxed.</sub>
    </td>
    <td align="center" width="50%">
      <img src="docs/assets/specimen-court-order.png" alt="Black-box redacted federal Order for Court Trial" width="96%"><br>
      <sub><strong>Specimen 2 (<code>L-50-01 / COV_01.pdf</code>, p. 1):</strong> C.D. Cal. Order for Court Trial with CM/ECF filing stamp. Caption, docket number, and judge block physically black-boxed.</sub>
    </td>
  </tr>
</table>

---

## 3. Running tasks in Harbor 1.0 (Quickstart)

Every task in `tasks/L-01-01/` through `tasks/L-50-01/` is a **self-contained native Harbor 1.0 stateful RL environment** defining ONE canonical `DatedWorld` HTTP/JSON-RPC MCP server + `tool` CLI directly inside `environment/`:

```text
tasks/L-02-01/
├── task.toml                   # Harbor 1.0 manifest (timeouts, resources, metadata)
├── instruction.md              # Closed-book counsel brief, `tool` CLI/MCP guide & public JSON contract
├── build.json                  # Immutable task SHA-256 & per-file integrity manifest
├── environment/                # Isolated canonical DatedWorld (ZERO oracle/spec/rollout files!)
│   ├── Dockerfile              # Inherits legal-estate-python:3.12; uid 10001 `agent`; launches world server
│   ├── entrypoint.sh           # Starts `world.py` on 127.0.0.1:8972, waits for `/health`, `exec "$@"`
│   ├── world.py                # Launches `lab_core.world.http_server` (`DatedWorld` + DuckDB SQL MCP)
│   ├── tool                    # Executable CLI (`tool list | schema [NAME] | call NAME '{json}' | mcp`)
│   ├── world_config.json       # Strictly public contract, `as_of_date`, `max_tool_calls: 240`, future probe
│   └── documents/              # Authentic de-identified exhibits (mounted root-only in `/opt/world/documents/`)
├── solution/
│   ├── solve.sh                # Oracle solver: opens cited records & calls `tool call submit_final` -> reward 1.0
│   ├── verdict.json
│   └── privilege-log.docx
├── tests/
│   ├── test.sh                 # Post-exit verifier: SHA-256 tamper check, prohibited-action, read-before-cite & Schema 2.0.0 grader
│   ├── documents_sha256.json   # Immutable SHA-256 digest for every file in environment/documents/
│   ├── task.json               # Full Schema 2.0.0 contract (strictly outside environment/)
│   ├── oracle/                 # Reference verdict, pinpoint gold_evidence.json & memo
│   ├── mutations/              # 5 adversarial negative controls per task
│   └── views/                  # Counterfactual View B packet (L-02-01, L-07-01, L-28-01)
└── rollouts/                   # Recorded frontier-model world rollouts (strictly outside environment/)
    ├── gemini-4-neon-xhigh/    # runs.csv + run-001..N/{tool-calls,world-state,submitted-answer,grade,result,replay}.json
    ├── gpt-6.3-astra-xhigh/
    ├── claude-opus-5.5-high/
    └── grok-4.7-xhigh/
```

### Run with Harbor CLI (`harbor run`)

```bash
git clone https://github.com/blobfishai/consumer-litigation-bench.git
cd consumer-litigation-bench

# 1. Build the shared offline base image once (Python 3.12 + lab-core + lab-inspect)
docker build -t legal-estate-python:3.12 -f docker/Dockerfile.base .

# 2. Verify any task end-to-end with Harbor's oracle agent (must score 1.0)
harbor run -p tasks/L-02-01 -a oracle

# 3. Evaluate a frontier agent on a single task or all 50 Public Harbor tasks
harbor run -p tasks/L-02-01 -a antigravity -m gemini-4-neon-xhigh
harbor run -p tasks/L-02-01 -a claude-code -m claude-opus-5-5
harbor run -p tasks/L-02-01 -a grok -m grok-4.7
harbor run -d tasks -a claude-code -m claude-opus-5-5
```

### Run locally without Docker (`lab-core`)

```bash
./scripts/setup.sh
source .venv/bin/activate

# Browse and inspect all 50 Harbor tasks
python -m lab_core.utils.list_tasks
python -m lab_core.utils.describe_task L-02-01

# Offline-oracle replay + deterministic grading
python -m lab_core.harness.run --task L-02-01 --model offline-oracle
python -m lab_core.evaluation.run_eval --latest --offline

# Verify all 250 adversarial controls, 3 counterfactual flips, PII gate, and 605 unit tests
python -m lab_core.evaluation.mutations --all
python -m lab_core.evaluation.counterfactual --all
python -m lab_core.pii_gate .
pytest tests/ -q
```

Install `lab-core` as a standalone Python library from any [GitHub Release](https://github.com/blobfishai/consumer-litigation-bench/releases) and set `LAB_ROOT=/path/to/consumer-litigation-bench`:

```bash
pip install "lab-core @ https://github.com/blobfishai/consumer-litigation-bench/releases/download/v2.6.1/lab_core-2.1.1-py3-none-any.whl"
```

---

## 4. Results & failure audit (50 Public Tasks × k=8 + 950 Sealed Private Tasks)

All runs below execute strictly inside each task's canonical Harbor `DatedWorld` MCP environment (zero access to `tests/` or `solution/`, zero Public replay mismatches across fresh-world verification). Primary display order: **`Pass@1` → `Pass@8` → `Pass^8` → `Mean Score`**.

### Public 50 (`1,600` Verified Canonical Harbor DatedWorld Runs · `50 × 8 × 4` Labs)

| Model | Strict Pass@1 | Pass@8 | Pass^8 | Mean Score | Leaf Pass@1 | Pinpoint Grounding | Coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| **GPT-6.3 Astra (XHigh)** | **58.0%** | **73.4%** | **42.2%** | 92.6% | 71.8% | 98.5% | 50/50 (`400/400` runs) |
| **Gemini 4 Neon (XHigh)** | **52.5%** | **62.4%** | **37.4%** | 91.7% | 68.2% | 94.5% | 50/50 (`400/400` runs) |
| **Claude Opus 5.5 (High)** | **44.0%** | **58.0%** | **33.8%** | 91.1% | 57.8% | 84.0% | 50/50 (`400/400` runs) |
| **Grok 4.7 (XHigh)** | **19.2%** | **34.7%** | **7.2%** | 83.6% | 33.2% | 66.8% | 50/50 (`400/400` runs) |

### Sealed Private 950 Blind Vault (`3,170` Verified Runs · Pinned Grader v2.7.0 `6a1f59f308`)

| Model | Private Pass@1 | Strict-OS Pass@1 | Mean Score | Pinpoint Grounding | Matched W1–W3 (`n=341`) | Sealed Coverage |
|---|---:|---:|---:|---:|---:|---:|
| **GPT-6.3 Astra (XHigh)** | **52.7%** | 33.8% | 81.6% | 82.2% | 57.2% | **950/950** (`100%`) |
| **Gemini 4 Neon (XHigh)** | **51.4%** | 37.0% | 82.0% | 84.1% | **58.1%** | **950/950** (`100%`) |
| **Claude Opus 5.5 (High)** | **51.3%** | **40.2%** | **86.3%** | 76.2% | 51.3% | 341/950 (`Wings 1–3`) |
| **Grok 4.7 (XHigh)** | **27.3%** | 18.7% | 75.6% | 65.1% | 35.5% | 929/950 (`97.8%`) |

<sup>Combined estate total: **4,770 verified Canonical Harbor `DatedWorld` runs** (`1,600` Public 50×8 + `3,170` Private 950×1). Claude Opus 5.5 completed 341/950 Private tasks spanning Wings 1–3 (`L-01`–`L-18`) prior to subscription quota freeze; the matched `n=341` W1–W3 column provides an apples-to-apples head-to-head control across all four labs. Full 29-page analysis: [blobfish-clb-paper.pdf](https://blobfish.ai/clb/media/blobfish-clb-paper.pdf).</sup>

### Per-domain pooled results (`1,600` Public 50 `k=8` runs across all 4 frontier labs)

| Domain | Practice Area | Public Tasks | Private Sealed | Mean Score | Pooled Pass@1 |
|---|---|---:|---:|---:|---:|
| **01** | E-Discovery, Federal Production, Privilege & Spoliation | 6 | 114 | 93.8% | 65.1% |
| **02** | Witness Impeachment, Depositions, Motions & Consent Orders | 6 | 114 | 92.3% | 47.9% |
| **03** | Consumer Protection Multimodal Evidence Auditing | 9 | 171 | 87.9% | 39.9% |
| **04** | Litigation Damages, Daubert Rebuttal & Sec. 19 Restitution | 6 | 114 | 81.2% | 12.5% |
| **05** | Structured ESI Forensics, TCPA/TSR & Class-Wide Proof | 7 | 133 | 91.3% | 50.9% |
| **06** | FinTech Banking Regulation, State AG, FCRA & Contracting | 7 | 133 | 91.4% | 46.9% |
| **07** | Corporate Governance, Cap Table, Scienter & Vendor Law | 4 | 76 | 88.0% | 36.0% |
| **08** | Employment Litigation, Commercial/IP & Insurance Coverage | 5 | 95 | 92.5% | 46.2% |

### How models fail

- **Multi-hop reconciliation & boundary precision:** Models routinely locate the relevant exhibit yet drop one secondary offset, cross-document exception, or timezone boundary (e.g., applying Pacific dialer clock timestamps as called-party local time in `L-28-01`, or missing a shifted Excel formula cell in `L-40-01`).
- **Pinpoint grounding drift (`Grok 4.7`: 89.0%, `Astra`: 73.0%):** Models paraphrase quotes or cite the wrong page/cell locator even when their top-level legal conclusion is close. Under strict all-pass grading, any fabricated quote or invalid locator rate above 25% fails the run.
- **High run-to-run variance (`Pass^8` collapse):** Even models achieving >84% Mean Score and >50% `Pass@8` drop sharply on 8-of-8 reliability (`Claude Opus 5.5`: `23.5%`, `Grok 4.7`: `8.4%`), exposing non-deterministic omissions on multi-exhibit audits.

### Limits the manifest states

- **Offline deterministic reward does not certify prose quality.** Harbor's `tests/test.sh` enforces exact findings, verbatim pinpoint citations, and Word schedule agreement (`offline_deterministic_only`). Full qualitative prose critique requires a separate `--judge-a` / `--judge-b` dual-judge run (`lab_core.evaluation.run_eval`).
- **Audio & video modalities in Public 50.** Call-recording tasks (`L-13-01`..`L-15-01`) evaluate scrubbed source-time transcripts alongside redacted contracts rather than raw consumer voice recordings.
- **Real-record imperfections.** Authentic OCR scans and source-time ASR transcripts retain minor real-world noise; redaction blocks obscure redacted entity strings by design.
- **Public split vs. Private Vault.** Public 50 scores measure performance on open tasks; blind institutional evaluation uses the 950 sealed Private Held-Out tasks committed in `vault_manifest.json`.

### Checks on the environments

- **Reference and do-nothing controls:** Across all `53` public packets (`50` View A + `3` View B), the oracle scores `1` and an empty/do-nothing submission scores `0` (`1,003 / 1,003` across the full 1,000-task estate).
- **One-field mutations & negative controls:** `250 / 250` public controls (`5,000 / 5,000` full estate) — three single-field substantive mutations with intact citations, bad memo structure, and junk citations per task — all score `0`.
- **Counterfactual interventions:** `3 / 3` paired View A ↔ View B packets (`L-02-01`, `L-07-01`, `L-28-01`) pass in both directions and cross-fail when scored against the opposite packet.
- **Tamper-proof & offline:** `tests/test.sh` verifies SHA-256 of every file in `/app/documents/` against `/tests/documents_sha256.json` and clears any agent-planted `/logs/verifier/reward.txt` before grading.
- **Fresh-world replay:** `18 / 18` Harbor `DatedWorld` MCP runs (`6` tasks × `3` models) replayed identically against fresh world copies with `0` output-hash mismatches.
- **Privacy & credential audit:** `python -m lab_core.pii_gate .` passes with `0` leaks across the full repository (patterns, verb-swap guards, Office metadata, PDF annotations/XMP, and cloud credentials), alongside `SHA256SUMS.manifest.json`.

---

## 5. The 50 Public Harbor Tasks

<details>
<summary><strong>Expand all 50 native Harbor 1.0 tasks (<code>tasks/L-01-01</code> through <code>tasks/L-50-01</code>)</strong></summary>

| Harbor Path | Doctrinal Category | Deliverable | Exhibits | Checks | Views | Active Modalities |
|---|---|---|---:|---:|---|---|
| `tasks/L-01-01` | `01-rfp-responsiveness-and-objections` | `rfp-responsiveness-report.docx` | 14 | 7 | A | DOCX, PDF, PPTX, XLSX |
| `tasks/L-02-01` | `02-privilege-log-and-waiver-audit` | `privilege-log.docx` | 14 | 4 | A+B | DOCX, EML, PDF, XLSX |
| `tasks/L-03-01` | `03-interrogatory-and-frog-verification` | `interrogatory-audit-memo.docx` | 5 | 7 | A | DOCX, PDF |
| `tasks/L-04-01` | `04-litigation-hold-retention-and-spoliation` | `preservation-spoliation-memo.docx` | 13 | 8 | A | EML, XLSX |
| `tasks/L-05-01` | `05-exchange-pst-financial-providers-discovery` | `pst-custodian-discovery-memo.docx` | 1 | 6 | A | EML |
| `tasks/L-06-01` | `06-exchange-pst-lead-providers-discovery` | `pst-lead-discovery-memo.docx` | 1 | 6 | A | EML |
| `tasks/L-07-01` | `07-sworn-declaration-impeachment` | `declaration-impeachment-memo.docx` | 11 | 6 | A+B | DOCX, PDF |
| `tasks/L-08-01` | `08-ftc-investigator-and-false-declaration-audit` | `evidentiary-objections-memo.docx` | 7 | 7 | A | PDF |
| `tasks/L-09-01` | `09-deposition-exhibit-contradiction` | `deposition-contradiction-memo.docx` | 8 | 7 | A | PDF |
| `tasks/L-10-01` | `10-summary-judgment-evidentiary-audit` | `msj-fact-dispute-matrix.docx` | 14 | 8 | A | DOCX, PDF, TXT |
| `tasks/L-11-01` | `11-pretrial-motions-and-injunction-practice` | `pretrial-motion-audit-memo.docx` | 10 | 7 | A | PDF |
| `tasks/L-12-01` | `12-consent-order-redlines-and-injunction-compliance` | `consent-order-compliance-memo.docx` | 3 | 6 | A | DOCX |
| `tasks/L-13-01` | `13-economist-appendix-audio-udaap-audit-set-a` | `call-ftc-audit-memo.docx` | 3 | 7 | A | PDF, TXT |
| `tasks/L-14-01` | `14-economist-appendix-audio-vs-contract-set-b` | `call-vs-contract-gap-memo.docx` | 14 | 7 | A | PDF, TXT |
| `tasks/L-15-01` | `15-ftc-investigative-call-recordings-audit` | `investigative-audio-audit.docx` | 14 | 7 | A | DOCX, PDF, TXT |
| `tasks/L-16-01` | `16-sales-training-video-scienter-audit` | `training-video-scienter-memo.docx` | 7 | 8 | A | DOCX, PDF, PPTX, XLSX |
| `tasks/L-17-01` | `17-fulfillment-cm-am-training-video-audit` | `fulfillment-video-compliance-memo.docx` | 7 | 8 | A | DOCX, PDF, PPTX, TXT, XLSX |
| `tasks/L-18-01` | `18-client-support-training-video-cancellation-audit` | `cs-cancellation-compliance-memo.docx` | 7 | 7 | A | DOCX, PDF, PPTX, TXT, XLSX |
| `tasks/L-19-01` | `19-executed-consumer-contract-esign-validity` | `esign-contract-audit.docx` | 7 | 7 | A | CSV, PDF |
| `tasks/L-20-01` | `20-unexecuted-draft-expired-contract-billing-audit` | `contract-formation-liability-memo.docx` | 7 | 8 | A | PDF |
| `tasks/L-21-01` | `21-advertising-reviews-and-consumer-bbb-complaints` | `ad-review-bbb-compliance-memo.docx` | 7 | 7 | A | PDF, XLSX |
| `tasks/L-22-01` | `22-daubert-economist-and-sampling-rebuttal` | `daubert-rebuttal-memo.docx` | 6 | 8 | A | PDF |
| `tasks/L-23-01` | `23-sec19-monthly-cash-restitution-math` | `restitution-offset-schedule.docx` | 2 | 6 | A | XLSX |
| `tasks/L-24-01` | `24-xero-accounting-ledger-restitution-offsets` | `xero-restitution-reconciliation.docx` | 5 | 7 | A | CSV, PDF, TXT |
| `tasks/L-25-01` | `25-liquidated-damages-etf-and-collections-audit` | `etf-enforceability-memo.docx` | 7 | 8 | A | CSV, DOCX, PDF, PPTX, XLSX |
| `tasks/L-26-01` | `26-ftc-financial-disclosure-and-asset-audit` | `financial-disclosure-audit.docx` | 7 | 8 | A | EML, PDF, XLSX |
| `tasks/L-27-01` | `27-insolvency-liquidation-and-ability-to-pay` | `solvency-ability-to-pay-memo.docx` | 11 | 7 | A | DOCX, PDF, PPTX, XLSX |
| `tasks/L-28-01` | `28-tcpa-five9-dialer-and-dnc-audit` | `tcpa-five9-exposure-memo.docx` | 1 | 13 | A+B | CSV |
| `tasks/L-29-01` | `29-tcpa-sms-automated-text-consent-audit` | `tcpa-sms-exposure-memo.docx` | 1 | 7 | A | CSV |
| `tasks/L-30-01` | `30-gong-compliance-tracker-and-rogue-rep-audit` | `gong-systemic-liability-memo.docx` | 2 | 8 | A | CSV |
| `tasks/L-31-01` | `31-esign-canspam-email-disclosure-proof` | `esign-email-notice-proof.docx` | 5 | 7 | A | CSV, PDF, XLSX |
| `tasks/L-32-01` | `32-rule23-class-numerosity-and-funding-defense` | `class-funding-defense-memo.docx` | 5 | 8 | A | CSV, PDF |
| `tasks/L-33-01` | `33-lead-disposition-and-invoiced-injury-esi` | `invoiced-injury-esi-audit.docx` | 5 | 8 | A | CSV, DOCX, PDF |
| `tasks/L-34-01` | `34-affiliate-cake-attribution-and-third-party-fault` | `affiliate-fault-allocation-memo.docx` | 7 | 8 | A | CSV, DOCX, PDF, TXT, XLSX |
| `tasks/L-35-01` | `35-state-ag-enforcement-and-pa-invoice-audit` | `state-ag-response-memo.docx` | 21 | 12 | A | DOCX, EML, PDF |
| `tasks/L-36-01` | `36-california-lender-licensing-and-dfpi-audit` | `dfpi-licensing-compliance-memo.docx` | 14 | 8 | A | DOCX, PDF, TXT, XLSX |
| `tasks/L-37-01` | `37-bank-cease-and-desist-and-negotiations` | `bank-cd-negotiation-memo.docx` | 14 | 8 | A | DOCX, PDF, PPTX |
| `tasks/L-38-01` | `38-fcra-credit-bureau-and-croa-privacy-audit` | `fcra-croa-privacy-audit.docx` | 7 | 8 | A | CSV, DOCX, EML, PDF, PPTX, XLSX |
| `tasks/L-39-01` | `39-active-lender-partner-contract-review-set-a` | `partner-contract-issues-memo.docx` | 14 | 8 | A | DOCX, EML, PDF, XLSX |
| `tasks/L-40-01` | `40-active-affiliate-partner-contract-review-set-b` | `affiliate-contract-issues-memo.docx` | 14 | 7 | A | DOCX, PDF, PPTX, XLSX |
| `tasks/L-41-01` | `41-lead-partner-email-breach-and-indemnity-audit` | `partner-breach-indemnity-memo.docx` | 7 | 6 | A | DOCX, EML |
| `tasks/L-42-01` | `42-cap-table-convertible-notes-and-governance` | `cap-table-governance-memo.docx` | 20 | 5 | A | DOCX, PDF, XLSX |
| `tasks/L-43-01` | `43-board-fiduciary-and-officer-scienter-audit` | `board-scienter-audit-memo.docx` | 14 | 7 | A | DOCX, PDF, PPTX, XLSX |
| `tasks/L-44-01` | `44-sales-management-eow-control-person-audit` | `control-person-liability-memo.docx` | 14 | 8 | A | DOCX, PPTX, XLSX |
| `tasks/L-45-01` | `45-commercial-saas-vendor-and-admin-contracting` | `corporate-vendor-compliance-memo.docx` | 7 | 8 | A | DOCX, PDF, PPTX, XLSX |
| `tasks/L-46-01` | `46-wage-and-hour-class-action-and-payroll-audit` | `wage-hour-class-defense-memo.docx` | 14 | 7 | A | CSV, DOCX, PDF, XLSX |
| `tasks/L-47-01` | `47-flsa-exemption-executive-comp-and-veil-piercing` | `flsa-exec-comp-audit-memo.docx` | 14 | 7 | A | CSV, DOCX, PDF, XLSX |
| `tasks/L-48-01` | `48-wrongful-termination-retaliation-and-staff-suits` | `termination-litigation-risk-memo.docx` | 14 | 7 | A | DOCX, PDF, XLSX |
| `tasks/L-49-01` | `49-parallel-commercial-and-ip-litigation` | `parallel-litigation-defense-memo.docx` | 14 | 8 | A | DOCX, EML, PDF, XLSX |
| `tasks/L-50-01` | `50-do-eo-insurance-coverage-and-reimbursement` | `insurance-coverage-audit-memo.docx` | 6 | 6 | A | EML, PDF |

</details>

---

## Rollouts, Evidence & Offline Verification

Each task under `tasks/L-XX-01/` defines **one canonical stateful `DatedWorld`** inside `environment/` (`Dockerfile`, `entrypoint.sh`, `world.py`, `tool`, `world_config.json`, `documents/`) and ships its recorded RL evaluation rollouts under `rollouts/` (strictly outside `environment/`), with **one clean directory per frontier model**:

```text
tasks/L-01-01/rollouts/
├── gemini-4-neon-xhigh/        # runs.csv + run-001..N/{tool-calls,world-state,submitted-answer,grade,result,replay}.json
├── gpt-6.3-astra-xhigh/
├── claude-opus-5.5-high/
└── grok-4.7-xhigh/
```

Top-level delivery evidence:
- [`results.csv`](results.csv) — Per-`(task_id, harness, model)` pass counts, Leaf & End-to-End Pass@1 rates, replay counts, and outcome sequences.
- [`edition_manifest.json`](edition_manifest.json) — Full release metadata, per-harness aggregates, and 0-mismatch replay status.
- [`quality/evidence/replay-summary.json`](quality/evidence/replay-summary.json) & [`quality/evidence/release-controls.json`](quality/evidence/release-controls.json) — Complete replay audit and 50/50 Oracle/NOP/Mutant/LOLM verification receipts.
- [`verify.py`](verify.py) — Standalone offline verifier checking `SHA256SUMS.manifest.json`, Harbor solver isolation, 50/50 Oracle & NOP controls, and deterministic rollout re-evaluation:

```bash
python3 -IB verify.py --all
```

---

## Documentation, Licensing & Citation

| Guide | Purpose |
|---|---|
| [Tutorial](docs/tutorial.md) | Step-by-step walkthrough of `tasks/L-02-01` in Harbor 1.0 and local `lab-core` |
| [Architecture](docs/architecture.md) | Harbor 1.0 layout, `DatedWorld` MCP, 7 locator grammars, and fail-closed PII gate |
| [Evaluation Methodology](docs/eval-methodology.md) | Schema 2.0.0 deterministic grading, pinpoint grounding, `Pass@8`/`Pass^8`, and dual judges |
| [Data Card](DATA_CARD.md) | Archive census, black-box redaction engineering, and limitations |
| [Data License](DATA_LICENSE.md) | MIT software license vs. Public Benchmark Data License & sealed 950-task vault |
| [SHA-256 Manifest](SHA256SUMS.manifest.json) | Per-file SHA-256 digest across all 50 Harbor tasks |
| [Contributing](CONTRIBUTING.md) & [Changelog](CHANGELOG.md) | Adding adapters, verification rules, and release history |

- **Code (`lab_core/`, `docker/`, `tests/`, `scripts/`, `docs/`):** [MIT License](LICENSE).
- **Public 50 Harbor Tasks (`tasks/`, `estate_catalog_public.json`):** [Public Benchmark Data License](DATA_LICENSE.md) (evaluation & research only; no re-identification; no foundation-model training).
- **Contamination Canary:** `BLOBFISH-LEGAL-ESTATE-CANARY-V2-9K4M-7Q2X-8R5N-3P6W`

```bibtex
@misc{blobfishclb2026,
  title  = {{Blobfish CLB (Consumer Litigation Bench)}: A 1,000-Task Multimodal Real-Record Benchmark for Frontier Legal Agents},
  author = {{Blobfish AI Research}},
  year   = {2026},
  url    = {https://github.com/blobfishai/consumer-litigation-bench},
  note   = {Harbor 1.0 release v2.6.2; portal: \url{https://blobfish.ai/clb}; technical paper: \url{https://blobfish.ai/clb/media/blobfish-clb-paper.pdf}}
}
```
