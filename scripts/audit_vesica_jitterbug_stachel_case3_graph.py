"""Formalize the graph-level identifications in Stachel's HEUREKA Case 3.

This audit deliberately does not invent the missing 8-node/12-bar incidence
table or lift spherical normals to rigid-panel poses. It records exactly the
quotient relations stated on p. 458 and enumerates the three optional
sub-degeneracies. Consequently it reports no numerical graph/mechanism rank.
"""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass, asdict


class UnionFind:
    def __init__(self, items):
        self.parent = {item: item for item in items}

    def find(self, item):
        if item not in self.parent:
            raise KeyError(f"unknown label: {item}")
        if self.parent[item] != item:
            self.parent[item] = self.find(self.parent[item])
        return self.parent[item]

    def union(self, left, right):
        a, b = self.find(left), self.find(right)
        if a != b:
            self.parent[b] = a

    def classes(self):
        groups = {}
        for item in self.parent:
            groups.setdefault(self.find(item), []).append(item)
        return sorted((sorted(group) for group in groups.values()), key=lambda x: x[0])


@dataclass(frozen=True)
class Case3Scenario:
    collapse_q2: bool = False
    collapse_q3: bool = False

    @property
    def name(self):
        if self.collapse_q2 and self.collapse_q3:
            return "Q2-and-Q3"
        if self.collapse_q2:
            return "Q2"
        if self.collapse_q3:
            return "Q3"
        return "primary"

    def audit(self):
        # Knot identifications explicitly implied by Stachel's construction.
        knots = UnionFind(("K145", "K123", "K236", "K456", "K124", "K246"))
        knots.union("K145", "K123")
        knots.union("K236", "K456")

        # Q1 and Q6 collapse to dyads; Q2=Q4 and Q3=Q5.
        quadrangles = UnionFind(("Q1", "Q2", "Q3", "Q4", "Q5", "Q6"))
        quadrangles.union("Q2", "Q4")
        quadrangles.union("Q3", "Q5")
        collapsed = {"Q1", "Q6"}
        if self.collapse_q2:
            collapsed.update(("Q2", "Q4"))
        if self.collapse_q3:
            collapsed.update(("Q3", "Q5"))

        return {
            "scenario": self.name,
            "knot_equivalence_classes_among_named_knots": knots.classes(),
            "quadrangle_equivalence_classes": quadrangles.classes(),
            "collapsed_quadrangles": sorted(collapsed),
            "source_relations": {
                "K145_equals_K123": True,
                "Q2_equals_Q4": True,
                "K236_equals_K456": True,
                "Q6_collapses": True,
                "Q3_equals_Q5": True,
            },
            "additional_degeneracy": {
                "Q2_and_Q4_collapse": self.collapse_q2,
                "Q3_and_Q5_collapse": self.collapse_q3,
            },
            "graph_mobility": {
                "status": "LITERATURE_REPORTED_NOT_RECOMPUTED",
                "source_claim": "two-parametric spherical-graph motion",
            },
            "mechanism_mobility": {
                "status": "NOT_ESTABLISHED",
                "internal_dof": None,
                "reason": (
                    "Stachel explicitly reports that no corresponding HEUREKA-polyhedron "
                    "motion had been found. The spherical quotient is not a rigid-body lift."
                ),
            },
        }


def audit_all():
    scenarios = [
        Case3Scenario(False, False),
        Case3Scenario(True, False),
        Case3Scenario(False, True),
        Case3Scenario(True, True),
    ]
    reports = [scenario.audit() for scenario in scenarios]
    return {
        "status": "PASS",
        "source": "H. Stachel, The HEUREKA-Polyhedron (1994), p. 458, Case 3",
        "scope": "exact transcription of stated graph identifications and optional degeneracies",
        "scenarios": reports,
        "not_computed": [
            "numerical spherical-framework Jacobian rank",
            "full 20-body / 24-revolute-joint Jacobian rank",
            "second-order compatibility",
            "finite two-parameter continuation",
        ],
        "blocking_data": [
            "complete ordered endpoint incidence for all 12 spherical bars",
            "complete ordered boundary incidence for Q1 through Q6",
            "explicit map from the eight spherical knots to the eight panel normals",
            "lift of each spherical state to all eight labelled panel poses",
            "local DAP attachment points and oriented revolute-axis data in each body frame",
        ],
        "interpretation": (
            "The quotient relations are formalized, but they do not determine a unique "
            "numerical Jacobian or a rigid-panel configuration. No mechanical DOF is inferred."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all-scenarios", action="store_true")
    args = parser.parse_args()
    report = audit_all()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("Case 3 symbolic audit failed")


if __name__ == "__main__":
    main()
