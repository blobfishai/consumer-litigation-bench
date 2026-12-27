# Blobfish Legal Estate — Public Benchmark Data License

This repository separates **software code** from **benchmark evaluation data**:

1. **Software, Harness, Verifiers, Tests & Documentation (`lab_core/**`, `tests/**`, `docs/**`, `scripts/**`, `.github/**`):**
   Licensed under the [MIT License](LICENSE).
2. **Public 50 Benchmark Tasks & Catalog Metadata (`tasks/**`, `estate_catalog_public.json`, `vault_manifest.json`, `source_commitments.json`):**
   De-identified public benchmark evaluation subset with direct identifiers removed, redactions applied, or entities pseudonymized (`Meridian Capital Advisory, LLC`), and audited against pattern, verb-swap, `privacy_audit_gate`, and external 32-byte HMAC-SHA256 privacy gates.

## Permitted Use

You may download, run, and inspect the Public 50 benchmark tasks solely for:
1. Evaluating, benchmarking, and auditing AI models, legal agent harnesses, and deterministic verifiers.
2. Reproducing published metrics, deterministic replays, and non-commercial academic or technical research.

## Restrictions

1. **No Re-Identification or External Linkage:** Do not attempt to re-identify redacted parties, witnesses, counsel, employees, or consumers, or join benchmark exhibits against external court dockets, commercial databases, or public registries.
2. **No Foundation-Model Training / Contamination:** Do not ingest `tasks/**`, exhibits, reference memos, or verdicts into LLM pretraining, mid-training, or post-training corpora (Canary: `BLOBFISH-LEGAL-ESTATE-CANARY-V2-9K4M-7Q2X-8R5N-3P6W`).
3. **No Unlicensed Commercial Redistribution of Data:** The MIT software license grants no commercial data redistribution or sublicensing rights over `tasks/**`.
4. **Private Held-Out Vault:** The 950 Private Held-Out partitions (`02-private-*` through `20-private-*`) are not distributed in this repository and remain sealed for contamination-free blind audits.
