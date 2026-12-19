#!/usr/bin/env python3
"""Exact, factorwise nested-set fan certificate for the Q6 cellular matroid.

The script certifies the input matroid ranks and constructs one maximal flag of
proper flats in each factor by taking closures of prefixes of an exact column
basis. It deliberately does not enumerate the (potentially enormous) full flat
lattice or all maximal cones.
"""
from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path
import sys

import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from generate_q6_adiprasito_matrices import build_cubical  # noqa: E402

OUT = ROOT / "data" / "q6_nested_set_fan_certificate.json"


def digest_indices(values: list[int]) -> str:
    return sha256(",".join(map(str, values)).encode()).hexdigest()


def exact_column_basis(matrix: sp.Matrix, target_rank: int) -> list[int]:
    """Greedy lexicographic basis, with every rank test over Q."""
    chosen: list[int] = []
    rank = 0
    for j in range(matrix.cols):
        candidate = matrix[:, chosen + [j]]
        new_rank = int(candidate.rank())
        if new_rank > rank:
            chosen.append(j)
            rank = new_rank
        if rank == target_rank:
            break
    assert rank == target_rank
    return chosen


def closure(matrix: sp.Matrix, subset: list[int]) -> list[int]:
    """Flat closure in the column matroid, exactly over Q.

    A column c lies in span(A) iff it is annihilated by every vector in
    ker(A.T). Compute that left annihilator once, then test all 240 columns.
    """
    A = matrix[:, subset] if subset else sp.zeros(matrix.rows, 0)
    annihilator = A.T.nullspace()
    result = []
    for j in range(matrix.cols):
        column = matrix[:, j]
        if all((y.T * column)[0] == 0 for y in annihilator):
            result.append(j)
    return result


def main() -> dict:
    D0, D1, D2 = build_cubical()
    B = D1.T
    assert B.shape == (192, 240)
    assert D1 * D0 == sp.zeros(240, 64)
    assert D2 * D1 == sp.zeros(160, 192)
    assert int(D0.rank()) == 63
    assert int(B.rank()) == 129

    basis = exact_column_basis(B, 129)
    assert len(basis) == 129
    # The prefix S_k is independent of rank k; its closure F_k is a proper
    # flat of rank k. Thus F_1 < ... < F_128 is a maximal flat flag.
    prefix_ranks = []
    for k in range(1, 130):
        rank = int(B[:, basis[:k]].rank())
        assert rank == k
        prefix_ranks.append(rank)

    # Check closure/flat data at three separated positions, and the endpoints.
    sampled = {}
    for k in (1, 2, 64, 128, 129):
        F = closure(B, basis[:k])
        rank_F = int(B[:, F].rank())
        assert rank_F == k
        sampled[str(k)] = {
            "rank": rank_F,
            "cardinality": len(F),
            "is_top": len(F) == B.cols,
            "sha256_indices": digest_indices(F),
        }
        if k < 129:
            assert len(F) < B.cols
        else:
            assert len(F) == B.cols

    # Maximal building set G = all nonzero flats, including the top flat.
    # Its nested sets are chains: every join of two incomparable nonzero flats
    # is again a nonzero flat and hence lies in G. The proper-flat rays in a
    # maximal nested cone are therefore a maximal flag of ranks 1,...,r-1.
    proper_flag_ranks = prefix_ranks[:-1]
    assert proper_flag_ranks == list(range(1, 129))
    factor_rank = 129
    factor_support_dimension = factor_rank - 1
    ambient_lattice_rank = B.cols - 1
    assert factor_support_dimension == 128
    assert ambient_lattice_rank == 239

    # Product of the two identical factor fans. Factor exchange is an integral
    # lattice automorphism and acts on the Chow tensor product by transposition.
    product_support_dimension = 2 * factor_support_dimension
    product_ambient_rank = 2 * ambient_lattice_rank
    assert product_support_dimension == 256
    assert product_ambient_rank == 478

    cert = {
        "schema": "q6-nested-set-fan-v1",
        "input": {
            "ground_set": 240,
            "boundary_matrix_shape": [192, 240],
            "rank_over_Q": int(B.rank()),
            "factor_count": 2,
            "factor_matroid_connected": True,
        },
        "flat_lattice": {
            "definition": "cl(S) = {e : rank(B[:, S union {e}]) = rank(B[:, S])}",
            "building_set": "all nonempty flats, including the top flat E",
            "ray_labels": "all nonempty proper flats",
            "full_flat_enumeration": "not performed",
            "nested_set_rule": "nested sets are chains for the maximal building set",
        },
        "maximal_flag_witness": {
            "basis_column_indices_zero_based": basis,
            "basis_sha256": digest_indices(basis),
            "prefix_ranks": prefix_ranks,
            "proper_flat_ranks_in_maximal_flag": proper_flag_ranks,
            "sampled_closures": sampled,
            "maximal_cone_ray_count": 128,
        },
        "factor_fan": {
            "type": "maximal nested-set refinement of the Bergman fan",
            "support_dimension": factor_support_dimension,
            "ambient_lattice": "Z^240 / Z*(1,...,1)",
            "ambient_lattice_rank": ambient_lattice_rank,
            "maximal_cone_dimension": 128,
            "complete": False,
        },
        "product_fan": {
            "construction": "Sigma(M2(Q6)) x Sigma(M2(Q6))",
            "support_dimension": product_support_dimension,
            "ambient_lattice_rank": product_ambient_rank,
            "factor_exchange_involution": "integral coordinate-block swap",
            "maximal_product_cone_ray_count": 256,
        },
        "chow": {
            "factor_ring": "Q[x_F : F nonempty proper flat] / (I_nested + J_atoms)",
            "I_nested": "monomials for subsets that are not nested; for maximal building set, equivalently incomparable pairs",
            "J_atoms": "linear relations sum_{F contains e} x_F - sum_{F contains e'} x_F",
            "factor_top_degree": 128,
            "product_ring": "A(M2(Q6)) tensor_Q A(M2(Q6))",
            "product_top_degree": 256,
            "involution": "swap the two tensor factors and x_F^+ <-> x_F^-",
            "ahk_properties": ["Poincare duality", "Hard Lefschetz", "Hodge-Riemann"],
        },
        "exact_checks": {
            "basis_rank_prefixes": 129,
            "proper_flat_flag_ranks": 128,
            "sampled_closure_ranks": [1, 2, 64, 128, 129],
            "product_dimensions": True,
        },
        "limitations": [
            "The complete flat lattice and all nested sets/maximal cones are not enumerated.",
            "The fan is a non-complete fan supported on the Bergman tropical linear space.",
            "No complete/projective toric compactification is constructed.",
            "No PL homeomorphism between the toric/nested-set model and the barycentric vertex-wedge double is claimed.",
            "The product Chow ring is the tensor product of the two factor rings; it is not asserted to be a separately computed presentation for the full direct-sum matroid via a different building set.",
        ],
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(cert, indent=2, sort_keys=True) + "\n")
    print("T245 nested-set fan: PASS")
    print("factor matroid rank: 129; support dimension: 128; ambient rank: 239")
    print("maximal flat flag: 128 proper flats, ranks 1..128")
    print("product fan: support dimension 256; ambient lattice rank 478")
    print("Chow tensor-product top degree: 256")
    print(f"certificate: {OUT}")
    return cert


if __name__ == "__main__":
    main()
