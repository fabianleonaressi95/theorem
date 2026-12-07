#!/usr/bin/env python3
"""Certify that the signed edge-permutation lifts of Aut(Q6)
= Z2^6 ⋊ S6 respect the group relations, for the oriented Q6
cochain complex.

For each of the 11 generators g (6 bit-flips, 5 adjacent coordinate
swaps) we compute a signed permutation R_g = P_g D_g that leaves the
target operator G invariant (D_g diagonal of signs, solved from the
covariance equation).  We then evaluate relation words:

  R_g^2 = I            (involutions: flips and swaps)
  braid: R_s_i R_s_j R_s_i = R_s_j R_s_i R_s_j   (|i-j|=1)
  commute: distant swaps and all flip pairs
  wreath: R_f_i R_s_j = R_s_j R_f_{s_j(i)}        (hyperoctahedral)

Each relator is checked at two distinct levels:
(1) exact representation: the complete signed-permutation matrix of
every relator must equal I;
(2) weaker covariance: its permutation part is I and its residual
diagonal sign lies in the stabilizer of G, D_W G D_W = G.
The weaker condition does NOT establish a representation of Aut(Q6),
and does not automatically imply a projective representation (the
residual diagonal subgroup need not be central). Wreath relations are
also distinguished as exact equalities versus equality up to sign.
"""Certify the signed monomial representation of Aut(Q6) on oriented edges.

The 11 diagonal sign vectors are first selected by solving the numerical
covariance equations D_g (P_g^T G P_g) D_g = G. Since each selected sign
vector is only defined up to a global sign, a finite Z2 gauge solve fixes
the six flip-generator signs so the wreath identities hold exactly.

After freezing the lifts as integer matrices with entries in {-1,0,1},
all Coxeter/involution/commutation relators and all wreath identities are
checked by exact integer matrix products. This proves that the selected
lifts define a genuine representation of Z2^6 ⋊ S6. It does NOT prove
that G is invariant exactly: covariance residuals remain numerical.

Usage: python3 scripts/audit_q6_signed_rep_relations.py [G-source]
Default G-source: recompute G_2 via audit_q6_feec_energy_excess_spectra.
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_singular_feec_refinement import (
    build_q6_two_skeleton_refinement)
from scripts.audit_q6_feec_energy_excess_spectra import (
    _edge_automorphism_generators, energy_excess)


def solve_signs(B, A):
    """Find diagonal sign d with d (B) d = A entrywise-consistent.

    B = P^T A P; want D B D = A, i.e. d_i d_j B_ij = A_ij.
    BFS over the nonzero-pattern graph; returns d or None.
    """
    N = A.shape[0]
    d = np.zeros(N)
    d[0] = 1.0
    seen = np.zeros(N, bool)
    seen[0] = True
    adj = [[] for _ in range(N)]
    for i in range(N):
        for j in range(i + 1, N):
            if abs(A[i, j]) > 1e-9 or abs(B[i, j]) > 1e-9:
                adj[i].append(j)
                adj[j].append(i)
    dq = collections.deque([0])
    while dq:
        i = dq.popleft()
        for j in adj[i]:
            if abs(B[i, j]) > 1e-9:
                val = d[i] * A[i, j] / B[i, j]
                if abs(abs(val) - 1.0) > 1e-6:
                    return None
                if not seen[j]:
                    d[j] = np.sign(val)
                    seen[j] = True
                    dq.append(j)
            elif abs(A[i, j]) > 1e-9:
                return None
    if not seen.all():
        return None
    return d


def signed_perms(G, complex_):
    """Return list of (name, P, D) with D P^T G P D = G."""
    Ps = _edge_automorphism_generators(complex_)
    names = [f"flip{i}" for i in range(6)] + [
        f"swap{i}_{i+1}" for i in range(5)]
    out = []
    for nm, P in zip(names, Ps):
        d = solve_signs(P.T @ G @ P, G)
        if d is None:
            out.append((nm, P, None))
        else:
            out.append((nm, P, np.diag(d)))
            out.append((nm, P.astype(np.int64), None))
        else:
            # Freeze selected signs as integer signed-permutation matrices.
            out.append((nm, P.astype(np.int64), np.diag(np.sign(d)).astype(np.int64)))
    return out


def mat_of(gen_list, word):
    """Product of signed perms along word (indices into gen_list)."""
    R = np.eye(gen_list[0][1].shape[0])
    R = np.eye(gen_list[0][1].shape[0], dtype=np.int64)
    for idx in word:
        _, P, D = gen_list[idx]
        R = R @ (P @ D)
    return R


def perm_part(R, tol=1e-9):
    """Extract permutation part of a signed permutation matrix."""
    N = R.shape[0]
    P = np.zeros_like(R)
    used = set()
    for i in range(N):
        j = int(np.argmax(np.abs(R[i])))
        if j in used or abs(R[i, j]) < 1 - tol:
            return None
        used.add(j)
        P[i, j] = np.sign(R[i, j])
    return P


def sign_part(R):
    """Diagonal sign part: R = P D  =>  D = P^T R."""
    P = perm_part(R)
    if P is None:
        return None, None
    D = P.T @ R
    if not np.allclose(D, np.diag(np.diag(D)), atol=1e-9):
        return P, None
    return P, np.diag(np.diag(D))


def fix_global_flip_sign_gauge(gens, wreath_pairs):
    """Choose one global sign per flip so all wreath identities are exact.

    Multiplying a generator lift by -I preserves its conjugation action
    and its involution relation. The residual signs in the wreath
    identities therefore define a Z2 gauge problem on the six flips.
    Solve that finite constraint system, then freeze the selected lifts.
    """
    adjacency = [[] for _ in range(6)]
    for i, j, k in wreath_pairs:
        R1 = mat_of(gens, [i, 6 + j])
        R2 = mat_of(gens, [6 + j, k])
        if np.array_equal(R1, R2):
            ratio = 1
        elif np.array_equal(R1, -R2):
            ratio = -1
        else:
            raise ArithmeticError(
                f"wreath comparison ({i},{j},{k}) is not equal up to sign"
            )
        adjacency[i].append((k, ratio))
        adjacency[k].append((i, ratio))

    signs = [None] * 6
    for root in range(6):
        if signs[root] is not None:
            continue
        signs[root] = 1
        queue = collections.deque([root])
        while queue:
            i = queue.popleft()
            for k, ratio in adjacency[i]:
                required = signs[i] * ratio
                if signs[k] is None:
                    signs[k] = required
                    queue.append(k)
                elif signs[k] != required:
                    raise ArithmeticError("inconsistent global flip-sign gauge")

    gauged = []
    for i, (name, P, D) in enumerate(gens):
        if i < 6 and D is not None:
            D = D * int(signs[i])
        gauged.append((name, P, D))
    return gauged, signs


def run(n=2):
    coarse = build_q6_two_skeleton_refinement(1)
    fine = build_q6_two_skeleton_refinement(n)
    G = energy_excess(coarse, fine, n)
    gens = signed_perms(G, coarse)
    idx = {nm: i for i, (nm, _, _) in enumerate(gens)}

    missing = [nm for nm, _, D in gens if D is None]

    # Relation words as index sequences.  Generators:
    # 0..5 flips f0..f5 ; 6..10 swaps s0..s4 (s_i swaps coords i,i+1)
    relations = []
    for i in range(11):
        relations.append((f"{gens[i][0]}^2", [i, i]))
    for i in range(5):
        for j in range(i + 2, 5):
            relations.append(
                (f"swap{i} commutes swap{j}", [6 + i, 6 + j, 6 + i, 6 + j]))
    for i in range(4):
        a, b = 6 + i, 6 + i + 1
        relations.append((f"braid s{i},s{i+1}", [a, b, a, b, a, b]))
    for i in range(6):
        for j in range(6):
            if i != j:
                relations.append(
                    (f"flips {i},{j} commute",
                     [i, j, i, j]))
    # wreath: f_i s_j = s_j f_{s_j(i)}  -> word f_i s_j s_j f_k? use
    # f_i s_j f_i^{-1} = f_{s_j(i)}  i.e. f_i s_j f_i s_j = s_j f_k s_j? simpler:
    # check f_i s_j = s_j f_{s_j(i)} as  [i, 6+j] vs [6+j, k]
    wreath_pairs = []
    for j in range(5):
        for i in range(6):
            k = i if (i != j and i != j + 1) else (
                i + 1 if i == j else j)
            wreath_pairs.append((i, j, k))

    # The covariance solve fixes each diagonal sign vector only up to a
    # global sign. Choose those six residual signs so the full wreath
    # presentation is represented by exact matrix equalities.
    gens, flip_global_signs = fix_global_flip_sign_gauge(gens, wreath_pairs)

    results = []
    all_covariant = True
    all_exact = True
    for label, word in relations:
        R = mat_of(gens, word)
        P, D = sign_part(R)
        if P is None:
            results.append({"relation": label, "status": "not_signed_perm"})
            all_covariant = False
            all_exact = False
            continue
        perm_is_id = np.allclose(P, np.eye(P.shape[0]), atol=1e-9)
        # D is the residual sign; test D G D = G
        DG = D @ G @ D
        err = float(np.linalg.norm(DG - G))
        covariant = perm_is_id and err < 1e-8
        exact = bool(np.allclose(R, np.eye(R.shape[0]), atol=1e-9))
        exact = bool(np.array_equal(R, np.eye(R.shape[0], dtype=np.int64)))
        all_covariant &= covariant
        all_exact &= exact
        results.append({"relation": label,
                        "perm_is_identity": bool(perm_is_id),
                        "sign_residual_norm": err,
                        "exact_matrix_identity": exact,
                        "stabilizer_covariance": bool(covariant),
                        "status": ("exact" if exact else
                                   "stabilizer_only" if covariant else "fail")})

    # wreath relations: compare R_{f_i s_j} vs R_{s_j f_k}
    wreath = []
    all_wreath_up_to_sign = True
    all_wreath_exact = True
    for i, j, k in wreath_pairs:
        R1 = mat_of(gens, [i, 6 + j])
        R2 = mat_of(gens, [6 + j, k])
        # they should differ by overall sign at most: R1 = +- R2
        exact = bool(np.allclose(R1, R2, atol=1e-9))
        up_to_sign = exact or bool(np.allclose(R1, -R2, atol=1e-9))
        exact = bool(np.array_equal(R1, R2))
        up_to_sign = exact or bool(np.array_equal(R1, -R2))
        wreath.append({"f_i": i, "s_j": j, "f_k": k,
                       "exact_relation": exact,
                       "consistent_up_to_sign": up_to_sign})
        all_wreath_exact &= exact
        all_wreath_up_to_sign &= up_to_sign

    return {
        "n": n,
        "relation_arithmetic": "exact integer arithmetic on entries in {-1,0,1}",
        "global_flip_sign_gauge": flip_global_signs,
        "generator_sign_vectors": {
            nm: np.diag(D).astype(int).tolist()
            for nm, _, D in gens if D is not None
        },
        "generators_missing_signs": missing,
        "num_relations": len(results),
        "relations": results,
        "wreath_relations": wreath,
        "all_relators_stabilizer_covariant": bool(all_covariant and not missing),
        "all_relators_exact": bool(all_exact and not missing),
        "all_wreath_relations_up_to_sign": bool(all_wreath_up_to_sign and not missing),
        "all_wreath_relations_exact": bool(all_wreath_exact and not missing),
        "genuine_Aut_Q6_representation": bool(
            all_exact and all_wreath_exact and not missing),
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
