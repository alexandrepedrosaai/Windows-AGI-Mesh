$ErrorActionPreference = 'Stop'
python tools/validate_catalog.py
python tools/run_selftests.py
python tools/inventory.py
Write-Host 'Optional family compilers should run in dedicated CI jobs; unavailable toolchains must not be reported as passed.'
