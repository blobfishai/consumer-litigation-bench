# Contributing

Thank you for helping improve **Blobfish Legal Estate**. This guide covers adding model adapters, improving the `lab_core` harness or verifier, running offline tests, and cutting `lab-core` wheel releases.

## Ground Rules

- **Never commit real client PII, raw archive paths, or external HMAC keys/denylists.** Every pull request must pass `python -m lab_core.pii_gate .`.
- **Keep tasks strictly closed-book.** Never leak oracle answers, rubric criteria, or verifier hints into filenames, `instructions`, or active exhibits.
- **Maintain deterministic verifier invariants.** Every task must pass `offline-oracle`, reject empty/NOP submissions, reject all 5 negative controls (`mut_01..mut_03`, `ctrl_bad_memo`, `ctrl_junk_citations`), and pass anti-exploit checks.
- **Do not commit `results/` or `.env`.** Both are gitignored.

## Development Setup

```bash
./scripts/setup.sh
source .venv/bin/activate
```

Run the full offline verification suite before opening a PR:

```bash
ruff check lab_core/ tests/ scripts/
pytest tests/ -v
python -m lab_core.evaluation.mutations --all
python -m lab_core.evaluation.counterfactual --all
python -m lab_core.pii_gate .
```

## Adding a Model Adapter

Provider adapters live in `lab_core/harness/adapters/providers.py` (stdlib HTTP with River-Pilot-hardened backoff, prompt caching, and declarative provider dialects in `lab_core/harness/dialect.py`). To add a provider:

1. Register its endpoint and environment variable in `ENDPOINTS` (never silently discover implicit credentials).
2. Add dialect rules in `lab_core/harness/dialect.py`.
3. Add unit tests in `tests/test_adapters_and_judges.py` and `tests/test_river_pilot_hardening.py` using stubbed transports (no live network calls in offline CI).

## Releasing `lab-core`

`lab-core` is built as a pure-Python wheel excluding `tasks/`, `tests/`, `docs/`, and `results/`:

```bash
python -m build --wheel
python scripts/check_wheel.py dist/lab_core-*.whl
```

To publish a release:
1. Update `version` in `pyproject.toml` and record scoring-relevant changes in `CHANGELOG.md`.
2. Tag `vX.Y.Z` on `main` and push the tag — `.github/workflows/release.yml` verifies the tag, runs `pytest`, builds and checks the wheel, smoke-tests it outside the repo, writes `SHA256SUMS`, and publishes the GitHub Release.
