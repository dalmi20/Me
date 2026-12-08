#!/usr/bin/env bash
# PostToolUse (Edit|Write|MultiEdit): when a pipeline cell (cellules/*.py) or a harness tool changed, re-run the
# regression tests (Step 5.1 + Step 5.2, fake NLI, synthetic inputs). On failure, exit 2 feeds the log back to Claude.
INPUT="$(cat)"
FILE="$(printf '%s' "$INPUT" | python3 -c 'import sys,json; print(json.load(sys.stdin).get("tool_input",{}).get("file_path",""))' 2>/dev/null)"
case "$FILE" in
  */cellules/*.py|*/outils/*.py) ;;
  *) exit 0 ;;
esac
OUT="$("$CLAUDE_PROJECT_DIR/scripts/run_tests.sh" 2>&1)"
if [ $? -ne 0 ]; then
  printf 'Regression tests FAILED after editing %s:\n%s\n' "$FILE" "$OUT" | tail -40 >&2
  exit 2
fi
exit 0
