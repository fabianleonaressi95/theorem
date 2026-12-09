"""Audit the dimensional obstruction to a curvature test on Stachel M_O.

The current ideal mechanism reconstruction has one internal degree of freedom
after quotienting global SE(3). A regular SO(3) connection pulled back to an
interval has no curvature 2-form; parallel transport around a closed path in
that interval is trivial when the connection is single-valued and regular.
This audit deliberately does not manufacture a second configuration parameter.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_revolute_jacobian import audit as jacobian_audit


def audit() -> dict:
    report = jacobian_audit()
    samples = report["samples"]
    ranks = [int(item["rank"]) for item in samples]
    nullities = [int(item["nullity"]) for item in samples]
    mobility_checks = [
        bool(item["expected_special_mobility_check"]["matches_one_internal_dof"])
        for item in samples
    ]
    accepted = (
        report["status"] == "PASS"
        and len(samples) >= 3
        and all(rank == 113 for rank in ranks)
        and all(nullity == 7 for nullity in nullities)
        and all(mobility_checks)
    )
    return {
        "status": "PASS" if accepted else "FAIL",
        "model": report["model"],
        "sample_parameters": [float(item["t"]) for item in samples],
        "jacobian_shape": [120, 120],
        "sampled_jacobian_ranks": ranks,
        "sampled_total_nullities": nullities,
        "global_SE3_modes": 6,
        "internal_mobility_after_SE3_quotient": 1,
        "configuration_dimension_supported_by_this_audit": 1,
        "geometric_consequence": (
            "The audited M_O branch is a one-dimensional regular configuration "
            "branch at the sampled points. Its pullback curvature 2-form vanishes "
            "for dimensional reasons. On an interval, a regular single-valued "
            "connection has path-independent endpoint transport; a closed path "
            "has identity holonomy."
        ),
        "holonomy_boundary": (
            "No nontrivial closed-loop holonomy or Cartan curvature can be "
            "extracted from the present one-parameter branch alone. A valid next "
            "step requires an independently derived second internal degree of "
            "freedom, a configuration-space quotient with a justified global "
            "identification, or a separately specified external control family. "
            "A reparameterization of t or a frame-gauge change is not such a degree "
            "of freedom."
        ),
        "scope_caveat": (
            "Rank/nullity are numerically audited at the listed configurations, "
            "not proved globally over the full branch. Singular points, branch "
            "end identifications, non-single-valued frame data, or additional "
            "mechanical constraints/controls require separate analysis."
        ),
        "epistemic_status": (
            "NUMERICALLY_SUPPORTED_ONE_INTERNAL_DOF_ON_SAMPLED_M_O_BRANCH; "
            "ONE_DIMENSIONAL_NO_CURVATURE_OBSTRUCTION; "
            "NONTRIVIAL_HOLONOMY_REQUIRES_ADDITIONAL_CONFIGURATION_STRUCTURE"
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    result = audit()
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(rendered + chr(10), encoding="utf-8")
    print(rendered)
    if result["status"] != "PASS":
        raise SystemExit("one-dimensional branch holonomy no-go audit failed")


if __name__ == "__main__":
    main()
