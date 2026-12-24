# Tutorial

This tutorial walks through **Blobfish Legal Estate** end to end: setting up your environment, inspecting a real-record legal assignment, running both the deterministic `offline-oracle` self-test and a live frontier model, grading the deliverables against Schema `2.0.0` deterministic + pinpoint citation checks, verifying adversarial mutations and counterfactual View A/B flips, and exporting an isolated Harbor `DatedWorld` container.

---

## What We're Going To Do

We will use the flagship e-discovery Harbor 1.0 task **`tasks/L-02-01`** (*FTC v. Meridian Capital Advisory — Privilege Log & Mediation Waiver Audit*).

It contains **14 real-record exhibits** under `environment/documents/` (black-box-redacted PDFs, native Word redlines with OOXML tracked changes, Excel production logs, and EML counsel/mediation threads), a Harbor 1.0 `task.toml` + `instruction.md`, a reference `solution/solve.sh` oracle solver, a tamper-proof `tests/test.sh` verifier, **5 adversarial negative controls**, and a **paired counterfactual `view_b`** where omitting a single email to the mediator flips the waiver finding.

---

## Step 1: Run Directly in Harbor 1.0 (Recommended)

Clone the repository, build the shared offline base image once, and verify `tasks/L-02-01` with Harbor's oracle agent:

```bash
git clone https://github.com/blobfishai/legal-estate-benchmark.git
cd legal-estate-benchmark

# Build shared offline base image (Python 3.12 + lab-core + lab-inspect)
docker build -t legal-estate-python:3.12 -f docker/Dockerfile.base .

# Verify oracle scores 1.0 inside Harbor
harbor run -p tasks/L-02-01 -a oracle

# Run a frontier agent inside Harbor
harbor run -p tasks/L-02-01 -a claude-code -m claude-opus-5-5
harbor run -p tasks/L-02-01 -a antigravity -m gemini-4-neon-xhigh
harbor run -p tasks/L-02-01 -a grok -m grok-4.7
```

---

## Step 1b: Or Set Up Local Python Environment (No Docker)

```bash
./scripts/setup.sh
source .venv/bin/activate
```

`setup.sh` creates `.venv`, installs `lab-core` with dev dependencies (`pip install -e ".[dev]"`), lists the 50 public tasks, and replays `L-02-01` via `offline-oracle`.

---

## Step 2: Browse and Inspect Tasks

List all 50 public tasks across the 8 legal practice domains:

```bash
python -m lab_core.utils.list_tasks
python -m lab_core.utils.list_tasks --wing wing-1
python -m lab_core.utils.list_tasks --modality pdf
python -m lab_core.utils.list_tasks --counterfactual
```

Inspect `L-02-01` in detail:

```bash
python -m lab_core.utils.describe_task L-02-01
```

This displays:
- The closed-book counsel assignment (`instructions`).
- Expected deliverables (`privilege-log.docx` and `verdict.json`).
- All 14 active evidence files and sizes under `documents/`.
- Every Schema `2.0.0` deterministic check, required pinpoint citation claim key, rubric criterion, and the counterfactual `view_b` flip keys.

To inspect the counterfactual packet where one dispositive email is withheld:

```bash
python -m lab_core.utils.describe_task L-02-01 --view view_b
```

---

## Step 3: Run the Offline-Oracle Self-Test

Verify your local harness and grader without any API keys using the privileged `offline-oracle` adapter:

```bash
python -m lab_core.harness.run --task L-02-01 --model offline-oracle
python -m lab_core.evaluation.run_eval --latest --offline
```

Expected output:

```text
Run complete: results/20261221T..._L-02-01
L-02-01 offline_deterministic_only all_pass True deterministic 1.0 grounding 1.0
```

Each run writes its transcript, metrics, submitted deliverables, `scores.json`, and an HTML summary (`report.html`) under `results/<timestamp>_<task_id>/`.

---

## Step 4: Run a Live Frontier Model

Configure API credentials in a local `.env` file at the repository root (`.env` is gitignored):

```text
ANTHROPIC_API_KEY=...
OPENAI_API_KEY=...
GEMINI_API_KEY=...
XAI_API_KEY=...
```

Run any supported provider (`anthropic/<model>`, `openai/<model>`, `google/<model>`, `xai/<model>`):

```bash
python -m lab_core.harness.run --task L-02-01 --model google/gemini-4-neon-xhigh
```

During execution, the harness exposes only the active closed-book packet and public contract (never `oracle/`, `mutations/`, `criteria`, or `views/`). The agent inspects exhibits using seven structured tools (`glob`, `read`, `grep`, `query_csv`, `write`, `edit`, `finish`).

### Grade Offline (Deterministic + Pinpoint Grounding + Memo Schedule)

```bash
python -m lab_core.evaluation.run_eval --latest --offline
```

`all_pass` is `True` **only** when:
1. Every typed deterministic finding in `verdict.json` matches the Schema `2.0.0` oracle within declared tolerances.
2. Every required `claim_key` is grounded by a verbatim pinpoint citation (`page:N`, `paragraph:N`, `revisions`, `sheet:Name!Cell`, `row:N`, `header:Field`, `attachment:file#sub`) verified directly against the active exhibits.
3. The Word deliverable (`privilege-log.docx`) contains genuine prose, `Analysis` and `Schedule` headings, and a schedule table agreeing with `verdict.json`.

### Grade with Dual Evidence-Grounded Judges

For full rubric evaluation on top of the deterministic prerequisite gate, supply two distinct configured judges:

```bash
python -m lab_core.evaluation.run_eval \
  --latest \
  --judge-a anthropic/claude-opus-5-5 \
  --judge-b openai/gpt-6.3-astra
```

Only rubric criteria approved by **both** independent judges earn credit.

---

## Step 5: Verify Anti-Exploit Controls & Counterfactuals

Confirm that the verifier rejects all single-field mutations, bad memos, and fabricated citations across all 50 public tasks (250 negative controls), and passes all bidirectional View A ↔ View B counterfactual flips:

```bash
python -m lab_core.evaluation.mutations --all
python -m lab_core.evaluation.counterfactual --all
python -m lab_core.pii_gate .
```

Aggregate multiple runs into a comparison leaderboard (`results/leaderboard.json` and `results/leaderboard.html`):

```bash
python -m lab_core.evaluation.compare
```

---

## Step 6: Export a Containerized Harbor Environment

To evaluate external agents (Claude Code, Codex, Antigravity, Grok CLI, or custom tool loops) inside an isolated Harbor container with `lab-inspect` and read-only verifier separation:

```bash
python -m lab_core.sandbox.harbor_export --task L-02-01 --dest /tmp/harbor-L-02-01 --overwrite
```

Only `environment/` enters the agent container; `tests/` is mounted read-only at `/tests` after the agent finishes so the solver can never inspect the oracle or grading scripts.
