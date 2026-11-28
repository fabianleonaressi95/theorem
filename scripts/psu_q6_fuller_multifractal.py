#!/usr/bin/env python3
"""Reproducible Q6–PSU–Fuller finite-level and transfer-matrix audit.

Dependencies: numpy, scipy.
Run: python scripts/psu_q6_fuller_multifractal.py
"""
from __future__ import annotations

import argparse
import math
import numpy as np
from scipy.linalg import eigvals
from scipy.optimize import brentq

PHI = (1.0 + math.sqrt(5.0)) / 2.0
A = np.array([
    [-1.0 / PHI, 1.0 / PHI, PHI**2],
    [-PHI**2, 1.0 / PHI, -1.0 / PHI],
    [PHI**2, 1.0 / PHI, 1.0 / PHI],
], dtype=float)
T = np.array([1.0, -1.0, -PHI])
GAMMA = math.sqrt(5.0 / (16.0 + 8.0 * PHI))
DELTA = math.sqrt(5.0 / 8.0)
G = np.diag([GAMMA, GAMMA, DELTA])
SCALE_PARENT = 4.0


def bits3(k: int) -> tuple[int, int, int]:
    return ((k >> 2) & 1, (k >> 1) & 1, k & 1)


def base_vectors() -> np.ndarray:
    return np.array([G @ (T + A @ np.array(bits3(b), dtype=float))
                     for b in range(8)])


def full_states(p: np.ndarray) -> np.ndarray:
    out = []
    for b in range(8):
        for s in range(8):
            signs = np.array([(-1.0) ** x for x in bits3(s)])
            out.append(signs * p[b])
    return np.asarray(out)


def build_edges(p: np.ndarray):
    """Return directed edges (v,w,length,family,direction), v=8*b+s."""
    edges = []
    for b in range(8):
        for s in range(8):
            v = 8 * b + s
            for j in range(3):
                bit = 1 << (2 - j)
                bp = b ^ bit
                sp = s ^ bit
                lb = float(np.linalg.norm(G @ A[:, j]))
                lf = float(2.0 * abs(p[b, j]))
                edges.append((v, 8 * bp + s, lb, "base", j))
                edges.append((v, 8 * b + sp, lf, "fibre", j))
    return edges


def transition_probabilities(edges):
    by_source: dict[int, list[tuple]] = {v: [] for v in range(64)}
    for edge in edges:
        by_source[edge[0]].append(edge)
    probabilities = {}
    for v, row in by_source.items():
        conductances = np.array([1.0 / e[2] for e in row])
        weights = conductances / conductances.sum()
        for edge, weight in zip(row, weights):
            probabilities[(edge[0], edge[1])] = float(weight)
    return probabilities


def transfer_matrix(q: float, tau: float, edges, probabilities) -> np.ndarray:
    matrix = np.zeros((64, 64), dtype=float)
    for v, w, length, _family, _direction in edges:
        prob = probabilities[(v, w)]
        ratio = length / SCALE_PARENT
        matrix[v, w] += prob**q * ratio**(-tau)
    return matrix


def spectral_radius(matrix: np.ndarray) -> float:
    return float(np.max(np.abs(eigvals(matrix))))


def tau_of_q(q: float, edges, probabilities) -> float:
    def equation(tau):
        return spectral_radius(transfer_matrix(q, tau, edges, probabilities)) - 1.0
    lo, hi = -20.0, 20.0
    flo, fhi = equation(lo), equation(hi)
    if flo * fhi > 0:
        raise RuntimeError(f"Could not bracket tau({q}); endpoint values {flo}, {fhi}")
    return float(brentq(equation, lo, hi, xtol=1e-12))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--spectrum", action="store_true",
                        help="also compute tau(q) for q=-1,0,0.5,1,1.5,2,3")
    args = parser.parse_args()

    p = base_vectors()
    x = full_states(p)
    edges = build_edges(p)

    # Exact combinatorial counts for Q_6 = Q_3 □ Q_3.
    assert len(x) == 64
    assert len({tuple(np.round(row, 12)) for row in x}) == 64
    assert len(edges) == 64 * 6 // 2 * 2  # 384 directed arcs = 192 undirected edges
    undirected_edges = len(edges) // 2
    assert undirected_edges == 192
    assert math.comb(6, 2) * 2**4 == 240
    assert undirected_edges - 64 + 1 == 129

    # Covariance over all 64 signed states.
    covariance = x.T @ x / 64.0
    np.testing.assert_allclose(covariance, 1.25 * np.eye(3), atol=1e-12)
    np.testing.assert_allclose(covariance / 5.0, 0.25 * np.eye(3), atol=1e-12)

    base_lengths = sorted({round(e[2], 6) for e in edges if e[3] == "base"})
    fibre_lengths = sorted({round(e[2], 6) for e in edges if e[3] == "fibre"})
    assert len(base_lengths) == 3
    assert len(fibre_lengths) == 10
    assert len(set(base_lengths + fibre_lengths)) == 13

    probs = transition_probabilities(edges)
    row_sums = np.zeros(64)
    for (v, _w), probability in probs.items():
        row_sums[v] += probability
    np.testing.assert_allclose(row_sums, np.ones(64), atol=1e-14)

    print("phi =", f"{PHI:.15f}")
    print("p_b vectors:")
    for b, vector in enumerate(p):
        print(f"  {b:03b}: " + " ".join(f"{z:.9f}" for z in vector))
    print("base lengths:", base_lengths)
    print("fibre lengths:", fibre_lengths)
    print("covariance:")
    print(covariance)
    print("Q6 counts: V=64, E=192, squares=240, beta_1(graph)=129")
    print("directed transition matrix: 64 x 64; six nonzero entries per row")
    print("rho(M(1,0)) =", f"{spectral_radius(transfer_matrix(1, 0, edges, probs)):.12f}")

    if args.spectrum:
        print("q, tau(q)")
        for q in (-1.0, 0.0, 0.5, 1.0, 1.5, 2.0, 3.0):
            print(f"{q:.1f}, {tau_of_q(q, edges, probs):.12f}")


if __name__ == "__main__":
    main()
