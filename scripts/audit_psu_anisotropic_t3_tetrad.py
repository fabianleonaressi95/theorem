"""Exact component audit for a diagonal 4+1D T^3 Weitzenboeck coframe.

The model is ds^2=-N(l)^2dt^2+dl^2+sum_i H_i(l)^2 (dx^i)^2.
It is a product-torus ansatz, not yet the physical 3+1D PSU tetrad.
"""
import sympy as sp


def build_components():
    l = sp.symbols("l", real=True)
    N = sp.Function("N")(l)
    H = [sp.Function(f"H{i}")(l) for i in range(1, 4)]
    coords = [sp.Symbol("t"), l, *[sp.Symbol(f"x{i}") for i in range(1, 4)]]
    scales = [N, sp.Integer(1), *H]
    dim = 5
    e = sp.diag(*scales)
    einv = sp.diag(*[1 / s for s in scales])

    Gamma = {}
    for rho in range(dim):
        for nu in range(dim):
            for mu in range(dim):
                value = sp.simplify(sum(
                    einv[rho, a] * sp.diff(e[a, nu], coords[mu])
                    for a in range(dim)
                ))
                if value != 0:
                    Gamma[(rho, nu, mu)] = value

    torsion = {}
    for rho in range(dim):
        for mu in range(dim):
            for nu in range(dim):
                value = sp.simplify(
                    Gamma.get((rho, nu, mu), 0)
                    - Gamma.get((rho, mu, nu), 0)
                )
                if value != 0:
                    torsion[(rho, mu, nu)] = value

    curvature = {}
    for rho in range(dim):
        for sigma in range(dim):
            for mu in range(dim):
                for nu in range(dim):
                    value = (
                        sp.diff(Gamma.get((rho, sigma, nu), 0), coords[mu])
                        - sp.diff(Gamma.get((rho, sigma, mu), 0), coords[nu])
                    )
                    for lam in range(dim):
                        value += (
                            Gamma.get((rho, lam, mu), 0)
                            * Gamma.get((lam, sigma, nu), 0)
                            - Gamma.get((rho, lam, nu), 0)
                            * Gamma.get((lam, sigma, mu), 0)
                        )
                    value = sp.simplify(value)
                    if value != 0:
                        curvature[(rho, sigma, mu, nu)] = value
    return l, N, H, Gamma, torsion, curvature


def audit():
    l, N, H, Gamma, torsion, curvature = build_components()
    expected_gamma = {(0, 0, 1): sp.diff(N, l) / N}
    for i, Hi in enumerate(H, start=2):
        expected_gamma[(i, i, 1)] = sp.diff(Hi, l) / Hi
    assert Gamma == expected_gamma

    expected_torsion = {}
    for rho, _, _ in expected_gamma:
        q = expected_gamma[(rho, rho, 1)]
        expected_torsion[(rho, 1, rho)] = q
        expected_torsion[(rho, rho, 1)] = -q
    assert torsion == expected_torsion
    assert curvature == {}

    r, R = sp.symbols("r R", positive=True)
    A1 = 1 / r
    A2 = 1 / (R + r)
    A3 = R / (r * (R + r))
    assert sp.simplify(A1 - A2 - A3) == 0

    # d/dl log(H1/(H2 H3)) = A1-A2-A3 = 0 under the conditional map.
    q1, q2, q3 = sp.symbols("A1 A2 A3")
    assert sp.simplify(q1 - q2 - q3).subs(q1, q2 + q3) == 0

    return {
        "dimension": 5,
        "spacetime_signature": "(-,+,+,+,+)",
        "connection_components": len(Gamma),
        "torsion_components_including_antisymmetric_partners": len(torsion),
        "curvature_components_nonzero": len(curvature),
        "independent_rate_map": "H_i'/H_i=A_i (conditional)",
        "integrated_triplet_consequence": "H1/(H2*H3)=constant",
        "scope": "exact 4+1D product-torus coframe; physical 3+1D interpretation remains open",
    }


if __name__ == "__main__":
    print(audit())
