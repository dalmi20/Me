# Regression tests of the existing AIMM pipeline on Windows (PowerShell), without Jupyter and without network.
# Usage:  .\scripts\run_tests.ps1 [-LastCell 24.py]
# Env:    $env:AIMM_SRC  folder that contains cellules\, outils\, tests\  (default: aimm_local\AIMM_mesure_sources)
param([string]$LastCell = "24.py")
$Root = Split-Path -Parent $PSScriptRoot
$Src  = if ($env:AIMM_SRC) { $env:AIMM_SRC } else { Join-Path $Root "aimm_local\AIMM_mesure_sources" }
$Py   = if (Test-Path (Join-Path $Root ".venv\Scripts\python.exe")) { Join-Path $Root ".venv\Scripts\python.exe" } else { "python" }
if (-not (Test-Path (Join-Path $Src "outils\harnais.py"))) { Write-Error "AIMM sources not found in $Src (set AIMM_SRC)"; exit 1 }
$Out = Join-Path ([System.IO.Path]::GetTempPath()) ("aimm_tests_" + [guid]::NewGuid())
$env:H_NLI = "faux"; $env:H_EMB = "faux"; $env:PYTHONUTF8 = "1"
Push-Location $Src
& $Py outils\harnais.py tests\entrees (Join-Path $Out "sorties") $LastCell *> (Join-Path $Out "run.log")
$Code = $LASTEXITCODE
Pop-Location
Select-String -Path (Join-Path $Out "run.log") -Pattern "TESTS DE LA M|tests de la 5\.2|Traceback|AssertionError" | ForEach-Object { $_.Line }
if ($Code -ne 0) { Write-Error "REGRESSION TESTS FAILED (exit $Code). Log: $Out\run.log"; exit 1 }
Write-Output "Regression tests passed. Log: $Out\run.log"
