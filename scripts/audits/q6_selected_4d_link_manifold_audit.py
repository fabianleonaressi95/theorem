#!/usr/bin/env python3
"""Conditional PL 4-manifold recognition for selected Q6 ambient-edge links.

A selected 4-complex is accepted only when every one of its vertex links is
already certified as a PL 3-ball or a full ambient S^3. The lower-dimensional
face links then follow from the PL links inside those 3-balls/spheres, and the
dimension-independent all-face recognition theorem yields a PL 4-manifold
with boundary.
"""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.audits.q6_ambient_link_prefix_suffix_h1 import (
    GAMMA_VERTICES, ORDER, ORDER_RANK, S6_FACETS
)
from scripts.audits.q6_selected_3d_link_shellings import (
    audit_selected_3d_link_shellings,
)


def build_4d_link_families():
    """Map each ambient edge to its labelled 4-simplex link facets."""
    links = defaultdict(list)
    for ambient_facet in S6_FACETS:
        gamma = set(ambient_facet) & GAMMA_VERTICES
        assert len(gamma) == 3, (ambient_facet, gamma)
        label = min(ORDER_RANK[v] for v in gamma)
        for sigma in combinations(ambient_facet, 2):
            link_facet = tuple(sorted(set(ambient_facet) - set(sigma)))
            assert len(link_facet) == 5
            links[tuple(sorted(sigma))].append((link_facet, label))
    return links


def missing_vertex_link_certificates(
    sigma, selected_facets, cut, certified_3d, threshold_cuts_by_tau
):
    """Return ambient 2-faces whose selected 3D links lack PL ball/S3 proofs."""
    vertices = {v for facet in selected_facets for v in facet}
    missing = []
    for vertex in vertices:
        tau = tuple(sorted(set(sigma) | {vertex}))
        available_cuts = [
            threshold for threshold in threshold_cuts_by_tau.get(tau, ())
            if threshold <= cut
        ]
        if not available_cuts or (tau, max(available_cuts)) not in certified_3d:
            missing.append(tau)
    return sorted(set(missing))


def audit_selected_4d_link_manifolds():
    """Exhaustively test all selected 4D link states against certified 3D links."""
    report3 = audit_selected_3d_link_shellings(include_state_keys=True)
    certified_3d = {
        (tuple(tau), cut)
        for tau, cut in report3["certified_state_keys"]
    }
    threshold_cuts_by_tau = defaultdict(list)
    for tau, cut in report3["threshold_state_keys"]:
        threshold_cuts_by_tau[tuple(tau)].append(cut)
    for tau in threshold_cuts_by_tau:
        threshold_cuts_by_tau[tau].sort()
    links = build_4d_link_families()

    summary = {
        "ambient_1_faces": len(links),
        "nonempty_threshold_states": 0,
        "full_ambient_s4_states": 0,
        "proper_selected_states": 0,
        "recognized_pl_4_manifold_states": 0,
        "blocked_by_unresolved_3d_vertex_links": 0,
        "vertex_link_checks": 0,
        "unresolved_vertex_link_checks": 0,
        "first_blocked_examples": [],
        "source_3d_certificate_counts": {
            "fixed_order_3_balls": report3["fixed_order_shelling_certified_3_balls"],
            "backtracking_recovered_3_balls": report3["backtracking_recovered_3_balls"],
            "full_ambient_s3_links": report3["full_ambient_sphere_states"],
            "unresolved_3d_states": report3["unresolved_threshold_states"],
        },
    }

    for sigma, labelled in links.items():
        by_facet = {facet: label for facet, label in labelled}
        assert len(by_facet) == len(labelled), sigma
        all_facets = [facet for facet, _ in labelled]
        labels = sorted({label for _, label in labelled})
        for cut in (label + 1 for label in labels if label < len(ORDER) - 1):
            selected = [
                facet for facet, label in labelled if label < cut
            ]
            if not selected:
                continue
            summary["nonempty_threshold_states"] += 1
            if len(selected) == len(all_facets):
                summary["full_ambient_s4_states"] += 1
                continue

            summary["proper_selected_states"] += 1
            missing = missing_vertex_link_certificates(
                sigma, selected, cut, certified_3d, threshold_cuts_by_tau
            )
            selected_vertices = {v for facet in selected for v in facet}
            summary["vertex_link_checks"] += len(selected_vertices)
            summary["unresolved_vertex_link_checks"] += len(missing)
            if not missing:
                summary["recognized_pl_4_manifold_states"] += 1
            else:
                summary["blocked_by_unresolved_3d_vertex_links"] += 1
                if len(summary["first_blocked_examples"]) < 8:
                    summary["first_blocked_examples"].append({
                        "ambient_edge": sigma,
                        "cut": cut,
                        "selected_4_simplices": len(selected),
                        "vertices": len(selected_vertices),
                        "missing_3d_link_certificates": missing[:8],
                    })

    summary["all_nonempty_states_accounted_for"] = (
        summary["full_ambient_s4_states"]
        + summary["recognized_pl_4_manifold_states"]
        + summary["blocked_by_unresolved_3d_vertex_links"]
        == summary["nonempty_threshold_states"]
    )
    summary["status"] = (
        "PASS_ALL_SELECTED_4D_LINKS_PL_MANIFOLD_WITH_BOUNDARY"
        if summary["blocked_by_unresolved_3d_vertex_links"] == 0
        else "PARTIAL_CONDITIONAL_4D_LINK_RECOGNITION"
    )
    summary["scope"] = (
        "A proper selected 4D link is recognized as a PL 4-manifold with "
        "boundary only when every vertex link is certified as a PL 3-ball "
        "or full ambient S^3. The dimension-independent all-face theorem "
        "then supplies the remaining face-link conditions. Blocked states "
        "are unresolved, not classified as non-manifolds. Full ambient links "
        "are S^4 by the ambient combinatorial S^6 certificate. This does not "
        "recognize 4-balls or 4-spheres and does not construct the codimension-"
        "zero metro."
    )
    return summary


if __name__ == "__main__":
    import json
    print(json.dumps(audit_selected_4d_link_manifolds(), indent=2))
    print("Q6 SELECTED 4D LINK MANIFOLD AUDIT: COMPLETE")
