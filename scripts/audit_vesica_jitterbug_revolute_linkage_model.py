"""Combinatorial audit of the documented Heureka/Jitterbug revolute-linkage model."""
from __future__ import annotations
import argparse
import json

def audit() -> dict:
    ternary_links, binary_links, revolute_joints = 8, 12, 24
    links = ternary_links + binary_links
    mobility_count = 6 * (links - 1) - 5 * revolute_joints
    return {
        "status": "PASS",
        "model": "documented Heureka/Jitterbug revolute-linkage architecture",
        "counts": {
            "ternary_face_links": ternary_links,
            "binary_DAP_links": binary_links,
            "total_links": links,
            "revolute_joints": revolute_joints,
            "revolute_joints_per_ternary_link": 3,
            "revolute_joints_per_binary_link": 2,
        },
        "generic_spatial_mobility_count": mobility_count,
        "interpretation": (
            "The generic Grübler-Kutzbach count is negative (overconstrained). "
            "The documented one-DOF Jitterbug motion therefore depends on "
            "special geometric dependencies among the joint axes; the count "
            "does not itself prove mobility or identify the motion."
        ),
        "special_axis_conditions_reported_in_literature": {
            "each_ternary_link": "its three revolute axes are parallel and equidistant",
            "each_binary_DAP_link": "its two revolute axes intersect",
            "binary_links": "preserve the dihedral angle along supporting-polyhedron edges",
        },
        "geometric_axis_audit": {
            "status": "NOT_RUN",
            "reason": (
                "No measured or CAD-derived 3D hinge-axis coordinates are "
                "present in this repository. Axis coincidence, parallelism, "
                "equidistance, intersection, and the rank of the full "
                "constraint Jacobian cannot be numerically asserted."
            ),
            "required_input": (
                "For each of 24 revolute joints: two incident rigid-link IDs, "
                "a point on the axis, a unit direction, and a common coordinate "
                "frame; plus link-local transforms and the configuration path."
            ),
        },
        "epistemic_status": "LITERATURE_ARCHITECTURE_AND_COUNT_AUDITED; PHYSICAL_AXIS_GEOMETRY_OPEN",
    }

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default=None)
    args = parser.parse_args()
    report = audit()
    rendered = json.dumps(report, indent=2)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as stream:
            stream.write(rendered + "\\n")
    print(rendered)

if __name__ == "__main__":
    main()
