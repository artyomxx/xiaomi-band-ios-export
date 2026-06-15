#!/usr/bin/env bash
# Export fitness data from Mi Fitness sandbox copy (band-export-from-sandbox).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT"
if [[ ! -x .venv/bin/band-export-from-sandbox ]]; then
	echo "Missing .venv — run: python3 -m venv .venv && .venv/bin/pip install -e ." >&2
	exit 1
fi
exec .venv/bin/band-export-from-sandbox "$@"
