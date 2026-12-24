#!/usr/bin/env bash
# scripts/setup.sh — Idempotent environment bootstrap for Blobfish Legal Estate.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

log() { printf "\033[1;34m[setup]\033[0m %s\n" "$*"; }
ok()  { printf "\033[1;32m[ ok ]\033[0m %s\n" "$*"; }
fail() { printf "\033[1;31m[fail]\033[0m %s\n" "$*" >&2; exit 1; }

PYTHON_BIN="${PYTHON_BIN:-python3}"
command -v "$PYTHON_BIN" >/dev/null 2>&1 || fail "Python 3.12+ is required."

PY_VER="$("$PYTHON_BIN" -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')"
"$PYTHON_BIN" -c 'import sys; raise SystemExit(0 if sys.version_info >= (3, 12) else 1)' \
  || fail "Python 3.12+ required (detected $PY_VER)."
ok "python $PY_VER"

if [ ! -d ".venv" ]; then
  log "Creating virtual environment at .venv"
  "$PYTHON_BIN" -m venv .venv
fi
ok ".venv ready"

log "Installing lab-core editable package with dev dependencies"
.venv/bin/python -m pip install -q --upgrade pip
.venv/bin/python -m pip install -q -e ".[dev]"
ok "lab-core installed"

log "Running smoke checks (task catalog + offline-oracle replay)"
.venv/bin/python -m lab_core.utils.list_tasks | tail -n 1
.venv/bin/python -m lab_core.harness.run --task L-02-01 --model offline-oracle
.venv/bin/python -m lab_core.evaluation.run_eval --latest --offline
ok "Setup complete. Activate with: source .venv/bin/activate"
