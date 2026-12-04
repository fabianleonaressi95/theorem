"""Exact local-link audit for the Q6 cubical 2-skeleton.

No numerical linear algebra is used: local links are reconstructed from
actual square incidences, rather than inserted from the expected answer.
"""
from itertools import combinations, product
from collections import defaultdict


def _axis_of_edge(a, b):
    changed = [i for i, (x, y) in enumerate(zip(a, b)) if x != y]
    assert len(changed) == 1
    return changed[0]


def _signed_direction(origin, neighbor):
    axis = _axis_of_edge(origin, neighbor)
    return (axis, 1 if neighbor[axis] > origin[axis] else -1)


def q6_two_skeleton():
    vertices = list(product((0, 1), repeat=6))
    edges = set()
    faces = set()
    edge_to_faces = defaultdict(set)
    vertex_link_edges = defaultdict(set)

    for v in vertices:
        for i in range(6):
            w = list(v)
            w[i] ^= 1
            edges.add(tuple(sorted((v, tuple(w)))))

    for free_axes in combinations(range(6), 2):
        fixed_axes = [i for i in range(6) if i not in free_axes]
        for fixed_values in product((0, 1), repeat=4):
            base = [0] * 6
            for i, value in zip(fixed_axes, fixed_values):
                base[i] = value
            corners = []
            for a, b in ((0, 0), (1, 0), (1, 1), (0, 1)):
                p = base.copy()
                p[free_axes[0]] = a
                p[free_axes[1]] = b
                corners.append(tuple(p))
            face = tuple(corners)
            faces.add(face)
            for k in range(4):
                e = tuple(sorted((corners[k], corners[(k + 1) % 4])))
                edge_to_faces[e].add(face)
            for k, v in enumerate(corners):
                axis_a = _axis_of_edge(v, corners[(k - 1) % 4])
                axis_b = _axis_of_edge(v, corners[(k + 1) % 4])
                vertex_link_edges[v].add(tuple(sorted((axis_a, axis_b))))

    return vertices, edges, faces, edge_to_faces, vertex_link_edges


def test_q6_two_skeleton_exact_counts_and_edge_pages():
    vertices, edges, faces, edge_to_faces, _ = q6_two_skeleton()
    assert (len(vertices), len(edges), len(faces)) == (64, 192, 240)
    assert set(map(len, edge_to_faces.values())) == {5}
    assert len(edge_to_faces) == 192


def test_every_vertex_link_is_complete_graph_k6_from_face_incidence():
    vertices, _, _, _, links = q6_two_skeleton()
    expected = set(combinations(range(6), 2))
    assert len(vertices) == 64
    assert all(links[v] == expected for v in vertices)
    assert len(expected) == 15


def grid_two_skeleton(n):
    """2-skeleton of the full [0,n]^6 cubical grid."""
    vertices = list(product(range(n + 1), repeat=6))
    edges = set()
    edge_to_faces = defaultdict(set)
    vertex_link_edges = defaultdict(set)
    for v in vertices:
        for axis in range(6):
            if v[axis] < n:
                w = list(v)
                w[axis] += 1
                edges.add(tuple(sorted((v, tuple(w)))))
    for axes in combinations(range(6), 2):
        fixed_axes = [i for i in range(6) if i not in axes]
        for fixed in product(range(n + 1), repeat=4):
            base = [0] * 6
            for i, value in zip(fixed_axes, fixed):
                base[i] = value
            for a in range(n):
                for b in range(n):
                    p00 = base.copy()
                    p00[axes[0]], p00[axes[1]] = a, b
                    p10 = p00.copy()
                    p10[axes[0]] += 1
                    p11 = p10.copy()
                    p11[axes[1]] += 1
                    p01 = p00.copy()
                    p01[axes[1]] += 1
                    corners = (tuple(p00), tuple(p10), tuple(p11), tuple(p01))
                    face = corners
                    for k in range(4):
                        e = tuple(sorted((corners[k], corners[(k + 1) % 4])))
                        edge_to_faces[e].add(face)
                    for k, v in enumerate(corners):
                        direction_a = _signed_direction(v, corners[(k - 1) % 4])
                        direction_b = _signed_direction(v, corners[(k + 1) % 4])
                        vertex_link_edges[v].add(tuple(sorted((direction_a, direction_b))))
    return vertices, edges, edge_to_faces, vertex_link_edges


def test_level_one_full_cube_grid_has_position_dependent_edge_pages():
    vertices, edges, edge_to_faces, _ = grid_two_skeleton(2)
    assert len(vertices) == 3**6
    assert len(edges) == 6 * 2 * 3**5
    assert len(edge_to_faces) == len(edges)
    assert {len(fs) for fs in edge_to_faces.values()} == set(range(5, 11))


def test_level_one_full_cube_grid_has_position_dependent_singular_links():
    vertices, edges, edge_to_faces, _ = grid_two_skeleton(2)
    assert (len(vertices), len(edges), sum(map(len, edge_to_faces.values())) // 4) == (
        729, 2916, 4860
    )
    page_counts = {len(fs) for fs in edge_to_faces.values()}
    assert min(page_counts) == 5
    assert max(page_counts) == 10
    assert page_counts == set(range(5, 11))


def test_fully_interior_grid_vertex_link_is_complete_six_partite():
    _, _, _, links = grid_two_skeleton(2)
    center = (1, 1, 1, 1, 1, 1)
    directions = {(axis, sign) for axis in range(6) for sign in (-1, 1)}
    expected = {
        tuple(sorted((a, b)))
        for a, b in combinations(directions, 2)
        if a[0] != b[0]
    }
    assert len(directions) == 12
    assert len(expected) == 60
    assert links[center] == expected



# ---------------------------------------------------------------------------
# Five-page book: finite-dimensional cochain / Maxwell transmission benchmark
# ---------------------------------------------------------------------------
import numpy as np


def five_page_book_complex(glued):
    """Return integer incidence matrices D0:C0->C1 and D1:C1->C2.

    Each page is an oriented square with boundary
    -spine + first_side + outer_edge + last_side.
    In the glued model the spine edge and its two endpoints are shared.
    In the decoupled model each page has its own copies.
    """
    if glued:
        d0 = np.zeros((16, 12), dtype=np.int64)
        d1 = np.zeros((5, 16), dtype=np.int64)
        for page in range(5):
            a, b = 2 + 2 * page, 3 + 2 * page
            first = 1 + 3 * page
            if page == 0:
                d0[0, 0], d0[0, 1] = -1, 1
            d0[first, 0], d0[first, a] = -1, 1
            d0[first + 1, a], d0[first + 1, b] = -1, 1
            d0[first + 2, b], d0[first + 2, 1] = -1, 1
            d1[page, 0] = -1
            d1[page, first:first + 3] = 1
        return d0, d1

    d0 = np.zeros((20, 20), dtype=np.int64)
    d1 = np.zeros((5, 20), dtype=np.int64)
    for page in range(5):
        v0, e0 = 4 * page, 4 * page
        for local_edge, (tail, head) in enumerate(((0, 1), (0, 2), (2, 3), (3, 1))):
            d0[e0 + local_edge, v0 + tail] = -1
            d0[e0 + local_edge, v0 + head] = 1
        d1[page, e0:e0 + 4] = (-1, 1, 1, 1)
    return d0, d1


def _symmetric_generalized_eigenvalues(stiffness, mass):
    """Eigenvalues of Kx=lambda Mx for positive diagonal M."""
    inv_sqrt = np.diag(1.0 / np.sqrt(np.diag(mass)))
    return np.linalg.eigvalsh(inv_sqrt @ stiffness @ inv_sqrt)


def test_five_page_book_glued_and_decoupled_cochain_complexes():
    d0g, d1g = five_page_book_complex(glued=True)
    d0d, d1d = five_page_book_complex(glued=False)
    assert np.array_equal(d1g @ d0g, np.zeros((5, 12), dtype=np.int64))
    assert np.array_equal(d1d @ d0d, np.zeros((5, 20), dtype=np.int64))
    assert (np.linalg.matrix_rank(d0g), np.linalg.matrix_rank(d1g)) == (11, 5)
    assert (np.linalg.matrix_rank(d0d), np.linalg.matrix_rank(d1d)) == (15, 5)
    # Both complexes are contractible: dim C1 = rank D0 + rank D1,
    # hence their first cohomology and harmonic 1-form kernel vanish.
    assert 16 == np.linalg.matrix_rank(d0g) + np.linalg.matrix_rank(d1g)
    assert 20 == np.linalg.matrix_rank(d0d) + np.linalg.matrix_rank(d1d)


def test_five_page_book_assembled_mass_and_decoupled_spectra():
    d0g, d1g = five_page_book_complex(glued=True)
    d0d, d1d = five_page_book_complex(glued=False)

    # P0 and P1 duplicate the shared spine endpoints/edge into page-local
    # copies. Their pullback masses sum the five local unit contributions.
    p0 = np.zeros((20, 12), dtype=np.int64)
    p1 = np.zeros((20, 16), dtype=np.int64)
    for page in range(5):
        p0[4 * page, 0] = 1
        p0[4 * page + 1, 1] = 1
        p0[4 * page + 2, 2 + 2 * page] = 1
        p0[4 * page + 3, 3 + 2 * page] = 1
        p1[4 * page, 0] = 1
        for local_edge in range(3):
            p1[4 * page + 1 + local_edge, 1 + 3 * page + local_edge] = 1

    # These are exact chain-map identities: vertex and edge traces must both
    # be identified for the glued differential to be inherited.
    assert np.array_equal(d0d @ p0, p1 @ d0g)
    assert np.array_equal(d1d @ p1, d1g)

    m0 = p0.T @ p0
    m1 = p1.T @ p1
    m2 = np.eye(5)
    assert np.array_equal(np.diag(m0), np.array([5, 5] + [1] * 10))
    assert np.array_equal(np.diag(m1), np.array([5] + [1] * 15))

    # Hodge 1-form stiffness for the stated cochain masses:
    # K1 = M1 D0 M0^{-1} D0^T M1 + D1^T M2 D1.
    k_glued = (
        m1 @ d0g @ np.linalg.inv(m0) @ d0g.T @ m1
        + d1g.T @ m2 @ d1g
    )
    ev_glued = _symmetric_generalized_eigenvalues(k_glued, m1)
    assert np.all(np.diag(m0) > 0) and np.all(np.diag(m1) > 0)
    assert np.all(ev_glued > 0)
    assert np.allclose(
        ev_glued,
        [1, 1, 1, 1, 2, 2] + [3] * 8 + [4, 4],
        atol=1e-10,
    )

    # Five independent unit-mass square pages: direct sum of five page
    # Hodge operators, not the glued complex.
    k_decoupled = d0d @ d0d.T + d1d.T @ d1d
    ev_decoupled = np.linalg.eigvalsh(k_decoupled)
    assert np.all(ev_decoupled > 0)
    assert np.allclose(ev_decoupled, [2] * 10 + [4] * 10, atol=1e-10)


def test_edge_only_penalty_is_not_the_glued_maxwell_domain():
    d0d, d1d = five_page_book_complex(glued=False)
    k_decoupled = d0d @ d0d.T + d1d.T @ d1d

    # Four constraints identify the five copies of the spine 1-cochain.
    b = np.zeros((4, 20))
    for page in range(1, 5):
        b[page - 1, 0] = 1
        b[page - 1, 4 * page] = -1

    # Q parametrizes the subspace with a single common spine-edge value.
    # It deliberately does not identify the duplicated spine vertices.
    q = np.zeros((20, 16))
    q[0, 0] = 1
    column = 1
    for page in range(5):
        for local_edge in range(1, 4):
            q[4 * page + local_edge, column] = 1
            column += 1
    gram = q.T @ q
    inv_sqrt_gram = np.diag(1.0 / np.sqrt(np.diag(gram)))
    constrained_limit = np.linalg.eigvalsh(
        inv_sqrt_gram @ (q.T @ k_decoupled @ q) @ inv_sqrt_gram
    )
    assert np.allclose(constrained_limit, [2] * 6 + [3] * 4 + [4] * 6)

    eta = 1.0e5
    k_penalty = k_decoupled + eta * (b.T @ b)
    ev_penalty = np.linalg.eigvalsh(k_penalty)
    # Four jump modes become stiff; the remaining 16 modes converge to the
    # edge-only constrained limit, which is not the correctly glued spectrum.
    assert np.count_nonzero(ev_penalty > 100.0) == 4
    assert np.allclose(ev_penalty[:16], constrained_limit, atol=2e-4)
    glued_spectrum = np.array([1, 1, 1, 1, 2, 2] + [3] * 8 + [4, 4])
    assert not np.allclose(constrained_limit, glued_spectrum)



def five_page_trace_maps_and_constraints():
    """Build local-to-glued maps and exact jump constraints in C0 and C1."""
    p0 = np.zeros((20, 12), dtype=np.int64)
    p1 = np.zeros((20, 16), dtype=np.int64)
    c0 = np.zeros((8, 20), dtype=np.int64)
    c1 = np.zeros((4, 20), dtype=np.int64)
    for page in range(5):
        # Local page vertices -> global glued vertices.
        p0[4 * page, 0] = 1
        p0[4 * page + 1, 1] = 1
        p0[4 * page + 2, 2 + 2 * page] = 1
        p0[4 * page + 3, 3 + 2 * page] = 1
        # Local page edges -> global glued edges.
        p1[4 * page, 0] = 1
        for local_edge in range(3):
            p1[4 * page + 1 + local_edge, 1 + 3 * page + local_edge] = 1
        if page:
            # Identify both spine endpoint values with page zero.
            c0[2 * (page - 1), 0] = 1
            c0[2 * (page - 1), 4 * page] = -1
            c0[2 * (page - 1) + 1, 1] = 1
            c0[2 * (page - 1) + 1, 4 * page + 1] = -1
            # Identify the spine-edge coefficient with page zero.
            c1[page - 1, 0] = 1
            c1[page - 1, 4 * page] = -1
    return p0, p1, c0, c1


def test_compatible_zero_and_one_cochain_trace_constraints():
    """Both trace kernels define the same quotient cochain complex."""
    d0g, d1g = five_page_book_complex(glued=True)
    d0d, d1d = five_page_book_complex(glued=False)
    p0, p1, c0, c1 = five_page_trace_maps_and_constraints()

    # Exact trace constraints: ker(C_k) = im(P_k), certified by
    # annihilation plus matching rank/nullity.
    assert np.array_equal(c0 @ p0, np.zeros((8, 12), dtype=np.int64))
    assert np.array_equal(c1 @ p1, np.zeros((4, 16), dtype=np.int64))
    assert np.linalg.matrix_rank(c0) == 8
    assert np.linalg.matrix_rank(c1) == 4
    assert np.linalg.matrix_rank(p0) == 12
    assert np.linalg.matrix_rank(p1) == 16
    assert 20 - np.linalg.matrix_rank(c0) == np.linalg.matrix_rank(p0)
    assert 20 - np.linalg.matrix_rank(c1) == np.linalg.matrix_rank(p1)

    # The quotient maps commute with both differentials. This is the
    # compatibility condition missing from an edge-only penalty.
    assert np.array_equal(d0d @ p0, p1 @ d0g)
    assert np.array_equal(d1d @ p1, d1g)

    # Induced local-unit masses and the adjoint are formed AFTER quotienting.
    m0 = p0.T @ p0
    m1 = p1.T @ p1
    m2 = np.eye(5)
    delta1 = np.linalg.solve(m0, d0g.T @ m1)
    k1 = m1 @ d0g @ delta1 + d1g.T @ m2 @ d1g
    ev = _symmetric_generalized_eigenvalues(k1, m1)
    expected = [1, 1, 1, 1, 2, 2] + [3] * 8 + [4, 4]
    assert np.allclose(ev, expected, atol=1e-10)

    # The mass-weighted codifferential is the adjoint of D0:
    # <D0 u,w>_M1 = <u,delta1 w>_M0 for arbitrary cochains.
    rng = np.random.default_rng(834)
    u = rng.normal(size=12)
    w = rng.normal(size=16)
    lhs = (d0g @ u) @ (m1 @ w)
    rhs = u @ (m0 @ (delta1 @ w))
    assert np.isclose(lhs, rhs, atol=1e-11)


def test_soft_edge_penalty_converges_after_exact_vertex_quotient():
    """Finite-dimensional penalty theorem with C0 already quotiented.

    The vertex trace is imposed exactly when constructing the quotient
    codifferential (hence K_glue). The remaining C1 trace is imposed by
    eta*C1.T*C1 on the decoupled edge-coordinate space.
    """
    d0g, d1g = five_page_book_complex(glued=True)
    p0, p1, c0, c1 = five_page_trace_maps_and_constraints()
    m0 = p0.T @ p0
    m1 = p1.T @ p1
    m2 = np.eye(5)
    delta1 = np.linalg.solve(m0, d0g.T @ m1)
    k_glued = m1 @ d0g @ delta1 + d1g.T @ m2 @ d1g

    # Minimum-norm left inverse of the local-copy injection. This defines
    # one symmetric nonnegative extension of the quotient form off ker(C1).
    left_inverse = np.linalg.solve(m1, p1.T)
    ambient_stiffness = left_inverse.T @ k_glued @ left_inverse
    assert np.allclose(ambient_stiffness, ambient_stiffness.T, atol=1e-12)

    target = np.array([1, 1, 1, 1, 2, 2] + [3] * 8 + [4, 4], dtype=float)
    for eta in (1.0e2, 1.0e3, 1.0e4):
        penalized = ambient_stiffness + eta * (c1.T @ c1)
        values = np.linalg.eigvalsh(penalized)
        assert np.allclose(values[:16], target, atol=1e-10)
        assert np.allclose(values[-4:], eta * np.array([1, 1, 1, 5]), atol=1e-9)
        # Four constraint-normal modes diverge; C1 C1^T has eigenvalues 1,1,1,5.
        assert np.count_nonzero(values > 10.0) == 4
        assert np.all(values[-4:] > 0.5 * eta)
\n    # The limiting constrained generalized problem is precisely the
    # quotient problem: P1.T A P1 = K_glue, P1.T P1 = M1.
    assert np.allclose(p1.T @ ambient_stiffness @ p1, k_glued, atol=1e-11)
    assert np.array_equal(c1 @ p1, np.zeros((4, 16), dtype=np.int64))
