#!/usr/bin/env python3
"""Issue #1581 / P1: explicit Jitterbug configuration-space certificate.

This audit packages the existing Stachel HEUREKA constrained-linkage model as
the configuration space requested for the Jitterbug problem: 20 rigid bodies,
24 revolute joints, and 120 scalar instantaneous constraints in the 120-dimensional
body-twist space.  It does not claim a global finite-motion theorem; it certifies
the local infinitesimal mobility at the audited regular configurations and the
absence of a second independent internal direction.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_mobility_obstruction import audit as mobility_audit


def audit() -> dict:
    mobility = mobility_audit()
    if mobility["status"] != "PASS":
        raise AssertionError("underlying HEUREKA mobility audit failed")

    mo = mobility["M_O_samples"]
    mt = mobility["M_T_samples"]
    mt_end = mobility["M_T_endpoint_approach_samples"]

    def all_one_internal(samples):
        return all(
            s["full_nullity"] == 7
            and s["global_SE3_rank"] == 6
            and s["internal_nullity_after_SE3_quotient"] == 1
            and s["one_internal_dof"]
            for s in samples
        )

    gaps = [s["nearest_nonzero_quotient_singular_value"] for s in mt_end]
    endpoint_gap_closes = all(gaps[i + 1] < gaps[i] for i in range(len(gaps) - 1))

    if not (all_one_internal(mo) and all_one_internal(mt) and all_one_internal(mt_end)):
        raise AssertionError("expected exactly one internal DOF on both branches")
    if not endpoint_gap_closes:
        raise AssertionError("M_T endpoint singular gap did not close monotonically")

    return {
        "status": "NUMERIC_CONFIGURATION_SPACE_CERTIFICATE",
        "problem": "issue_1581_P1_jitterbug_continuous_kinematics",
        "configuration_space": {
            "ambient_twist_dimension": 120,
            "bodies": "8 triangular face-links + 12 binary DAP links",
            "revolute_joints": 24,
            "scalar_constraints": 120,
            "constraint_type": (
                "per revolute joint: 3 point-velocity coincidence equations and "
                "2 relative-angular-velocity equations transverse to the joint axis"
            ),
            "zero_set": "C(q)=0 in body-twist coordinates; local mobility is nullity(J)-6 after SE(3) quotient",
        },
        "explicit_path": {
            "name": "Stachel HEUREKA M_O branch",
            "parameter": "t in (0,1)",
            "reconstruction": "scripts/audit_vesica_jitterbug_stachel_reconstruction.py::reconstruct",
            "named_configurations": {
                "cuboctahedron": "t = 1/2",
                "icosahedral_positions": ["t = (3 - sqrt(5))/2", "t = (sqrt(5) - 1)/2"],
            },
            "second_branch": "Stachel tetrahedral M_T branch, parameter lambda in (0,1/2)",
        },
        "certificate": {
            "method": mobility["method"],
            "M_O_samples": mo,
            "M_T_samples": mt,
            "M_T_endpoint_approach_samples": mt_end,
            "full_nullity": 7,
            "SE3_rank": 6,
            "internal_nullity_after_SE3_quotient": 1,
            "second_independent_internal_direction": "absent at all audited regular samples",
            "M_T_endpoint_singular_gap": gaps,
        },
        "interpretation": (
            "At the audited regular configurations the constrained configuration "
            "space is locally one-dimensional modulo global SE(3): rank(J)=113, "
            "nullity(J)=7, and the unique non-rigid kernel direction is the "
            "finite-difference tangent of the explicit M_O/M_T branch.  The M_T "
            "endpoint samples show the nearest independent direction closing "
            "toward the excluded singular limit lambda -> 1/2."
        ),
        "what_is_not_proved": [
            "global finite continuation of the one-DOF branch over a nontrivial interval",
            "connected-component decomposition of the full constraint zero set",
            "collision/clearance freedom for all intermediate bodies",
            "physical realization, tolerances, or actuator constraints",
            "a two-dimensional admissible configuration family or nonzero curvature",
        ],
        "epistemic_status": (
            "NUMERIC_INFINITESIMAL_MOBILITY_CERTIFICATE; "
            "EXPLICIT_CONSTRAINT_MODEL_PRESENT; "
            "GLOBAL_FINITE_MOBILITY_AND_COMPONENTS_OPEN"
        ),
        "reproduction": [
            "PYTHONPATH=. python3 scripts/audits/devin1581_jitterbug_configuration_space.py",
            "PYTHONPATH=. python3 -m unittest tests.test_devin1581_jitterbug_configuration_space -v",
        ],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rendered = json.dumps(audit(), indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()
