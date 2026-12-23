#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT"

REPS_GAP="${Q6_REPS_GAP:-${HOME}/gap-local/reps.g}"
EXPECTED_SHA256="d2f421ff61f5f9c6fe7544d762c0b2560dc2d9a5a8cc8ad6ac644ab7172647f8"

if [[ ! -f "$REPS_GAP" ]]; then
  echo "reps.g not found; fetching pinned upstream copy."
  Q6_REPS_GAP="$REPS_GAP" bash "$ROOT/scripts/audits/fetch_peter_webb_reps.sh"
fi

ACTUAL_SHA256="$(sha256sum "$REPS_GAP" | awk '{print $1}')"
if [[ "$ACTUAL_SHA256" != "$EXPECTED_SHA256" ]]; then
  echo "ERROR: reps.g SHA-256 mismatch." >&2
  echo "Expected: $EXPECTED_SHA256" >&2
  echo "Actual:   $ACTUAL_SHA256" >&2
  exit 3
fi

echo "reps_g_sha256=$ACTUAL_SHA256"
gap -q "$REPS_GAP" "$ROOT/scripts/audits/q6_representation_swap_embedded.g"
python3 research/q6_representation_audit/independent_checker/q6_verify_embedded_swap.py
