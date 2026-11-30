"""Exact count and symmetry-orbit audit for the dodecahedron/icosahedron/Q6 bridge."""
from fractions import Fraction
import itertools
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


def _phi_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def _phi_mul(x, y):
    """Multiply a+b*phi in Z[phi], using phi**2 = phi+1."""
    a, b = x
    c, d = y
    return (a*c + b*d, a*d + b*c + b*d)


def _phi_sign(x):
    """Exact sign of a+b*phi, phi=(1+sqrt(5))/2; no floating point."""
    a, b = x
    y, z = 2*a + b, b  # sign(a+b*phi) = sign(y+z*sqrt(5))
    if z == 0:
        return (y > 0) - (y < 0)
    if y == 0:
        return (z > 0) - (z < 0)
    if y > 0 and z > 0:
        return 1
    if y < 0 and z < 0:
        return -1
    if y > 0 and z < 0:
        return 1 if y*y > 5*z*z else (-1 if y*y < 5*z*z else 0)
    return 1 if 5*z*z > y*y else (-1 if 5*z*z < y*y else 0)


def _phi_det3(matrix):
    """Exact determinant of a 3x3 matrix over Z[phi]."""
    def p(x, y, z):
        return _phi_mul(_phi_mul(x, y), z)
    terms = (
        p(matrix[0][0], matrix[1][1], matrix[2][2]),
        p(matrix[0][1], matrix[1][2], matrix[2][0]),
        p(matrix[0][2], matrix[1][0], matrix[2][1]),
        tuple(-v for v in p(matrix[0][2], matrix[1][1], matrix[2][0])),
        tuple(-v for v in p(matrix[0][1], matrix[1][0], matrix[2][2])),
        tuple(-v for v in p(matrix[0][0], matrix[1][2], matrix[2][1])),
    )
    return (sum(term[0] for term in terms),
            sum(term[1] for term in terms))


def icosahedral_signed_axis_group():
    """Exact proper icosahedral action on six oriented antipodal axes.

    Coordinates and Gram signs are computed in Z[phi], not by floating-point
    rotation recovery. A signed permutation is accepted iff it preserves all
    pairwise inner-product signs and has positive orientation on one basis
    triple. Since all six vectors have equal norm and pairwise dot products
    are +/-phi, these conditions preserve the full Gram matrix exactly.
    """
    # One representative from each antipodal pair of icosahedron vertices.
    # Each coordinate is stored as (a,b) for a+b*phi.
    vertices = (
        ((0, 0), (1, 0), (0, 1)),
        ((0, 0), (1, 0), (0, -1)),
        ((1, 0), (0, 1), (0, 0)),
        ((1, 0), (0, -1), (0, 0)),
        ((0, 1), (0, 0), (1, 0)),
        ((0, 1), (0, 0), (-1, 0)),
    )

    def dot_sign(i, j):
        value = (0, 0)
        for x, y in zip(vertices[i], vertices[j]):
            value = _phi_add(value, _phi_mul(x, y))
        return _phi_sign(value)

    gram_sign = tuple(tuple(dot_sign(i, j) for j in range(6))
                      for i in range(6))
    basis = (0, 2, 4)
    source = [[vertices[i][row] for i in basis] for row in range(3)]
    source_orientation = _phi_sign(_phi_det3(source))
    group = set()

    for permutation in itertools.permutations(range(6)):
        for signs in itertools.product((1, -1), repeat=6):
            if any(
                signs[i] * signs[j] * gram_sign[i][j]
                != gram_sign[permutation[i]][permutation[j]]
                for i in range(6) for j in range(i + 1, 6)
            ):
                continue
            image_basis = [
                [tuple(signs[col] * value
                       for value in vertices[permutation[col]][row])
                 for col in basis]
                for row in range(3)
            ]
            if _phi_sign(_phi_det3(image_basis)) != source_orientation:
                continue
            group.add((tuple(permutation), tuple(signs)))

    if len(group) != 60:
        raise AssertionError(
            f"exact proper icosahedral signed-axis group has order {len(group)}, expected 60"
        )
    return group


def square_orbit_sizes_under_signed_icosahedral_action():
    group=icosahedral_signed_axis_group()
    unseen=q6_square_faces(); sizes=[]
    while unseen:
        face=next(iter(unseen)); orbit=set()
        for p,s in group:
            varying,fixed=face
            nv=frozenset(p[i] for i in varying)
            nf=tuple(sorted((p[i],bit if s[i]==1 else 1-bit) for i,bit in fixed))
            orbit.add((nv,nf))
        sizes.append(len(orbit)); unseen.difference_update(orbit)
    return tuple(sorted(sizes))

def signed_symmetry_audit():
    sizes=square_orbit_sizes_under_signed_icosahedral_action()
    return {"signed_icosahedral_group_order":len(icosahedral_signed_axis_group()),
            "q6_square_count":len(q6_square_faces()),"square_orbit_sizes":sizes,
            "orbit_size_histogram":{n:sizes.count(n) for n in sorted(set(sizes))},
            "signed_action_transitive_on_squares":len(sizes)==1}


def flag_normalized_taylor_data():
    """Exact quadratic model from a uniform flag atom and equal curvature axiom.

    The normalized counting measure assigns mass 1/120 to each of the 120
    dodecahedral flags. The model postulates that both initial linear response
    and constant second derivative equal this single-flag mass. This is an
    explicit constitutive assumption, not a consequence of flag counting.
    """
    n_flags = platonic_flag_counts()[0]
    atom = Fraction(1, n_flags)
    f0, first_derivative, second_derivative = Fraction(1,2), atom, atom
    coefficients = (f0, first_derivative, second_derivative / 2)
    return {
        "flag_count": n_flags,
        "single_flag_mass": atom,
        "f0": f0,
        "first_derivative_at_zero": first_derivative,
        "second_derivative": second_derivative,
        "polynomial_coefficients": coefficients,
        "polynomial_values_at_0_1_2": tuple(
            evaluate(coefficients, x) for x in (0,1,2)
        ),
        "second_forward_difference": second_derivative,
        "assumption_status": "CONDITIONAL: equal linear response and curvature per flag atom",
    }


def forward_difference(coefficients, x):
    return evaluate(coefficients, x+1) - evaluate(coefficients, x)


def second_forward_difference(coefficients, x):
    return forward_difference(coefficients, x+1) - forward_difference(coefficients, x)


def flag_count_identifiability_audit():
    """Show exactly what 120 equiprobable flags do and do not determine.

    The same 120-point probability space supports observables with different
    second differences. Thus cardinality/uniform measure alone cannot fix
    the curvature law; an observable and a geometric update operator are
    additional data.
    """
    n = platonic_flag_counts()[0]
    atom = Fraction(1, n)
    domain = range(5)
    zero = tuple(Fraction(0) for _ in domain)
    unit_curvature = tuple(Fraction(k*(k-1), 2*n) for k in domain)
    arbitrary_curvature = tuple(Fraction(7*k*(k-1), 2*n) for k in domain)
    return {
        "flag_count": n,
        "uniform_atom_mass": atom,
        "zero_observable_second_differences":
            tuple(second_forward_difference((Fraction(0),)*3, k) for k in range(3)),
        "unit_curvature_sequence": unit_curvature,
        "unit_curvature_second_differences":
            tuple(unit_curvature[k+2]-2*unit_curvature[k+1]+unit_curvature[k]
                  for k in range(3)),
        "sevenfold_curvature_sequence": arbitrary_curvature,
        "sevenfold_curvature_second_differences":
            tuple(arbitrary_curvature[k+2]-2*arbitrary_curvature[k+1]+arbitrary_curvature[k]
                  for k in range(3)),
        "conclusion": "flag count fixes atom mass only; curvature needs an observable and update law",
    }


def dodecahedral_flag_coxeter_audit(tol=1e-8):
    """Enumerate the 120 flags as the finite Coxeter group H3=[5,3].

    The three involutions r0,r1,r2 change respectively vertex, edge, face
    in a flag. Their simple-root Gram matrix has off-diagonal entries
    -cos(pi/5), -cos(pi/3), and 0. Enumeration is floating-point with
    tolerance; it is a computational Coxeter realization, not an exact
    Q(sqrt(5)) certificate.
    """
    import numpy as np
    from collections import deque, Counter
    gram=np.array([[1.0,-np.cos(np.pi/5),0.0],
                   [-np.cos(np.pi/5),1.0,-0.5],
                   [0.0,-0.5,1.0]])
    roots=np.linalg.cholesky(gram).T
    reflections=[]
    for i in range(3):
        v=roots[:,i]
        reflections.append(np.eye(3)-2.0*np.outer(v,v))
    def key(M):
        return tuple(np.round(M,8).ravel())
    identity=np.eye(3)
    matrices={key(identity):identity}
    frontier=[identity]
    while frontier:
        M=frontier.pop()
        for R in reflections:
            N=M@R
            k=key(N)
            if k not in matrices:
                matrices[k]=N
                frontier.append(N)
    elements=list(matrices.values())
    index={key(M):i for i,M in enumerate(elements)}
    generators=[
        [index[key(M@R)] for M in elements]
        for R in reflections
    ]
    # Cayley graph shortest-path shells from the identity flag.
    root=index[key(identity)]
    distances=[None]*len(elements)
    distances[root]=0
    queue=deque([root])
    while queue:
        u=queue.popleft()
        for perm in generators:
            v=perm[u]
            if distances[v] is None:
                distances[v]=distances[u]+1
                queue.append(v)
    shells=Counter(distances)
    shell_sequence=tuple(shells[k] for k in range(max(shells)+1))
    second_shell_difference=tuple(
        shell_sequence[k+2]-2*shell_sequence[k+1]+shell_sequence[k]
        for k in range(len(shell_sequence)-2)
    )
    # Verify Coxeter orders numerically at the matrix level.
    def matrix_order(A, order):
        return np.allclose(np.linalg.matrix_power(A,order),np.eye(3),atol=tol)
    coxeter_relations={
        "r0_squared":matrix_order(reflections[0],2),
        "r1_squared":matrix_order(reflections[1],2),
        "r2_squared":matrix_order(reflections[2],2),
        "(r0r1)^5":matrix_order(reflections[0]@reflections[1],5),
        "(r1r2)^3":matrix_order(reflections[1]@reflections[2],3),
        "(r0r2)^2":matrix_order(reflections[0]@reflections[2],2),
    }
    return {
        "flag_count":len(elements),
        "generator_permutation_degrees":tuple(len(set(p)) for p in generators),
        "generator_involutions":tuple(all(p[p[i]]==i for i in range(len(p))) for p in generators),
        "coxeter_relations":coxeter_relations,
        "connected":all(x is not None for x in distances),
        "diameter":max(distances),
        "shell_sizes":shell_sequence,
        "shell_second_differences":second_shell_difference,
        "constant_shell_curvature_1_over_120":
            all(x==Fraction(1,120) for x in second_shell_difference),
        "arithmetic":"FLOATING_POINT_Coxeter_H3_realization",
    }
