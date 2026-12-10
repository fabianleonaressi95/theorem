"""Exact symbolic audit of the controlled PSU radial-time tetrad block.

This is not a full four-dimensional PSU/toroidal teleparallel solution.
"""
import sympy as sp


def audit():
    t, l = sp.symbols("t l", real=True)
    N = sp.Function("N")(l)
    coords = (t, l)
    e = sp.diag(N, 1)
    einv = sp.diag(1 / N, 1)

    Gamma = {}
    for rho in range(2):
        for nu in range(2):
            for mu in range(2):
                value = sp.simplify(sum(
                    einv[rho, a] * sp.diff(e[a, nu], coords[mu])
                    for a in range(2)
                ))
                if value != 0:
                    Gamma[(rho, nu, mu)] = value
    assert Gamma == {(0, 0, 1): sp.diff(N, l) / N}

    # T is antisymmetric in its last two indices; store both signs.
    torsion = {}
    for rho in range(2):
        for mu in range(2):
            for nu in range(2):
                value = sp.simplify(
                    Gamma.get((rho, nu, mu), 0)
                    - Gamma.get((rho, mu, nu), 0)
                )
                if value != 0:
                    torsion[(rho, mu, nu)] = value
    expected_torsion = {
        (0, 1, 0): sp.diff(N, l) / N,
        (0, 0, 1): -sp.diff(N, l) / N,
    }
    assert torsion == expected_torsion

    curvature = {}
    for rho in range(2):
        for sigma in range(2):
            for mu in range(2):
                for nu in range(2):
                    value = (
                        sp.diff(Gamma.get((rho, sigma, nu), 0), coords[mu])
                        - sp.diff(Gamma.get((rho, sigma, mu), 0), coords[nu])
                    )
                    for lam in range(2):
                        value += (
                            Gamma.get((rho, lam, mu), 0)
                            * Gamma.get((lam, sigma, nu), 0)
                            - Gamma.get((rho, lam, nu), 0)
                            * Gamma.get((lam, sigma, mu), 0)
                        )
                    value = sp.simplify(value)
                    if value != 0:
                        curvature[(rho, sigma, mu, nu)] = value
    assert curvature == {}

    r, R = sp.symbols("r R", positive=True)
    A1, A2, A3 = 1 / r, 1 / (R + r), R / (r * (R + r))
    assert sp.simplify(A1 - A2 - A3) == 0
    assert sp.simplify(A1.subs(R, r / 2) / A2.subs(R, r / 2)) == 3
    assert sp.simplify(A2.subs(R, r / 2) / A3.subs(R, r / 2)) == 2

    return {
        "connection_nonzero": {"Gamma^t_(t l)": "N'(l)/N(l)"},
        "torsion_nonzero": {"T^t_(l t)": "N'(l)/N(l)"},
        "weizenboeck_curvature_components_nonzero": 0,
        "triplet_identity": "A1-A2-A3=0",
        "triplet_ratio_at_R_over_r_half": "3:2:1",
        "scope": "exact radial-time block only; no full PSU toroidal torsion scalar or Green kernel",
    }


if __name__ == "__main__":
    print(audit())
