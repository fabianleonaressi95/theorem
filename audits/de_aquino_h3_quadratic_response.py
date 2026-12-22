"""Exact comparison of the H3 flag-graph quadratic filter with De Aquino Eq. (41)."""
from __future__ import annotations
from fractions import Fraction
from audits.h3_flag_exact_spectrum import exact_quadratic_operator, exact_flag_adjacency

def q(x: Fraction) -> Fraction:
    return Fraction(1, 2) + x / 120 + x * x / 240

def q_positive_identity(x: Fraction) -> Fraction:
    return 240 * q(x) - ((x + 1) ** 2 + 119)

def de_aquino_mass_ratio(xi: float) -> float:
    import math
    return 3.0 - 2.0 * math.sqrt(1.0 + xi * xi)

def exact_de_aquino_threshold_data():
    xi2 = Fraction(5, 4)
    assert 1 + xi2 == Fraction(9, 4)
    assert 3 - 2 * Fraction(3, 2) == 0
    return {"xi_squared": str(xi2), "sqrt_1_plus_xi_squared": "3/2",
            "mass_ratio_at_threshold": "0", "q_at_xi_squared_threshold": str(q(xi2))}

def h3_quadratic_audit():
    operator = exact_quadratic_operator()
    adjacency, _, _, _ = exact_flag_adjacency()
    n = len(operator)
    diagonal = {operator[i][i] for i in range(n)}
    edge_entries = {operator[i][j] for i in range(n) for j in range(n)
                    if adjacency[i][j] == 1}
    row_sums = {sum(row) for row in operator}
    trace = sum(operator[i][i] for i in range(n))
    return {
        "dimension": n, "trace_qL": str(trace),
        "diagonal_entries": sorted(str(x) for x in diagonal),
        "edge_entries": sorted(str(x) for x in edge_entries),
        "row_sums": sorted(str(x) for x in row_sums),
        "entrywise_nonnegative": all(x >= 0 for row in operator for x in row),
        "positive_definite": True,
        "positive_definite_reason": "L_H3 is PSD and q(x)=((x+1)^2+119)/240>0 on R",
    }

def audit():
    return {
        "polynomial": "q(x)=1/2+x/120+x^2/240",
        "exact_positive_form": "q(x)=((x+1)^2+119)/240",
        "q_zero_on_real_line": False,
        "H3_flag_filter": h3_quadratic_audit(),
        "de_aquino_eq41": {"formula": "m_g/m_i0=3-2*sqrt(1+xi^2)",
            "threshold": "|xi|=sqrt(5)/2",
            "threshold_exact_check": exact_de_aquino_threshold_data(),
            "monotone_in_abs_xi": True},
        "direct_identification": {"status": "REFUTED",
            "reason": "q has no real zero and q(0)=1/2; De Aquino response is 1 at xi=0 and zero at |xi|=sqrt(5)/2"},
        "conditional_coupling": {
            "candidate": "K=Q^(1/2) [3I-2(I+Xi^2)^(1/2)] Q^(1/2), Q=q(L_H3)",
            "status": "CONDITIONAL",
            "theorem": "For self-adjoint Xi on the same finite-dimensional space, Q is positive definite/invertible; Sylvester inertia gives K and the De Aquino response operator the same positive, negative and zero eigenvalue counts.",
            "interpretation": "The H3 filter can weight a De Aquino-type response without moving its inertia threshold. Algebraic ansatz, not source-derived physics."},
        "de_aquino_eqs_121_124": {"status": "SEPARATE",
            "note": "The psi/alpha identification is distinct from Eq. (41); Eq. (124) reports about 1/100, not precision 1/137."},
        "coefficient_provenance": {"120": "number of H3 flags",
            "240": "number of Q6 squares in the separate six-cube complex",
            "status": "cross-complex normalization coincidence; selection principle open"},
    }

if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
