---
name: reproducibility
description: Reproducible local execution of the AIMM pipeline on Windows (and Linux) - Python environment, pinned dependencies, offline NLI model, data location outside the repository, PowerShell commands, run manifest. Use when preparing a local run, adding a dependency, or documenting results.
---
# Reproducibility and local deployment

## Windows (PowerShell)
```
git clone <repo> ; cd <repo>
py -3.13 -m venv .venv ; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:AIMM_SRC = "C:\path\to\AIMM_mesure_sources"      # confidential, outside the repository
.\scripts\run_tests.ps1
$env:AIMM_ENTREES = "C:\path\to\inputs" ; $env:AIMM_SORTIES = "C:\path\to\outputs"
python $env:AIMM_SRC\outils\harnais.py $env:AIMM_ENTREES $env:AIMM_SORTIES 24.py
```
Real NLI: `pip install torch transformers`, download the model once (approved), then set `HF_HUB_OFFLINE=1`.

## Run manifest (proposal)
Record per run: git commit, ontology file + version + sha256, input file hashes, settings (PROCESSUS, CHOIX,
REGLE_LIEN, MODELE_NLI), library versions, NLI cache hash, start/end time.

## Constraints
Data, ontology and outputs never enter the repository (public). Pin every new dependency with its justification.
