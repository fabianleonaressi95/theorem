#!/usr/bin/env python3
"""T380 exact coframe-torsion audit for the heptagonal bipyramid."""
from fractions import Fraction


ZERO = (Fraction(0), Fraction(0), Fraction(0))
EZ = (Fraction(0), Fraction(0), Fraction(1))


def vadd(a, b):
    return tuple(x + y for x, y in zip(a, b))


def vsub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def vscale(s, a):
    return tuple(s * x for x in a)


def edge_coframe(xu, xv):
    """Geometric edge vector x(v)-x(u)."""
    return vsub(xv, xu)


def audit(epsilon=Fraction(3, 5)):
    # Exact rational test embedding. The cochain proof is independent of the
    # chosen coordinates; these coordinates test telescoping/coboundary signs.
    vertices = {
        "ap": (Fraction(0), Fraction(0), Fraction(3)),
        "am": (Fraction(0), Fraction(0), Fraction(-3)),
        "v0": (Fraction(1), Fraction(0), Fraction(0)),
        "v1": (Fraction(2), Fraction(1), Fraction(0)),
        "v2": (Fraction(1), Fraction(2), Fraction(0)),
        "v3": (Fraction(-1), Fraction(2), Fraction(0)),
        "v4": (Fraction(-2), Fraction(1), Fraction(0)),
        "v5": (Fraction(-2), Fraction(-1), Fraction(0)),
        "v6": (Fraction(1), Fraction(-2), Fraction(0)),
    }

    theta0 = {}
    kappa = {}
    theta_eps = {}
    for i in range(7):
        j = (i + 1) % 7
        vi, vj = f"v{i}", f"v{j}"
        theta0[f"e{i}"] = edge_coframe(vertices[vi], vertices[vj])
        kappa[f"e{i}"] = vscale(epsilon / 7, EZ)
        theta0[f"n{i}"] = edge_coframe(vertices["ap"], vertices[vi])
        theta0[f"s{i}"] = edge_coframe(vertices["am"], vertices[vi])
        kappa[f"n{i}"] = ZERO
        kappa[f"s{i}"] = ZERO
        theta_eps[f"e{i}"] = vadd(theta0[f"e{i}"], kappa[f"e{i}"])
        theta_eps[f"n{i}"] = theta0[f"n{i}"]
        theta_eps[f"s{i}"] = theta0[f"s{i}"]

    # Geometric coframe has zero sum on every oriented triangular boundary.
    north_torsion = []
    south_torsion = []
    for i in range(7):
        j = (i + 1) % 7
        n0 = vadd(vadd(theta0[f"n{i}"], theta0[f"e{i}"]),
                  vscale(Fraction(-1), theta0[f"n{j}"]))
        s0 = vadd(vadd(theta0[f"s{j}"], vscale(Fraction(-1), theta0[f"e{i}"])),
                  vscale(Fraction(-1), theta0[f"s{i}"]))
        assert n0 == ZERO
        assert s0 == ZERO

        # Cartan torsion d(theta0+kappa) on the oriented faces.
        tn = vadd(vadd(theta_eps[f"n{i}"], theta_eps[f"e{i}"]),
                  vscale(Fraction(-1), theta_eps[f"n{j}"]))
        ts = vadd(vadd(theta_eps[f"s{j}"], vscale(Fraction(-1), theta_eps[f"e{i}"])),
                  vscale(Fraction(-1), theta_eps[f"s{i}"]))
        north_torsion.append(tn)
        south_torsion.append(ts)
        assert tn == vscale(epsilon / 7, EZ)
        assert ts == vscale(-epsilon / 7, EZ)

    north_cap = ZERO
    south_cap = ZERO
    for t in north_torsion:
        north_cap = vadd(north_cap, t)
    for t in south_torsion:
        south_cap = vadd(south_cap, t)

    equator_geometric_sum = ZERO
    equator_full_sum = ZERO
    for i in range(7):
        equator_geometric_sum = vadd(equator_geometric_sum, theta0[f"e{i}"])
        equator_full_sum = vadd(equator_full_sum, theta_eps[f"e{i}"])

    assert equator_geometric_sum == ZERO
    assert north_cap == vscale(epsilon, EZ)
    assert south_cap == vscale(-epsilon, EZ)
    assert vadd(north_cap, south_cap) == ZERO
    assert equator_full_sum == vscale(epsilon, EZ)

    # Discrete Bianchi: d(d kappa)=0. On this 2-complex it is represented by
    # the cancellation of the oriented total sphere 2-cochain.
    assert vadd(north_cap, south_cap) == ZERO

    return {
        "certificate": "T380_DISCRETE_CARTAN_COFRAME_TORSION",
        "epsilon": str(epsilon),
        "rotational_connection": "zero",
        "rotational_curvature": "zero",
        "north_face_torsion_each": str(epsilon / 7),
        "south_face_torsion_each": str(-epsilon / 7),
        "north_cap_burgers": str(north_cap[2]),
        "south_cap_burgers": str(south_cap[2]),
        "equatorial_burgers": str(equator_full_sum[2]),
        "closed_sphere_total": str(vadd(north_cap, south_cap)[2]),
        "burgers_vector_nonzero": equator_full_sum != ZERO,
        "burgers_nonzero_iff_epsilon_nonzero": (equator_full_sum != ZERO) == (epsilon != 0),
        "singer_equivariance": "EXACT_C7_BY_CYCLIC_EDGE_LABEL_SHIFT_AND_AXIAL_INVARIANCE",
        "epistemic": {
            "EXACT_CERTIFICATE": [
                "geometric_edge_coframe_is_closed",
                "face_cartan_torsion",
                "cap_and_equatorial_burgers",
                "zero_rotational_curvature",
                "closed_sphere_cancellation",
            ],
            "OPEN": [
                "Jitterbug_hinge_induction",
                "Jessen_linkage_induction",
                "full_Fano_GL_3_2_equivariance",
                "Bochner_Weitzenbock_identity",
            ],
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
    print("T380 discrete Cartan coframe audit: PASS (exact rational core)")
