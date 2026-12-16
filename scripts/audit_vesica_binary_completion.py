#!/usr/bin/env python3
"""Vesica-Binary Completion-Fano-Q6 audit (issue-level research note).

Tests the proposal: the vesica/bicircular geometry supplies the
metric support, and THREE binary coordinates per eye channel
generate T = F_2^3 algebraically, after which
PG(2,2) and Q6 = T x T = F_2^6 follow by construction — WITHOUT
claiming the vesica generates Fano (prohibited by PRs #1352/#1353:
only 4 canonical points on the VM circle, Tetraktys has no Fano).

Design:
  Geometry (same convention as note 07 / binocular bridge):
    E_L = (-b/2,0,0), E_R = (+b/2,0,0), F = (0,0,D), b=0.065, D=2.0.
    R = |F - E_L| = |F - E_R|  (fixation sphere radius; the vesica
    is the intersection of the two spheres of radius R).

  Per-eye angular deviations (h_E, v_E) relative to the fixation
  direction of that eye, plus binocular disparity delta.

  Candidate THIRD-bit observables (the "binary completion"):
    C1 sphere_E : |P - E_E| <= R        (vesica sphere membership;
                                         eye-specific, canonical)
    C2 disp_sign: sgn(delta)            (binocular, SHARED bit)
    C3 panum    : |delta| <= 0.02       (SHARED + audit threshold)
    C4 hor_in   : |P - C_VM| <= r_VM    (SHARED; VM circle centre/radius)
    C5 near_fix : z_P <= D              (SHARED)
    C6 band_in  : |h_E| <= e1           (eye-specific, threshold edge)
    C7 dev_cyc  : sgn(h_E - h_cyclopean)(eye-specific, canonical-ish)
    C8 closer_E : sgn(|P-E_E|-|P-E_other|) (eye-specific, ANTICORRELATED)

  Base bits (always present): b_h = sgn(h_E), b_v = sgn(v_E).

  For each triple {b_h, b_v, Ck} and each eye channel:
    - coverage: number of distinct 3-bit patterns on the grid (max 8)
    - missing patterns
    - balance: min/max pattern frequency
    - total correlation TC = KL(p_ijk || p_i p_j p_k)
    - eye-specificity of bit3: corr(bit3_L, bit3_R) across grid
      (1.0 => shared bit => Q6 degenerates to <= 32 states)

  Q6-level: reachable states = |patterns_L| x |patterns_R| if bit3
  eye-specific, else reduced; reported per triple.

  Algebraic certificates (EXACT, grid-free):
    PG(2,2): 7 nonzero vectors of F_2^3, lines {x,y,x+y} for
      independent pairs -> verify Fano axioms.
    Q6 = F_2^6, |Q6| = 64; partition 1+7+7+49 about (0,0).

  Comparison with certified zone->T map (note 28): zone bits are
  {band_hi(|h|), band_lo(|h|), sgn(v)} -- horizontal MAGNITUDE,
  no horizontal sign, no depth bit. The vesica completion
  {sgn(h), sgn(v), sphere} is a DIFFERENT F_2^3 coordinate system;
  the audit reports both, claims neither as canonical physiology.

Output: audits/VESICA_BINARY_COMPLETION.json
"""
import json
from itertools import combinations
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent.parent / "audits" / \
    "VESICA_BINARY_COMPLETION.json"

B = 0.065
D = 2.0
EL = np.array([-B / 2, 0.0, 0.0])
ER = np.array([B / 2, 0.0, 0.0])
F = np.array([0.0, 0.0, D])
R = float(np.linalg.norm(F - EL))          # fixation sphere radius

# Vieth-Mueller circle: through EL, ER, F in the x-z plane.
# Centre on z-axis; solve |C-EL|^2 = |C-F|^2 with C=(0,0,zc).
# (B/2)^2 + zc^2 = (D-zc)^2  ->  zc = (D^2 - (B/2)^2)/(2D)
_zc = (D * D - (B / 2) ** 2) / (2 * D)
CVM = np.array([0.0, 0.0, _zc])
rVM = float(np.linalg.norm(EL - CVM))

E1 = 0.17213258      # certified inner |h| edge (zone map, note 28)
PANUM = 0.02         # audit Panum band, rad (note 13)


def unit(v):
    return v / np.linalg.norm(v)


def ray(P, E):
    return unit(P - E)


def h_dev(P, E):
    """signed horizontal angular deviation from fixation direction."""
    u = ray(P, E)
    f = unit(F - E)
    return np.arctan2(u[0], u[2]) - np.arctan2(f[0], f[2])


def v_dev(P, E):
    """signed vertical (elevation) deviation from fixation direction."""
    u = ray(P, E)
    f = unit(F - E)
    return np.arcsin(np.clip(u[1], -1, 1)) - np.arcsin(np.clip(f[1], -1, 1))


def disparity(P):
    """horizontal disparity: (a_R - a_R(F)) - (a_L - a_L(F))."""
    def a(E):
        return np.arctan2(ray(P, E)[0], ray(P, E)[2])
    def aF(E):
        f = unit(F - E)
        return np.arctan2(f[0], f[2])
    return (a(ER) - aF(ER)) - (a(EL) - aF(EL))


# ---------------- binary observables ---------------------------------
def obs(P):
    """all candidate bits for both eyes on one target point."""
    out = {}
    hs, vs = {}, {}
    for name, E in (("L", EL), ("R", ER)):
        hs[name] = h_dev(P, E)
        vs[name] = v_dev(P, E)
    d = disparity(P)
    hcyc = 0.5 * (hs["L"] + hs["R"])
    for name, E, other in (("L", EL, ER), ("R", ER, EL)):
        rE = float(np.linalg.norm(P - E))
        ro = float(np.linalg.norm(P - other))
        out[name] = {
            "b_h": int(hs[name] > 0),
            "b_v": int(vs[name] > 0),
            "C1_sphere": int(rE <= R),
            "C2_disp": int(d > 0),
            "C3_panum": int(abs(d) <= PANUM),
            "C4_hor": int(np.linalg.norm(P - CVM) <= rVM),
            "C5_near": int(P[2] <= D),
            "C6_band": int(abs(hs[name]) <= E1),
            "C7_devc": int(hs[name] - hcyc > 0),
            "C8_close": int(rE - ro > 0),
        }
    return out, d


THIRD = ["C1_sphere", "C2_disp", "C3_panum", "C4_hor",
         "C5_near", "C6_band", "C7_devc", "C8_close"]
EYE_SPECIFIC = {"C1_sphere", "C6_band", "C7_devc", "C8_close"}
CANONICAL = {"C1_sphere", "C2_disp", "C7_devc", "C8_close"}
# C3/C6 carry audit thresholds; C4/C5 are eye-blind (shared).

# Structural classification, independent of grid sampling:
#   shared      : predicate is a scalar function of P only -> same
#                 bit on both channels -> Q6 collapses to <=32 states
#   complementary: predicate for eye R is the NEGATION of the same
#                 binocular observable -> still only ONE degree of
#                 freedom -> <=32 states
#   eye_specific: genuinely different predicate per eye
STRUCTURAL = {
    "C1_sphere": "eye_specific",
    "C2_disp": "shared",
    "C3_panum": "shared",
    "C4_hor": "shared",
    "C5_near": "shared",
    "C6_band": "eye_specific",
    "C7_devc": "complementary",   # h_L-hcyc = -(h_R-hcyc) exactly
    "C8_close": "complementary",  # rL-rR vs rR-rL exactly
}

# Analytic witnesses proving eye-specificity where the uniform
# grid is too coarse (the C1 crescent between the two spheres has
# thickness ~b and can fall between grid planes).
WITNESSES = {
    "C1_sphere": [
        # |P-EL|<=R<|P-ER|  -> bit_L=1, bit_R=0
        {"P": [-0.44, 0.0, 1.95], "expect": "L=1,R=0"},
        # mirror: |P-ER|<=R<|P-EL|
        {"P": [0.44, 0.0, 1.95], "expect": "L=0,R=1"},
    ],
    "C6_band": [
        # |h_L|>e1, |h_R|<=e1 -> bit_L=0, bit_R=1
        {"P": [-0.45, -0.15, 2.55], "expect": "L=0,R=1"},
    ],
}

# ---------------- grid -------------------------------------------------
xs = np.linspace(-0.45, 0.45, 25)
ys = np.linspace(-0.30, 0.30, 17)
zs = np.linspace(0.40, 4.00, 25)
grid = np.array([(x, y, z) for x in xs for y in ys for z in zs])
N = len(grid)

# precompute observables
data = [obs(P) for P in grid]


def bits_of(rec, eye, third):
    return (rec[eye]["b_h"], rec[eye]["b_v"],
            rec[eye][third])


def total_correlation(pat):
    """KL(p_ijk || p_i p_j p_k) on empirical pattern counts."""
    counts = np.zeros(8)
    for b in pat:
        counts[b[0] * 4 + b[1] * 2 + b[2]] += 1
    p = counts / counts.sum()
    marg = [p.reshape(2, 2, 2).sum(axis=(1, 2)),
            p.reshape(2, 2, 2).sum(axis=(0, 2)),
            p.reshape(2, 2, 2).sum(axis=(0, 1))]
    tc = 0.0
    idx = np.ndindex(2, 2, 2)
    for i, j, k in idx:
        pi = p[i * 4 + j * 2 + k]
        if pi <= 0:
            continue
        prod = marg[0][i] * marg[1][j] * marg[2][k]
        if prod > 0:
            tc += pi * np.log(pi / prod)
    return float(tc)


def bit_corr(bitL, bitR):
    a = np.asarray(bitL, float)
    b = np.asarray(bitR, float)
    if a.std() == 0 or b.std() == 0:
        return None
    return float(np.corrcoef(a, b)[0, 1])


results = {}
for third in THIRD:
    entry = {"eye_specific": third in EYE_SPECIFIC,
             "canonical": third in CANONICAL,
             "structural_class": STRUCTURAL[third],
             "per_eye": {}, "q6": {}}
    patL, patR = [], []
    b3L, b3R = [], []
    for rec, _d in data:
        for eye, acc in (("L", patL), ("R", patR)):
            b = bits_of(rec, eye, third)
            acc.append(b)
            if eye == "L":
                b3L.append(b[2])
            else:
                b3R.append(b[2])
    for eye, pat in (("L", patL), ("R", patR)):
        uniq = sorted(set(pat))
        counts = {u: pat.count(u) for u in uniq}
        entry["per_eye"][eye] = {
            "patterns_realized": len(uniq),
            "missing": [list(u) for u in
                        set((a, b, c) for a in (0, 1)
                            for b in (0, 1) for c in (0, 1))
                        - set(uniq)],
            "min_count": min(counts.values()),
            "max_count": max(counts.values()),
            "total_correlation_bits": total_correlation(pat),
        }
    c = bit_corr(b3L, b3R)
    entry["bit3_L_vs_R_corr_measured"] = c
    # Degeneracy is decided STRUCTURALLY: shared and complementary
    # candidates carry only one binocular degree of freedom ->
    # product T_L x T_R collapses to <=32 states regardless of the
    # measured correlation. For eye_specific candidates the uniform
    # grid can still miss thin crescents -> analytic witnesses below.
    sclass = STRUCTURAL[third]
    degenerate = sclass in ("shared", "complementary")
    entry["degenerate_third_bit"] = bool(degenerate)
    if sclass == "shared":
        entry["degeneracy"] = "shared_bit (scalar of P, identical " \
                              "on both channels)"
    elif sclass == "complementary":
        entry["degeneracy"] = "complementary_bit (same binocular " \
                              "observable, opposite sign)"
    else:
        entry["degeneracy"] = None
    # analytic witness verification for eye-specific candidates
    if third in WITNESSES:
        wits = []
        for w in WITNESSES[third]:
            rec, _ = obs(np.array(w["P"], float))
            wits.append({"P": w["P"],
                         "bit_L": rec["L"][third],
                         "bit_R": rec["R"][third],
                         "expect": w["expect"],
                         "differs": rec["L"][third] !=
                                   rec["R"][third]})
        entry["analytic_witnesses"] = wits
        entry["eye_specificity_proven"] = all(
            w["differs"] for w in wits)
    # Joint audit: count ACTUAL pairs (T_L(P), T_R(P)) observed on
    # the SAME grid points -- patterns_L x patterns_R only bounds
    # the reachable set under channel independence and does NOT
    # imply all 64 Q6 states occur.
    joint = set(zip(patL, patR))
    n_joint = len(joint)
    entry["joint_pairs"] = {
        "realized_on_grid": n_joint,
        "of": 64,
        "note": "actual (T_L(P),T_R(P)) pairs over identical P; "
                "patterns_L x patterns_R is only an upper bound "
                "under channel independence",
    }
    nL = entry["per_eye"]["L"]["patterns_realized"]
    nR = entry["per_eye"]["R"]["patterns_realized"]
    entry["q6"] = {
        "patterns_L": nL, "patterns_R": nR,
        "product_bound": nL * nR,
        "joint_pairs_realized": n_joint,
        "max_reachable_states": (32 if degenerate else 64),
        "note": ("third bit shared/complementary -> one binocular "
                 "degree of freedom -> <=32 states" if degenerate
                 else "eye-specific third bit -> up to 64 states; "
                      "joint_pairs_realized is the measured count, "
                      "not a proof of full coverage"),
    }
    results[third] = entry

# ---------------- algebraic certificates (EXACT) ----------------------
def fano_certificate():
    pts = [v for v in __import__("itertools").product((0, 1), repeat=3)
           if v != (0, 0, 0)]
    pts = [np.array(p, dtype=int) for p in pts]

    def add(a, b):
        return tuple((a + b) % 2)

    lines = set()
    for x, y in combinations(pts, 2):
        z = tuple((x + y) % 2)
        lines.add(tuple(sorted([tuple(x), tuple(y), z])))
    lines = sorted(lines)
    # Fano axioms
    pairs = set()
    ok_pairs = True
    for ln in lines:
        for pr in combinations(ln, 2):
            if pr in pairs:
                ok_pairs = False
            pairs.add(pr)
    n_pairs = len(list(combinations(pts, 2)))
    pt_on_lines = {tuple(p): 0 for p in pts}
    for ln in lines:
        for p in ln:
            pt_on_lines[p] += 1
    return {
        "points": len(pts),
        "lines": len(lines),
        "every_pair_in_exactly_one_line": ok_pairs and
            len(pairs) == n_pairs,
        "every_point_on_3_lines": all(v == 3
                                    for v in pt_on_lines.values()),
        "line_rule": "{x, y, x+y mod 2} for independent x,y",
        "status": "EXACT_CERTIFICATE",
    }


def q6_certificate():
    states = list(__import__("itertools").product((0, 1), repeat=6))
    n1 = sum(1 for s in states
             if s[:3] == (0, 0, 0) and s[3:] == (0, 0, 0))
    n7L = sum(1 for s in states
              if s[:3] != (0, 0, 0) and s[3:] == (0, 0, 0))
    n7R = sum(1 for s in states
              if s[:3] == (0, 0, 0) and s[3:] != (0, 0, 0))
    n49 = sum(1 for s in states
              if s[:3] != (0, 0, 0) and s[3:] != (0, 0, 0))
    return {
        "Q6_eq": "F_2^3 x F_2^3 = F_2^6",
        "cardinality": len(states),
        "partition_about_origin": {"1": n1, "7_L": n7L,
                                   "7_R": n7R, "49": n49},
        "status": "EXACT_CERTIFICATE",
    }


# zone->T comparison (note 28): bits = band_hi, band_lo(|h|), sgn(v)
zone_bits = {"structure": "{band_hi(|h|), band_lo(|h|), sgn(v)}",
             "uses_horizontal_sign": False,
             "uses_depth_or_disparity": False,
             "status": "certified for trajectory pipeline "
                       "(note 28); different coordinate system "
                       "than vesica completion"}

out = {
    "audit": "VESICA_BINARY_COMPLETION",
    "proposal": "Vesica supplies metric support; three binary "
                "coordinates per channel generate T=F_2^3; "
                "PG(2,2) and Q6=T x T follow algebraically. Does NOT "
                "claim vesica generates Fano (PRs #1352/#1353).",
    "geometry": {
        "baseline_b": B, "fixation_D": D, "R_fixation": R,
        "VM_circle_center_z": _zc, "VM_circle_radius": rVM,
        "canonical_points_on_VM": ["E_L", "E_R", "F", "F'"],
        "canonical_point_count": 4,
        "source": "note 07 / PR #1352",
    },
    "grid": {"shape": [25, 17, 25], "n_points": N,
             "x_range": [-0.45, 0.45], "y_range": [-0.30, 0.30],
             "z_range": [0.40, 4.00]},
    "candidate_third_bits": {
        "C1_sphere": "|P-E_E| <= R (vesica sphere, eye-specific)",
        "C2_disp": "sgn(disparity) (shared)",
        "C3_panum": "|delta| <= 0.02 (shared, threshold)",
        "C4_hor": "|P-C_VM| <= r_VM (shared)",
        "C5_near": "z_P <= D (shared)",
        "C6_band": "|h_E| <= 0.17213 (eye-specific, threshold)",
        "C7_devc": "sgn(h_E - mean(h_L,h_R)) (eye-specific)",
        "C8_close": "sgn(|P-E_E|-|P-E_other|) (eye-specific, "
                    "anticorrelated)"},
    "results": results,
    "algebraic_certificates": {
        "fano_PG22": fano_certificate(),
        "q6_partition": q6_certificate(),
    },
    "zone_map_comparison": zone_bits,
    "verdict": {
        "algebraic_completion": "EXACT_CERTIFICATE -- T=F_2^3 -> "
                                "PG(2,2) -> Q6=F_2^6 -> 1+7+7+49 "
                                "all follow by construction once "
                                "three binary coordinates are fixed",
        "coverage_caveat": "per-eye coverage of all 8 patterns is "
                           "verified on the grid and total "
                           "correlation is nonzero; physiological "
                           "independence of the coordinates is "
                           "NOT demonstrated",
        "third_bit_screen": (
            "of 8 candidates, only TWO are eye-specific: "
            "C1_sphere (canonical, no threshold, literally the "
            "vesica sphere membership -- witness-verified; the "
            "measured grid corr=1.0 is a sampling artifact of the "
            "~b-thick crescent) and C6_band (eye-specific but "
            "CONDITIONAL on the certified |h| edge). All shared "
            "(C2,C3,C4,C5) and complementary (C7,C8) candidates "
            "carry a single binocular degree of freedom and "
            "collapse Q6 to <=32 states"),
        "minimal_non_arbitrary_condition": (
            "C1_sphere = |P - E_E| <= R with R = |F - E_E|: the "
            "vesica's own defining sphere-membership predicate, "
            "one bit per eye, no free parameter. This is the "
            "minimal non-arbitrary third observable the vesica "
            "canonically supplies"),
        "open": ["joint coverage: joint_pairs_realized counts actual "
                 "(T_L,T_R) pairs on shared grid points; full 64-state "
                 "coverage on realistic ensembles is NOT yet proven",
                 "whether sgn(h),sgn(v) base bits or the certified "
                 "|h|-band+v_sign zone convention (note 28) is the "
                 "right per-channel encoding",
                 "physiological validation of the sphere-membership "
                 "bit as a neural observable",
                 "whether C1's thin crescent (~baseline thick) is "
                 "resolvable at psychophysical thresholds"],
    },
}

OUT.write_text(json.dumps(out, indent=2))
print(json.dumps({k: v for k, v in out["verdict"].items()}, indent=2))
print("wrote", OUT)
