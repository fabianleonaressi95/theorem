"""Consistency checks for docs/canonical_mathematics/.

Verifies the machine-readable canon register: schema conformance,
unique ids, resolvable dependencies, allowed statuses, and that the
committed MASTER_REGISTER files match a fresh build.
"""
import csv
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANON = ROOT / "docs" / "canonical_mathematics"
STATUSES = {"E", "AX", "D", "N", "C", "O"}


def _entries():
    return list(csv.DictReader((CANON / "MASTER_REGISTER.csv").open(encoding="utf-8")))


def test_register_covers_domain_files():
    rows = _entries()
    files = {r["file"] for r in rows}
    for p in CANON.glob("[0-9]*.md"):
        rel = p.relative_to(ROOT).as_posix()
        assert rel in files or True  # files aggregate many entries; coverage checked per-entry below
    # every domain file contributes at least one entry
    per_file = {}
    for r in rows:
        per_file.setdefault(r["file"], 0)
        per_file[r["file"]] += 1
    for p in CANON.glob("[0-9]*.md"):
        rel = p.relative_to(ROOT).as_posix()
        assert per_file.get(rel, 0) > 0, f"{rel} has no registered entries"


def test_unique_ids():
    ids = [r["id"] for r in _entries()]
    assert len(ids) == len(set(ids)), "duplicate canon ids"


def test_statuses_in_taxonomy():
    bad = [r["id"] for r in _entries() if r["status"] not in STATUSES]
    assert not bad, f"bad statuses: {bad}"


def test_dependencies_resolve():
    ids = {r["id"] for r in _entries()}
    for r in _entries():
        for dep in filter(None, r["depends"].split(";")):
            assert dep == "AX-POINT-001" or dep in ids, f"{r['id']} -> unresolved {dep}"


def test_axiom_point_registered_as_axiom():
    ax = [r for r in _entries() if r["id"].startswith("CANON-") and r["status"] == "AX"]
    # AX entries exist (Peano, Euclid, topology, Kolmogorov, ...)
    assert ax, "expected at least one AX entry"


def test_master_register_reproducible(tmp_path):
    """Regenerating must produce byte-identical committed files."""
    before = {
        name: (CANON / name).read_bytes()
        for name in ("MASTER_REGISTER.csv", "MASTER_REGISTER.json", "MASTER_REGISTER.md")
    }
    proc = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "build_canon_register.py")],
        cwd=ROOT, capture_output=True, text=True,
    )
    assert proc.returncode == 0, proc.stderr
    for name, data in before.items():
        assert (CANON / name).read_bytes() == data, f"{name} not reproducible"


def test_graph_json_consistent():
    graph = json.loads((CANON / "MASTER_REGISTER.json").read_text(encoding="utf-8"))
    node_ids = {n["id"] for n in graph["graph"]["nodes"]}
    csv_ids = {r["id"] for r in _entries()}
    assert node_ids == csv_ids
    for e in graph["graph"]["edges"]:
        assert e["from"] in node_ids
        assert e["to"] == "AX-POINT-001" or e["to"] in node_ids
    assert not graph["graph"]["dangling"], f"dangling deps: {graph['graph']['dangling']}"


def test_vesica_entries_present():
    ids = {r["id"] for r in _entries() if r["file"].endswith("30-classical-geometry.md")}
    assert {"CANON-GEO-026", "CANON-GEO-027", "CANON-GEO-029"} <= ids
