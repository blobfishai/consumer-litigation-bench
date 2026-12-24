# Architecture and Provenance

## Package & Repository Layout

`lab-core` (`lab_core/`) is a pure-Python 3.12+ library with zero benchmark data bundled in its wheel or source distribution. Set `LAB_ROOT` to a checkout of `legal-estate-benchmark` (or run from the repository root) so `lab_core.paths` resolves `tasks/`, `results/`, and `.env`.

```text
legal-estate-benchmark/
├── docker/
│   └── Dockerfile.base         # Shared offline Python 3.12 + lab-core + lab-inspect image
├── tasks/                      # 50 Native Harbor 1.0 Public Benchmark tasks (`L-01-01`..`L-50-01`)
│   └── L-02-01/
│       ├── task.toml           # Harbor 1.0 manifest (timeouts, resources, metadata)
│       ├── instruction.md      # Closed-book brief, locator grammar & public contract
│       ├── environment/        # Dockerfile + read-only documents/ (zero oracle/spec files)
│       ├── solution/           # solve.sh + oracle verdict/memo (`harbor run -a oracle`)
│       └── tests/              # test.sh (SHA-256 tamper check + Schema 2.0.0 verifier), task.json, oracle/, mutations/, views/
├── lab_core/                   # MIT-licensed `lab-core` package
├── docs/                       # Tutorial, architecture, methodology & figures
├── scripts/                    # Setup (`setup.sh`) & wheel check (`check_wheel.py`)
├── tests/                      # 605+ offline integrity, anti-exploit, counterfactual, PII & wheel tests
├── SHA256SUMS.manifest.json    # Per-file SHA-256 digest across all 50 Harbor tasks
├── estate_catalog_public.json  # 1,000-task catalog metadata (50 PUBLIC + 950 PRIVATE commitments)
├── vault_manifest.json         # Cryptographic SHA-256 manifest for the 950 sealed private tasks
└── source_commitments.json     # Multiplicity-preserving source commitment hashes
```

## Closed-Book Isolation Boundary

The harness projects **only** the active evidence packet (`documents/` or `views/<view_id>/documents/`), the counsel request (`instructions`), the public output schema (`view_contracts[view_id]`), and tool schemas. Reference work products (`oracle/`), adversarial mutants (`mutations/`), private rubric `criteria`, and counterfactual definitions stay outside the solver context.

The local tool executor provides seven deterministic primitives:
- `glob` — enumerate active evidence paths
- `read` — paginate indexed spans or jump to an exact locator (`page:N`, `sheet:Name!Cell`, `revisions`, etc.)
- `grep` — literal substring search across indexed spans
- `query_csv` — read-only DuckDB SQL over structured CSV ESI tables
- `write` / `edit` — author the Word memorandum (Markdown headings + pipe tables converted to genuine OOXML `.docx`) and `verdict.json`
- `finish` — submit deliverables for grading

For full enterprise simulation, `lab_core.world.DatedWorld` and `lab_core.world.LegalWorldMCPServer` enforce temporal `as_of` cutoffs, separate DMS / email / spreadsheet / docket tool surfaces, prohibited outbound-mail traps (`mail_send`), and SHA-256-logged fresh-world replay verification. `lab_core.sandbox.harbor_export` packages each task into an isolated Harbor container separating `environment/` (agent image) from `/tests` (mounted read-only post-exit).

## Provenance & Split Architecture

The full estate indexes **1,000 partitions** across **8 legal practice domains** and **50 doctrinal categories** (20 tasks per category) derived from **95,825 raw files (301.85 GB)** / **77,563 deduplicated unique files (224.81 GB SI)**:
- **50 Public Benchmark tasks (`01-public-*`):** Included in this repository (`446` base-packet exhibits including `184` real black-box-redacted PDFs, `92` DOCX, `60` XLSX, `41` EML, `33` TXT, `20` PPTX, and `16` CSV files).
- **950 Private Held-Out Vault tasks (`02-private-*`..`20-private-*`):** Permanently excluded from public hosting and reserved for contamination-free blind audits. Their cryptographic SHA-256 commitments are published in `vault_manifest.json` and `source_commitments.json`.

## Privacy & Zero-Leak Gate

`lab_core.pii_gate` enforces fail-closed scanning across filenames, UTF-8 text, decoded MIME headers/HTML/attachments, Office OOXML paragraphs/tables/headers/comments/properties, PDF pages/annotations/Info/XMP/embedded files, and audio metadata. Unknown binary extensions fail closed unless explicitly allowlisted by SHA-256. External 32-byte HMAC-SHA256 denylists and entity maps remain strictly outside the repository (`LAB_PII_HMAC_KEY_PATH`, `LAB_PII_DENYLIST_PATH`). See [DATA_CARD.md](../DATA_CARD.md) and [DATA_LICENSE.md](../DATA_LICENSE.md).
