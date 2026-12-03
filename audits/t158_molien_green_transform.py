#!/usr/bin/env python3
"""T158: exact Molien-leading-coefficient -> 600-cell Green transform.

Arithmetic is exact in Q(sqrt(5)).  The theorem has two ingredients:
(1) character Molien asymptotics give [m^2] B_rho(m)=d_rho/240 for every
    irreducible rho of 2I;
(2) for each nontrivial rho, multiply that coefficient by
    T_rho=240*d_rho/lambda_rho, where lambda_rho is the T157 Laplacian
    eigenvalue.  The sum is exactly tr(L^+)=3701/315.

This is a finite-dimensional linear functional, not a claim that the
full Molien quasipolynomial equals a graph Green kernel.
"""
from fractions import Fraction as F
import json

# Q(sqrt(5)) elements are pairs (a,b) representing a+b*sqrt(5).
Z = (F(0), F(0))
O = (F(1), F(0))

def add(x, y):
    return (x[0] + y[0], x[1] + y[1])

def neg(x):
    return (-x[0], -x[1])

def sub(x, y):
    return add(x, neg(y))

def mul(x, y):
    return (x[0]*y[0] + 5*x[1]*y[1],
            x[0]*y[1] + x[1]*y[0])

def div(x, y):
    den = y[0]*y[0] - 5*y[1]*y[1]
    if den == 0:
        raise ZeroDivisionError
    return ((x[0]*y[0] - 5*x[1]*y[1])/den,
            (x[1]*y[0] - x[0]*y[1])/den)

def scale(x, q):
    return (x[0]*q, x[1]*q)

def fmt(x):
    a, b = x
    if b == 0:
        return str(a)
    if a == 0:
        return f"{b}*sqrt(5)"
    sign = "+" if b > 0 else "-"
    return f"{a}{sign}{abs(b)}*sqrt(5)"

def audit():
    # T157 character column and Laplacian eigenvalues, in Q(sqrt(5)).
    # Rows: label, dimension d, lambda. The trivial row is the zero mode.
    rows = [
        ("1",  1, Z),
        ("2",  2, (F(9), F(-3))),
        ("2'", 2, (F(9), F(3))),
        ("3",  3, (F(10), F(-2))),
        ("3'", 3, (F(10), F(2))),
        ("4",  4, (F(15), F(0))),
        ("4'", 4, (F(9), F(0))),
        ("5",  5, (F(12), F(0))),
        ("6",  6, (F(14), F(0))),
    ]
    assert sum(d*d for _, d, _ in rows) == 120
    assert sum(d for _, d, _ in rows) == 30

    output = []
    total = Z
    for label, d, lam in rows:
        a = (F(d, 240), F(0))  # Molien cumulative quadratic coefficient
        if lam == Z:
            output.append({
                "irrep": label, "dimension": d,
                "molien_quadratic_coefficient": fmt(a),
                "laplacian_eigenvalue": "0",
                "transfer_weight": None,
                "green_contribution": None,
                "sector": "trivial zero mode; omitted from L+",
            })
            continue
        transfer = div((F(240*d), F(0)), lam)
        contribution = mul(a, transfer)
        assert contribution == div((F(d*d), F(0)), lam)
        total = add(total, contribution)
        output.append({
            "irrep": label, "dimension": d,
            "molien_quadratic_coefficient": fmt(a),
            "laplacian_eigenvalue": fmt(lam),
            "transfer_weight": fmt(transfer),
            "green_contribution": fmt(contribution),
            "sector": "nontrivial",
        })

    assert total == (F(3701,315), F(0))
    diagonal = div(total, (F(120), F(0)))
    assert diagonal == (F(3701,37800), F(0))

    # Explicitly verify the weighted sum is the T157 regular-representation
    # Green trace sum d_rho^2/lambda_rho, not merely a fitted decimal.
    direct = Z
    for _, d, lam in rows:
        if lam != Z:
            direct = add(direct, div((F(d*d),F(0)),lam))
    assert direct == total

    return {
        "status": "PASS",
        "arithmetic": "exact Q(sqrt(5))",
        "irreducible_sectors": len(rows),
        "sum_dimension_squares": 120,
        "molien_leading_coefficient": "d_rho/240 for every irrep",
        "transfer": "T_rho = 240*d_rho/lambda_rho, nontrivial sectors only",
        "green_trace_from_molien_coefficients": fmt(total),
        "green_trace_direct_from_t157_spectrum": fmt(direct),
        "green_diagonal": fmt(diagonal),
        "sectors": output,
        "scope": (
            "Exact linear-functional identity between the Molien quadratic "
            "coefficient vector and the T157 Green trace. It does not identify "
            "the full Molien quasipolynomial with a graph Green kernel, does "
            "not determine periodic/constant terms, and excludes the trivial "
            "zero mode from the Green pseudoinverse."
        ),
    }

if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
