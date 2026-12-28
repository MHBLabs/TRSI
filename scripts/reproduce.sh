#!/usr/bin/env bash
set -euo pipefail
export PYTHONPATH=src
for phase in {1..9}; do
  python scripts/run.py "$phase" --mode "${1:-STANDARD}"
done
if [[ ${1:-STANDARD} == STANDARD ]]; then
  python scripts/synthesis.py
  python scripts/database.py
fi
python -m pytest -q
