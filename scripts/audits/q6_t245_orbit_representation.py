#!/usr/bin/env python3
"""Modular-minor certificates for Q6 anisotropic group-orbit hulls.

A full column-rank minor modulo a prime is an exact certificate of full
column rank over Q. A modular rank below the column count is only a lower
bound; the rational rank is left OPEN unless an independent upper-bound
certificate is supplied.
"""
import argparse
import hashlib
import itertools
import json
import zipfile
from pathlib import Path

import numpy as np
import sympy as sp

MATRIX_NPZ = "A13_RGS_PSU_QLG_KAGGLE/RGS_PSU_all_matrices.npz"
FIBRE_NPZ = ("A13_RGS_PSU_QLG_KAGGLE/"
             "RGS_PSU_fiber_connection_audit/psu_fibre_connection_matrices.npz")
PRIMES = (1000003, 1000033, 1000037, 1000039,
          1000081, 1000099, 1000117, 1000121)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def dyadic_int(a):
    a = np.asarray(a, dtype=np.float64)
    ratios = [float(x).as_integer_ratio() for x in a.flat]
    k = max(d.bit_length() - 1 for _, d in ratios)
    out = np.empty(a.shape, dtype=object)
    for ix, (n, d) in zip(np.ndindex(a.shape), ratios):
        out[ix] = n * (1 << (k - (d.bit_length() - 1)))
    return out, k


def signed_perms():
    for p in itertools.permutations(range(3)):
        P = np.eye(3, dtype=int)[:, p]
        for signs in itertools.product((-1, 1), repeat=3):
            yield P @ np.diag(signs)


def perm_map(X, S):
    lookup = {tuple(x.tolist()): i for i, x in enumerate(X)}
    p = []
    for x in X:
        j = lookup.get(tuple((S @ x).tolist()))
        if j is None:
            return None
        p.append(j)
    return np.array(p, dtype=int) if len(set(p)) == 64 else None


def compose(p, q):
    return q[p]


def edge_lift(p, edges):
    pairs = [tuple(map(int, e[:2])) for e in edges]
    lookup = {tuple(sorted(e)): (i, e) for i, e in enumerate(pairs)}
    T = np.zeros((192, 192), dtype=int)
    for a, (i, j) in enumerate(pairs):
        pi, pj = int(p[i]), int(p[j])
        b, oriented = lookup[tuple(sorted((pi, pj)))]
        T[b, a] = 1 if (pi, pj) == oriented else -1
    if not (np.all(np.sum(np.abs(T), axis=0) == 1)
            and np.all(np.sum(np.abs(T), axis=1) == 1)):
        raise AssertionError("edge lift is not a signed permutation")
    return T


def vertex_lift(S, p):
    D = np.zeros((192, 192), dtype=int)
    for i in range(64):
        for a in range(3):
            for b in range(3):
                D[3 * p[i] + a, 3 * i + b] = S[a, b]
    return D


def rank_mod_p_witness(A, p):
    """Gaussian elimination over F_p; return rank and a nonzero pivot minor."""
    M = [[int(x) % p for x in row] for row in A]
    m, n = len(M), len(M[0]) if M else 0
    row_ids = list(range(m))
    pivot_rows, pivot_cols = [], []
    rank = 0
    for col in range(n):
        pivot = next((r for r in range(rank, m) if M[r][col]), None)
        if pivot is None:
            continue
        M[rank], M[pivot] = M[pivot], M[rank]
        row_ids[rank], row_ids[pivot] = row_ids[pivot], row_ids[rank]
        inv = pow(M[rank][col], -1, p)
        prow = M[rank]
        for j in range(col, n):
            prow[j] = prow[j] * inv % p
        for r in range(rank + 1, m):
            factor = M[r][col]
            if factor:
                row = M[r]
                for j in range(col, n):
                    row[j] = (row[j] - factor * prow[j]) % p
        pivot_rows.append(row_ids[rank])
        pivot_cols.append(col)
        rank += 1
        if rank == m:
            break
    return rank, pivot_rows, pivot_cols


def det_mod(A, p):
    M = [[int(x) % p for x in row] for row in A]
    n = len(M)
    det = 1
    for col in range(n):
        pivot = next((r for r in range(col, n) if M[r][col]), None)
        if pivot is None:
            return 0
        if pivot != col:
            M[col], M[pivot] = M[pivot], M[col]
            det = (-det) % p
        value = M[col][col]
        det = det * value % p
        inv = pow(value, -1, p)
        for row in range(col + 1, n):
            factor = M[row][col] * inv % p
            if factor:
                for j in range(col, n):
                    M[row][j] = (M[row][j] - factor * M[col][j]) % p
    return det


def orbit_matrix(F, actions):
    return np.concatenate([T @ F for T in actions], axis=1)


def certify_orbit_matrix(A):
    columns = A.shape[1]
    prime_results = {}
    witness = None
    lower_bound = 0
    for p in PRIMES:
        rank, rows, cols = rank_mod_p_witness(A, p)
        lower_bound = max(lower_bound, rank)
        item = {"rank_mod_p": rank}
        if rank:
            item["pivot_rows_zero_based"] = rows
            item["pivot_columns_zero_based"] = cols
        if rank == columns:
            minor = [[A[i, j] for j in cols] for i in rows]
            determinant = det_mod(minor, p)
            if determinant == 0:
                raise AssertionError("claimed pivot minor vanished modulo p")
            item["full_column_rank_minor_determinant_mod_p"] = determinant
            witness = {"prime": p, "rows_zero_based": rows,
                       "columns_zero_based": cols,
                       "determinant_mod_p": determinant}
        prime_results[str(p)] = item
    exact = lower_bound == columns
    return {
        "matrix_shape": list(A.shape),
        "rank_lower_bound_over_Q": lower_bound,
        "rank_upper_bound": columns,
        "exact_rank": columns if exact else None,
        "status": "EXACT_CERTIFICATE_FULL_COLUMN_RANK" if exact
                  else "OPEN_RANK_BRACKET",
        "full_rank_minor_witness": witness,
        "modular_rank_checks": prime_results,
    }


def run(rgs_bundle, a13_bundle):
    with zipfile.ZipFile(rgs_bundle) as zf:
        JA = np.load(zf.open("J_A.npy"), allow_pickle=False)
        JB = np.load(zf.open("J_B.npy"), allow_pickle=False)
    with zipfile.ZipFile(a13_bundle) as zf:
        matrices = np.load(zf.open(MATRIX_NPZ), allow_pickle=False)
        fibre = np.load(zf.open(FIBRE_NPZ), allow_pickle=False)
        X = matrices["X_Oh_reconstructed"]
        Q = matrices["Q_tangent"]
        adjacency = matrices["Q6_adjacency"]
        edges = fibre["edges"].astype(int)

    if JA.shape != JB.shape or JA.shape != (188, 3):
        raise ValueError("expected J_A,J_B with shape (188,3)")
    if Q.shape != (192, 188) or X.shape != (64, 3):
        raise ValueError("unexpected Q_tangent or X shape")
    if adjacency.shape != (64, 64) or edges.shape != (192, 3):
        raise ValueError("unexpected adjacency/edge shape")

    ambient = []
    for S in signed_perms():
        p = perm_map(X, S)
        if p is not None:
            ambient.append((S, p))
    G = [(S, p) for S, p in ambient
         if np.array_equal(adjacency[np.ix_(p, p)], adjacency)]
    if (len(ambient), len(G)) != (48, 16):
        raise ValueError(f"expected group orders (48,16), got ({len(ambient)},{len(G)})")

    Ds = [vertex_lift(S, p) for S, p in G]
    Ts = [edge_lift(p, edges) for S, p in G]
    pidx = {tuple(p.tolist()): i for i, (_, p) in enumerate(G)}
    for i, (_, p) in enumerate(G):
        for j, (_, q) in enumerate(G):
            k = pidx[tuple(compose(p, q).tolist())]
            if not np.array_equal(Ds[k], Ds[j] @ Ds[i]):
                raise AssertionError("vertex action multiplication law failed")
            if not np.array_equal(Ts[k], Ts[j] @ Ts[i]):
                raise AssertionError("edge action multiplication law failed")

    Qz, _ = dyadic_int(Q)
    Jz, _ = dyadic_int(np.column_stack((JA, JB)))
    Xz, _ = dyadic_int(X)
    Z = Qz @ Jz
    B1 = np.zeros((192, 192), dtype=object)
    for eidx, (i, j) in enumerate(edges[:, :2]):
        for c in range(3):
            dx = int(Xz[j, c] - Xz[i, c])
            B1[eidx, 3 * i + c] = dx
            B1[eidx, 3 * j + c] = dx
    for D, T in zip(Ds, Ts):
        if not np.array_equal(B1 @ D, T @ B1):
            raise AssertionError("exact B1 equivariance failed")
    Y = B1 @ Z

    frames = {
        "A_source_nodal": (Z[:, :3], Ds),
        "B_source_nodal": (Z[:, 3:], Ds),
        "AB_source_nodal": (Z, Ds),
        "A_Q6_edge": (Y[:, :3], Ts),
        "B_Q6_edge": (Y[:, 3:], Ts),
        "AB_Q6_edge": (Y, Ts),
    }
    output = {}
    for name, (F, actions) in frames.items():
        certificate = certify_orbit_matrix(orbit_matrix(F, actions))
        seed_dim = F.shape[1]
        certificate["seed_frame_dimension"] = seed_dim
        certificate["orbit_subspaces_count"] = 16
        if certificate["exact_rank"] == 16 * seed_dim:
            certificate["representation"] = {
                "type": "direct_sum_of_regular_representations",
                "regular_representation_multiplicity": seed_dim,
                "irreducible_multiplicities": {
                    "each_of_8_one_dimensional_irreps": seed_dim,
                    "each_of_2_two_dimensional_irreps": 2 * seed_dim,
                },
                "dimension_check": 16 * seed_dim,
            }
        else:
            certificate["representation"] = None
            certificate["interpretation"] = (
                "The exact orbit-hull dimension is unresolved; no irreducible "
                "multiplicities are asserted."
            )
        output[name] = certificate

    return {
        "title": "T245 Q6 anisotropic orbit-hull rank and representation certificate",
        "status": "MIXED_EXACT_AND_OPEN",
        "scope": (
            "A full-column-rank minor modulo a prime proves the corresponding "
            "rational rank exactly. Modular rank below the column count is only "
            "a lower bound and is not promoted to an exact rank."
        ),
        "archive_sha256": {
            "188D_FINAL_BUNDLE.zip": sha256(rgs_bundle),
            "A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip": sha256(a13_bundle),
        },
        "group": {"abstract_group": "D8 x C2", "order": 16,
                  "ambient_signed_permutation_group_order": len(ambient)},
        "interpretation": {
            "seed_triplet_stabilizers": "trivial for A, B and AB by prior exact certificate",
            "seed_spaces_are_G_modules": False,
            "3_plus_3_or_5_plus_1_on_seed_six_space":
                "not defined: the six-dimensional seed space is not G-invariant",
            "regular_module_rule": (
                "If the 16 orbit subspaces are in direct sum, the orbit hull "
                "is d copies of the regular representation, where d is the "
                "seed dimension."
            ),
        },
        "orbit_hulls": output,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--rgs-bundle", type=Path, required=True)
    parser.add_argument("--a13-bundle", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = run(args.rgs_bundle, args.a13_bundle)
    rendered = json.dumps(result, indent=2, sort_keys=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
