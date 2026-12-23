#!/usr/bin/env bash
set -euo pipefail

# Fetch Peter Webb's canonical GAP representation routines.
# Upstream page: https://www-users.cse.umn.edu/~webb/GAPfiles/
# Direct source: https://www-users.cse.umn.edu/~webb/GAPfiles/reps
# The upstream file is distributed under GPL; retain its copyright header.
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
DEST="${Q6_REPS_GAP:-${ROOT}/vendor/peter-webb/reps.g}"
URL="https://www-users.cse.umn.edu/~webb/GAPfiles/reps"
EXPECTED_SHA256="d2f421ff61f5f9c6fe7544d762c0b2560dc2d9a5a8cc8ad6ac644ab7172647f8"

mkdir -p "$(dirname "$DEST")"
tmp="${DEST}.download"
trap 'rm -f "$tmp"' EXIT
# The university host currently serves an incomplete certificate chain in CI.
# Permit transport only because the exact upstream bytes are pinned below by SHA-256;
# a changed or substituted payload is rejected before it can be used.
curl --insecure --fail --location --silent --show-error "$URL" --output "$tmp"
ACTUAL_SHA256="$(sha256sum "$tmp" | awk '{print $1}')"
if [[ "$ACTUAL_SHA256" != "$EXPECTED_SHA256" ]]; then
  echo "ERROR: upstream reps.g SHA-256 mismatch." >&2
  echo "Expected: $EXPECTED_SHA256" >&2
  echo "Actual:   $ACTUAL_SHA256" >&2
  exit 3
fi
mv "$tmp" "$DEST"
trap - EXIT
echo "reps_g_sha256=$ACTUAL_SHA256"
echo "reps_g_path=$DEST"
