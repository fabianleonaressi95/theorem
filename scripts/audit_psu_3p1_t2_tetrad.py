"""Exact SymPy audit of the 3+1D PSU T^2 Weitzenboeck coframe."""
import sympy as sp


def build_components():
    t, l, x, y = sp.symbols("t l x y", real=True)
    r0, R, c1, c2 = sp.symbols("r0 R c1 c2", positive=True)
    r = sp.sqrt(r0**2 + l**2)
    N = sp.Function("N")(l)
    H1, H2 = c1 * r, c2 * (R + r)
    coords = (t, l, x, y)
    scales = (N, sp.Integer(1), H1, H2)
    dim = 4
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
    return l, r0, R, r, N, H1, H2, Gamma, torsion, curvature


def audit():
    l, r0, R, r, N, H1, H2, Gamma, torsion, curvature = build_components()
    rp = sp.diff(r, l)
    a1 = sp.simplify(rp / r)
    a2 = sp.simplify(rp / (R + r))
    a3 = sp.simplify(R * rp / (r * (R + r)))
    assert sp.simplify(a1 - a2 - a3) == 0
    assert sp.simplify(sp.diff(H1, l) / H1 - a1) == 0
    assert sp.simplify(sp.diff(H2, l) / H2 - a2) == 0
    assert sp.simplify(sp.diff(sp.log(H1 / H2), l) - a3) == 0

    expected = {
        (0, 0, 1): sp.diff(N, l) / N,
        (2, 2, 1): a1,
        (3, 3, 1): a2,
    }
    assert set(Gamma) == set(expected)
    assert all(sp.simplify(Gamma[k] - v) == 0 for k, v in expected.items())
    expected_torsion = {}
    for rho, _, _ in expected:
        q = expected[(rho, rho, 1)]
        expected_torsion[(rho, 1, rho)] = q
        expected_torsion[(rho, rho, 1)] = -q
    assert set(torsion) == set(expected_torsion)
    assert all(sp.simplify(torsion[k] - v) == 0 for k, v in expected_torsion.items())
    assert curvature == {}

    assert sp.simplify(r.subs(l, -l) - r) == 0
    assert sp.simplify(rp.subs(l, 0)) == 0
    for a in (a1, a2, a3):
        assert sp.simplify(a.subs(l, 0)) == 0
        assert sp.simplify(a.subs(l, -l) + a) == 0

    return {
        "dimension": 4,
        "spatial_topology": "T2",
        "connection_components": len(Gamma),
        "torsion_components_including_partners": len(torsion),
        "curvature_components_nonzero": len(curvature),
        "triplet_identity": "a1-a2-a3=0",
        "throat_rates": "a1(0)=a2(0)=a3(0)=0",
        "scope": "exact 3+1D diagonal T2 coframe; dynamics and Green boundary conditions open",
    }


if __name__ == "__main__":
    print(audit())
