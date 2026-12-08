---
name: regression-testing
description: Run the existing AIMM regression tests (Step 5.1 Excel 37 tests, Step 5.2 35 tests, fake NLI, synthetic inputs) and report real counts; add tests for new behaviour. Use before and after every code change and before any delivery.
---
# Regression testing

## Commands
- Linux/macOS/Claude Code Web: `scripts/run_tests.sh` (all) or `scripts/run_tests.sh T.py` (stop after Step 5.1 tests).
- Windows PowerShell: `.\scripts\run_tests.ps1` or `.\scripts\run_tests.ps1 -LastCell T.py`.
- Direct: `cd $AIMM_SRC && H_NLI=faux python outils/harnais.py tests/entrees <out> 24.py`.
  `H_NLI=faux`: deterministic fake NLI (no network). Unset: no NLI (single reader, uncalibrated).

## Rules
- Report the counts printed by the run ("37/37 réussis", "35 tests de la 5.2 réussis"), not the remembered ones.
- A failing test stops the pipeline (assert). Fix the method, not the test, unless the test is shown wrong.
- New behaviour ⇒ fabricated input + expected output in the T.py / T2.py style. Real NLI must be checked separately
  where the model is available (not in the development sandbox).
