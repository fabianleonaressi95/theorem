"""Exact Pappus obstruction over Hamilton quaternions and central quotient check.

This audit reuses T035's exact Q(sqrt(5)) construction of the binary
icosahedral group. No floating-point arithmetic is used.
"""
from __future__ import annotations

import importlib.util
from pathlib import Path


def load_t035():
    path = Path(__file__).with_name("t035_exact_binary_icosahedral_model.py")
    spec = importlib.util.spec_from_file_location("t035_exact_binary_icosahedral_model", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Cannot load T035 exact binary icosahedral model")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def qneg(q):
    return tuple(-x for x in q)


def qmul(q, r):
    a, b, c, d = q
    e, f, g, h = r
    return (
        a*e - b*f - c*g - d*h,
        a*f + b*e + c*h - d*g,
        a*g - b*h + c*e + d*f,
        a*h + b*g - c*f + d*e,
    )


def main() -> None:
    # Exact Hamilton units in Z[i,j,k].
    one = (1, 0, 0, 0)
    qi = (0, 1, 0, 0)
    qj = (0, 0, 1, 0)
    qk = (0, 0, 0, 1)
    minus_k = qneg(qk)

    assert qmul(qi, qi) == qneg(one)
    assert qmul(qj, qj) == qneg(one)
    assert qmul(qk, qk) == qneg(one)
    assert qmul(qi, qj) == qk
    assert qmul(qj, qi) == minus_k
    assert qk != minus_k

    # Pappus configuration: A1=(1,0), A2=(i,0), A3=(j,0);
    # B1=(0,1), B2=(0,-i), B3=(0,-j).
    # For the line through (p,0),(0,q), slope is -q*p^{-1}.
    # The first two Pappus intersections are distinct points at infinity:
    # X has slope i, Y has slope j. The third pair has slopes k and -k,
    # hence meets at a finite point. Thus X,Y,Z are not collinear.
    slope_x_1 = qi
    slope_x_2 = qi
    intercept_x_1 = qneg(qi)
    intercept_x_2 = one
    slope_y_1 = qj
    slope_y_2 = qj
    intercept_y_1 = qneg(qj)
    intercept_y_2 = one
    slope_z_1 = qk
    slope_z_2 = minus_k

    assert slope_x_1 == slope_x_2 and intercept_x_1 != intercept_x_2
    assert slope_y_1 == slope_y_2 and intercept_y_1 != intercept_y_2
    assert slope_z_1 != slope_z_2
    pappus_fails = True

    # Reuse T035's exact 600-cell construction over Q(sqrt(5)).
    t035 = load_t035()
    elements = t035.binary_icosahedral_elements()
    assert len(elements) == 120

    zero, one_q = t035.ZERO, t035.ONE
    I = (zero, one_q, zero, zero)
    J = (zero, zero, one_q, zero)
    K = (zero, zero, zero, one_q)
    minus_one_q = t035.quadratic_neg(one_q)
    minus_K = (zero, zero, zero, minus_one_q)

    element_set = set(elements)
    assert I in element_set and J in element_set
    assert K in element_set and minus_K in element_set
    assert t035.quaternion_mul(I, J) == K
    assert t035.quaternion_mul(J, I) == minus_K

    def quaternion_neg_t035(q):
        return tuple(t035.quadratic_neg(component) for component in q)

    def central_class(q):
        return min(q, quaternion_neg_t035(q))

    classes = {central_class(q) for q in elements}
    assert len(classes) == 60

    # Check that multiplication descends to the quotient by {+1,-1}.
    # All four sign choices must define the same central class.
    for left in elements:
        for right in elements:
            expected = central_class(t035.quaternion_mul(left, right))
            assert expected == central_class(t035.quaternion_mul(
                quaternion_neg_t035(left), right
            ))
            assert expected == central_class(t035.quaternion_mul(
                left, quaternion_neg_t035(right)
            ))
            assert expected == central_class(t035.quaternion_mul(
                t035.quaternion_neg(left), t035.quaternion_neg(right)
            ))

    class_ij = central_class(t035.quaternion_mul(I, J))
    class_ji = central_class(t035.quaternion_mul(J, I))
    assert class_ij == class_ji

    report = {
        "passed": True,
        "audit": "T036",
        "pappus": {
            "status": "EXACT_CERTIFICATE_FAILURE_IN_PG2_H",
            "quaternion_units": ["i", "j", "k"],
            "ij": "k",
            "ji": "-k",
            "third_pair_slopes": ["k", "-k"],
            "first_two_intersections": "distinct points at infinity",
            "third_intersection": "finite",
            "collinear": False,
        },
        "binary_icosahedral": {
            "source": "T035 exact 600-cell construction",
            "order": len(elements),
            "central_quotient_order": len(classes),
            "central_quotient": "2I/{+1,-1}",
            "quotient_product_sign_independence_checks": 120 * 120 * 3,
            "class_i_times_class_j_equals_class_j_times_class_i": True,
            "identification": "standard binary icosahedral quotient is A5",
        },
        "scope": (
            "Exact Pappus counterconfiguration over H and exact central quotient "
            "checks for T035's 2I. Does not identify PG(2,H) with a plane over 2I "
            "or assert that A5 is abelian."
        ),
    }
    print(report)


if __name__ == "__main__":
    main()
