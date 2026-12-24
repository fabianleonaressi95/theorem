#!/usr/bin/env python3
"""Exact Coxeter-lattice audit for the II_{9,1} spacetime cut-and-project source."""
from __future__ import annotations
import json
import sympy as sp

N = 10

def schlaefli_matrix() -> sp.Matrix:
    s = 2 * sp.eye(N)
    for i in range(7):
        s[i, i + 1] = s[i + 1, i] = -1
    s[1, 8] = s[8, 1] = -1
    s[8, 9] = s[9, 8] = -1
    return s

def simple_reflections(s: sp.Matrix) -> list[sp.Matrix]:
    out = []
    for i in range(N):
        r = sp.eye(N)
        r[i, :] -= s[i, :]
        out.append(r)
    return out

def coxeter_element(s: sp.Matrix) -> sp.Matrix:
    c = sp.eye(N)
    for r in simple_reflections(s):
        c = c * r
    return c

def exact_audit() -> dict:
    s = schlaefli_matrix()
    c = coxeter_element(s)
    minors = [sp.factor(s[:k, :k].det()) for k in range(1, N + 1)]
    pivots = [sp.factor(minors[0])] + [
        sp.factor(minors[i] / minors[i - 1]) for i in range(1, N)
    ]
    lam = sp.Symbol("lambda")
    charpoly = sp.Poly(c.charpoly().as_expr(), lam)
    expected = sp.Poly(
        lam**10 + lam**9 - lam**7 - lam**6 - lam**5 - lam**4
        - lam**3 + lam + 1, lam
    )
    checks = {
        "schlaefli_symmetric": s == s.T,
        "diagonal_roots_norm_squared_2": all(s[i, i] == 2 for i in range(N)),
        "determinant_minus_one": s.det() == -1,
        "lorentzian_signature_9_1_by_exact_sylvester_pivots":
            sum(1 for x in pivots if bool(x > 0)) == 9
            and sum(1 for x in pivots if bool(x < 0)) == 1,
        "integral_even_gram_form": all(x.q == 1 for x in s)
            and all(s[i, i] % 2 == 0 for i in range(N)),
        "coxeter_matrix_integral": all(x.q == 1 for x in c),
        "coxeter_preserves_lorentzian_gram": c.T * s * c == s,
        "coxeter_determinant_one": c.det() == 1,
        "characteristic_polynomial_matches_source": charpoly == expected,
    }
    return {
        "checks": checks,
        "all_exact_checks_pass": all(checks.values()),
        "det_gram": int(s.det()),
        "leading_principal_minors": [int(x) for x in minors],
        "ldl_pivots": [str(x) for x in pivots],
        "coxeter_characteristic_polynomial": str(charpoly.as_expr()),
        "coxeter_matrix": [[int(c[i, j]) for j in range(N)] for i in range(N)],
    }

def spectral_diagnostic() -> dict:
    c = coxeter_element(schlaefli_matrix())
    roots = sp.nroots(c.charpoly().as_expr(), n=30, maxsteps=300)
    vals = [complex(z) for z in roots]
    real = [z for z in vals if abs(z.imag) < 1e-12]
    unit = [z for z in vals if abs(abs(z) - 1.0) < 1e-10]
    return {
        "real_eigenvalues": [[z.real, z.imag] for z in real],
        "unit_circle_eigenvalue_count": len(unit),
        "unit_circle_pairs": len(unit) // 2,
        "four_candidate_physical_3plus1_splittings": len(unit) == 8 and len(real) == 2,
        "classification": "NUMERIC spectral-location diagnostic; exact characteristic polynomial is separate",
    }

def main() -> None:
    exact = exact_audit()
    spectral = spectral_diagnostic()
    result = {
        "status": "PASS" if exact["all_exact_checks_pass"] and spectral["four_candidate_physical_3plus1_splittings"] else "FAIL",
        "exact": exact,
        "spectral": spectral,
        "scope": {
            "lattice": "II_{9,1} in the E10 simple-root basis",
            "paper_decomposition": "R^{3,1} physical + R^{6,0} internal",
            "not_claimed": [
                "an identification of the internal lattice with D6",
                "an embedding/intertwiner of the Q6 Boolean module into the II_{9,1} internal eigenspace",
                "a Q6-compatible Lorentzian cut-and-project window",
                "a physical spacetime or gravity model"
            ]
        }
    }
    print(json.dumps(result, indent=2))
    if result["status"] != "PASS":
        raise SystemExit(1)

if __name__ == "__main__":
    main()
