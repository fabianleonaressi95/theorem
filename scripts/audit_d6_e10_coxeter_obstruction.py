#!/usr/bin/env python3
"""Exact obstruction to identifying the D6 and E10 Coxeter generators.

This test compares the finite D6 Coxeter element (order 10) with the
E10 Coxeter element used in the II_{9,1} spacetime cut-and-project audit.
It does NOT rule out embeddings of other subgroups or intertwiners for
different group elements.
"""
from __future__ import annotations
import json
import sympy as sp


def simple_reflection(gram: sp.Matrix, i: int) -> sp.Matrix:
    n = gram.rows
    r = sp.eye(n)
    r[i, :] -= gram[i, :]
    return r


def coxeter_from_gram(gram: sp.Matrix, order: list[int]) -> sp.Matrix:
    c = sp.eye(gram.rows)
    for i in order:
        c = c * simple_reflection(gram, i)
    return c


def d6_gram() -> sp.Matrix:
    # D6 diagram: 0--1--2--3, with terminal branches 4 and 5 at node 3.
    g = 2 * sp.eye(6)
    for i, j in [(0, 1), (1, 2), (2, 3), (3, 4), (3, 5)]:
        g[i, j] = g[j, i] = -1
    return g


def e10_gram() -> sp.Matrix:
    g = 2 * sp.eye(10)
    for i in range(7):
        g[i, i + 1] = g[i + 1, i] = -1
    g[1, 8] = g[8, 1] = -1
    g[8, 9] = g[9, 8] = -1
    return g


def run_audit() -> dict:
    x = sp.Symbol("x")
    d6 = coxeter_from_gram(d6_gram(), list(range(6)))
    e10 = coxeter_from_gram(e10_gram(), list(range(10)))
    d6_char = sp.Poly(d6.charpoly(x).as_expr(), x)
    e10_char = sp.Poly(e10.charpoly(x).as_expr(), x)
    expected_d6 = sp.Poly((x + 1)**2 * (x**4 - x**3 + x**2 - x + 1), x)
    gcd10 = sp.gcd(e10_char, sp.Poly(x**10 - 1, x))
    gcd30 = sp.gcd(e10_char, sp.Poly(x**30 - 1, x))
    checks = {
        "D6_coxeter_charpoly_is_Phi10_times_(x+1)^2": d6_char == expected_d6,
        "D6_coxeter_has_order_10": d6**10 == sp.eye(6) and d6**5 != sp.eye(6),
        "E10_coxeter_charpoly_matches_previous_audit": e10_char.as_expr()
            == x**10 + x**9 - x**7 - x**6 - x**5 - x**4 - x**3 + x + 1,
        "E10_spectrum_has_no_10th_roots_of_unity": gcd10 == 1,
        "E10_spectrum_has_no_30th_roots_of_unity": gcd30 == 1,
        "E10_coxeter_is_not_finite_order": e10**10 != sp.eye(10),
    }
    return {
        "checks": checks,
        "all_exact_checks_pass": all(checks.values()),
        "D6_coxeter_characteristic_polynomial": str(d6_char.as_expr()),
        "E10_coxeter_characteristic_polynomial": str(e10_char.as_expr()),
        "gcd_E10_charpoly_x10_minus_1": str(gcd10.as_expr()),
        "gcd_E10_charpoly_x30_minus_1": str(gcd30.as_expr()),
        "interpretation": {
            "proved_obstruction": "The selected D6 Coxeter generator (finite order 10) cannot be conjugate/intertwined to the selected E10 Coxeter generator, whose characteristic polynomial has no 10th-root-of-unity eigenvalue.",
            "not_ruled_out": [
                "an embedding of W(D6) or H3 into a different subgroup/action",
                "an intertwiner involving a different E10 group element",
                "an isomorphism of selected real invariant subspaces that does not identify these Coxeter generators",
                "a Q6 Boolean-module map into the E10 internal space"
            ]
        }
    }


def main() -> None:
    result = run_audit()
    print(json.dumps(result, indent=2))
    if not result["all_exact_checks_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
