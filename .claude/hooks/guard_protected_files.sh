#!/usr/bin/env bash
# PreToolUse guard (Edit|Write|MultiEdit|NotebookEdit): blocks writes to
#   - the ontology (*.owl, *.ttl, *.rdf): it is used as it is (CLAUDE.md, "Ontology preservation");
#   - original documents and validated inputs (tests/entrees/, aimm-dataset/, etape4 outputs);
#   - the assembled notebook (edit the cells in cellules/, then re-assemble).
# Exit code 2 blocks the call and returns the reason to Claude.
INPUT="$(cat)"
FILE="$(printf '%s' "$INPUT" | python3 -c 'import sys,json; d=json.load(sys.stdin).get("tool_input",{}); print(d.get("file_path") or d.get("notebook_path") or "")' 2>/dev/null)"
[ -z "$FILE" ] && exit 0
case "$FILE" in
  *.owl|*.ttl|*.rdf)
    echo "BLOCKED: $FILE is an ontology file. The ontology is used as it is: no new classes, properties or axioms. Put missing knowledge in the methodological layer and ask the researcher." >&2; exit 2 ;;
  */tests/entrees/*|*/aimm-dataset/*|*/etape4/*)
    echo "BLOCKED: $FILE is an original document or a validated input. Never modify inputs; write to an output folder." >&2; exit 2 ;;
  */AIMM_mesure_v*.ipynb)
    echo "BLOCKED: the notebook is assembled from cellules/. Edit the cell file, then run outils/assembler.py." >&2; exit 2 ;;
esac
exit 0
