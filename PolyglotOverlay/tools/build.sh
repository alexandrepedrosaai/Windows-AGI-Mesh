#!/usr/bin/env bash
set -euo pipefail
python3 tools/validate_catalog.py
python3 tools/run_selftests.py
python3 tools/inventory.py
echo "Optional family compilers should run in dedicated CI jobs; unavailable toolchains must not be reported as passed."
