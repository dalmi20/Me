#!/usr/bin/env bash
# Regression tests of the existing AIMM pipeline (Step 5.1 Excel reading + Step 5.2 evidence analysis), run without
# Jupyter through the project's harness, on the synthetic test inputs, with the fake NLI reader (no network needed).
# Usage: scripts/run_tests.sh [last cell, default 24.py]
# Env:   AIMM_SRC    folder that contains cellules/, outils/, tests/   (default: aimm_local/AIMM_mesure_sources)
#        AIMM_PYTHON Python interpreter with the dependencies           (default: .venv/bin/python, else python3)
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SRC="${AIMM_SRC:-$ROOT/aimm_local/AIMM_mesure_sources}"
PY="${AIMM_PYTHON:-}"
[ -z "$PY" ] && { [ -x "$ROOT/.venv/bin/python" ] && PY="$ROOT/.venv/bin/python" || PY=python3; }
if [ ! -f "$SRC/outils/harnais.py" ]; then
  echo "AIMM sources not found in $SRC (set AIMM_SRC). Tests skipped." >&2; exit 0
fi
OUT="$(mktemp -d)"; LOG="$OUT/run.log"
( cd "$SRC" && H_NLI=faux H_EMB=faux "$PY" outils/harnais.py tests/entrees "$OUT/sorties" "${1:-24.py}" ) >"$LOG" 2>&1
CODE=$?
grep -E "TESTS DE LA MÉTHODE EXCEL|tests de la 5\.2|échou|AssertionError|Traceback" "$LOG" | head -20
if [ $CODE -ne 0 ]; then echo "REGRESSION TESTS FAILED (exit $CODE). Full log: $LOG" >&2; tail -25 "$LOG" >&2; exit 1; fi
echo "Regression tests passed. Log: $LOG"
