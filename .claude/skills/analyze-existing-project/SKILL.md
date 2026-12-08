---
name: analyze-existing-project
description: Inventory and analyze the existing AIMM resources (sources, notebooks, ontology, Step 4.8 outputs, journals, evidence logs, tests) and separate verified facts from reported claims. Use at the start of a session, before proposing any change, or when the researcher hands over new files.
---
# Analyze the existing project

## Purpose
Know exactly what exists and what is only mentioned, before any proposal.

## Inputs
`$AIMM_SRC` (default `aimm_local/AIMM_mesure_sources`), uploads, the handoff `CLAUDE.md` inside the sources, `docs/`.

## Procedure
1. List every file (type, size, version string inside it). Unzip uploads into the scratchpad or `aimm_local/`, never into tracked folders.
2. Read the handoff notes, then the cells in execution order (see `outils/assembler.py`).
3. Check versions: ontology `owl:versionInfo` + hash; classification notebook version and the ontology it loads;
   Step 4.8 "À propos" sheet (ontology used to produce the links).
4. Re-run the tests: `scripts/run_tests.sh` (skill `regression-testing`).
5. Write the inventory with one status per item: available / mentioned but missing / outdated.
6. Label every finding: verified · reported-validated · reported-unverified · assumption · hypothesis · proposal · limitation.

## Output
An inventory table and a findings list (update `docs/` only if the researcher asks for it).

## Constraints
Read-only. Do not open executed notebook outputs beyond what is needed: they may contain confidential content.
