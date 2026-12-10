"""Exact symbolic audit of TEGR/GR field equations for the PSU T2 ansatz."""
import sympy as sp


def einstein_mixed(metric, coords):
    dim = len(coords)
    inverse = sp.simplify(metric.inv())
    gamma = {}
    for a in range(dim):
        for b in range(dim):
            for c in range(dim):
                value = sp.simplify(sum(
                    inverse[a, d] * (
                        sp.diff(metric[d, b], coords[c])
                        + sp.diff(metric[d, c], coords[b])
                        - sp.diff(metric[b, c], coords[d])
                    ) / 2
                    for d in range(dim)
                ))
                if value != 0:
                    gamma[a, b, c] = value

    ricci = {}
    for a in range(dim):
        for b in range(dim):
            value = 0
            for c in range(dim):
                value += (
                    sp.diff(gamma.get((c, a, b), 0), coords[c])
                    - sp.diff(gamma.get((c, a, c), 0), coords[b])
                )
                for d in range(dim):
                    value += (
                        gamma.get((c, a, b), 0) * gamma.get((d, c, d), 0)
                        - gamma.get((d, a, c), 0) * gamma.get((c, b, d), 0)
                    )
            ricci[a, b] = sp.simplify(value)

    scalar = sp.simplify(sum(
        inverse[a, b] * ricci[a, b]
        for a in range(dim) for b in range(dim)
    ))
    mixed = {}
    for a in range(dim):
        for b in range(dim):
            cov = sp.simplify(ricci[a, b] - metric[a, b] * scalar / 2)
            mixed[a, b] = sp.simplify(sum(
                inverse[a, c] * cov for c in range(dim)
            ))
    return mixed


def audit():
    t, l, x, y = sp.symbols("t l x y", real=True)
    r0, R, c1, c2 = sp.symbols("r0 R c1 c2", positive=True)
    N = sp.Function("N")(l)
    r = sp.sqrt(r0**2 + l**2)
    H1, H2 = c1 * r, c2 * (R + r)
    coords = (t, l, x, y)
    metric = sp.diag(-N**2, 1, H1**2, H2**2)
    G = einstein_mixed(metric, coords)

    A = sp.diff(N, l) / N
    B = sp.diff(H1, l) / H1
    C = sp.diff(H2, l) / H2
    expected = {
        (0, 0): sp.diff(B, l) + B**2 + sp.diff(C, l) + C**2 + B*C,
        (1, 1): A*(B+C) + B*C,
        (2, 2): sp.diff(A, l) + A**2 + sp.diff(C, l) + C**2 + A*C,
        (3, 3): sp.diff(A, l) + A**2 + sp.diff(B, l) + B**2 + A*B,
    }
    for key, value in expected.items():
        assert sp.simplify(G[key] - value) == 0

    closed_form = r0**2 / r**4 + 1 / (r * (R + r))
    assert sp.simplify(expected[(0, 0)] - closed_form) == 0
    assert sp.simplify(closed_form.subs(l, 0) -
                       (1/r0**2 + 1/(r0*(R+r0)))) == 0

    # G^t_t is independent of N: no lapse can turn this geometry into vacuum.
    assert sp.simplify(G[(0, 0)].diff(sp.diff(N, l))) == 0
    assert sp.simplify(G[(0, 0)].diff(N)) == 0

    kappa, p_l = sp.symbols("kappa p_l")
    reconstruction = (kappa*p_l - B*C)/(B+C)
    assert sp.simplify(reconstruction*(B+C) + B*C - kappa*p_l) == 0

    return {
        "mixed_einstein_components_checked": 4,
        "Gtt_closed_form": "r0**2/r**4 + 1/(r*(R+r))",
        "Gtt_strictly_positive_for_r0,R>0": True,
        "vacuum_compatible_for_any_lapse": False,
        "required_energy_density": "-Gtt/(8*pi*G) < 0",
        "lapse_reconstruction": "A=(8*pi*G*p_l-B*C)/(B+C), l!=0",
        "scope": "exact TEGR/GR geometry; matter closure remains open",
    }


if __name__ == "__main__":
    print(audit())
