"""Exact low-dimensional Artinian quotients for the barycentric Q6 link spheres.

For d>=1, K_d = Susp(sd(boundary Delta^d)).  Its rank-colour Artinian
reduction splits as B_d tensor Q[z]/(z^2).  This computes the actual
barycentric face ring, not the auxiliary cross-polytope ring.

The SymPy Groebner backend is currently capped at d<=3.  d=4,5 and all
primitive Hodge-Riemann signatures remain explicitly uncomputed.
"""
from __future__ import annotations

from itertools import combinations, product
import random


def _sympy():
    try:
        import sympy as sp
        return sp
    except ImportError as exc:
        raise RuntimeError("Install sympy>=1.12 to run exact barycentric algebra") from exc


def _base_groebner(d):
    sp = _sympy()
    faces = tuple(f for r in range(1, d + 1)
                  for f in combinations(range(d + 1), r))
    groups = {r: tuple(f for f in faces if len(f) == r)
              for r in range(1, d + 1)}
    eliminated = {groups[r][0] for r in groups}
    retained = tuple(f for f in faces if f not in eliminated)
    variables = sp.symbols("x0:" + str(len(retained)))
    variable_of = dict(zip(retained, variables))
    substitutions = {
        groups[r][0]: -sum(variable_of[f] for f in groups[r][1:])
        for r in groups
    }

    def x(face):
        return substitutions[face] if face in substitutions else variable_of[face]

    relations = [
        sp.expand(x(a) * x(b))
        for a, b in combinations(faces, 2)
        if not (set(a).issubset(b) or set(b).issubset(a))
    ]
    gb = sp.groebner(relations, *variables, order="grevlex", domain=sp.QQ)
    if not gb.is_zero_dimensional:
        raise ArithmeticError("rank-colour quotient is not Artinian")
    return gb, tuple(variables)


def _standard_monomials(gb, variables):
    leading = [p.LM(order=gb.order).exponents for p in gb.polys]
    bounds = []
    for i in range(len(variables)):
        pure = [m[i] for m in leading if m[i] and
                all(v == 0 for j, v in enumerate(m) if j != i)]
        if not pure:
            raise ArithmeticError("missing pure-power bound in initial ideal")
        bounds.append(min(pure))
    return tuple(
        tuple(e) for e in product(*(range(b) for b in bounds))
        if not any(all(a <= b for a, b in zip(m, e)) for m in leading)
    )


def _reduce_monomial(exponent, gb, variables):
    sp = _sympy()
    monomial = sp.prod(v ** p for v, p in zip(variables, exponent))
    remainder = gb.reduce(monomial)[1]
    return {tuple(m): c for m, c in
            sp.Poly(remainder, *variables, domain=sp.QQ).terms() if c}


def _multiply(element, linear, gb, variables, apex):
    sp = _sympy()
    exponent, zpower = element
    base = sp.prod(v ** p for v, p in zip(variables, exponent))
    polynomial = sp.Poly(sp.expand(base * (apex if zpower else 1) * linear),
                         apex, *variables, domain=sp.QQ)
    result = {}
    for monomial, coefficient in polynomial.terms():
        z = monomial[0]
        if z >= 2:
            continue
        for reduced, scalar in _reduce_monomial(monomial[1:], gb, variables).items():
            key = (reduced, z)
            result[key] = result.get(key, 0) + coefficient * scalar
    return {key: value for key, value in result.items() if value}


def _power_map(k, power, gb, variables, apex, bases, linear):
    sp = _sympy()
    source = bases[k]
    target = bases.get(k + power, ())
    target_index = {e: i for i, e in enumerate(target)}
    matrix = sp.zeros(len(target), len(source))
    for j, element in enumerate(source):
        current = {element: sp.Integer(1)}
        for _ in range(power):
            following = {}
            for old, coefficient in current.items():
                for new, scalar in _multiply(old, linear, gb, variables, apex).items():
                    following[new] = following.get(new, 0) + coefficient * scalar
            current = {e: c for e, c in following.items() if c}
        for element, coefficient in current.items():
            if element in target_index:
                matrix[target_index[element], j] = coefficient
    return matrix


def barycentric_link_artinian_data(dimension, seed=2):
    """Build the actual barycentric quotient and certify its HL ranks over Q."""
    if not 0 <= dimension <= 3:
        raise ValueError("the current exact Groebner backend is certified only for d<=3")
    sp = _sympy()
    N = dimension + 1
    if dimension == 0:
        return {
            "sphere_dimension": 0, "socle_degree": 1,
            "hilbert_vector": (1, 1),
            "hl_maps": ({"k": 0, "rank": 1, "source_dim": 1,
                         "target_dim": 1, "full_rank": True},),
            "hard_lefschetz_pass": True, "exact_field": "Q",
            "hodge_riemann_tested": False,
        }

    gb, variables = _base_groebner(dimension)
    base_monomials = _standard_monomials(gb, variables)
    base_by_degree = {}
    for monomial in base_monomials:
        base_by_degree.setdefault(sum(monomial), []).append(monomial)

    apex = sp.Symbol("z_apex")
    bases = {}
    for degree in range(N + 1):
        bases[degree] = tuple(
            [(m, 0) for m in base_by_degree.get(degree, ())]
            + [(m, 1) for m in base_by_degree.get(degree - 1, ())]
        )

    rng = random.Random(seed)
    coefficients = tuple(rng.randint(-3, 3) for _ in range(len(variables) + 1))
    if not any(coefficients):
        coefficients = (1,) + coefficients[1:]
    linear = sum(c * v for c, v in zip(coefficients[:-1], variables))
    linear += coefficients[-1] * apex

    maps = []
    for k in range(N // 2 + 1):
        power = N - 2 * k
        matrix = _power_map(k, power, gb, variables, apex, bases, linear)
        rank = int(matrix.rank())
        source_dim, target_dim = len(bases[k]), len(bases[N-k])
        maps.append({
            "k": k, "power": power, "rank": rank,
            "source_dim": source_dim, "target_dim": target_dim,
            "full_rank": rank == source_dim == target_dim,
        })

    return {
        "sphere_dimension": dimension, "socle_degree": N,
        "hilbert_vector": tuple(len(bases[k]) for k in range(N + 1)),
        "rank_colour_l_sop": tuple(
            "sum_{|F|=%d} x_F" % r for r in range(1, dimension + 1)
        ) + ("x_plus + x_minus",),
        "lefschetz_coefficients": coefficients,
        "hl_maps": tuple(maps),
        "hard_lefschetz_pass": all(m["full_rank"] for m in maps),
        "exact_field": "Q", "hodge_riemann_tested": False,
        "ring_description": "Artinian reduction of SR(Susp(sd(boundary Delta^d)))",
    }


def certify_barycentric_link_lefschetz(max_dimension=3):
    if not 0 <= max_dimension <= 3:
        raise ValueError("max_dimension must be between 0 and 3")
    records = tuple(barycentric_link_artinian_data(d)
                    for d in range(max_dimension + 1))
    return {
        "dimensions_computed": tuple(range(max_dimension + 1)),
        "records": records,
        "all_hard_lefschetz_pass": all(r["hard_lefschetz_pass"] for r in records),
        "hodge_riemann_tested": False,
        "dimensions_not_computed": tuple(range(max_dimension + 1, 6)),
        "limitation": (
            "Exact SymPy Groebner elimination is resource-intensive at d=4; "
            "d=4,5 and primitive Hodge-Riemann signatures remain open."
        ),
    }
