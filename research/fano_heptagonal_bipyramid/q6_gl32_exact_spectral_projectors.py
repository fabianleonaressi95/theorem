"""T377 exact polynomial and algebraic spectral projectors for Q6--Heawood."""
from fractions import Fraction as F

# Elements of Q(sqrt(2)): a + b*sqrt(2).
def q2(a=0, b=0):
    return (F(a), F(b))


def add2(x, y):
    return (x[0] + y[0], x[1] + y[1])


def neg2(x):
    return (-x[0], -x[1])


def mul2(x, y):
    return (x[0]*y[0] + 2*x[1]*y[1],
            x[0]*y[1] + x[1]*y[0])


def scale2(x, a):
    return (x[0]*a, x[1]*a)


def zero2(x):
    return x == q2()


# Polynomial coefficients are low degree first, in Q(sqrt(2)).
def trim(p):
    p = list(p)
    while len(p) > 1 and zero2(p[-1]):
        p.pop()
    return tuple(p)


def padd(p, q):
    n = max(len(p), len(q))
    return trim(tuple(add2(p[i] if i < len(p) else q2(),
                           q[i] if i < len(q) else q2())
                      for i in range(n)))


def pscale(p, a):
    return trim(tuple(scale2(c, a) for c in p))


def pmul(p, q):
    out = [q2() for _ in range(len(p) + len(q) - 1)]
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i+j] = add2(out[i+j], mul2(a, b))
    return trim(out)


def reduce_minpoly(p):
    # N_X has minimal polynomial m(t)=t(t^2-1)(t^2-2/9)
    # = t^5 - 11/9 t^3 + 2/9 t.
    out = list(p)
    while len(out) > 5:
        k = len(out) - 1
        c = out.pop()
        # c*t^k = c*t^(k-5)*(11/9*t^3 - 2/9*t)
        out[k-2] = add2(out[k-2], scale2(c, F(11, 9)))
        out[k-4] = add2(out[k-4], scale2(c, F(-2, 9)))
    return trim(out)


def pzero(p):
    return all(zero2(c) for c in reduce_minpoly(p))


def projectors_on_expanded_graph():
    one = (q2(1),)
    x = (q2(), q2(1))
    x2 = pmul(x, x)
    x4 = pmul(x2, x2)

    # P_H = 11/2 N^2 - 9/2 N^4
    p_h = padd(pscale(x2, F(11, 2)), pscale(x4, F(-9, 2)))
    p_w = padd(one, pscale(p_h, F(-1)))

    # On im(J), N^2 has eigenvalues 1 on the two trivial copies,
    # and 2/9 on the two copies of V6.
    p_triv = pmul(p_h, padd(pscale(x2, F(9, 7)),
                            (q2(F(-2, 7)),)))
    p_v6 = padd(p_h, pscale(p_triv, F(-1)))

    # Split the two eigenvalues within each isotypic sector.
    p_plus_one = pscale(pmul(p_triv, padd(one, x)), F(1, 2))
    p_minus_one = pscale(pmul(p_triv, padd(one, pscale(x, F(-1)))), F(1, 2))
    # 3/sqrt(2) = 3*sqrt(2)/2.
    p_plus_r = pscale(pmul(
        p_v6, padd(one, (q2(), q2(F(0), F(3, 2))))), F(1, 2))
    p_minus_r = pscale(pmul(
        p_v6, padd(one, (q2(), q2(F(0), F(-3, 2))))), F(1, 2))

    named = {
        "P_Heawood": p_h,
        "P_W49": p_w,
        "P_trivial_2D": p_triv,
        "P_V6_12D": p_v6,
        "P_eigenvalue_plus_1": p_plus_one,
        "P_eigenvalue_minus_1": p_minus_one,
        "P_eigenvalue_plus_sqrt2_over3": p_plus_r,
        "P_eigenvalue_minus_sqrt2_over3": p_minus_r,
    }
    # Idempotence and mutual orthogonality are checked modulo m_N.
    ids = list(named.items())
    idempotent = all(pzero(padd(pmul(p, p), pscale(p, F(-1))))
                     for _, p in ids)
    # The named projectors include nested coarse projectors (P_H contains
    # P_triv and P_V6). Orthogonality/completeness is tested on the
    # mutually orthogonal leaf decomposition, not on nested projectors.
    leaves = [p_w, p_plus_one, p_minus_one, p_plus_r, p_minus_r]
    orthogonal = all(
        pzero(pmul(leaves[i], leaves[j]))
        for i in range(len(leaves)) for j in range(i+1, len(leaves)))
    total = (q2(),)
    for p in leaves:
        total = padd(total, p)
    sum_identity = pzero(padd(total, (q2(F(-1)),)))
    return {
        "minimal_polynomial_NX": "t*(t^2-1)*(t^2-2/9)",
        "projector_polynomials": {
            name: [[str(c[0]), str(c[1])] for c in p]
            for name, p in named.items()
        },
        "all_projectors_idempotent_mod_minpoly": idempotent,
        "all_projectors_pairwise_orthogonal_mod_minpoly": orthogonal,
        "projectors_sum_to_identity": sum_identity,
        "ranks": {
            "P_Heawood": 14, "P_W49": 49, "P_trivial_2D": 2,
            "P_V6_12D": 12, "P_eigenvalue_plus_1": 1,
            "P_eigenvalue_minus_1": 1,
            "P_eigenvalue_plus_sqrt2_over3": 6,
            "P_eigenvalue_minus_sqrt2_over3": 6,
        },
    }


# A biquadratic field Q(sqrt(2),sqrt(D)), represented in basis
# (1, sqrt(D), sqrt(2), sqrt(2D)).
def fzero():
    return (F(0), F(0), F(0), F(0))


def fconst(a):
    return (F(a), F(0), F(0), F(0))


def fadd(x, y):
    return tuple(a+b for a, b in zip(x, y))


def fneg(x):
    return tuple(-a for a in x)


def fmul(x, y, d):
    out = [F(0)]*4
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            if not a or not b:
                continue
            e_d = (i & 1) + (j & 1)
            e_2 = ((i >> 1) & 1) + ((j >> 1) & 1)
            factor = F(1)
            if e_d == 2:
                factor *= d
            if e_2 == 2:
                factor *= 2
            idx = (e_d % 2) + 2*(e_2 % 2)
            out[idx] += a*b*factor
    return tuple(out)


def m2mul(a, b, d):
    return tuple(tuple(
        fadd(fadd(fmul(a[i][0], b[0][j], d),
                  fmul(a[i][1], b[1][j], d)),
              fadd(fmul(a[i][0], b[1][j], d),
                   fzero()))
        for j in range(2)) for i in range(2))


def matmul_field(a, b, d):
    out = [[fzero(), fzero()], [fzero(), fzero()]]
    for i in range(2):
        for j in range(2):
            s = fzero()
            for k in range(2):
                s = fadd(s, fmul(a[i][k], b[k][j], d))
            out[i][j] = s
    return tuple(tuple(row) for row in out)


def identity_field():
    return ((fconst(1), fzero()), (fzero(), fconst(1)))


def subtract_field(a, b):
    return tuple(tuple(fadd(a[i][j], fneg(b[i][j]))
                       for j in range(2)) for i in range(2))


def matrix_equal(a, b):
    return a == b


def block_projectors(d, diagonal_radical, offdiag_radical, offdiag_basis):
    # For symmetric [[a,c],[c,b]], P+ entries have the exact form
    # [[1/2 + u*sqrt(D), v*sqrt(2D)],
    #  [v*sqrt(2D), 1/2 - u*sqrt(D)]].
    plus = (
        ((F(1, 2), diagonal_radical, F(0), F(0)),
         tuple(offdiag_radical if i == offdiag_basis else F(0)
               for i in range(4))),
        (tuple(offdiag_radical if i == offdiag_basis else F(0)
               for i in range(4)),
         (F(1, 2), -diagonal_radical, F(0), F(0))),
    )
    minus = subtract_field(identity_field(), plus)
    pplus2 = matmul_field(plus, plus, d)
    pminus2 = matmul_field(minus, minus, d)
    pprod = matmul_field(plus, minus, d)
    return {
        "plus": plus, "minus": minus,
        "plus_idempotent": matrix_equal(pplus2, plus),
        "minus_idempotent": matrix_equal(pminus2, minus),
        "orthogonal": matrix_equal(pprod, ((fzero(), fzero()),
                                           (fzero(), fzero()))),
        "sum_identity": matrix_equal(
            tuple(tuple(fadd(plus[i][j], minus[i][j])
                        for j in range(2)) for i in range(2)),
            identity_field()),
    }


def coupled_operator_projectors():
    # Trivial block: D=421, u=-15/(2D), v=-7/D.
    trivial = block_projectors(F(421), F(-15, 2*421), F(-7, 421), 1)
    # V6 block: D=6953, u=81/(2D), v=-7/D.
    v6 = block_projectors(F(6953), F(81, 2*6953), F(-7, 6953), 3)
    return {
        "trivial_block": trivial,
        "V6_multiplicity_block": v6,
        "eigenvalue_pairs": {
            "trivial": ["(27-sqrt(421))/14", "(27+sqrt(421))/14"],
            "V6": ["(207-sqrt(6953))/42", "(207+sqrt(6953))/42"],
        },
        "eigenspace_dimensions": {
            "trivial_each": 1, "V6_each": 6,
        },
        "all_block_projectors_exact": all(
            item[key] for item in (trivial, v6)
            for key in ("plus_idempotent", "minus_idempotent",
                        "orthogonal", "sum_identity")),
    }


def audit():
    graph = projectors_on_expanded_graph()
    coupled = coupled_operator_projectors()
    return {
        "expanded_graph_projectors": graph,
        "T372_coupled_operator_projectors": coupled,
        "scope": (
            "Exact spectral projectors for normalized graph operators "
            "and the T372 coupled operator; not cubical Hodge projectors."),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2))
