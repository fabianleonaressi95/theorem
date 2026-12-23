#!/usr/bin/env python3
"""T330: automorphism stabilizer of the labelled Stachel incidence package.

The underlying panel--DAP graph is Q3. We enumerate its 48 graph
automorphisms and retain only those preserving the per-panel projective
axis Gram/hinge-distance blocks and per-DAP paired-axis Gram/separation.
All comparisons use body-wise rigid-motion invariants, not coordinates
expressed in unrelated body frames.
"""
from __future__ import annotations
import itertools
import json
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audits.t323_nonlinear_se20_constraint_map import body_local_joint_data
from scripts.audits.t324_mt_frozen_variety_lift import graph_data
from scripts.audits.t329_labelled_incidence_gram import (
    package, mt_records_in_aligned_frames,
)

TOL = 2e-8

def edge_key(a, b):
    return tuple(sorted((str(a), str(b))))

def graph_from_records(records):
    panels = sorted({str(r["panel_id"]) for r in records})
    daps = sorted({str(r["dap_id"]) for r in records})
    dap_endpoints = {}
    panel_daps = {p: set() for p in panels}
    for rec in records:
        p, d = str(rec["panel_id"]), str(rec["dap_id"])
        panel_daps[p].add(d)
        dap_endpoints.setdefault(d, set()).add(p)
    if len(panels) != 8 or len(daps) != 12:
        raise AssertionError("expected 8 panels and 12 DAPs")
    if any(len(panel_daps[p]) != 3 for p in panels):
        raise AssertionError("each panel must meet exactly three DAPs")
    if any(len(dap_endpoints[d]) != 2 for d in daps):
        raise AssertionError("each DAP must join exactly two panels")
    edge_to_dap = {}
    for d, endpoints in dap_endpoints.items():
        e = tuple(sorted(endpoints))
        if e in edge_to_dap:
            raise AssertionError("parallel DAP edges are not expected")
        edge_to_dap[e] = d
    return panels, daps, panel_daps, dap_endpoints, edge_to_dap

def close(a, b):
    return bool(np.max(np.abs(np.asarray(a, dtype=float)-np.asarray(b, dtype=float))) < TOL)

def preserves_package(permutation, panel_ids, edge_to_dap, pkg):
    # permutation maps each panel label to its image.
    induced_dap = {}
    for endpoints, did in edge_to_dap.items():
        image_edge = tuple(sorted((permutation[endpoints[0]], permutation[endpoints[1]])))
        if image_edge not in edge_to_dap:
            return False
        induced_dap[did] = edge_to_dap[image_edge]

    panels, daps = pkg["panels"], pkg["daps"]
    for p in panel_ids:
        q = permutation[p]
        src, dst = panels[p], panels[q]
        src_daps = src["dap_labels"]
        mapped = [induced_dap[d] for d in src_daps]
        dst_daps = dst["dap_labels"]
        if set(mapped) != set(dst_daps):
            return False
        perm = [dst_daps.index(d) for d in mapped]
        Gs = np.asarray(src["axis_projective_gram"], dtype=float)
        Gd = np.asarray(dst["axis_projective_gram"], dtype=float)
        Ds = np.asarray(src["hinge_point_distance_matrix"], dtype=float)
        Dd = np.asarray(dst["hinge_point_distance_matrix"], dtype=float)
        if not close(Gs, Gd[np.ix_(perm, perm)]):
            return False
        if not close(Ds, Dd[np.ix_(perm, perm)]):
            return False

    for d, q in induced_dap.items():
        src, dst = daps[d], daps[q]
        mapped_panels = [permutation[p] for p in src["panel_labels"]]
        dst_panels = dst["panel_labels"]
        if set(mapped_panels) != set(dst_panels):
            return False
        perm = [dst_panels.index(p) for p in mapped_panels]
        Gs = np.asarray(src["axis_projective_gram"], dtype=float)
        Gd = np.asarray(dst["axis_projective_gram"], dtype=float)
        if not close(Gs, Gd[np.ix_(perm, perm)]):
            return False
        if abs(float(src["hinge_point_separation"])
               - float(dst["hinge_point_separation"])) >= TOL:
            return False
    return True

def enumerate_graph_automorphisms(records, pkg):
    panels, daps, panel_daps, dap_endpoints, edge_to_dap = graph_from_records(records)
    autos = []
    for image in itertools.permutations(panels):
        perm = dict(zip(panels, image))
        if any(tuple(sorted((perm[a], perm[b]))) not in edge_to_dap
               for a, b in edge_to_dap):
            continue
        autos.append(perm)
    if len(autos) != 48:
        raise AssertionError(f"expected Aut(Q3) of order 48, got {len(autos)}")
    stabilizer = [a for a in autos if preserves_package(a, panels, edge_to_dap, pkg)]
    return panels, daps, edge_to_dap, autos, stabilizer

def orbits(items, group, action):
    """Compute orbits for an explicitly supplied group action."""
    unseen = set(items)
    out = []
    while unseen:
        seed = min(unseen)
        orbit = {action(g, seed) for g in group}
        unseen -= orbit
        out.append(sorted(orbit))
    return out

def audit():
    body_ids, mo_records = body_local_joint_data(0.5)
    mt_nodes, mt_edges, cube_nodes, cube_edges, mapping, iso_count = graph_data()
    mt_records = mt_records_in_aligned_frames(
        0.25, body_ids, mo_records, mapping, mt_nodes, mt_edges
    )
    mo_pkg, mt_pkg = package(mo_records), package(mt_records)
    panels, daps, edge_to_dap, autos_mo, stab_mo = enumerate_graph_automorphisms(mo_records, mo_pkg)
    panels_mt, daps_mt, edge_to_dap_mt, autos_mt, stab_mt = enumerate_graph_automorphisms(mt_records, mt_pkg)
    if panels != panels_mt or daps != daps_mt or edge_to_dap != edge_to_dap_mt:
        raise AssertionError("M_O and relabelled M_T incidence graphs differ")
    group_intersection = [
        a for a in stab_mo
        if any(all(a[p] == b[p] for p in panels) for b in stab_mt)
    ]
    panel_orbits = orbits(panels, group_intersection, lambda a, p: a[p])
    def induced_edge(a, d):
        endpoints = next(e for e, label in edge_to_dap.items() if label == d)
        image = tuple(sorted((a[endpoints[0]], a[endpoints[1]])))
        return edge_to_dap[image]
    dap_orbits = orbits(daps, group_intersection, induced_edge)
    package_equal = all(
        close(mo_pkg[k][label][field], mt_pkg[k][label][field])
        for k in ("panels", "daps")
        for label in mo_pkg[k]
        for field in mo_pkg[k][label]
        if field not in ("dap_labels", "panel_labels")
    )
    return {
        "status": "PASS",
        "underlying_graph": "Q3",
        "exact_graph_automorphism_order": len(autos_mo),
        "M_O_labelled_package_stabilizer_order": len(stab_mo),
        "M_T_labelled_package_stabilizer_order": len(stab_mt),
        "common_labelled_stabilizer_order": len(group_intersection),
        "panel_orbits_under_common_stabilizer": panel_orbits,
        "DAP_orbits_under_common_stabilizer": dap_orbits,
        "M_O_and_relabelled_M_T_bodywise_invariants_equal_within_tolerance": package_equal,
        "T324_graph_isomorphisms": iso_count,
        "M_T_sample_parameter": 0.25,
        "numeric_tolerance": TOL,
        "interpretation": (
            "The stabilizer is the subgroup of Aut(Q3) preserving the complete "
            "body-wise scalar package: each panel's projective axis Gram and hinge "
            "distance matrix, and each DAP's paired-axis Gram and hinge separation. "
            "It is invariant under independent proper rigid changes of each body's "
            "local frame. Equality of the two packages after T324 relabelling means "
            "this scalar stabilizer does not distinguish the sampled M_O and M_T "
            "representatives. This does not prove a global finite-motion path."
        ),
        "epistemic_status": (
            "EXACT_ENUMERATION_OF_AUT_Q3; NUMERIC_STABILIZER_OF_BODYWISE_INVARIANT_PACKAGE; "
            "GLOBAL_COMPONENT_CONNECTIVITY_OPEN"
        ),
    }

if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2))
    if result["status"] != "PASS":
        raise SystemExit("T330 labelled incidence stabilizer audit failed")
