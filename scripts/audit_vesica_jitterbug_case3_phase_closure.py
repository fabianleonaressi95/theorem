"""Phase-closure reduction for the Case-3 equilateral/vesica panel model.

For a fixed spherical normal pair (theta_C, theta_D), each labelled panel is
represented by an equilateral triangle of circumradius 1/sqrt(3).  The 12
physical joints are the edges of the cube graph on the eight labelled panels.

For each panel, the six permutations of its three incident joints reduce to
two cyclic-order parities: cyclic shifts are absorbed into that panel's phase.
The solver exhausts all 2**8 parity assignments.  For fixed phases, the eight
panel centres enter the 12 joint-closure equations linearly and are eliminated
by projecting onto the five-dimensional cycle space of the cube graph.

This is a numerical feasibility search, not an interval certificate or a
nonexistence proof.
"""
from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import least_squares

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_case3_panel_lift import (
    PANEL_LABELS, panel_incidence,
)
from scripts.audit_vesica_jitterbug_stachel_case3_graph import configuration
from scripts.case3_vesica_equilateral import tangent_frame

RADIUS = 1.0 / np.sqrt(3.0)
PANEL_NAMES = tuple(PANEL_LABELS.values())
NORMAL_NODE = {
    "K123": "A", "K145": "A", "K236": "B", "K456": "B",
    "K124": "C", "K246": "D", "K135": "E", "K356": "F",
}
NODE_INDEX = {name: i for i, name in enumerate(("A", "B", "C", "D", "E", "F"))}


def prepare_phase_system(theta_c: float, theta_d: float):
    """Build the cube-graph incidence and fixed tangent frames."""
    data_edges, incident = panel_incidence()
    edges = list(data_edges)
    panel_index = {panel: i for i, panel in enumerate(PANEL_LABELS)}
    edge_index = {edge: i for i, edge in enumerate(edges)}
    incidence = np.zeros((len(edges), len(PANEL_LABELS)), dtype=float)
    for row, (left, right) in enumerate(edges):
        incidence[row, panel_index[left]] = 1.0
        incidence[row, panel_index[right]] = -1.0

    # B has rank 7 for the connected cube graph; its left nullspace is
    # precisely the five independent graph-cycle closure conditions.
    u_svd, singular, _vt = np.linalg.svd(incidence, full_matrices=True)
    rank = int(np.sum(singular > 1e-12))
    if incidence.shape != (12, 8) or rank != 7:
        raise ValueError(f"unexpected cube incidence rank: {incidence.shape}, {rank}")
    cycle_projector = u_svd[:, rank:].T

    normals_by_node = configuration(float(theta_c), float(theta_d))
    normals_by_panel = {
        name: normals_by_node[NODE_INDEX[NORMAL_NODE[name]]]
        for name in PANEL_NAMES
    }
    frames = {}
    for name in PANEL_NAMES:
        u, v, n = tangent_frame(normals_by_panel[name])
        frames[name] = np.column_stack((u, v))

    # The canonical incidence order is fixed by panel_incidence().  A sign
    # selects one of the two cyclic-order parities; phase absorbs cyclic shifts.
    slots = {}
    for panel, name in zip(PANEL_LABELS, PANEL_NAMES):
        ordered = sorted(incident[panel])
        slots[name] = {edge: k for k, edge in enumerate(ordered)}

    edge_panels = [(PANEL_LABELS[left], PANEL_LABELS[right]) for left, right in edges]
    return {
        "edges": edges,
        "edge_panels": edge_panels,
        "incidence": incidence,
        "cycle_projector": cycle_projector,
        "frames": frames,
        "slots": slots,
        "rank": rank,
    }


def phase_edge_offsets(system, phases, parities):
    """Return one local offset vector per endpoint of each physical joint."""
    left_offsets = np.zeros((12, 3), dtype=float)
    right_offsets = np.zeros((12, 3), dtype=float)
    for row, (left, right) in enumerate(system["edge_panels"]):
        for panel, target in ((left, left_offsets), (right, right_offsets)):
            slot = system["slots"][panel][system["edges"][row]]
            angle = phases[PANEL_NAMES.index(panel)] + (
                1.0 if parities[PANEL_NAMES.index(panel)] > 0 else -1.0
            ) * (2.0 * np.pi * slot / 3.0)
            direction = np.array([np.cos(angle), np.sin(angle)])
            target[row] = RADIUS * (system["frames"][panel] @ direction)
    return left_offsets, right_offsets


def phase_closure_residual(system, phases, parities):
    """The 15 independent scalar cycle-closure residuals for fixed phases."""
    left, right = phase_edge_offsets(system, np.asarray(phases), parities)
    rhs = right - left
    return (system["cycle_projector"] @ rhs).ravel()


def reconstruct_centres(system, phases, parities):
    """Least-squares panel centres, zero-mean gauge, and closure diagnostics."""
    left, right = phase_edge_offsets(system, np.asarray(phases), parities)
    rhs = right - left
    centres = np.linalg.lstsq(system["incidence"], rhs, rcond=None)[0]
    centres -= centres.mean(axis=0)
    closure = system["incidence"] @ centres - rhs
    # Average the two endpoint reconstructions as the physical joint estimate.
    joints = np.zeros((12, 3), dtype=float)
    for row, (panel_left, panel_right) in enumerate(system["edge_panels"]):
        il = PANEL_NAMES.index(panel_left)
        ir = PANEL_NAMES.index(panel_right)
        joints[row] = 0.5 * (
            centres[il] + left[row] + centres[ir] + right[row]
        )
    pair_distances = np.linalg.norm(
        joints[:, None, :] - joints[None, :, :], axis=2
    )
    pair_distances += np.eye(12) * 1e6
    return {
        "centres": centres,
        "joints": joints,
    edge_labels = [f"{left}--{right}" for left, right in system["edge_panels"]]
    coincident_pairs = [
        {"joint_a": edge_labels[i], "joint_b": edge_labels[j],
         "distance": float(pair_distances[i, j])}
        for i in range(12) for j in range(i + 1, 12)
        if pair_distances[i, j] <= 1e-6
    ]
    return {
        "centres": centres,
        "joints": joints,
        "joint_labels": edge_labels,
        "coincident_pairs": coincident_pairs,
        "max_vector_closure_residual": float(np.max(np.linalg.norm(closure, axis=1))),
        "minimum_joint_separation": float(np.min(pair_distances)),
        "closure_matrix": closure,
    }


def search_phase_compatibility(
    theta_c: float,
    theta_d: float,
    starts_per_parity: int = 2,
    max_nfev: int = 1200,
    seed: int = 20261204,
):
    """Exhaust 256 parity assignments and numerically minimize cycle residuals."""
    system = prepare_phase_system(theta_c, theta_d)
    records = []
    best = None
    accepted = []
    for parity_bits in itertools.product((-1, 1), repeat=8):
        parities = np.asarray(parity_bits, dtype=int)
        parity_best = None
        for start in range(int(starts_per_parity)):
            rng_seed = int(seed) + sum((i + 1) * (1 if bit > 0 else 0) * (2**i)
                                       for i, bit in enumerate(parity_bits)) * 17 + start
            rng = np.random.default_rng(rng_seed)
            phases0 = rng.uniform(-np.pi, np.pi, size=8)
            result = least_squares(
                lambda x: phase_closure_residual(system, x, parities),
                phases0,
                method="trf",
                max_nfev=int(max_nfev),
                ftol=1e-12, xtol=1e-12, gtol=1e-12,
            )
            residual = phase_closure_residual(system, result.x, parities)
            norm = float(np.linalg.norm(residual))
            candidate = {
                "parities": [int(x) for x in parity_bits],
                "phases": result.x.tolist(),
                "cycle_residual_norm": norm,
                "max_abs_cycle_component": float(np.max(np.abs(residual))),
                "success": bool(result.success),
                "nfev": int(result.nfev),
            }
            if parity_best is None or norm < parity_best["cycle_residual_norm"]:
                parity_best = candidate
            if norm <= 1e-9:
                geometry = reconstruct_centres(system, result.x, parities)
                accepted.append({
                    **candidate,
                    "max_vector_closure_residual": geometry["max_vector_closure_residual"],
                    "minimum_joint_separation": geometry["minimum_joint_separation"],
                    "coincident_pairs": geometry["coincident_pairs"],
                    "joint_labels": geometry["joint_labels"],
                    "centres": geometry["centres"].tolist(),
                    "joints": geometry["joints"].tolist(),
                })
        records.append(parity_best)
        if best is None or parity_best["cycle_residual_norm"] < best["cycle_residual_norm"]:
            best = parity_best

    accepted_nondegenerate = [
        item for item in accepted if item["minimum_joint_separation"] > 1e-6
    ]
    return {
        "status": (
            "NONDEGENERATE_PHASE_CLOSURE_FOUND" if accepted_nondegenerate
            else "DEGENERATE_PHASE_CLOSURE_ONLY" if accepted
            else "NO_PHASE_CLOSURE_FOUND_IN_FINITE_SEARCH"
        ),
        "parameters": {"theta_C": float(theta_c), "theta_D": float(theta_d)},
        "panel_count": 8,
        "physical_joint_count": 12,
        "incidence_rank": system["rank"],
        "cycle_rank": int(system["cycle_projector"].shape[0]),
        "phase_variables": 8,
        "parity_assignments_exhausted": len(records),
        "starts_per_parity": int(starts_per_parity),
        "total_local_starts": len(records) * int(starts_per_parity),
        "best_attempt": best,
        "accepted_closures": accepted,
        "accepted_nondegenerate_closure_count": len(accepted_nondegenerate),
        "epistemic_status": (
            "FINITE_NUMERICAL_SEARCH_ONLY; NOT AN INTERVAL CERTIFICATE; "
            "NO_NONEXISTENCE_CLAIM"
        ),
        "interpretation": (
            "All 2^8 cyclic-order parity assignments were tested. For fixed phases, "
            "the eight panel centres were eliminated exactly by projection onto "
            "the five-dimensional cycle space. A zero residual is a static labelled "
            "equilateral-panel closure; strict separation of all 12 joints is checked "
            "independently. This is not a full mechanical DAP pose/Jacobian proof."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--theta-c", type=float, required=True)
    parser.add_argument("--theta-d", type=float, required=True)
    parser.add_argument("--starts-per-parity", type=int, default=2)
    parser.add_argument("--max-nfev", type=int, default=1200)
    parser.add_argument("--seed", type=int, default=20261204)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = search_phase_compatibility(
        args.theta_c, args.theta_d, args.starts_per_parity,
        args.max_nfev, args.seed,
    )
    rendered = json.dumps(report, indent=2)
    print(rendered)
    if args.output:
        args.output.write_text(rendered + "\\n", encoding="utf-8")
        args.output.write_text(rendered + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
