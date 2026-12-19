"""Exact GL(3,2)_L x GL(3,2)_R orbit audit of Q6 qubit-generating dual pairs.

A local pair is (v, chi) in F2^3 x (F2^3)^*.  The group acts by
(v,chi) -> (A v, chi o A^{-1}).  A global pair is admissible when
chi_L(v_L)+chi_R(v_R)=1.
"""
from __future__ import annotations
import json
from itertools import product
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "research" / "Q6_DUAL_PAIR_ORBITS_V01.json"

def dot(a: int, b: int) -> int:
    return (a & b).bit_count() & 1

def mv(A: tuple[int, int, int], v: int) -> int:
    return sum(dot(row, v) << i for i, row in enumerate(A))

def mm(A, B):
    cols = [sum(((B[i] >> j) & 1) << i for i in range(3)) for j in range(3)]
    return tuple(sum(dot(A[i], cols[j]) << j for j in range(3)) for i in range(3))

def gl32():
    mats = [A for A in product(range(8), repeat=3)
            if len({mv(A, v) for v in range(8)}) == 8]
    assert len(mats) == 168
    return mats

def inverse(A, group):
    I = (1, 2, 4)
    for B in group:
        if mm(A, B) == I and mm(B, A) == I:
            return B
    raise ArithmeticError("matrix inverse not found")

def dual_action(Ainv, chi):
    # chi'(x') = chi(A^{-1}x'); evaluate on the three coordinate vectors.
    return sum(dot(chi, mv(Ainv, 1 << j)) << j for j in range(3))

def act_local(A, Ainv, pair):
    v, chi = pair
    return mv(A, v), dual_action(Ainv, chi)

def local_orbit(rep, group, inverses):
    return {act_local(A, inverses[A], rep) for A in group}

def local_type(v, chi):
    if v == 0 and chi == 0: return "A"
    if v != 0 and chi == 0: return "B"
    if v == 0 and chi != 0: return "C"
    if dot(v, chi) == 0: return "D"
    return "E"

def vertex_stratum(vL, vR):
    if vL == 0 and vR == 0: return "origin"
    if vL != 0 and vR == 0: return "7_L"
    if vL == 0 and vR != 0: return "7_R"
    return "49"

def main():
    G = gl32()
    inv = {A: inverse(A, G) for A in G}
    reps = {"A": (0, 0), "B": (1, 0), "C": (0, 1),
            "D": (1, 2), "E": (1, 1)}
    local = {k: local_orbit(v, G, inv) for k, (v, _) in reps.items()}
    expected = {"A": 1, "B": 7, "C": 7, "D": 21, "E": 28}
    assert {k: len(v) for k, v in local.items()} == expected
    assert set.union(*local.values()) == set(product(range(8), repeat=2))
    assert sum(map(len, local.values())) == 64
    for k, orbit in local.items():
        assert {local_type(v, c) for v, c in orbit} == {k}

    # Each admissible global orbit has exactly one local E-type factor.
    names = []
    global_sizes = {}
    strata_counts = {}
    all_pairs = set()
    for side in ("L", "R"):
        for zero_type in ("A", "B", "C", "D"):
            typL, typR = (("E", zero_type) if side == "L"
                          else (zero_type, "E"))
            name = f"({typL},{typR})"
            pairs = set()
            for (vL, cL), (vR, cR) in product(local[typL], local[typR]):
                if (dot(vL, cL) ^ dot(vR, cR)) == 1:
                    pairs.add((vL, vR, cL, cR))
            expected_size = expected[typL] * expected[typR]
            assert len(pairs) == expected_size, (name, len(pairs), expected_size)
            assert not (all_pairs & pairs)
            all_pairs |= pairs
            names.append(name)
            global_sizes[name] = len(pairs)
            strata = {"origin": 0, "7_L": 0, "7_R": 0, "49": 0}
            for vL, vR, _, _ in pairs:
                strata[vertex_stratum(vL, vR)] += 1
            strata_counts[name] = strata

    assert len(all_pairs) == 2016
    expected_global = {
        "(E,A)": 28, "(E,B)": 196, "(E,C)": 196, "(E,D)": 588,
        "(A,E)": 28, "(B,E)": 196, "(C,E)": 196, "(D,E)": 588,
    }
    assert global_sizes == expected_global

    # Directly enumerate every admissible pair and confirm exact coverage.
    admissible = {
        (vL, vR, cL, cR)
        for vL, vR, cL, cR in product(range(8), repeat=4)
        if (dot(vL, cL) ^ dot(vR, cR)) == 1
    }
    assert len(admissible) == 2016 and admissible == all_pairs

    aggregate = {"origin": 0, "7_L": 0, "7_R": 0, "49": 0}
    for strata in strata_counts.values():
        for key, value in strata.items():
            aggregate[key] += value
    assert aggregate == {"origin": 0, "7_L": 224, "7_R": 224, "49": 1568}

    # Factor-support sparsity: count active L/R blocks separately for
    # the translation vector and its covector.  This is a declared
    # locality criterion, not a consequence of the group action alone.
    support_scores = {}
    for name in names:
        typL, typR = name[1], name[3]
        v_support = int(typL in ("B", "D", "E")) + int(typR in ("B", "D", "E"))
        chi_support = int(typL in ("C", "D", "E")) + int(typR in ("C", "D", "E"))
        support_scores[name] = {
            "v_active_factors": v_support,
            "chi_active_factors": chi_support,
            "total_factor_support": v_support + chi_support,
        }
    minimum = min(x["total_factor_support"] for x in support_scores.values())
    minimizers = sorted(k for k, x in support_scores.items()
                        if x["total_factor_support"] == minimum)
    assert minimum == 2 and minimizers == ["(A,E)", "(E,A)"]

    return {
        "audit": "q6-dual-pair-orbits-v0.1",
        "status": "PASS",
        "group": "GL(3,2)_L x GL(3,2)_R",
        "group_order": 168 * 168,
        "local_pair_orbits": {
            "A": {"condition": "v=0, chi=0", "size": 1},
            "B": {"condition": "v!=0, chi=0", "size": 7},
            "C": {"condition": "v=0, chi!=0", "size": 7},
            "D": {"condition": "v!=0, chi!=0, chi(v)=0", "size": 21},
            "E": {"condition": "v!=0, chi!=0, chi(v)=1", "size": 28}
        },
        "global_admissible_pairs": 2016,
        "global_orbits": global_sizes,
        "vertex_stratum_counts_by_orbit": strata_counts,
        "aggregate_vertex_stratum_counts": aggregate,
        "factor_support_by_orbit": support_scores,
        "minimum_factor_support_selection": {
            "criterion": "minimize active L/R factor blocks in v plus active L/R factor blocks in chi",
            "minimum_score": minimum,
            "selected_orbits": minimizers,
            "interpretation": "one-factor-localized qubit; two mirror branches related by L<->R",
            "unique_branch": False,
            "status": "CONDITIONAL_ON_LOCALITY_MINIMUM_CRITERION"
        },
        "conclusions": {
            "E_A_and_A_E": "fully aligned left-only and right-only dual pairs; 28 each",
            "left_supported_translation_vectors": "224 pairs across (E,A) and (E,C)",
            "right_supported_translation_vectors": "224 pairs across (A,E) and (C,E)",
            "mixed_translation_vectors": "1568 pairs across the other four orbits",
            "unique_qubit_selected_by_vertex_partition": "NOT ESTABLISHED",
            "partition_role": "1+7_L+7_R+49 classifies the translation vector v, not the covector chi"
        }
    }

if __name__ == "__main__":
    result = main()
    OUT.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
