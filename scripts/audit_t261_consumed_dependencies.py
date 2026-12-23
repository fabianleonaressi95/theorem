#!/usr/bin/env python3
"""T261 consumed-dependency audit runner.

Executes the recovered arithmetic/geometric/Q6 dependency audits without modifying
their certificates, records exit codes and required PASS/OPEN markers, and writes
a machine-readable dependency certificate for the Kristall framework.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research" / "T261_CONSUMED_DEPENDENCIES.json"

# (name, path, markers, timeout_seconds)
COMMANDS = [
    ("vesica_eisenstein_c6_kappa7", "audits/vesica_eisenstein_c6_kappa7_bridge.py", ["EXACT_EMBEDDING_INTERTWINER=PASS", "T_hex=E*M_kappa*E^{-1}"], 60),
    ("q6_49_davenport_heilbronn_sqrt7", "scripts/audit_q6_49_davenport_heilbronn_sqrt7.py", ["Q6 edges: 3 + 3 + 9 + 9 + 21 + 21 + 126 = 192", "LIMIT: no q=7 Davenport"], 60),
    ("davenport_heilbronn_mod7_characters", "scripts/audit_davenport_heilbronn_mod7_characters.py", ["All period-7 Davenport-Heilbronn numerical audits passed"], 60),
    ("zeckendorf_nontautological", "scripts/audit_zeckendorf_nontautological.py", ["non-tautological injective coding EXISTS", "remains OPEN"], 60),
    ("q6_leibniz_sectors", "scripts/audit_q6_leibniz_sectors.py", ["49_isotypic", "EXACT orthogonal ANOVA decomposition"], 60),
    ("q6_zeckendorf_map", "scripts/audit_q6_zeckendorf_map.py", ["M8: explicit injective map EXISTS", "remains OPEN"], 60),
    ("zeckendorf_automaton", "scripts/audit_zeckendorf_automaton.py", ["NO-GO proven", "alternative codings remain OPEN"], 60),
    ("eisenstein_pentagon_obstruction", "scripts/audit_eisenstein_pentagon_obstruction.py", ["bridge_reformulation", "crystallographic restriction"], 60),
    ("davenport_heilbronn_kappa_fields", "audits/davenport_heilbronn_kappa_fields.py", ["Q(kappa_7)", "sqrt(3)"], 60),
    ("davenport_heilbronn_de_aquino_bridge", "audits/davenport_heilbronn_de_aquino_bridge.py", ["common_operator_status", "OPEN"], 60),
    ("q6_projective_f7_singer_cycle", "scripts/audit_q6_projective_f7_singer_cycle.py", ["CONFIRMED nonzero affine-translation defects", "not a cubical graph isomorphism"], 60),
    ("zeckendorf_zernike_leibniz_hodge", "research/audits/audit_zeckendorf_zernike_leibniz_hodge.py", ["PASS exact polynomial Leibniz identities", "LIMIT"], 60),
    ("t245_fibonacci_q6_triplets", "scripts/audit_t245_fibonacci_q6_triplets.py", [], 60),
    ("spacetime_fibonacci_q6", "scripts/audit_spacetime_fibonacci_q6.py", ["CONDITIONAL"], 60),
    ("q6_matched_radius_fibonacci_modes", "scripts/audit_q6_matched_radius_fibonacci_modes.py", [], 120),
    ("t112_golden_kthny", "scripts/audit_t112_golden_kthny.py", [], 60),
    ("t139_supergolden_icosahedron", "scripts/audit_t139_supergolden_icosahedron.py", ["||[L,J]||_F=0.000e+00"], 60),
    ("q6_golden_zonotope_t161", "scripts/audit_q6_golden_zonotope_t161.py", [], 60),
    ("zeta15_minkowski", "scripts/audit_zeta15_minkowski.py", [], 60),
    ("golden_superaurea_cuboid_sphere", "experiments/q6_golden_superaurea_cuboid_sphere_audit.py", [], 60),
    ("t098_gradient_barycentre_bridge", "scripts/audit_64tg_t098_gradient_barycentre_bridge.py", [], 60),
    ("q6_barycentric_gradient_bridge", "audits/q6_barycentric_gradient_bridge.py", [], 60),
    ("t257_bg_gradient_barycentre", "scripts/audit_t257_bg_gradient_barycentre.py", [], 60),
    ("t170_extended_jitterbug_barycentric_gradient", "scripts/audit_t170_extended_jitterbug_barycentric_gradient.py", [], 60),
    ("t146_dodecahedron_q6_dual_barycentre", "scripts/audit_t146_dodecahedron_q6_dual_barycentre.py", [], 60),
    ("q6_t218_gradient_barycenter", "scripts/audit_q6_t218_gradient_barycenter.py", [], 60),
    ("q6_t219_relative_dual_gradient", "scripts/audit_q6_t219_relative_dual_gradient.py", ["PASS_EXACT_INCIDENCE_AND_LOCAL_COVARIANCE"], 60),
    ("q6_cell_hodge", "scripts/audit_q6_cell_hodge.py", [], 60),
    ("q6_cubical_hodge", "scripts/audit_q6_cubical_hodge.py", [], 60),
    ("q6_full_cubical_hodge", "scripts/audit_q6_full_cubical_hodge.py", ["gauge_covariant_C2_C3_extension", "OPEN"], 60),
    ("q6_cubical_chain_complex", "scripts/audit_q6_cubical_chain_complex.py", ["euler_characteristic"], 60),
    ("q6_cup_product", "scripts/audit_q6_cup_product.py", ["zero_in_cohomology"], 60),
    ("q6_hodge_dirac", "scripts/audit_q6_hodge_dirac.py", [], 60),
    ("q6_covariant_hodge", "scripts/audit_q6_covariant_hodge.py", [], 60),
    ("q6_curvature_hodge_dirac", "scripts/audit_q6_curvature_hodge_dirac.py", [], 60),
    ("q6_whitney_hodge_transport", "scripts/audit_q6_whitney_hodge_transport.py", ["MOSCO_AND_CONTINUUM_SPECTRAL_CONVERGENCE_OPEN"], 120),
    ("q6_feec_pullback_hodge_energy", "scripts/audit_q6_feec_pullback_hodge_energy.py", [], 120),
    ("q6_hodge_anisotropic_mass", "scripts/audit_q6_hodge_anisotropic_mass.py", [], 60),
    ("q6_su2_link_laplacian", "scripts/audit_q6_su2_link_laplacian.py", ["NUMERIC"], 60),
    ("q6_t208_psu_hodge", "scripts/audit_q6_t208_psu_hodge.py", [], 60),
    ("t086_hodge_projection", "scripts/audit_t086_hodge_projection.py", [], 60),
    ("t087_covariant_hodge", "scripts/audit_t087_covariant_hodge.py", [], 60),
    ("qat_rgs_kirchhoff_fluid_gauge", "scripts/audit_qat_rgs_kirchhoff_fluid_gauge.py", [], 60),
    ("q6_barycenter_duality", "scripts/audit_q6_barycenter_duality.py", [], 60),
    ("vesica_p1_gradient_operator", "scripts/audit_vesica_p1_gradient_operator.py", ["OK"], 60),
    ("q6_cmr_barycentric", "scripts/audit_q6_cmr_barycentric.py", [], 60),
    ("q6_cmr_incidence", "scripts/audit_q6_cmr_incidence.py", [], 60),
    ("q6_deviation_partition", "scripts/audit_q6_deviation_partition.py", ["EXACT (combinatorial partition); CONDITIONAL (irrep reading)"], 60),
    ("dodecahedron_q6_chain_map", "scripts/audit_dodecahedron_q6_chain_map.py", [], 60),
    ("c60_q6_bridge", "scripts/audit_c60_q6_bridge.py", ["open"], 60),
    ("c60_q6_vertex_bijection", "scripts/audit_c60_q6_vertex_bijection.py", [], 60),
    ("icosahedral_q6_mixed_representation", "scripts/audit_icosahedral_q6_mixed_representation.py", [], 60),
    ("h3_d6_q6_lorentzian", "scripts/audit_h3_d6_q6_lorentzian.py", [], 60),
    ("mathieu_kernel64_q6", "scripts/audit_mathieu_kernel64_q6.py", ["EXACT_CERTIFICATE"], 60),
    ("t160_covariant_gradient_energy", "scripts/audit_t160_covariant_gradient_energy.py", ["NUMERIC"], 300),
]

KNOWN_BLOCKERS = [
    {"name": "t162_refined_covariant_whitney_commuting_defect", "path": "scripts/audit_t162_refined_covariant_whitney_commuting_defect.py", "state": "EXECUTED_TIMEOUT", "detail": "manual run exceeded 120s; not promoted"},
    {"name": "q6_boundary_operators", "path": "scripts/audit_q6_boundary_operators.py", "state": "REGISTERED_ONLY", "detail": "script path absent in this checkout"},
    {"name": "q6_cubical_betti_exact", "path": "scripts/audit_q6_cubical_betti_exact.py", "state": "REGISTERED_ONLY", "detail": "script path absent in this checkout"},
    {"name": "q6_divisor_incidence", "path": "scripts/audit_q6_divisor_incidence.py", "state": "REGISTERED_ONLY", "detail": "script path absent in this checkout"},
    {"name": "q6_delta_complex_orientation", "path": "scripts/audit_q6_delta_complex_orientation.py", "state": "REGISTERED_ONLY", "detail": "script path absent in this checkout"},
    {"name": "q6_cubical_refinement_poset", "path": "scripts/audit_q6_cubical_refinement_poset.py", "state": "REGISTERED_ONLY", "detail": "script path absent in this checkout"},
    {"name": "rgs_q6_hodge_scaling", "path": "scripts/audit_rgs_q6_hodge_scaling.py", "state": "REGISTERED_ONLY", "detail": "requires --input/--output arguments; not executed without certified inputs"},
]


def run_one(path: str, timeout: int):
    env = os.environ.copy()
    env["PYTHONPATH"] = str(ROOT) + os.pathsep + env.get("PYTHONPATH", "")
    proc = subprocess.run(
        [sys.executable, str(ROOT / path)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=timeout,
        env=env,
    )
    output = proc.stdout + proc.stderr
    return proc.returncode, output


def audit_dependencies():
    results = []
    for name, path, markers, timeout in COMMANDS:
        try:
            code, output = run_one(path, timeout)
            timed_out = False
        except subprocess.TimeoutExpired as exc:
            code, output, timed_out = 124, (exc.stdout or "") + (exc.stderr or ""), True
        found = [m for m in markers if m in output]
        tail = [line for line in output.splitlines() if line.strip()][-8:]
        results.append({
            "name": name,
            "path": path,
            "command": f"PYTHONPATH=. python3 {path}",
            "exit_code": code,
            "timed_out": timed_out,
            "markers_found": found,
            "markers_missing": [m for m in markers if m not in output],
            "tail": tail,
        })
    ok = all(r["exit_code"] == 0 and not r["timed_out"] for r in results)
    return {
        "certificate": "t261_consumed_dependencies",
        "scope": "executes recovered dependency audits; does not modify their certificates or promote OPEN items",
        "results": results,
        "known_blockers": KNOWN_BLOCKERS,
        "all_exit_zero": ok,
        "verification": {"result": "PASS" if ok else "FAIL"},
    }


def main():
    report = audit_dependencies()
    OUT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    failed = [
        {
            "name": item["name"],
            "path": item["path"],
            "exit_code": item["exit_code"],
            "timed_out": item["timed_out"],
            "tail": item["tail"],
        }
        for item in report["results"]
        if item["exit_code"] != 0 or item["timed_out"]
    ]
    print(json.dumps({
        "result": report["verification"]["result"],
        "json": str(OUT),
        "count": len(report["results"]),
        "blockers": len(report["known_blockers"]),
        "failed_audits": failed,
    }, indent=2))
    if report["verification"]["result"] != "PASS":
        sys.exit(1)


if __name__ == "__main__":
    main()
