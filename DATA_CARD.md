# Blobfish Consumer Litigation Bench (CLB) — Data Card

**Canary ID:** `BLOBFISH-LEGAL-ESTATE-CANARY-V2-9K4M-7Q2X-8R5N-3P6W`
**Release Scope:** **50 Public Harbor 1.0 Evaluation Tasks (`v2.8.3`, Dec 24, 2026)** released by Blobfish AI under signed data-partner rights and owner sign-off, following multimodal PII black-box redaction and post-redaction answer-key/grader verification (`0` `key_gate` FAILs, `0` K3 holds, `50/50` Oracle/NOP controls, `0` `pii_gate` & `privacy_audit_gate` findings). **950 Private Held-Out Vault Tasks** remain sealed off-repo for contamination-free blind evaluation.

## Dataset Summary

Blobfish Consumer Litigation Bench (CLB) is derived from a multi-year enterprise litigation, FTC regulatory enforcement, state Attorney General, commercial contracting, corporate governance, and employment operating archive:
- **Full indexed archive:** `95,825` raw files (`301.85 GB` SI) / `77,563` deduplicated unique files (`224.81 GB` SI) partitioned into `1,000` tasks (`840` file-disjoint partitions + `160` container-shard partitions across `8` legal practice domains and `50` doctrinal categories).
- **Public 50-task Harbor 1.0 suite (`tasks/`):** Contains `389` staged base-packet files (`158` PDFs — consisting of `100` original redacted PDFs and `58` text-reconstructed PDFs — `92` DOCX, `60` XLSX, `41` EML, `20` PPTX, `14` CSV, `4` TXT; legacy one-line placeholder stubs removed).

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

## Privacy, Redaction & Verification Status

1. **Honest PDF Provenance:** Of the `158` staged PDFs in the Public 50 suite, `100` are redacted source PDFs and `58` are text-reconstructed PDFs.
2. **Hardened Privacy & Key Gates (Dec 24, 2026):** All `50` public tasks were scrubbed with black-box PDF redaction, OOXML/XLSX/EML entity pseudonymization, spelled-out transcript redaction, and OCR/rubric cleanup, verified against `lab_core.pii_gate`, `lab_core.privacy_audit_gate`, and `lab_core.evaluation.key_gate` (`0` FAILs, `0` K3 holds). Hardcoded partner identifiers have been removed from scanner source code.
3. **Verb-Swap Protection:** Automated `verb_swap` checks ensure entity pseudonymization (`Meridian Capital Advisory, LLC`) never corrupts English verbs or alters legal meaning.
4. **Sensitive Archive Exclusions:** Unredacted payroll, HR/immigration files, ID images, medical/leave records, and 760 staff portraits (4.41 GB) are permanently excluded from all benchmark splits.

## Known Limitations & Responsible Use

- Real-world OCR scans and source-time call transcripts preserve authentic transcription imperfections characteristic of discovery records; `L-13-01` evaluates scrubbed source-time transcripts alongside the redacted agreement rather than raw consumer audio.
- Automated privacy scanners cannot mathematically guarantee zero indirect inference from rare public docket events. Users must comply with the no-re-identification and anti-contamination terms in [DATA_LICENSE.md](DATA_LICENSE.md).
- Do not rely on redacted benchmark records as legal advice or authenticated court originals.
