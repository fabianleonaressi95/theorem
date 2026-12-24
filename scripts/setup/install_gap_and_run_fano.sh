#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
AUDIT="$ROOT/scripts/audits/fano_singer_incidence_gf2.g"

if ! command -v gap >/dev/null 2>&1; then
  if ! command -v apt-get >/dev/null 2>&1; then
    echo "ERROR: GAP is missing and this installer supports Debian/Ubuntu apt-get systems." >&2
    exit 2
  fi
  if [[ "${EUID}" -eq 0 ]]; then
    apt-get update
    DEBIAN_FRONTEND=noninteractive apt-get install -y gap gap-float
  elif command -v sudo >/dev/null 2>&1; then
    sudo apt-get update
    sudo env DEBIAN_FRONTEND=noninteractive apt-get install -y gap gap-float
  else
    echo "ERROR: GAP is missing; install gap and gap-float with apt, or run this script with sudo." >&2
    exit 2
  fi
fi

if [[ ! -f "$AUDIT" ]]; then
  echo "ERROR: audit script not found: $AUDIT" >&2
  exit 3
fi

echo "GAP_VERSION=$(gap -q -c 'Print(GAPInfo.Version); QUIT;')"
gap -q "$AUDIT"
