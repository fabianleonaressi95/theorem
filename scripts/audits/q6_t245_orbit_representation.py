#!/usr/bin/env python3
"""Exact D8 x C2 representation decomposition of Q6 anisotropic orbit hulls."""
import argparse, hashlib, itertools, json, zipfile
from pathlib import Path
import numpy as np
import sympy as sp

MATRIX_NPZ = "A13_RGS_PSU_QLG_KAGGLE/RGS_PSU_all_matrices.npz"
FIBRE_NPZ = ("A13_RGS_PSU_QLG_KAGGLE/"
             "RGS_PSU_fiber_connection_audit/psu_fibre_connection_matrices.npz")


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
    assert np.all(np.sum(np.abs(T), axis=0) == 1)
    assert np.all(np.sum(np.abs(T), axis=1) == 1)
    return T


def vertex_lift(S, p):
    D = np.zeros((192, 192), dtype=int)
    for i in range(64):
        for a in range(3):
            for b in range(3):
                D[3 * p[i] + a, 3 * i + b] = S[a, b]
    return D


def group_coordinates(G):
    r = np.array([[-1, 0, 0], [0, 0, 1], [0, -1, 0]], dtype=int)
    s = np.diag([-1, -1, 1])
    z = -np.eye(3, dtype=int)
    powers = [np.linalg.matrix_power(r, a) for a in range(4)]
    coords = {}
    for i, (S, _) in enumerate(G):
        matches = []
        for a, b, c in itertools.product(range(4), range(2), range(2)):
            candidate = powers[a] @ (s if b else np.eye(3, dtype=int))
            candidate = candidate @ (z if c else np.eye(3, dtype=int))
            if np.array_equal(S, candidate):
                matches.append((a, b, c))
        if len(matches) != 1:
            raise ValueError(f"group element {i} has {len(matches)} coordinates")
        coords[i] = matches[0]
    if len(set(coords.values())) != 16:
        raise ValueError("group coordinates are not bijective")
    return coords


def irreducible_characters(G):
    coords = group_coordinates(G)
    chars = {}
    for er, es, ez in itertools.product((-1, 1), repeat=3):
        name = f"1d_r{er:+d}_s{es:+d}_z{ez:+d}"
        chars[name] = [
            (er ** a) * (es ** b) * (ez ** c)
            for a, b, c in (coords[i] for i in range(16))
        ]
    R = sp.Matrix([[0, -1], [1, 0]])
    S = sp.diag(1, -1)
    for ez in (-1, 1):
        name = f"2d_z{ez:+d}"
        values = []
        for i in range(16):
            a, b, c = coords[i]
            M = (R ** a) * (S ** b) * (ez ** c * sp.eye(2))
            values.append(int(sp.trace(M)))
        chars[name] = values
    return chars, coords


def exact_orbit_hull(F, actions):
    blocks = [sp.Matrix(T.tolist()) * F for T in actions]
    orbit_matrix = blocks[0]
    for block in blocks[1:]:
        orbit_matrix = orbit_matrix.row_join(block)
    independent_columns = orbit_matrix.T.rref()[1]
    H = orbit_matrix[:, list(independent_columns)]
    if H.cols == 0:
        raise ValueError("orbit hull has dimension zero")
    pivot_rows = H.T.rref()[1]
    square = H[list(pivot_rows), :]
    square_inv = square.inv()
    coordinates = []
    for T in actions:
        TH = sp.Matrix(T.tolist()) * H
        C = square_inv * TH[list(pivot_rows), :]
        if TH != H * C:
            raise AssertionError("orbit hull is not invariant")
        coordinates.append(C)
    return H, coordinates, [int(i) for i in pivot_rows]


def decompose_character(coordinates, irreps):
    chi = [int(C.trace()) for C in coordinates]
    multiplicities = {}
    for name, psi in irreps.items():
        m = sp.Rational(sum(chi[i] * psi[i] for i in range(16)), 16)
        if m.q != 1 or m < 0:
            raise AssertionError(f"invalid multiplicity {m} for {name}")
        if m:
            multiplicities[name] = int(m)
    dims = {name: (2 if name.startswith("2d_") else 1) for name in irreps}
    reconstructed = sum(multiplicities.get(n, 0) * dims[n] for n in irreps)
    if reconstructed != coordinates[0].rows:
        raise AssertionError("character decomposition dimension mismatch")
    return {"character_values_in_group_order": chi,
            "irreducible_multiplicities": multiplicities,
            "dimension_check": reconstructed}


def run(rgs_bundle, a13_bundle):
    with zipfile.ZipFile(rgs_bundle) as zf:
        JA = np.load(zf.open("J_A.npy"), allow_pickle=False)
        JB = np.load(zf.open("J_B.npy"), allow_pickle=False)
    with zipfile.ZipFile(a13_bundle) as zf:
        m = np.load(zf.open(MATRIX_NPZ), allow_pickle=False)
        f = np.load(zf.open(FIBRE_NPZ), allow_pickle=False)
        X, Q, adjacency = m["X_Oh_reconstructed"], m["Q_tangent"], m["Q6_adjacency"]
        edges = f["edges"].astype(int)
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
    irreps, coords = irreducible_characters(G)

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
    spaces = {
        "A_source_nodal": (sp.Matrix(Z[:, :3].tolist()), Ds),
        "B_source_nodal": (sp.Matrix(Z[:, 3:].tolist()), Ds),
        "AB_source_nodal": (sp.Matrix(Z.tolist()), Ds),
        "A_Q6_edge": (sp.Matrix(Y[:, :3].tolist()), Ts),
        "B_Q6_edge": (sp.Matrix(Y[:, 3:].tolist()), Ts),
        "AB_Q6_edge": (sp.Matrix(Y.tolist()), Ts),
    }
    output = {}
    for name, (F, actions) in spaces.items():
        H, matrices, pivots = exact_orbit_hull(F, actions)
        output[name] = {
            "seed_frame_dimension": F.cols,
            "orbit_hull_dimension": H.cols,
            "orbit_subspaces_count": 16,
            "orbit_hull_pivot_rows_zero_based": pivots,
            "representation": decompose_character(matrices, irreps),
        }
    names = list(irreps)
    inner_products = {}
    for i, ni in enumerate(names):
        for nj in names[i:]:
            value = sp.Rational(sum(irreps[ni][k] * irreps[nj][k]
                                    for k in range(16)), 16)
            inner_products[f"{ni}|{nj}"] = int(value)
            if value != (1 if ni == nj else 0):
                raise AssertionError("irreducible characters not orthonormal")
    return {
        "title": "T245 exact D8 x C2 decomposition of Q6 anisotropic orbit hulls",
        "status": "EXACT_CERTIFICATE_FOR_STORED_IEEE754_ARCHIVE_ARRAYS",
        "scope": "Exact over dyadic rationals represented by the two hash-identified archive bundles. This decomposes invariant orbit hulls, not the non-invariant seed triplet spaces.",
        "archive_sha256": {
            "188D_FINAL_BUNDLE.zip": sha256(rgs_bundle),
            "A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip": sha256(a13_bundle),
        },
        "group": {
            "abstract_group": "D8 x C2", "order": 16,
            "irreducible_character_count": len(irreps),
            "irreducible_character_orthogonality_exact": True,
            "irreducible_character_inner_products": inner_products,
            "element_coordinates_r_a_s_b_z_c": {
                str(i): list(coords[i]) for i in range(16)},
        },
        "interpretation": {
            "seed_triplet_stabilizers": "trivial for A, B and AB, by prior exact certificate",
            "seed_spaces_are_G_modules": False,
            "three_plus_three_or_five_plus_one_on_seed_six_space":
                "not defined: the six-dimensional seed space is not G-invariant",
            "correct_object_for_G_representation_theory":
                "the linear span of the complete G-orbit of each seed space",
        },
        "orbit_hull_decompositions": output,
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
