#!/usr/bin/env python3
"""T245: exact Fibonacci-composition / Q6-hexagram / archived-triplet audit.

The combinatorial layer is self-contained. The archive layer interprets stored
float64 arrays as exact dyadic rationals and tests whether the induced Q6
O_h^16 action transports the actual A triplet to B (and conversely), both in
the nodal and corrected edge-cochain representations.

No identification between the abstract six-bit tensor code and the physical
188D triplets is assumed: the transporter test is the required bridge.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import zipfile
from pathlib import Path

import numpy as np
import sympy as sp

try:
    from scripts.audits import rgs_q6_oh16_stabilizer_classification as base
except ModuleNotFoundError:
    from audits import rgs_q6_oh16_stabilizer_classification as base

EXPECTED_RGS_SHA256 = "a2660035925a63e04e63ba2ccf15496fb2ef76be75dd3ad9c814977324b76aa2"
EXPECTED_A13_SHA256 = "7ca0cdfeadbe1d693d4f776a5e22d957630b206b842f4b822f3afb578c488922"


def compositions_12(n: int) -> list[tuple[int, ...]]:
    if n < 1:
        return []
    out = []
    def visit(remaining, prefix):
        if remaining == 0:
            out.append(tuple(prefix))
            return
        if remaining >= 1:
            visit(remaining - 1, prefix + [1])
        if remaining >= 2:
            visit(remaining - 2, prefix + [2])
    visit(n, [])
    return out


def boundary_word(parts: tuple[int, ...]) -> str:
    """1 marks a cut; 0 marks continuation inside a part of size two."""
    n = sum(parts)
    cuts = set()
    pos = 0
    for part in parts[:-1]:
        pos += part
        cuts.add(pos)
    return "".join("1" if gap in cuts else "0" for gap in range(1, n))


def admissible_hexagrams() -> list[str]:
    return [
        "".join(map(str, w))
        for w in itertools.product((0, 1), repeat=6)
        if "00" not in "".join(map(str, w))
    ]


def reverse_word(w: str) -> str:
    return w[::-1]


def discrete_tensors(w: str):
    a = 2 * np.array([int(x) for x in w[:3]], dtype=int) - 1
    b = 2 * np.array([int(x) for x in w[3:]], dtype=int) - 1
    return (
        np.outer(a, a) - np.eye(3, dtype=int),
        np.outer(b, b) - np.eye(3, dtype=int),
        np.outer(a, b),
    )


def tensor_key(w: str):
    return tuple(x.tobytes() for x in discrete_tensors(w))


def combinatorial_certificate():
    counts = {str(n): len(compositions_12(n)) for n in range(1, 14)}
    words = admissible_hexagrams()
    assert len(words) == 21
    # The boundary encoding is a bijection from ordered compositions of 7.
    encoded = {boundary_word(p) for p in compositions_12(7)}
    assert encoded == set(words) and len(encoded) == 21

    fixed = [w for w in words if reverse_word(w) == w]
    seen, orbits = set(), []
    for w in words:
        if w in seen:
            continue
        v = reverse_word(w)
        seen.update((w, v))
        orbits.append([w, v])

    P = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]], dtype=int)
    for w in words:
        DA, DB, C = discrete_tensors(w)
        DA2, DB2, C2 = discrete_tensors(reverse_word(w))
        assert np.array_equal(DA2, P @ DB @ P.T)
        assert np.array_equal(DB2, P @ DA @ P.T)
        assert np.array_equal(C2, P @ C.T @ P.T)

    signatures = {tensor_key(w) for w in words}
    signature_classes = {}
    for w in words:
        signature_classes.setdefault(tensor_key(w), []).append(w)
    collisions = [v for v in signature_classes.values() if len(v) > 1]
    fixed_signatures = [
        w for w in words if tensor_key(w) == tensor_key(reverse_word(w))
    ]
    assert counts == {
        "1": 1, "2": 2, "3": 3, "4": 5, "5": 8, "6": 13,
        "7": 21, "8": 34, "9": 55, "10": 89, "11": 144,
        "12": 233, "13": 377,
    }
    assert len(fixed) == 3 and len(orbits) == 12
    assert len(signatures) == 20
    assert collisions == [["010101", "101010"]]
    assert len(fixed_signatures) == 5

    return {
        "composition_counts_1_to_13": counts,
        "boundary_encoding": "1=cut; 0=continue; no adjacent 00",
        "hexagrams": words,
        "hexagram_count": len(words),
        "reversal_fixed_words": fixed,
        "reversal_orbit_count": len(orbits),
        "reversal_orbits": orbits,
        "discrete_tensor_signature_count": len(signatures),
        "discrete_tensor_collision_classes": collisions,
        "reversal_fixed_tensor_signatures_representatives": fixed_signatures,
        "tensor_equivariance": "PASS: DA(rev)=P DB P^T; DB(rev)=P DA P^T; C(rev)=P C^T P^T",
    }


def exact_transporter_indices(source, target, actions):
    """Indices g with action[g] im(source) = im(target), exactly over Q."""
    S = sp.Matrix([[int(x) for x in row] for row in np.asarray(source, dtype=object).tolist()])
    Tgt = sp.Matrix([[int(x) for x in row] for row in np.asarray(target, dtype=object).tolist()])
    piv = Tgt.T.rref()[1]
    if len(piv) != Tgt.cols:
        raise ValueError("target frame is not full column rank")
    minor = Tgt[list(piv), :]
    minor_inv = minor.inv()
    found = []
    for idx, action in enumerate(actions):
        AS = sp.Matrix(action.tolist()) * S
        R = minor_inv * AS[list(piv), :]
        if AS - Tgt * R == sp.zeros(*AS.shape):
            found.append({"element_index": idx, "coefficient_map": [[str(R[i,j]) for j in range(R.cols)] for i in range(R.rows)]})
    return found



def exact_dyadic_matrix(a):
    """Interpret every stored float64 entry as its exact rational value."""
    a = np.asarray(a, dtype=np.float64)
    return sp.Matrix([
        [sp.Rational(*float(a[i, j]).as_integer_ratio()) for j in range(a.shape[1])]
        for i in range(a.shape[0])
    ])


def exact_anisotropy(H):
    """Exact isotropic/traceless decomposition and invariants over Q."""
    Hs = (H + H.T) / 2
    mu = sp.trace(Hs) / 3
    A = Hs - mu * sp.eye(3)
    I2 = sp.trace(A * A)
    I3 = A.det()
    return {
        "gram_symmetric_exact": [[str(Hs[i, j]) for j in range(3)] for i in range(3)],
        "isotropic_coefficient_exact": str(mu),
        "traceless_tensor_exact": [[str(A[i, j]) for j in range(3)] for i in range(3)],
        "tr_A2_exact": str(I2),
        "det_A_exact": str(I3),
        "characteristic_polynomial_exact": f"lambda^3 - ({I2}/2)*lambda - ({I3})",
        "eigenvalues_numeric": [float(x) for x in np.linalg.eigvalsh(np.array(Hs.evalf(), dtype=float))],
    }

def archive_matrix_application(rgs_bundle: Path, a13_bundle: Path):
    rgs_hash = hashlib.sha256(rgs_bundle.read_bytes()).hexdigest()
    a13_hash = hashlib.sha256(a13_bundle.read_bytes()).hexdigest()
    if rgs_hash != EXPECTED_RGS_SHA256 or a13_hash != EXPECTED_A13_SHA256:
        raise ValueError(
            "archive SHA-256 mismatch: T245 is pinned to the two bundles "
            "used by the existing exact stabilizer certificate"
        )
    with zipfile.ZipFile(rgs_bundle) as z:
        JA = np.load(z.open("J_A.npy"), allow_pickle=False)
        JB = np.load(z.open("J_B.npy"), allow_pickle=False)
        K0 = np.load(z.open("K0.npy"), allow_pickle=False)
    with zipfile.ZipFile(a13_bundle) as z:
        m = np.load(z.open(base.MATRIX_NPZ), allow_pickle=False)
        f = np.load(z.open(base.FIBRE_NPZ), allow_pickle=False)
        X = m["X_Oh_reconstructed"]
        Q = m["Q_tangent"]
        Adj = m["Q6_adjacency"]
        edges = f["edges"].astype(int)

    if JA.shape != (188, 3) or JB.shape != (188, 3) or K0.shape != (188, 188):
        raise ValueError("archive triplet/K0 shapes do not match the established 188D contract")
    if Q.shape != (192, 188) or X.shape != (64, 3) or edges.shape != (192, 3):
        raise ValueError("A13 archive shapes do not match the established Q6 contract")

    full = []
    for S in base.signed_perms():
        p = base.perm_map(X, S)
        if p is not None:
            full.append((S, p))
    G = [(S, p) for S, p in full if np.array_equal(Adj[np.ix_(p, p)], Adj)]
    if (len(full), len(G)) != (48, 16):
        raise AssertionError(f"expected (48,16) induced/adjacency-preserving actions, got {(len(full),len(G))}")

    Ds = [base.vertex_lift(S, p) for S, p in G]
    Ts = [base.edge_lift(p, edges) for S, p in G]

    Qz, _ = base.dyadic_int(Q)
    Jz, _ = base.dyadic_int(np.column_stack((JA, JB)))
    Xz, _ = base.dyadic_int(X)
    Z = Qz @ Jz
    B = np.zeros((192, 192), dtype=object)
    for eidx, (i, j) in enumerate(edges[:, :2]):
        for c in range(3):
            dx = int(Xz[j, c] - Xz[i, c])
            B[eidx, 3*i+c] = dx
            B[eidx, 3*j+c] = dx
    for D, T in zip(Ds, Ts):
        assert np.array_equal(B @ D, T @ B)
    Y = B @ Z

    transporters = {
        "nodal_A_to_B": exact_transporter_indices(Z[:, :3], Z[:, 3:], Ds),
        "nodal_B_to_A": exact_transporter_indices(Z[:, 3:], Z[:, :3], Ds),
        "edge_A_to_B": exact_transporter_indices(Y[:, :3], Y[:, 3:], Ts),
        "edge_B_to_A": exact_transporter_indices(Y[:, 3:], Y[:, :3], Ts),
    }

    JAq = exact_dyadic_matrix(JA)
    JBq = exact_dyadic_matrix(JB)
    K0q = exact_dyadic_matrix(K0)
    HAq = JAq.T * K0q * JAq
    HBq = JBq.T * K0q * JBq
    CABq = JAq.T * K0q * JBq
    JABq = JAq.row_join(JBq)
    joint_rank_exact = int(JABq.rank())
    cross_euclidean_exact = JAq.T * JBq

    def matrix_strings(M):
        return [[str(M[i, j]) for j in range(M.cols)] for i in range(M.rows)]

    return {
        "status": "ARCHIVE_BACKED_EXACT_DYADIC_TRANSPORTER_TEST",
        "archive_sha256": {
            "rgs_bundle": rgs_hash,
            "a13_bundle": a13_hash,
        },
        "group_order": len(G),
        "actual_archived_triplets": {
            "A": exact_anisotropy(HAq),
            "B": exact_anisotropy(HBq),
            "cross_energy_block_CAB_exact": matrix_strings(CABq),
            "euclidean_cross_gram_JATJB_exact": matrix_strings(cross_euclidean_exact),
            "joint_rank_exact": joint_rank_exact,
        },
        "exact_transporter_sets": transporters,
        "transporter_counts": {k: len(v) for k, v in transporters.items()},
        "anti_twin_group_realization": (
            "REALIZED_BY_AN_ELEMENT_OF_G" if any(transporters.values())
            else "NOT_REALIZED_BY_THE_TESTED_Q6_PRESERVING_Oh16_ACTION"
        ),
        "scope": (
            "A transporter is tested separately from a stabilizer. The result "
            "concerns the archive-defined nodal and corrected edge subspaces "
            "under the 16-element induced Q6 adjacency-preserving group only."
        ),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--rgs-bundle", type=Path)
    parser.add_argument("--a13-bundle", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = {"title": "T245 Fibonacci--hexagram--anisotropic triplet audit",
              "combinatorics": combinatorial_certificate()}
    if args.rgs_bundle or args.a13_bundle:
        if not (args.rgs_bundle and args.a13_bundle):
            parser.error("both --rgs-bundle and --a13-bundle are required together")
        result["archive_application"] = archive_matrix_application(args.rgs_bundle, args.a13_bundle)
    else:
        result["archive_application"] = {
            "status": "NOT_RUN",
            "reason": "Supply the two hash-identified archive bundles to execute the exact transporter test."
        }
    rendered = json.dumps(result, indent=2, sort_keys=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
