#!/usr/bin/env python3
"""Lightweight consistency check for docs/THEOREM_MASTER_REGISTER.csv.

Verifies:
- every theorems/**/*.md card has a register row (matched on `file`);
- no missing/extra rows;
- every status belongs to the allowed taxonomy;
- referenced scripts/tests paths exist;
- declared dependency paths resolve to exact theorem cards; unresolved/ambiguous declarations are reported;
- duplicate card ids are reported (known issue — see audit report).

Exit code 0 on success; warnings do not fail the check.
"""
from __future__ import annotations

import csv
import re
import subprocess
import sys
from io import StringIO
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "docs" / "THEOREM_MASTER_REGISTER.csv"
THEOREMS = ROOT / "theorems"

TAXONOMY = {
    "PROVED", "EXACT_CERTIFICATE", "NUMERICALLY_VERIFIED", "CONDITIONAL",
    "CANDIDATE", "HYPOTHESIS", "OPEN", "SUPERSEDED", "QUARANTINED",
}


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    cards = sorted(THEOREMS.rglob("*.md"))
    card_paths = {p.relative_to(ROOT).as_posix() for p in cards}

    if not CSV.is_file():
        print(f"ERROR: missing {CSV}")
        return 1
    with CSV.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))

    # If running in a Git checkout, identify the exact stale rows after the
    # generator has rewritten the working-tree CSV. This keeps the check
    # non-failing while making any committed/generated delta actionable.
    try:
        committed_text = subprocess.run(
            ["git", "show", "HEAD:docs/THEOREM_MASTER_REGISTER.csv"],
            cwd=ROOT, check=True, capture_output=True, text=True,
        ).stdout
        committed_rows = {
            r["file"]: r for r in csv.DictReader(StringIO(committed_text))
        }
        generated_rows = {r["file"]: r for r in rows}
        for path in sorted(set(committed_rows) | set(generated_rows)):
            old = committed_rows.get(path)
            new = generated_rows.get(path)
            if old != new:
                changed_fields = sorted(
                    (
                        k for k in set(old or {}) | set(new or {})
                        if (old or {}).get(k) != (new or {}).get(k)
                    ),
                    key=lambda key: (key is not None, "" if key is None else str(key)),
                    (k if k is not None else "<extra-columns>")
                    for k in set(old or {}) | set(new or {})
                    if (old or {}).get(k) != (new or {}).get(k)
                )
                warnings.append(
                    f"committed register row differs from generator: {path} "
                    f"(fields: {', '.join(str(k) for k in changed_fields)})"
                )
    except (OSError, subprocess.CalledProcessError) as exc:
        warnings.append(f"could not compare committed/generated CSV rows: {exc}")

    reg_paths = {r["file"] for r in rows}
    missing = card_paths - reg_paths
    extra = reg_paths - card_paths
    for m in sorted(missing):
        errors.append(f"card not in register: {m}")
    for e in sorted(extra):
        errors.append(f"register row without card: {e}")

    bad_status = [r["id"] for r in rows if r["status"] not in TAXONOMY]
    for b in bad_status:
        errors.append(f"status outside taxonomy: {b} -> {next(r['status'] for r in rows if r['id']==b)}")

    for r in rows:
        for col in ("scripts", "tests"):
            for ref in filter(None, r[col].split(";")):
                ref = ref.strip()
                if ref and not (ROOT / ref).exists():
                    warnings.append(f"{r['id']}: referenced {col} path missing: {ref}")
        for dep in filter(None, r["dependencies"].split(";")):
            dep = dep.strip()
            if not dep:
                continue
            if dep.startswith("theorems/"):
                if dep not in card_paths:
                    warnings.append(f"{r['id']}: dependency target path missing: {dep}")
            elif dep.startswith("unresolved:"):
                warnings.append(f"{r['id']}: unresolved declared dependency {dep}")
            elif dep.startswith("ambiguous:"):
                warnings.append(f"{r['id']}: ambiguous declared dependency {dep}")
            else:
                matches = [x for x in rows if x["id"] == dep]
                if not matches:
                    warnings.append(f"{r['id']}: unresolved legacy dependency {dep}")
                elif len(matches) > 1:
                    warnings.append(
                        f"{r['id']}: ambiguous legacy dependency {dep} "
                        f"({len(matches)} candidate cards)"
                    )

    ids = {}
    record_keys = {}
    for r in rows:
        ids.setdefault(r["id"], []).append(r["file"])
        key = r.get("record_key", "").strip()
        if not key:
            errors.append(f"missing unique record_key for {r['file']}")
        else:
            record_keys.setdefault(key, []).append(r["file"])
    for key, files in record_keys.items():
        if len(files) > 1:
            errors.append(f"duplicate record_key {key}: {', '.join(sorted(files))}")
    for cid, files in ids.items():
        if len(files) > 1:
            warnings.append(f"duplicate card id {cid}: {len(files)} files "
                            f"({', '.join(sorted(files)[:3])}{'...' if len(files)>3 else ''})")

    counts = {}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1

    print(f"cards={len(cards)} rows={len(rows)}")
    for s in sorted(TAXONOMY):
        print(f"  {s}: {counts.get(s, 0)}")
    for w in warnings:
        print(f"WARN {w}")
    for e in errors:
        print(f"ERROR {e}")
    print(f"errors={len(errors)} warnings={len(warnings)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
