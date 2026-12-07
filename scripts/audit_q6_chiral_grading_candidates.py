#!/usr/bin/env python3
"""Audit discrete Z2 grading candidates on the Q6 oriented edge cochain space.

The edge Hodge operator is denoted H1 here to avoid collision with the
signed antipodal pullback A1=-P used in T173.  Aut(Q6) acts by exact
signed-permutation matrices induced from vertex automorphisms and the
canonical orientation of edges.

The audit checks:
  * exact Coxeter/flip/wreath relations for the signed edge representation;
  * numerical H1-equivariance and M1-isometry;
  * scalar +/-I action on each full H1 eigenspace;
  * the central antipode (product of all six bit flips), especially its
    action on the six-dimensional 12/7 eigenspace.

This is a finite-complex symmetry audit, not a continuum chirality proof.
"""
from __future__ import annotations

import json
from itertools import combinations
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_q6_singular_feec_refinement import build_q6_two_skeleton_refinement
from scripts.audit_q6_feec_energy_excess_spectra import _hodge_operator
from scripts.q6_edge_antipode import antipode_edge_perm


def _map_vertex(vertex, kind, arg):
    out = list(vertex)
    if kind == "flip":
        out[arg] ^= 1
    else:
        out[arg], out[arg + 1] = out[arg + 1], out[arg]
    return tuple(out)


def signed_edge_generators(complex_):
    """Return exact integer signed-permutation lifts of Aut(Q6)."""
    edges = [tuple(e) for e in complex_.edges]
    edge_index = {edge: i for i, edge in enumerate(edges)}
    specs = [(f"flip{i}", "flip", i) for i in range(6)]
    specs += [(f"swap{i}_{i+1}", "swap", i) for i in range(5)]
    out = []
    n_edges = len(edges)

    for name, kind, arg in specs:
        P = np.zeros((n_edges, n_edges), dtype=np.int64)
        signs = np.ones(n_edges, dtype=np.int64)
        for source, (a, b) in enumerate(edges):
            ta = _map_vertex(a, kind, arg)
            tb = _map_vertex(b, kind, arg)
            canonical = (ta, tb) if ta < tb else (tb, ta)
            target = edge_index[canonical]
            P[target, source] = 1
            signs[source] = 1 if (ta, tb) == canonical else -1
        R = P @ np.diag(signs)
        out.append((name, R))
    return out


def _relations(generators):
    mats = [R for _, R in generators]
    I = np.eye(mats[0].shape[0], dtype=np.int64)
    results = []

    for i, (name, R) in enumerate(generators):
        results.append((f"{name}^2", R @ R, I))

    # Coxeter relations for S6.
    for i in range(5):
        for j in range(i + 2, 5):
            results.append((f"s{i}_s{j}_commute",
                            mats[6+i] @ mats[6+j],
                            mats[6+j] @ mats[6+i]))
    for i in range(4):
        a, b = mats[6+i], mats[6+i+1]
        results.append((f"s{i}_s{i+1}_braid",
                        a @ b @ a, b @ a @ b))

    # The six coordinate flips form (Z2)^6.
    for i in range(6):
        for j in range(6):
            if i != j:
                results.append((f"f{i}_f{j}_commute",
                                mats[i] @ mats[j], mats[j] @ mats[i]))

    # Wreath conjugation: f_i s_j = s_j f_{s_j(i)}.
    wreath = []
    for j in range(5):
        for i in range(6):
            k = i if i not in (j, j + 1) else (i + 1 if i == j else j)
            lhs = mats[i] @ mats[6+j]
            rhs = mats[6+j] @ mats[k]
            wreath.append((i, j, k, lhs, rhs))
            results.append((f"wreath_f{i}_s{j}_f{k}", lhs, rhs))

    failures = [name for name, lhs, rhs in results if not np.array_equal(lhs, rhs)]
    return results, wreath, failures


def _cluster_eigenspaces(eigenvalues, eigenvectors, tol=1e-7):
    clusters = []
    i = 0
    while i < len(eigenvalues):
        j = i
        while j + 1 < len(eigenvalues) and abs(eigenvalues[j+1] - eigenvalues[i]) < tol:
            j += 1
        clusters.append((float(eigenvalues[i]), eigenvectors[:, i:j+1]))
        i = j + 1
    return clusters


def _restriction_report(R, M1, eigenspaces, tol=1e-8):
    reports = []
    for value, E in eigenspaces:
        B = E.T @ M1 @ R @ E
        leakage = float(np.linalg.norm(R @ E - E @ B) /
                        max(1.0, np.linalg.norm(R @ E)))
        dim = E.shape[1]
        plus_error = float(np.linalg.norm(B - np.eye(dim)) / np.sqrt(dim))
        minus_error = float(np.linalg.norm(B + np.eye(dim)) / np.sqrt(dim))
        scalar_sign = 1 if plus_error < tol else (
            -1 if minus_error < tol else None)
        eigs = np.linalg.eigvals(B)
        plus_count = int(np.sum(np.abs(eigs - 1) < 1e-7))
        minus_count = int(np.sum(np.abs(eigs + 1) < 1e-7))
        reports.append({
            "hodge_eigenvalue": value,
            "dimension": dim,
            "leakage_norm": leakage,
            "plus_scalar_error": plus_error,
            "minus_scalar_error": minus_error,
            "scalar_sign": scalar_sign,
            "plus_multiplicity": plus_count,
            "minus_multiplicity": minus_count,
        })
    return reports


def run():
    coarse = build_q6_two_skeleton_refinement(1)
    H1, M1, eigenvalues, eigenvectors = _hodge_operator(coarse)
    eigenspaces = _cluster_eigenspaces(eigenvalues, eigenvectors)
    generators = signed_edge_generators(coarse)
    relations, wreath, failures = _relations(generators)

    I = np.eye(H1.shape[0])
    generator_reports = []
    for name, R in generators:
        comm = float(np.linalg.norm(H1 @ R - R @ H1) /
                     max(1.0, np.linalg.norm(H1)))
        metric = float(np.linalg.norm(R.T @ M1 @ R - M1) /
                       max(1.0, np.linalg.norm(M1)))
        restrictions = _restriction_report(R, M1, eigenspaces)
        split = [
            r for r in restrictions
            if abs(r["hodge_eigenvalue"] - 12.0/7.0) < 1e-7
            and r["plus_multiplicity"] == 3
            and r["minus_multiplicity"] == 3
            and r["leakage_norm"] < 1e-8
        ]
        generator_reports.append({
            "generator": name,
            "hodge_commutator_norm": comm,
            "mass_isometry_norm": metric,
            "scalar_on_every_full_eigenspace": all(
                r["scalar_sign"] in (-1, 1) and r["leakage_norm"] < 1e-8
                for r in restrictions
            ),
            "restrictions": restrictions,
            "three_plus_three_candidates_on_12_over_7": len(split) > 0,
        })

    # The central antipode is the product of all six commuting bit flips.
    flip_mats = [R for _, R in generators[:6]]
    antipode = np.eye(H1.shape[0], dtype=np.int64)
    for R in flip_mats:
        antipode = antipode @ R
    perm, signs = antipode_edge_perm(coarse)
    helper = np.zeros_like(antipode)
    helper[np.arange(len(perm)), perm] = signs.astype(np.int64)
    antipode_matches_helper = bool(np.array_equal(antipode, helper))
    antipode_restrictions = _restriction_report(antipode, M1, eigenspaces)

    low = next(r for r in antipode_restrictions
               if abs(r["hodge_eigenvalue"] - 12.0/7.0) < 1e-7)
    low_three_plus_three = (
        low["plus_multiplicity"] == 3 and low["minus_multiplicity"] == 3
    )

    # A product of three distinct coordinate flips is another involution.
    # On the six-dimensional V_1 gradient sector it acts with three +1
    # and three -1 eigenvalues. Enumerate all 20 oriented 3-subsets; a
    # subset and its complement define the same unoriented splitting.
    triple_flip_candidates = []
    I_int = np.eye(H1.shape[0], dtype=np.int64)
    for subset in combinations(range(6), 3):
        R = I_int.copy()
        for i in subset:
            R = R @ flip_mats[i]
        restrictions = _restriction_report(R, M1, eigenspaces)
        low3 = next(r for r in restrictions
                    if abs(r["hodge_eigenvalue"] - 12.0/7.0) < 1e-7)
        preserves_all = all(r["leakage_norm"] < 1e-8 for r in restrictions)
        split33 = (low3["plus_multiplicity"] == 3
                   and low3["minus_multiplicity"] == 3)
        if split33 and preserves_all:
            complement = tuple(i for i in range(6) if i not in subset)
            triple_flip_candidates.append({
                "flip_subset": list(subset),
                "complementary_subset": list(complement),
                "exact_involution": bool(np.array_equal(R @ R, I_int)),
                "preserves_all_11_hodge_eigenspaces": preserves_all,
                "12_over_7_plus_multiplicity": low3["plus_multiplicity"],
                "12_over_7_minus_multiplicity": low3["minus_multiplicity"],
                "restriction_scalar_on_12_over_7": low3["scalar_sign"] in (-1, 1),
            })
    unoriented_splittings = [
        tuple(item["flip_subset"])
        for item in triple_flip_candidates
        if tuple(item["flip_subset"]) < tuple(item["complementary_subset"])
    ]

    return {
        "status": "NUMERICALLY_VERIFIED_FINITE_Q6_CHIRAL_GRADING_AUDIT",
        "edge_dimension": H1.shape[0],
        "hodge_eigenspace_count": len(eigenspaces),
        "group_relation_count": len(relations),
        "wreath_relation_count": len(wreath),
        "all_group_relations_exact_integer": not failures,
        "group_relation_failures": failures,
        "generator_reports": generator_reports,
        "triple_flip_3plus3_candidates": triple_flip_candidates,
        "triple_flip_candidate_count": len(triple_flip_candidates),
        "unoriented_3plus3_splitting_count": len(unoriented_splittings),
        "unoriented_3plus3_splittings": [list(x) for x in unoriented_splittings],
        "central_antipode": {
            "matches_T173_signed_antipode_helper_exactly": antipode_matches_helper,
            "scalar_on_every_full_hodge_eigenspace": all(
                r["scalar_sign"] in (-1, 1) and r["leakage_norm"] < 1e-8
                for r in antipode_restrictions
            ),
            "restrictions": antipode_restrictions,
            "12_over_7_dimension": low["dimension"],
            "12_over_7_plus_multiplicity": low["plus_multiplicity"],
            "12_over_7_minus_multiplicity": low["minus_multiplicity"],
            "12_over_7_has_3_plus_3_split": low_three_plus_three,
        },
        "interpretation": (
            "The tested finite Aut(Q6) lifts preserve the Hodge eigenspaces. "
            "The central antipode is scalar -I on the full 12/7 eigenspace, "
            "so it is not itself a 3+3 split. Products of three coordinate "
            "flips do give exact 3+3 involutions: 20 oriented choices, or "
            "10 partitions up to complement. Q6 alone selects no preferred "
            "partition, and no transport to Lorentzian C_RL = gamma^5 tensor "
            "tau_3 is established."
        ),
        "numerical_tolerance": 1e-8,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
