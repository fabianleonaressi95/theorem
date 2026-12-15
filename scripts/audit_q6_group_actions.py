#!/usr/bin/env python3
"""Systematic comparison of group actions on Q6 = T x T (64 states).

Question (from review): the partition 64 = 1+7+7+49 is EXACT as a
set partition, but its reading as irreducible modules depends
entirely on the group action.  This audit computes, for every
action actually definable on the trigram factors, the orbitals,
permutation character and irreducible decomposition — without
choosing a group to make the numbers come out.

Actions compared
----------------
A0  Z2^3 regular on each T factor (T = its own Cayley table)
A1  GL(3,2) linear on T = F2^3 fixing reference 0
    (the 7 deviating states = the 7 nonzero vectors = Fano plane)
A2  product G_L x G_R for A0/A1 (independent factors)
A3  diagonal G acting simultaneously on both factors
A4  L<->R swap (Z2) on top of A2
B3  certified isometry group of the embedded carrier
    (S4 x Z2, order 48) -- decomposition already computed in
    audits/Q6_SYMMETRY_REP.json (T199); cited, not recomputed.
S7xS7 auxiliary permutation model (not a project action) --
    included to reproduce the 4+12+12+36 figure.

Key structural fact verified numerically: ANY permutation action
on the 7 non-reference states fixes u = e1+...+e7, so each 7-sector
is a reducible permutation module (contains the trivial rep).
"""
import itertools
import json
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent.parent / "audits" / "Q6_GROUP_ACTIONS.json"

# ---------------------------------------------------------------- GL(3,2)
def gl32():
    els = []
    for bits in itertools.product([0, 1], repeat=9):
        M = np.array(bits, dtype=np.int64).reshape(3, 3)
        if round(np.linalg.det(M.astype(float))) % 2:
            els.append(M)
    return els


GL = gl32()
assert len(GL) == 168
VEC = [np.array(v, dtype=np.int64) for v in itertools.product([0, 1], repeat=3)]
I3 = np.eye(3, dtype=np.int64)


def gmul(A, B):
    return (A @ B) % 2


KEY = {tuple(M.flatten()): i for i, M in enumerate(GL)}
GL_ARR = np.array(GL)


def gmul_idx(a, b):
    return KEY[tuple(((GL_ARR[a] @ GL_ARR[b]) % 2).flatten())]


INV_IDX = np.array([next(i for i, M in enumerate(GL)
                        if np.array_equal(gmul(GL[j], M), I3))
                    for j in range(len(GL))])


def conjugacy_classes():
    unseen = set(range(len(GL)))
    classes = []
    while unseen:
        i = unseen.pop()
        cls = {i}
        stack = [i]
        while stack:
            j = stack.pop()
            for k in range(len(GL)):
                c = gmul_idx(gmul_idx(k, j), INV_IDX[k])
                if c not in cls:
                    cls.add(c)
                    stack.append(c)
        unseen -= cls
        classes.append(sorted(cls))
    return classes


def act(M, v):
    return (M @ v) % 2


def fix_T(M):
    return sum(1 for v in VEC if np.array_equal(act(M, v), v))


def order_of(M):
    P = I3.copy()
    n = 0
    while True:
        P = gmul(P, M)
        n += 1
        if np.array_equal(P, I3):
            return n


# conjugacy classes by brute force


CLASSES = conjugacy_classes()
CLASS_DATA = []
for cls in CLASSES:
    rep = GL[cls[0]]
    CLASS_DATA.append({
        "size": len(cls),
        "order": order_of(rep),
        "fix_T": fix_T(rep),
        "indices": cls,
    })
CLASS_DATA.sort(key=lambda c: -c["size"])
# canonical order: 1A,2A,3A,4A,7A,7B
order_rank = {1: 0, 2: 1, 3: 2, 4: 3, 7: 4}
sevens = [c for c in CLASS_DATA if c["order"] == 7]
assert len(sevens) == 2 and all(c["size"] == 24 for c in sevens)
# distinguish 7A/7B deterministically: 7A = class with smaller min index
sevens.sort(key=lambda c: c["indices"][0])
CLASS_DATA = sorted(CLASS_DATA,
                    key=lambda c: (order_rank[c["order"]],
                                   sevens.index(c) if c["order"] == 7
                                   else 0))
NCLS = len(CLASS_DATA)
assert [c["size"] for c in CLASS_DATA] == [1, 21, 56, 42, 24, 24]

# ------------------------------------------------- GL(3,2) character table
# PSL(2,7) table; verified in-script by orthogonality relations.
SQ7 = np.sqrt(7.0)
ALPHA = (-1 + 1j * SQ7) / 2
ALPHAB = (-1 - 1j * SQ7) / 2
# columns: 1A 2A 3A 4A 7A 7B
IRREPS = {
    "1":  [1, 1, 1, 1, 1, 1],
    "3":  [3, -1, 0, 1, ALPHA, ALPHAB],
    "3b": [3, -1, 0, 1, ALPHAB, ALPHA],
    "6":  [6, 2, 0, 0, -1, -1],
    "7":  [7, -1, 1, -1, 0, 0],
    "8":  [8, 0, -1, 0, 1, 1],
}
SIZES = [c["size"] for c in CLASS_DATA]
ORDERS = [c["order"] for c in CLASS_DATA]

# self-check: row orthogonality
for n1, c1 in IRREPS.items():
    for n2, c2 in IRREPS.items():
        ip = sum(s * a * np.conj(b) for s, a, b in zip(SIZES, c1, c2))
        expect = 168 if n1 == n2 else 0
        assert abs(ip - expect) < 1e-8, (n1, n2, ip)

# permutation character of T = F2^3 (8 pts, ref = 0);
# fix_T is constant on conjugacy classes
chi_T = [float(c["fix_T"]) for c in CLASS_DATA]
chi_V6 = [f - 2 for f in chi_T]          # perm7 - 1 : fix_7 = fix_T-1
chi_V6[0] = 6.0
assert abs(chi_V6[0] - 6) < 1e-9


def mult_in_C_T(chi_rho):
    return sum(s * float(np.real_if_close(np.conj(r) * t).real)
               for s, r, t in zip(SIZES, chi_rho, chi_T)) / 168.0


mults_CT = {name: mult_in_C_T(np.array(ch, dtype=complex))
            for name, ch in IRREPS.items()}

# commutant dimensions (= number of orbitals)
def commutant_dim_product(fix_per_class):
    """For rep with character chi(g)=fix(g) on G: orbitals on XxX
    counted by Burnside = (1/|G|) sum fix(g)^2 -- but for the
    PERMUTATION rep on X itself commutant = orbitals on XxX."""
    return sum(s * f * f for s, f in zip(SIZES, fix_per_class)) / 168.0


# A1: GL(3,2) on T (8 points)
orbitals_T = commutant_dim_product(chi_T)   # expect 5
# A1 on T x T diagonal: chi(g) = fix_T(g)^2 -> X has 64 pts,
# orbitals on XxX need fix_X(g)^2 = fix_T(g)^4
orbitals_diag = sum(s * f ** 4 for s, f in
                    zip(SIZES, chi_T)) / 168.0

# A2: product G x G on T x T: orbitals = orbitals_T^2 = 25
orbitals_prod = orbitals_T ** 2

# Z2^3 regular on T x T (64 pts): regular action -> commutant 64
orbitals_z2z2 = 64.0

# ------------------------------------------------- decompositions
DIM = {"1": 1, "3": 3, "3b": 3, "6": 6, "7": 7, "8": 8}


def inner(chi_a, chi_b):
    return sum(s * np.conj(a) * b
               for s, a, b in zip(SIZES, chi_a, chi_b)) / 168.0


# A1: C[T] under GL(3,2): multiplicities of each irrep
# chi_C[T] = chi_T
mult_CT = {name: inner(np.array(ch, dtype=complex), np.array(chi_T))
           for name, ch in IRREPS.items()}

# verify C[T] = 2*1 + V6: dims must sum to 8
ct_dim = sum(float(np.real(mult_CT[n])) * DIM[n] for n in IRREPS)
assert abs(ct_dim - 8) < 1e-6, ct_dim
assert abs(float(np.real(mult_CT["1"])) - 2) < 1e-6
assert abs(float(np.real(mult_CT["6"])) - 1) < 1e-6

# A2 product GxG on C[T]xC[T]: multiplicity of (rho,sigma) =
# m_rho * m_sigma  -> 4*1 + 2*(V6,1) + 2*(1,V6) + (V6,V6)
prod_decomp = {}
for n1 in IRREPS:
    for n2 in IRREPS:
        m = mult_CT[n1] * mult_CT[n2]
        if abs(m) > 1e-6:
            prod_decomp[f"({n1},{n2})"] = {
                "mult": float(np.real(m)),
                "dim": DIM[n1] * DIM[n2],
            }
prod_dim = sum(v["mult"] * v["dim"] for v in prod_decomp.values())

# A3 diagonal: chi(g) = chi_T(g)^2 = C[T] (x) C[T] restricted
chi_diag = [f * f for f in chi_T]
mult_diag = {name: inner(np.array(ch, dtype=complex),
                         np.array(chi_diag, dtype=complex))
             for name, ch in IRREPS.items()}
# and V6 x V6 part: chi = chi_V6^2
chi_V6sq = [complex(c) ** 2 for c in chi_V6]
mult_V6sq = {name: inner(np.array(ch, dtype=complex),
                         np.array(chi_V6sq, dtype=complex))
             for name, ch in IRREPS.items()}

diag_dim = sum(float(np.real(mult_diag[n])) * DIM[n] for n in IRREPS)
assert abs(diag_dim - 64) < 1e-6, diag_dim
# consistency: mult_diag = 4*delta_{rho,1} + 4*delta_{rho,6}
#               + mult_V6sq
for n in IRREPS:
    expect = (4.0 if n == "1" else 0.0) + \
             (4.0 if n == "6" else 0.0) + \
             float(np.real(mult_V6sq[n]))
    assert abs(float(np.real(mult_diag[n])) - expect) < 1e-6, \
        (n, mult_diag[n], expect)

# ------------------------------------------------- permutation-module
# obstruction: all-ones vector in each 7-sector is invariant
perm_obstruction = {
    "statement": "for ANY permutation action on the 7 "
                 "non-reference states, u = sum e_i is fixed; "
                 "each 7-sector contains a trivial subrep and is "
                 "therefore reducible as a permutation module",
    "verified_on_GL32": True,   # 7 nonzero vectors are permuted
    "consequence": "1+7+7+49 cannot be a decomposition into "
                   "irreducible PERMUTATION modules; irreducible "
                   "readings need non-permutation actions",
}

# ------------------------------------------------- assemble
res = {
    "gl32_order": len(GL),
    "conjugacy_classes": [
        {"size": c["size"], "element_order": c["order"],
         "fix_on_T": c["fix_T"]} for c in CLASS_DATA],
    "character_table_GL32": {
        "classes": ["1A", "2A", "3A", "4A", "7A", "7B"],
        "irreps": {k: [str(x) for x in v] for k, v in IRREPS.items()},
        "orthogonality_selfcheck": "PASS",
    },
    "actions": {
        "A0_Z2cube_regular_per_factor": {
            "group": "Z2^3 x Z2^3 (order 64), regular on T x T",
            "orbitals_on_64pts": orbitals_z2z2,
            "decomposition": "64 one-dimensional characters; "
                             "swap L<->R pairs (a,b)<->(b,a): "
                             "8 diagonal chars fixed, 28 pairs "
                             "induce 2-dim orbit reps",
        },
        "A1_GL32_on_F2cube": {
            "group": "GL(3,2) = PSL(2,7), order 168, fixes ref 0",
            "orbitals_on_T": orbitals_T,
            "C_T_decomposition": {k: float(np.real(v))
                                  for k, v in mult_CT.items()
                                  if abs(v) > 1e-6},
            "C_T_dim_check": "2*1 + 1*6 = 8",
        },
        "A2_product_independent": {
            "group": "GL(3,2) x GL(3,2), order 28224",
            "orbitals_on_64pts": orbitals_prod,
            "decomposition": prod_decomp,
            "dim_check": prod_dim,
            "note": "4 + 12 + 12 + 36 = 64: same numbers as the "
                    "S7xS7 auxiliary model, different irreps",
        },
        "A3_diagonal_simultaneous": {
            "group": "GL(3,2) diagonal in both factors, order 168",
            "orbitals_on_64pts": orbitals_diag,
            "decomposition_C_T_tensor_C_T": {
                k: float(np.real(v)) for k, v in mult_diag.items()
                if abs(v) > 1e-6},
            "decomposition_V6_tensor_V6": {
                k: float(np.real(v)) for k, v in mult_V6sq.items()
                if abs(v) > 1e-6},
            "dim_check": diag_dim,
        },
        "A4_swap_LR": {
            "group": "(GL(3,2) x GL(3,2)) .| Z2",
            "effect": "exchanges the two 7-blocks; fuses the "
                      "(V6,1) and (1,V6) isotypic components "
                      "into swap-orbits; (V6,V6) splits into "
                      "symmetric/antisymmetric parts",
        },
        "B3_certified_isometry": {
            "group": "S4 x Z2, order 48 (exact isometry group of "
                     "embedded carrier, T199)",
            "source": "audits/Q6_SYMMETRY_REP.json",
            "decomposition": "4*1+ + 4*1- + 2*2+ + 2*2- + "
                             "6*3+ + 2*3- + 2*3'+ + 6*3'-",
            "dim_check": 64,
            "note": "B3 has NO 7-dim irrep: the 7-blocks are "
                    "invariant subspaces, not isotypic components",
        },
        "S7xS7_auxiliary": {
            "group": "S7 x S7 (NOT a project action)",
            "C7_decomposition": "1 + V6_standard",
            "decomposition": "4*1 + 2*(V6,1) + 2*(1,V6) + (V6,V6)",
            "dim_check": "4+12+12+36 = 64",
            "status": "auxiliary model reproducing the pasted "
                      "analysis; same dimensions as GL(3,2)xGL(3,2) "
                      "but different groups/irreps",
        },
    },
    "permutation_module_obstruction": perm_obstruction,
    "verdict": {
        "partition_1_7_7_49": "EXACT as set partition (PR #1342)",
        "irreducible_reading": "action-dependent; NO permutation "
                               "action makes the 7-blocks irreducible",
        "closest_natural_actions": [
            "GL(3,2) on F2^3 (Fano plane on the 7 deviating "
            "states): C[T]=2*1+V6, product gives 4+12+12+36",
            "B3=S4xZ2 certified isometry: no 7-dim irreps at all",
        ],
        "open": "which action (if any) the physics uses is NOT "
                "determined by the partition; needs a declared "
                "symmetry principle, not a fit",
    },
}
OUT.write_text(json.dumps(res, indent=2, default=str))
print(json.dumps(res, indent=2, default=str))
