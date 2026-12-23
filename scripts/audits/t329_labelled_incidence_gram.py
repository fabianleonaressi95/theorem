#!/usr/bin/env python3
"""T329: labelled incidence-Gram package for Stachel M_O/M_T.

Retains panel triples, DAP axis pairs, and body-local hinge-point geometry.
Compares M_T after the explicit T324 graph relabelling and frame alignment
with the frozen M_O reference package.
"""
from __future__ import annotations
import json, sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.audits.t323_nonlinear_se20_constraint_map import body_local_joint_data
from scripts.audits.t324_mt_frozen_variety_lift import audit_one_r, graph_data
from scripts.audits.t312_stachel_mt_finite_pose import build as mt_build

TOL = 2e-8

def unit(x):
    x = np.asarray(x, dtype=float)
    n = float(np.linalg.norm(x))
    if n < 1e-13:
        raise ValueError("zero direction")
    return x / n

def gram(vectors):
    rows = np.asarray([unit(v) for v in vectors])
    return np.abs(rows @ rows.T)

def package(records):
    panels, daps = {}, {}
    for rec in records:
        panels.setdefault(rec["panel_id"], []).append(rec)
        daps.setdefault(rec["dap_id"], []).append(rec)
    panel_blocks = {}
    for pid, group in panels.items():
        group = sorted(group, key=lambda x: str(x["dap_id"]))
        if len(group) != 3:
            raise AssertionError(f"panel {pid} does not have three incidences")
        points = [np.asarray(x["panel_point"], dtype=float) for x in group]
        distances = [[float(np.linalg.norm(a-b)) for b in points] for a in points]
        panel_blocks[str(pid)] = {
            "dap_labels": [str(x["dap_id"]) for x in group],
            "axis_projective_gram": gram([x["panel_axis"] for x in group]).tolist(),
            "hinge_point_distance_matrix": distances,
        }
    dap_blocks = {}
    for did, group in daps.items():
        group = sorted(group, key=lambda x: str(x["panel_id"]))
        if len(group) != 2:
            raise AssertionError(f"DAP {did} does not have two paired axes")
        dap_blocks[str(did)] = {
            "panel_labels": [str(x["panel_id"]) for x in group],
            "axis_projective_gram": gram([x["dap_axis"] for x in group]).tolist(),
            "hinge_point_separation": float(np.linalg.norm(
                np.asarray(group[0]["dap_point"], dtype=float)
                - np.asarray(group[1]["dap_point"], dtype=float))),
        }
    if len(panel_blocks) != 8 or len(dap_blocks) != 12:
        raise AssertionError("expected 8 panels and 12 DAPs")
    return {"panels": panel_blocks, "daps": dap_blocks}

def mt_records_in_aligned_frames(r, body_ids, mo_records, mapping, mt_nodes, mt_edges):
    panels, joints, _ = mt_build(float(r))
    mo_edge_to_dap = {}
    for did in {x["dap_id"] for x in mo_records}:
        endpoints = frozenset(x["panel_id"][1] for x in mo_records if x["dap_id"] == did)
        if len(endpoints) != 2:
            raise AssertionError("target DAP must join two distinct panels")
        mo_edge_to_dap[endpoints] = did
    source_to_target_dap = {}
    for jidx, joint in enumerate(joints):
        mapped = [("panel", mapping[p[0]]) for p in joint["incidences"]]
        edge = frozenset(p[1] for p in mapped)
        if edge not in mo_edge_to_dap:
            raise AssertionError("T324 graph isomorphism did not map an M_T DAP")
        source_to_target_dap[jidx] = mo_edge_to_dap[edge]
    aligned = audit_one_r(r, body_ids, mo_records, mapping, mt_nodes, mt_edges,
                          include_poses=True)["_aligned_poses"]
    out = []
    for jidx, joint in enumerate(joints):
        did = source_to_target_dap[jidx]
        point = np.asarray(joint["point"], dtype=float)
        for side, (source_panel, _vertex_index) in enumerate(joint["incidences"]):
            pid = ("panel", mapping[source_panel])
            axis = unit(joint["axes"][side])
            po, pR = aligned[pid]
            do, dR = aligned[did]
            out.append({
                "panel_id": pid, "dap_id": did,
                "panel_point": pR.T @ (point-po),
                "dap_point": dR.T @ (point-do),
                "panel_axis": unit(pR.T @ axis),
                "dap_axis": unit(dR.T @ axis),
            })
    if len(out) != 24:
        raise AssertionError(f"expected 24 mapped incidences, got {len(out)}")
    return out

def package_error(a, b):
    errors = []
    for kind in ("panels", "daps"):
        if set(a[kind]) != set(b[kind]):
            raise AssertionError(f"label sets differ in {kind}")
        for label in a[kind]:
            xa, xb = a[kind][label], b[kind][label]
            if xa.keys() != xb.keys():
                raise AssertionError(f"schema differs at {kind}/{label}")
            for key in xa:
                if key in ("dap_labels", "panel_labels"):
                    if xa[key] != xb[key]:
                        raise AssertionError(f"incidence labels differ at {kind}/{label}")
                else:
                    errors.append(float(np.max(np.abs(
                        np.asarray(xa[key], dtype=float)-np.asarray(xb[key], dtype=float)))))
    return max(errors, default=0.0)

def audit():
    body_ids, mo_records = body_local_joint_data(0.5)
    mt_nodes, mt_edges, cube_nodes, cube_edges, mapping, iso_count = graph_data()
    mt_records = mt_records_in_aligned_frames(0.25, body_ids, mo_records,
                                               mapping, mt_nodes, mt_edges)
    mo_package, mt_package = package(mo_records), package(mt_records)
    error = package_error(mo_package, mt_package)
    return {
        "status": "PASS" if error < TOL else "FAIL",
        "model": "T323 frozen body-local data plus T324 M_T-to-M_O relabelling",
        "panel_count": len(mo_package["panels"]),
        "dap_count": len(mo_package["daps"]),
        "incidence_count": len(mo_records),
        "panel_invariants": "labelled 3x3 projective axis Gram and hinge-point distance matrix",
        "dap_invariants": "labelled 2x2 projective axis Gram and paired hinge-point separation",
        "T324_graph_isomorphisms": iso_count,
        "M_T_parameter": 0.25,
        "max_labelled_package_error": error,
        "tolerance": TOL,
        "M_O_package": mo_package,
        "M_T_package_in_aligned_frames": mt_package,
        "interpretation": (
            "The package retains DAP pairing, panel triples and body-local hinge geometry, "
            "which the unlabelled 24-direction Gram matrix forgets. Agreement checks the "
            "T324 relabelling/frame alignment at one sampled M_T pose. Since that alignment "
            "is used in the comparison, this is not an independent proof of global component "
            "connectivity or an M_O-to-M_T finite path."
        ),
        "epistemic_status": "NUMERIC_LABELLED_INCIDENCE_PACKAGE_AND_T324_FRAME_COMPARISON; GLOBAL_COMPONENT_CONNECTIVITY_OPEN",
    }

if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("T329 labelled incidence-Gram audit failed")
