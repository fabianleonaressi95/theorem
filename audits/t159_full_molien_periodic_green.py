#!/usr/bin/env python3
"""T159: exact period-60 Molien quasipolynomials and their T157 Green weighting.

Uses only the Python standard library. All Molien coefficients are integers;
the Green transfer arithmetic is exact in Q(sqrt(5)).
"""
from fractions import Fraction as F
import hashlib
import json

NUMERATORS = {
    "1": (0, 30),
    "2": (1, 11, 19, 29),
    "2'": (7, 13, 17, 23),
    "3": (2, 10, 12, 18, 20, 28),
    "3'": (6, 10, 14, 16, 20, 24),
    "4": (6, 8, 12, 14, 16, 18, 22, 24),
    "4'": (3, 9, 11, 13, 17, 19, 21, 27),
    "5": (4, 8, 10, 12, 14, 16, 18, 20, 22, 26),
    "6": (5, 7, 9, 11, 13, 15, 15, 17, 19, 21, 23, 25),
}
DIMS = {"1": 1, "2": 2, "2'": 2, "3": 3, "3'": 3,
        "4": 4, "4'": 4, "5": 5, "6": 6}
# Q(sqrt(5)): pair (a,b) represents a+b*sqrt(5).
ZERO = (F(0), F(0))

def qadd(x, y):
    return (x[0] + y[0], x[1] + y[1])

def qmul(x, y):
    return (x[0]*y[0] + 5*x[1]*y[1],
            x[0]*y[1] + x[1]*y[0])

def qdiv(x, y):
    den = y[0]*y[0] - 5*y[1]*y[1]
    if den == 0:
        raise ZeroDivisionError
    return ((x[0]*y[0] - 5*x[1]*y[1])/den,
            (x[1]*y[0] - x[0]*y[1])/den)

def qscale(x, n):
    return (x[0]*n, x[1]*n)

def qfmt(x):
    a, b = x
    if b == 0:
        return str(a)
    if a == 0:
        return f"{b}*sqrt(5)"
    sign = "+" if b > 0 else "-"
    return f"{a}{sign}{abs(b)}*sqrt(5)"

def cumulative_series(label, max_degree):
    # N_rho(t)/((1-t^12)(1-t^20)); repeated numerator degree 15
    # in the 6 representation is intentional and means coefficient 2.
    h = [0] * (max_degree + 1)
    for shift in NUMERATORS[label]:
        for a in range((max_degree - shift)//12 + 1):
            rem = max_degree - shift - 12*a
            for b in range(rem//20 + 1):
                h[shift + 12*a + 20*b] += 1
    B = []
    running = 0
    for value in h:
        running += value
        B.append(running)
    return h, B

def fit_residue(B, residue):
    # The exact third-difference recurrence starts at degree 178.
    # q=2,3,4 determine B(60q+r)=Aq^2+Bq+C; recurrence proves it
    # for every q>=2.
    y2, y3, y4 = (B[60*q + residue] for q in (2, 3, 4))
    A = F(y4 - 2*y3 + y2, 2)
    Bq = F(y3 - y2) - 5*A
    C = F(y2) - 4*A - 2*Bq
    return A, Bq, C

def audit():
    assert sum(DIMS[x]**2 for x in DIMS) == 120
    assert all(len(NUMERATORS[x]) == 2*DIMS[x] for x in DIMS)
    max_degree = 60*12 + 59
    series = {}
    cumulative = {}
    for label in NUMERATORS:
        h, B = cumulative_series(label, max_degree)
        series[label], cumulative[label] = h, B

    # Sym^m(C^2) has dimension m+1 and decomposes into the nine 2I-irrep
    # sectors with these covariant multiplicities.
    for m in range(max_degree + 1):
        assert sum(DIMS[label]*series[label][m] for label in NUMERATORS) == m+1

    # Exact rational-function identity:
    # (1-t^60)^3 F_rho(t) is a polynomial of degree <= 177, since
    # (1-t^60)^3/((1-t)(1-t^12)(1-t^20)) has degree 147
    # and every Molien numerator has degree <= 30.
    # Hence Delta_60^3 B_rho(m)=0 for m>=178.
    for label, B in cumulative.items():
        for m in range(178, max_degree + 1):
            previous_180 = B[m-180] if m >= 180 else 0\n            assert B[m] - 3*B[m-60] + 3*B[m-120] - previous_180 == 0

    residue_data = {}
    for label, B in cumulative.items():
        residue_data[label] = {}
        for r in range(60):
            A, Bq, C = fit_residue(B, r)
            assert A == F(15*DIMS[label])
            for q in range(2, 13):
                assert B[60*q+r] == A*q*q + Bq*q + C
            residue_data[label][str(r)] = {
                "q2": str(A), "q1": str(Bq), "q0": str(C)
            }

    # T157 Laplacian spectrum. Each transfer weight is 240*d/lambda.
    spectrum = [
        ("1", 1, ZERO),
        ("2", 2, (F(9), F(-3))),
        ("2'", 2, (F(9), F(3))),
        ("3", 3, (F(10), F(-2))),
        ("3'", 3, (F(10), F(2))),
        ("4", 4, (F(15), F(0))),
        ("4'", 4, (F(9), F(0))),
        ("5", 5, (F(12), F(0))),
        ("6", 6, (F(14), F(0))),
    ]
    transfers = {}
    for label, d, lam in spectrum:
        if lam != ZERO:
            transfers[label] = qdiv((F(240*d), F(0)), lam)

    weighted_profile = []
    for r in range(60):
        q2 = q1 = q0 = ZERO
        for label, transfer in transfers.items():
            coeff = residue_data[label][str(r)]
            q2 = qadd(q2, qmul(transfer, (F(coeff["q2"]), F(0))))
            q1 = qadd(q1, qmul(transfer, (F(coeff["q1"]), F(0))))
            q0 = qadd(q0, qmul(transfer, (F(coeff["q0"]), F(0))))
        assert q2 == (F(296080, 7), F(0))  # 3600 * 3701/315
        weighted_profile.append({
            "residue_mod_60": r,
            "q2": qfmt(q2),
            "q1": qfmt(q1),
            "q0": qfmt(q0),
        })

    canonical = json.dumps(residue_data, sort_keys=True, separators=(",", ":"))
    digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    return {
        "status": "PASS",
        "arithmetic": "integer Molien coefficients; exact Q(sqrt(5)) Green weights",
        "irreducibles": 9,
        "period": 60,
        "cumulative_quasipolynomial_valid_for": "m=60q+r, 0<=r<60, q>=2",
        "third_difference_identity": "B(m)-3B(m-60)+3B(m-120)-B(m-180)=0 for m>=178",
        "degreewise_dimension_decomposition": "sum_rho d_rho*b_(m,rho)=m+1",
        "molien_quadratic_coefficients": "A_rho=15*d_rho in q; equivalently d_rho/240 in m",
        "full_residue_table_sha256": digest,
        "residue_table": residue_data,
        "green_weighted_profile": weighted_profile,
        "green_transform": {
            "transfer": "T_rho=240*d_rho/lambda_rho for rho != 1",
            "q_quadratic_coefficient": "296080/7 = 3600*(3701/315)",
            "meaning": (
                "The q^2 coefficient recovers the T157 Green trace. "
                "The q and constant coefficients form nonconstant period-60 "
                "corrections; they are not identified with a Green kernel."
            ),
        },
        "scope": (
            "Exact eventual period-60 quasipolynomials for all nine Molien "
            "covariant cumulative counts and their T157-weighted profile. "
            "No degree-to-graph-distance identification, no full Molien "
            "Green-kernel identity, and no explanation of the comparison "
            "constant 1/2 is asserted."
        ),
    }

if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
