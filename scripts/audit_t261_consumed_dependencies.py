#!/usr/bin/env python3
"""T261 consumed-dependency audit runner.

Executes the recovered arithmetic/geometric dependency audits without modifying
them, records exit codes and required PASS/OPEN markers, and writes a machine-
readable dependency certificate for the Kristall framework.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research" / "T261_CONSUMED_DEPENDENCIES.json"

COMMANDS = [
    ("vesica_eisenstein_c6_kappa7", "audits/vesica_eisenstein_c6_kappa7_bridge.py", ["EXACT_EMBEDDING_INTERTWINER=PASS", "T_hex=E*M_kappa*E^{-1}"]),
    ("q6_49_davenport_heilbronn_sqrt7", "scripts/audit_q6_49_davenport_heilbronn_sqrt7.py", ["Q6 edges: 3 + 3 + 9 + 9 + 21 + 21 + 126 = 192", "LIMIT: no q=7 Davenport"]),
    ("davenport_heilbronn_mod7_characters", "scripts/audit_davenport_heilbronn_mod7_characters.py", ["All period-7 Davenport-Heilbronn numerical audits passed"]),
    ("zeckendorf_nontautological", "scripts/audit_zeckendorf_nontautological.py", ["non-tautological injective coding EXISTS", "remains OPEN"]),
    ("q6_leibniz_sectors", "scripts/audit_q6_leibniz_sectors.py", ["49_isotypic", "EXACT orthogonal ANOVA decomposition"]),
    ("q6_zeckendorf_map", "scripts/audit_q6_zeckendorf_map.py", ["M8: explicit injective map EXISTS", "remains OPEN"]),
    ("zeckendorf_automaton", "scripts/audit_zeckendorf_automaton.py", ["NO-GO proven", "alternative codings remain OPEN"]),
    ("eisenstein_pentagon_obstruction", "scripts/audit_eisenstein_pentagon_obstruction.py", ["bridge_reformulation", "crystallographic restriction"]),
    ("davenport_heilbronn_kappa_fields", "audits/davenport_heilbronn_kappa_fields.py", ["Q(kappa_7)", "sqrt(3)"]),
    ("davenport_heilbronn_de_aquino_bridge", "audits/davenport_heilbronn_de_aquino_bridge.py", ["common_operator_status", "OPEN"]),
    ("q6_projective_f7_singer_cycle", "scripts/audit_q6_projective_f7_singer_cycle.py", ["CONFIRMED nonzero affine-translation defects", "not a cubical graph isomorphism"]),
]


def run_one(path: str):
    proc = subprocess.run(
        [sys.executable, str(ROOT / path)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=60,
    )
    output = proc.stdout + proc.stderr
    return proc.returncode, output


def audit_dependencies():
    results = []
    for name, path, markers in COMMANDS:
        code, output = run_one(path)
        found = [m for m in markers if m in output]
        tail = [line for line in output.splitlines() if line.strip()][-8:]
        results.append({
            "name": name,
            "path": path,
            "exit_code": code,
            "markers_found": found,
            "markers_missing": [m for m in markers if m not in output],
            "tail": tail,
        })
    ok = all(r["exit_code"] == 0 for r in results)
    return {
        "certificate": "t261_consumed_dependencies",
        "scope": "executes recovered dependency audits; does not modify their certificates or promote OPEN items",
        "results": results,
        "all_exit_zero": ok,
        "verification": {"result": "PASS" if ok else "FAIL"},
    }


def main():
    report = audit_dependencies()
    OUT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"result": report["verification"]["result"], "json": str(OUT), "count": len(report["results"])}, indent=2))
    if report["verification"]["result"] != "PASS":
        sys.exit(1)


if __name__ == "__main__":
    main()
