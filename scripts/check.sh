#!/usr/bin/env bash
# Validate the distributable skill collection; runtime helpers remain stdlib-only.
set -euo pipefail
root="$(cd -- "$(dirname -- "$0")/.." && pwd)"
exec python3 -B "$root/scripts/check.py"
