# Blobfish Consumer Litigation Bench (CLB) — Code & Evaluation Data License

> **Release Status (Dec 24, 2026 — v2.8.3):** This public repository distributes the **50 Public Harbor 1.0 evaluation tasks** (`tasks/**`) under Blobfish AI's signed data-partner rights and owner sign-off, subject to the evaluation-only, no-re-identification, and anti-contamination terms below. Commercial enterprise licensing for the full 1,000-task estate (including the 950 Private Held-Out Vault tasks) is available separately through Blobfish AI.

This repository separates **software code** from **benchmark evaluation data**:

1. **Software, Harness, Verifiers, Tests & Documentation (`lab_core/**`, `tests/**`, `docs/**`, `scripts/**`, `.github/**`):**
   Licensed under the [MIT License](LICENSE).
2. **Benchmark Tasks & Catalog Metadata (`tasks/**`, `estate_catalog_public.json`, `source_commitments.json`):**
   Licensed for **non-commercial benchmark evaluation and research use** under the terms below.

## Permitted Use

You may download, run, and inspect the 50 public Harbor 1.0 tasks (`tasks/**`) and reference verification tooling to evaluate AI models, reproduce published benchmark results, and publish aggregate evaluation metrics citing Blobfish Consumer Litigation Bench (CLB).

## Restrictions

1. **No Re-Identification or External Linkage:** Do not attempt to re-identify redacted parties, witnesses, counsel, employees, or consumers, or join benchmark exhibits against external court dockets, commercial databases, or public registries.
2. **No Foundation-Model Training / Contamination:** Do not ingest `tasks/**`, exhibits, reference memos, or verdicts into LLM pretraining, mid-training, or post-training corpora (Canary: `BLOBFISH-LEGAL-ESTATE-CANARY-V2-9K4M-7Q2X-8R5N-3P6W`).
3. **No Unlicensed Commercial Redistribution of Data:** The MIT software license grants no commercial data redistribution or sublicensing rights over `tasks/**`; contact Blobfish AI (`founders@blobfish.ai`) for commercial data licensing.
4. **Private Held-Out Vault:** The 950 Private Held-Out partitions (`02-private-*` through `20-private-*`) are not distributed in this repository and remain sealed for contamination-free blind audits.
