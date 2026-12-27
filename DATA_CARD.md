# Blobfish Legal Estate — Data Card

**Canary ID:** `BLOBFISH-LEGAL-ESTATE-CANARY-V2-9K4M-7Q2X-8R5N-3P6W`
**Release Scope:** **50 Public Benchmark Tasks (`v3.1.2`)**; **950 Private Held-Out Vault Tasks** remain sealed off-repo with cryptographic SHA-256 commitments in `vault_manifest.json` and `source_commitments.json`.

## Dataset Summary

Blobfish Legal Estate is derived from a multi-year enterprise litigation, FTC regulatory enforcement, state Attorney General, commercial contracting, corporate governance, and employment operating archive:
- **Full indexed raw archive:** `95,825` raw files (`301.85 GB` SI) / `77,563` deduplicated unique files (`224.81 GB` SI) across 12 native raw-archive formats, partitioned into `1,000` tasks (`840` file-disjoint partitions + `160` container-shard partitions across `8` legal practice domains and `50` doctrinal categories).
- **Staged Harbor task scope (All 1,000 tasks — 50 Public + 950 Private):** All staged task dossiers deliver **7 programmatically inspectable formats** (`PDF, EML, DOCX, XLSX, TXT, PPTX, CSV`; 0 raw MP4 video streams, WAV/MP3 audio files, binary PST containers, or raster images are staged in either split—audio/video/PST sources are represented as scrubbed `.txt`/`.eml` derivatives). The 50 Public tasks ship **`383` base-packet exhibits (`35.3 MB` SI)**: `154` PDF, `92` DOCX, `60` XLSX, `41` EML, `20` PPTX, `14` CSV, and `2` TXT.
- **Execution environment & verifier (`World v5.0.0` / `Grader v3.1.2`):** Tasks execute inside **Stateful Legal Enterprise World v5.0.0** (real per-document `as_of_date` temporal cutoffs, DuckDB SQL over CSV and Excel workbooks, docket/registry/mail search, exact decimal calculator, read-before-cite enforcement, and preflight `check_submission`) and are scored by pinned `grader_sha256` (`21605caf37d8be3f860bbf541d1eb2858c64bf5621de296890ecdd9abee49427`) using `substantive_all_pass` as primary Stage-1 Pass@1 alongside Stage-2 evidence-grounded cross-lab dual-judge rubrics and fail-closed `intent_drift_gate` + `privacy_audit_gate` + external HMAC `pii_gate` verification.

| Archive Modality (Full 1,000-Task Index) | Raw Files | Raw GB (SI) | Unique Files |
|---|---:|---:|---:|
| MP4 video | 753 | 155.26 | 480 (96.29 GB) |
| CSV structured ESI | 176 | 69.38 | 150 |
| Acrobat Sign & production/case PDFs | 65,906 | 25.89 | 59,302 |
| PST email archives | 5 | 8.71 | 5 |
| EML email threads | 9,012 | 4.11 | 5,719 |
| PPTX / PPT presentations | 4,046 | 7.48 | 2,025 |
| MP3 / WAV / M4A call recordings | 513 | 3.42 | 384+ |
| XLSX / XLS workbooks | 3,465 | 1.58 | 2,498 |
| DOCX / DOC documents | 6,499 | 0.87 | 3,587 |
| Images / scans | 4,138 | 8.10 | 2,239 |

## Privacy, Redaction & Zero-Leak Engineering

1. **Pure-Vector Redacted PDFs (`0` Embedded Raster Images):** All `154` public base-packet PDFs are de-identified with `0` embedded raster image objects (`/Subtype /Image`), stripped PDF Info, XMP XML, annotations, outlines, URIs, and embedded attachments, while preserving 1-to-1 page numbering.
2. **Non-PDF Exhibit Scrubbing & Neutral Metadata:** All `.docx`, `.xlsx`, `.pptx`, `.eml`, `.csv`, and `.txt` files are scrubbed in-place against direct PII patterns (SSN, EIN, phone, email, financial accounts, envelope IDs, docket numbers, security Q&A, credit scores/balances), external HMAC-SHA256 source-entity denylists, real counsel/law-firm/private-entity names, email display names, and private street addresses while preserving exact OOXML structure and neutral `"Legal Review"` Office metadata.
3. **Verb-Swap Protection:** Automated `verb_swap` checks ensure entity pseudonymization (`Meridian Capital Advisory, LLC`) never corrupts English verbs or alters legal meaning.
4. **Sensitive Archive Exclusions:** Unredacted payroll, HR/immigration files, ID images, medical/leave records, and 760 staff portraits (4.41 GB) are permanently excluded from all benchmark splits.

## Known Limitations & Responsible Use

- Real-world OCR scans and source-time call transcripts preserve authentic transcription imperfections characteristic of discovery records; `L-13-01` evaluates scrubbed source-time transcripts alongside the redacted agreement rather than raw consumer audio.
- Automated privacy scanners cannot mathematically guarantee zero indirect inference from rare public docket events. Users must comply with the no-re-identification and anti-contamination terms in [DATA_LICENSE.md](DATA_LICENSE.md).
- Do not rely on redacted benchmark records as legal advice or authenticated court originals.
