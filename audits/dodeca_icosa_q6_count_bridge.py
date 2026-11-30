"""Exact count and symmetry-orbit audit for the dodecahedron/icosahedron/Q6 bridge."""
from fractions import Fraction
from itertools import combinations, product
from math import comb

def platonic_flag_counts():
    return 120, 120

def q6_square_count():
    return comb(6, 2) * 2**4

def interpolate_quadratic():
    a, b, c = Fraction(1, 2), Fraction(1, 120), Fraction(1, 240)
    assert a + 4*b + 16*c == Fraction(3, 5)
    assert a + 6*b + 36*c == Fraction(7, 10)
    return a, b, c

def evaluate(coefficients, x):
    a, b, c = coefficients
    return a + b*x + c*x*x

def _mobius(a, b, c, d, point):
    if point is None:
        return None if c % 5 == 0 else (a * pow(c, -1, 5)) % 5
    den, num = (c*point+d) % 5, (a*point+b) % 5
    return None if den == 0 else (num * pow(den, -1, 5)) % 5

def _perm_from_matrix(matrix):
    points = (None, 0, 1, 2, 3, 4)
    index = {p:i for i,p in enumerate(points)}
    a,b,c,d = matrix
    return tuple(index[_mobius(a,b,c,d,p)] for p in points)

def _compose(p, q):
    return tuple(p[q[i]] for i in range(6))

def icosahedral_axis_permutation_group():
    generators = (_perm_from_matrix((1,1,0,1)), _perm_from_matrix((0,4,1,0)))
    identity = tuple(range(6))
    group, frontier = {identity}, [identity]
    while frontier:
        current = frontier.pop()
        for generator in generators:
            candidate = _compose(generator, current)
            if candidate not in group:
                group.add(candidate)
                frontier.append(candidate)
    return group

def q6_square_faces():
    faces = set()
    for varying in combinations(range(6), 2):
        remaining = [i for i in range(6) if i not in varying]
        for bits in product((0,1), repeat=4):
            faces.add((frozenset(varying), tuple(zip(remaining,bits))))
    return faces

def _act_on_square(face, permutation):
    varying, fixed = face
    return (frozenset(permutation[i] for i in varying),
            tuple(sorted((permutation[i], bit) for i,bit in fixed)))

def square_orbit_sizes_under_axis_permutations():
    group, unseen = icosahedral_axis_permutation_group(), q6_square_faces()
    sizes = []
    while unseen:
        representative = next(iter(unseen))
        orbit = {_act_on_square(representative,g) for g in group}
        sizes.append(len(orbit))
        unseen.difference_update(orbit)
    return tuple(sorted(sizes))

def symmetry_audit():
    group = icosahedral_axis_permutation_group()
    sizes = square_orbit_sizes_under_axis_permutations()
    return {"axis_group_order":len(group), "q6_square_count":len(q6_square_faces()),
            "square_orbit_sizes":sizes,
            "orbit_size_histogram":{n:sizes.count(n) for n in sorted(set(sizes))},
            "unsigned_axis_action_transitive_on_squares":len(sizes)==1,
            "scope":"unsigned coordinate-permutation action only; signed lift not audited"}

def count_level_rewrite():
    dodeca_flags, icosa_flags = platonic_flag_counts()
    squares, (a,b,c) = q6_square_count(), interpolate_quadratic()
    return {"dodecahedron_flags":dodeca_flags, "icosahedron_flags":icosa_flags,
            "q6_squares":squares, "two_sheet_count_matches":2*dodeca_flags==squares,
            "coefficients":(a,b,c),
            "rewrite_matches_counts":b==Fraction(1,dodeca_flags) and c==Fraction(1,squares),
            "spectral_values":tuple(evaluate((a,b,c),x) for x in (0,4,6)),
            "geometric_map_proved":False}

if __name__ == "__main__":
    print(count_level_rewrite())
    print(symmetry_audit())
