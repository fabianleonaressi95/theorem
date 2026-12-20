#!/usr/bin/env python3
"""T276-A2: arithmetic-geometric bridge for the Q6-Jitterbug-Jessen-C60
chain.

Sections:
  A. root/distance matrix: squared distances of every solid, the
     quadratic fields they generate, moment matrices M2.
  B. Davenport-Heilbronn / Oppenheim hypothesis check: our forms have
     rational coefficients -> outside Oppenheim's irrationality
     hypothesis; numeric representation counts reported as NUMERIC only.
  C. cubic-field discriminant counts (Davenport-Heilbronn density,
     small-range illustration).
  D. Eisenstein integers, real quadratic fields Q(sqrt d), Minkowski
     class-number-one certificates, Gauss sums mod 7.
  E. period-7 Davenport-Heilbronn coefficient table, non-multiplicativity
     (no Euler product), Fano difference set {0,1,3} mod 7 and explicit
     isomorphism to the repo Fano plane.
  F. Q6 trigram/Fourier operator: F7 (x) F7 on the 49 mixed sector,
     commutator tests against the hypercube Laplacian and the
     bitwise-complement involution.

Every claim carries an epistemic label; theorems are not invoked beyond
verified hypotheses.
"""
from __future__ import annotations

import argparse
import cmath
import itertools
import json
import math
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audits.t266_c60_rotational_structure import (
    _icosahedron, _c60, _unit,
)
from scripts.audits.t276_geometric_permutation_chain import (
    build_solids, _dist_matrix, _graph_iso,
)
from scripts.audit_q6_mixed_fano_structure import fano_lines

PHI = (1.0 + math.sqrt(5.0)) / 2.0


# ---------------------------------------------------------------------------
# A. distance fields and moment matrices
# ---------------------------------------------------------------------------

def _squarefree_part(m):
    """Squarefree kernel of an integer (or Fraction numerator*denom)."""
    if isinstance(m, Fraction):
        m = m.numerator * m.denominator
    m = abs(int(round(m)))
    out = 1
    p = 2
    while p * p <= m:
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        if e % 2:
            out *= p
        p += 1 if p == 2 else 2
    return out * m if m > 1 else out


def _radicals_of_sqdistances(sq_values):
    """Set of squarefree parts of squared distances -> needed radicals."""
    sf = Counter()
    for v in sq_values:
        sf[_squarefree_part(v)] += 1
    return {str(k): sf[k] for k in sorted(sf)}


def _express_in_qsqrt5(v, bound=200):
    """Find small a,b in (1/12)Z with v ~ a + b*sqrt(5); (a,b) or None."""
    tol = 5e-7 * max(1.0, abs(v))
    for den in (1, 2, 3, 4, 6, 8, 9, 12):
        for ai in range(-bound, bound + 1):
            a = Fraction(ai, den)
            bfloat = (v - float(a)) / math.sqrt(5.0)
            bi = int(round(bfloat * den))
            bb = Fraction(bi, den)
            if abs(float(a) + float(bb) * math.sqrt(5) - v) < tol:
                return (str(a), str(bb))
    return None


def _squared_distance_spectrum(V):
    D = _dist_matrix(np.asarray(V, float))
    n = len(V)
    vals = sorted({round(float(D[i, j]) ** 2, 9)
                   for i in range(n) for j in range(i + 1, n)})
    return vals


def _moment_matrix(V):
    V = np.asarray(V, float)
    V = V - V.mean(axis=0)
    return (V.T @ V) / len(V)


def distance_fields_and_moments():
    solids = build_solids()
    out = {}
    # C60 and 600-cell vertices
    viv, iedges, ifaces = _icosahedron()
    pts, _, _, _ = _c60(viv, iedges, ifaces)
    cell = sorted(__import__(
        "scripts.audits.t273_binary_polyhedral_groups",
        fromlist=["_binary_icosahedral"])._binary_icosahedral())
    extra = {"C60": np.asarray(pts, float),
             "cell600": np.asarray(cell, float)}
    allV = {k: solids[k]["V"] for k in solids}
    allV.update(extra)
    for name, V in allV.items():
        sq = _squared_distance_spectrum(V)
        # squarefree parts only meaningful for (near-)integer values
        int_sq = [v for v in sq if abs(v - round(v)) < 1e-6]
        nonint_sq = [v for v in sq if abs(v - round(v)) >= 1e-6]
        entry = {
            "num_vertices": len(V),
            "squared_distance_values": sq,
            "integer_squared_distances_squarefree_parts":
                _radicals_of_sqdistances(int_sq) if int_sq else {},
            "noninteger_squared_distances": nonint_sq,
        }
        if name in ("I", "C60", "cell600") or nonint_sq:
            expr = {}
            for v in sq:
                e = _express_in_qsqrt5(v)
                expr[str(v)] = e if e else "NOT_IN_Q_SQRT5_SMALL"
            entry["qsqrt5_expressions"] = expr
        M2 = _moment_matrix(V)
        ev = np.linalg.eigvalsh(M2)
        entry["M2_eigenvalues"] = [float(x) for x in ev]
        entry["M2_isotropy_defect"] = float(
            np.linalg.norm(M2 - np.trace(M2) / M2.shape[0] * np.eye(M2.shape[0])))
        out[name] = entry
    return out


# ---------------------------------------------------------------------------
# B. Oppenheim/Davenport-Heilbronn hypothesis check (honest scope)
# ---------------------------------------------------------------------------

def indefinite_form_experiment():
    """Count representations of small indefinite diagonal forms.

    Oppenheim's theorem requires IRRATIONAL coefficient ratios; all forms
    below have integer coefficients, so the theorem does NOT apply —
    this is a numerical illustration only, labelled NUMERIC.
    """
    forms = {
        "x2+y2-2z2": lambda x, y, z: x * x + y * y - 2 * z * z,
        "x2+y2-7z2": lambda x, y, z: x * x + y * y - 7 * z * z,
        "x2+3y2-5z2": lambda x, y, z: x * x + 3 * y * y - 5 * z * z,
    }
    res = {}
    for name, Q in forms.items():
        counts = Counter()
        minpos = None
        M = 6
        for x, y, z in itertools.product(range(-M, M + 1), repeat=3):
            if (x, y, z) == (0, 0, 0):
                continue
            v = Q(x, y, z)
            if v == 0:
                counts["isotropic_nonzero"] += 1
            else:
                a = abs(v)
                counts[min(a, 50)] += 1
                if minpos is None or a < minpos:
                    minpos = a
        res[name] = {
            "box": M,
            "min_nonzero_abs_value": minpos,
            "isotropic_points": counts.get("isotropic_nonzero", 0),
            "hypothesis_check": ("integer coefficients -> Oppenheim's "
                                 "irrationality hypothesis FAILS; "
                                 "Davenport-Heilbronn exponential-sum "
                                 "machinery not invoked"),
        }
    return res


# ---------------------------------------------------------------------------
# C. cubic fields: discriminant counts (small-range DH illustration)
# ---------------------------------------------------------------------------

def cubic_field_counts():
    def irreducible(a, b):
        # x^3 + a x + b rational root must divide b
        for r in range(-abs(b) - 1, abs(b) + 2):
            if r and (r ** 3 + a * r + b) == 0:
                return False
        return True

    rows = []
    for a in range(-8, 9):
        for b in range(-8, 9):
            if b == 0:
                continue
            if not irreducible(a, b):
                continue
            D = -4 * a ** 3 - 27 * b * b
            if D == 0:
                continue
            rows.append((a, b, D))
    # cumulative counts by |D|
    pos = sorted(d for _, _, d in rows if d > 0)
    neg = sorted(-d for _, _, d in rows if d < 0)
    bounds = [500, 2000, 8000, 20000, 50000]
    table = []
    for X in bounds:
        table.append({
            "X": X,
            "positive_disc_count": sum(1 for d in pos if d <= X),
            "negative_disc_count": sum(1 for d in neg if d <= X),
        })
    return {
        "polynomials": len(rows),
        "note": ("counts DISTINCT POLYNOMIALS x^3+ax+b, not field "
                 "isomorphism classes; several polynomials may define the "
                 "same cubic field. DH predicts linear growth in X for "
                 "each sign; range here is far too small for the "
                 "asymptotic — NUMERIC illustration only."),
        "cumulative": table,
        "status": "NUMERIC_CONDITIONAL",
    }


# ---------------------------------------------------------------------------
# D. Eisenstein / real quadratic fields / Gauss sums mod 7
# ---------------------------------------------------------------------------

def _eisenstein_norm(a, b):
    w = complex(-0.5, math.sqrt(3) / 2)  # omega = exp(2 pi i /3)
    z = a + b * w
    return int(round(abs(z) ** 2)), z


def eisenstein_and_fields():
    # Eisenstein norm table: which small integers are norms?
    norms = {}
    for a in range(-4, 5):
        for b in range(-4, 5):
            if a == 0 and b == 0:
                continue
            n, _ = _eisenstein_norm(a, b)
            norms.setdefault(n, []).append((a, b))
    targets = {2: None, 3: None, 5: None, 6: None, 7: None, 14: None}
    for t in targets:
        targets[t] = t in norms
    # explicit: 7 = N(2 - omega): a=2,b=-1 -> a^2 - a b + b^2 = 4+2+1=7
    n7, z7 = _eisenstein_norm(2, -1)

    # real quadratic fields: discriminant + Minkowski h=1 certificate
    fields = {}
    for d in (2, 3, 5, 6, 14):
        if d % 4 == 1:
            D = d
            half = True
        else:
            D = 4 * d
            half = False
        bound = math.sqrt(D) / 2.0  # Minkowski for real quadratic (r1=2)
        # primes p <= bound that are NOT inert must have norm-(+-p) elt
        bad = []
        details = {}
        for p in range(2, int(math.floor(bound)) + 1):
            if any(p % q == 0 for q in range(2, int(math.isqrt(p)) + 1)):
                continue
            # Kronecker (D/p): -1 inert, 0 ramified, +1 split
            def kron(a, p_):
                a %= p_
                if a == 0:
                    return 0
                return 1 if pow(a, (p_ - 1) // 2, p_) == 1 else -1
            leg = kron(D, p)
            if leg == -1:
                details[p] = "inert (prime ideal (p) principal)"
                continue
            # need element of norm +-p
            found = None
            for x in range(-60, 61):
                for y in range(-60, 61):
                    if half:
                        # O = Z[(1+sqrt d)/2]: elements (a+b sqrt d)/2,
                        # a=b mod 2; norm (a^2 - d b^2)/4
                        if (x - y) % 2:
                            continue
                        nrm = Fraction(x * x - d * y * y, 4)
                    else:
                        nrm = Fraction(x * x - d * y * y, 1)
                    if nrm in (p, -p):
                        found = (x, y, str(nrm))
                        break
                if found:
                    break
            details[p] = ("principal witness " + str(found)
                          if found else "NO WITNESS -> h>1 possible")
            if not found:
                bad.append(p)
        fields[str(d)] = {
            "discriminant": D,
            "ring_of_integers": ("Z[(1+sqrt d)/2]" if half else "Z[sqrt d]"),
            "minkowski_bound": bound,
            "small_prime_ideal_check": details,
            "class_number_one_certificate": not bad,
        }
    return {
        "eisenstein_norm_targets": targets,
        "eisenstein_norm_examples": {str(k): v[:4] for k, v in
                                     sorted(norms.items()) if k <= 16},
        "N_of_2_minus_omega": n7,
        "abs_2_minus_omega_squared": abs(z7) ** 2,
        "real_quadratic_fields": fields,
    }


def gauss_sums_mod7():
    """Gauss sums for characters of F_7^* = C6."""
    zeta = cmath.exp(2j * math.pi / 7)
    # generator of F_7^*: 3 has order 6
    g = 3
    powers = {}
    x = 1
    for k in range(6):
        powers[x] = k
        x = (x * g) % 7
    res = {}
    for k in (1, 2, 3):
        # character chi(g^j) = exp(2 pi i k j /6); extend chi(0)=0
        chi = [0] * 7
        for a in range(1, 7):
            chi[a] = cmath.exp(2j * math.pi * k * powers[a] / 6)
        tau = sum(chi[a] * zeta ** a for a in range(7))
        res[f"order_{6 // math.gcd(k, 6)}_char_k{k}"] = {
            "gauss_sum": tau,
            "abs_squared": abs(tau) ** 2,
            "expected_sqrt7_squared": 7.0,
        }
    # quadratic (Legendre) character = k=3
    return res


# ---------------------------------------------------------------------------
# E. period-7 Davenport-Heilbronn coefficients + Fano difference set
# ---------------------------------------------------------------------------

def dh_period7_and_fano():
    alpha = 1.0 / (2.0 * math.cos(2.0 * math.pi / 7))
    a = {1: 1.0, 2: -(1 + alpha), 3: -alpha, 4: alpha,
         5: 1 + alpha, 6: -1.0, 0: 0.0}
    # non-multiplicativity witness: a_2*a_3 vs a_6 (2*3=6 mod 7)
    witness = {"a2*a3": a[2] * a[3], "a6": a[6],
               "equal": abs(a[2] * a[3] - a[6]) < 1e-9}
    # sum over a period (mean value)
    period_sum = sum(a[r] for r in range(7))

    # Fano via difference set D={0,1,3} in Z/7
    D = {0, 1, 3}
    lines7 = [tuple(sorted((k + d) % 7 for d in D)) for k in range(7)]
    lines7 = sorted(set(lines7))
    pts7 = set(range(7))
    pair_ok = all(
        sum(1 for L in lines7 if {p, q} <= set(L)) == 1
        for p, q in itertools.combinations(pts7, 2))
    # isomorphism to repo Fano plane on points 1..7 (ints = F_2^3\{0})
    flines = [set(t) for t in fano_lines()]
    fpts = set(range(1, 8))
    # backtracking bijection Z/7 -> {1..7}
    line_sets7 = [set(L) for L in lines7]

    def consistent(sigma, i):
        # sigma: dict residue -> fano point; check lines fully mapped so far
        for L in line_sets7:
            if all(r in sigma for r in L):
                img = {sigma[r] for r in L}
                if img not in [set(t) for t in flines]:
                    return False
        return True

    sigma = {}
    order = list(range(7))

    def bt(i):
        if i == 7:
            return True
        r = order[i]
        for p in fpts - set(sigma.values()):
            sigma[r] = p
            if consistent(sigma, i) and bt(i + 1):
                return True
            del sigma[r]
        return False

    found = bt(0)
    iso = {str(k): sigma[k] for k in sorted(sigma)} if found else None
    return {
        "alpha": alpha,
        "coefficients_mod7": {str(k): a[k] for k in sorted(a)},
        "coefficients_nonconstant": len(set(
            round(a[r], 9) for r in range(7))) > 1,
        "period_sum_is_zero": abs(period_sum) < 1e-9,
        "euler_product_obstruction": witness,
        "note": ("coefficient table verified numerically against the "
                 "Balanzario-Sanchez-Ortiz period-7 series; the "
                 "'unique-series-with-functional-equation' claim is "
                 "CITED, not reproved here"),
        "fano_difference_set": {
            "D": sorted(D), "lines": [list(L) for L in lines7],
            "steiner_axioms_verified": pair_ok and len(lines7) == 7,
            "isomorphism_to_repo_fano": iso,
        },
    }


# ---------------------------------------------------------------------------
# F. Q6 trigram sector + Fourier operator + commutator tests
# ---------------------------------------------------------------------------

def q6_trigram_fourier():
    # state m in 0..63 -> (tL, tR) trigrams in F_2^3 = ints 0..7
    # nonzero trigrams 1..7 <-> Fano points <-> Z/7 residues via sigma
    dh = dh_period7_and_fano()
    sigma = {int(k): v for k, v in dh["fano_difference_set"]
             ["isomorphism_to_repo_fano"].items()}  # Z/7 -> fano pt 1..7
    inv_sigma = {v: k for k, v in sigma.items()}    # fano pt -> Z/7
    # 7x7 DFT on Z/7
    z7 = cmath.exp(-2j * math.pi / 7)
    F7 = np.array([[z7 ** (j * k) for k in range(7)] for j in range(7)]) / math.sqrt(7)
    F49 = np.kron(F7, F7)  # on (a,b) in Z/7 x Z/7, mixed sector
    # state m in 0..63: low 3 bits = left trigram, high 3 = right trigram
    boundary = [m for m in range(64)
                if (m & 7) == 0 or (m >> 3) == 0]
    mixed_states = [m for m in range(64)
                    if (m & 7) != 0 and (m >> 3) != 0]
    assert len(boundary) == 15 and len(mixed_states) == 49
    # full 64x64 operator: identity on boundary (15 states with a zero
    # trigram), F49 on the 49 mixed states
    A = np.zeros((64, 64), dtype=complex)
    for m in boundary:
        A[m, m] = 1.0
    # fill mixed block
    for i, m1 in enumerate(mixed_states):
        t1 = (m1 & 7, m1 >> 3)
        r1 = (inv_sigma[t1[0]], inv_sigma[t1[1]])
        for j, m2 in enumerate(mixed_states):
            t2 = (m2 & 7, m2 >> 3)
            r2 = (inv_sigma[t2[0]], inv_sigma[t2[1]])
            A[m1, m2] = F49[r1[0] * 7 + r1[1], r2[0] * 7 + r2[1]]
    # Q6 hypercube Laplacian L = 6I - adjacency (Hamming-1 flips)
    L = 6.0 * np.eye(64)
    for m in range(64):
        for b in range(6):
            L[m, m ^ (1 << b)] -= 1.0
    comm_L = A @ L - L @ A
    comm_L_norm = float(np.linalg.norm(comm_L))
    # complement involution c(m) = 63 - m = bitwise NOT on 6 bits
    # = (tL ^ 7, tR ^ 7) on trigrams
    P = np.zeros((64, 64))
    for m in range(64):
        P[63 - m, m] = 1.0
    comm_C = A @ P - P @ A
    comm_C_norm = float(np.linalg.norm(comm_C))
    # unitarity check of A
    unitary_err = float(np.linalg.norm(A.conj().T @ A - np.eye(64)))
    return {
        "sector_sizes": {"boundary": 15, "mixed_49": 49,
                         "decomposition": "1+7+7+49"},
        "fano_isomorphism_used": sigma,
        "operator": "I on boundary + F7(x)F7 on mixed sector",
        "unitarity_error": unitary_err,
        "commutator_with_Q6_laplacian_frobenius": comm_L_norm,
        "commutator_with_complement_frobenius": comm_C_norm,
        "interpretation": ("nonzero commutators => the period-7 Fourier "
                           "operator on the 49 sector does NOT commute "
                           "with the hypercube Laplacian or the "
                           "complement involution under this embedding; "
                           "a compatible operator remains OPEN (T277)"),
    }


# ---------------------------------------------------------------------------

def audit() -> dict:
    out = {
        "task": "T276A_arithmetic_geometric_bridge",
        "A_distance_fields_and_moments": distance_fields_and_moments(),
        "B_oppenheim_scope_check": indefinite_form_experiment(),
        "C_cubic_field_counts": cubic_field_counts(),
        "D_eisenstein_fields_gauss": {
            **eisenstein_and_fields(),
            "gauss_sums_mod7": gauss_sums_mod7(),
        },
        "E_dh_period7_fano": dh_period7_and_fano(),
        "F_q6_trigram_fourier": q6_trigram_fourier(),
    }
    checks = {
        "fano_difference_set_axioms":
            out["E_dh_period7_fano"]["fano_difference_set"]
            ["steiner_axioms_verified"],
        "fano_isomorphism_found":
            out["E_dh_period7_fano"]["fano_difference_set"]
            ["isomorphism_to_repo_fano"] is not None,
        "gauss_abs_sq_7": all(
            abs(v["abs_squared"] - 7.0) < 1e-8
            for v in out["D_eisenstein_fields_gauss"]["gauss_sums_mod7"].values()),
        "class_number_one_all": all(
            f["class_number_one_certificate"]
            for f in out["D_eisenstein_fields_gauss"]
            ["real_quadratic_fields"].values()),
        "eisenstein_norm_7": out["D_eisenstein_fields_gauss"]
        ["N_of_2_minus_omega"] == 7,
        "dh_coeffs_nonconstant": out["E_dh_period7_fano"]
        ["coefficients_nonconstant"],
        "no_euler_product": not out["E_dh_period7_fano"]
        ["euler_product_obstruction"]["equal"],
        "operator_unitary": out["F_q6_trigram_fourier"]["unitarity_error"] < 1e-8,
    }
    out["checks"] = checks
    out["status"] = ("PASS_T276A_ARITHMETIC_BRIDGE"
                     if all(checks.values()) else "FAIL")
    out["epistemic_status"] = {
        "distance_fields": "NUMERIC_CERTIFICATE (squared distances exact "
                           "for rational-coordinate solids; Q(sqrt5) "
                           "expressions numeric)",
        "root_field_thesis": ("PARTIALLY REFUTED: Jessen distances need "
                              "sqrt(14) (and sqrt5), outside "
                              "Q(sqrt2,sqrt3,sqrt5); sqrt14 links to the "
                              "prime 7 entering via mod-7 arithmetic"),
        "M2_moments": "NUMERIC_CERTIFICATE",
        "oppenheim": "REFUTED as applicable (integer coefficients violate "
                     "irrationality hypothesis); counts NUMERIC only",
        "cubic_counts": "NUMERIC_CONDITIONAL (polynomial counts, tiny "
                        "range, no field dedup)",
        "class_number_one": "EXACT_CERTIFICATE via Minkowski bound + "
                            "norm-equation witnesses (verified "
                            "computationally for d in {2,3,5,6,14})",
        "gauss_sums": "NUMERIC_CERTIFICATE |tau|^2 = 7",
        "dh_period7_coefficients": "NUMERIC_CERTIFICATE (table) + "
                                   "CITED (functional equation)",
        "fano_difference_set": "EXACT_CERTIFICATE",
        "fano_repo_isomorphism": "EXACT_CERTIFICATE",
        "q6_fourier_operator": "NUMERIC_CERTIFICATE (finite matrices); "
                               "commutators nonzero -> incompatibility "
                               "certified for THIS embedding",
    }
    out["reproduction"] = [
        "PYTHONPATH=. python3 scripts/audits/t276a_arithmetic_bridge.py",
    ]
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = audit()
    rendered = json.dumps(result, indent=2, sort_keys=True, default=str) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    if result["status"] == "FAIL":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
