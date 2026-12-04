"""Simultaneous finite-dimensional trace penalty on the full five-page cochain complex.

The ambient complex is the direct sum of five page-local square complexes.
The quotient identifies both spine endpoint 0-cochains and the spine 1-cochain.
Faces are already page-distinct, so C2 has no jump constraint.
"""
import numpy as np


def _complex(glued):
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
        for edge, (tail, head) in enumerate(((0, 1), (0, 2), (2, 3), (3, 1))):
            d0[4 * page + edge, 4 * page + tail] = -1
            d0[4 * page + edge, 4 * page + head] = 1
        d1[page, 4 * page:4 * page + 4] = (-1, 1, 1, 1)
    return d0, d1


def _trace_data():
    p0 = np.zeros((20, 12), dtype=np.int64)
    p1 = np.zeros((20, 16), dtype=np.int64)
    c0 = np.zeros((8, 20), dtype=np.int64)
    c1 = np.zeros((4, 20), dtype=np.int64)
    for page in range(5):
        p0[4 * page, 0] = 1
        p0[4 * page + 1, 1] = 1
        p0[4 * page + 2, 2 + 2 * page] = 1
        p0[4 * page + 3, 3 + 2 * page] = 1
        p1[4 * page, 0] = 1
        for edge in range(3):
            p1[4 * page + edge + 1, 1 + 3 * page + edge] = 1
        if page:
            c0[2 * (page - 1), 0] = 1
            c0[2 * (page - 1), 4 * page] = -1
            c0[2 * (page - 1) + 1, 1] = 1
            c0[2 * (page - 1) + 1, 4 * page + 1] = -1
            c1[page - 1, 0] = 1
            c1[page - 1, 4 * page] = -1
    return p0, p1, c0, c1


def _generalized_spectrum(k, m):
    inv_sqrt = np.diag(1.0 / np.sqrt(np.diag(m)))
    return np.linalg.eigvalsh(inv_sqrt @ k @ inv_sqrt)


def _full_hodge_data():
    d0g, d1g = _complex(True)
    d0d, d1d = _complex(False)
    p0, p1, c0, c1 = _trace_data()
    p2 = np.eye(5, dtype=np.int64)
    c2 = np.zeros((0, 5), dtype=np.int64)

    m0, m1, m2 = p0.T @ p0, p1.T @ p1, p2.T @ p2
    # Coordinate stiffness matrices M_k Delta_k for the quotient Hodge Laplacian.
    k0 = d0g.T @ m1 @ d0g
    delta1 = np.linalg.solve(m0, d0g.T @ m1)
    k1 = m1 @ d0g @ delta1 + d1g.T @ m2 @ d1g
    delta2 = np.linalg.solve(m1, d1g.T @ m2)
    k2 = m2 @ d1g @ delta2

    p = np.zeros((45, 33), dtype=float)
    p[:20, :12] = p0
    p[20:40, 12:28] = p1
    p[40:45, 28:33] = p2
    c = np.zeros((12, 45), dtype=float)
    c[:8, :20] = c0
    c[8:12, 20:40] = c1
    k = np.zeros((33, 33), dtype=float)
    k[:12, :12] = k0
    k[12:28, 12:28] = k1
    k[28:33, 28:33] = k2
    m = np.zeros((33, 33), dtype=float)
    m[:12, :12] = m0
    m[12:28, 12:28] = m1
    m[28:33, 28:33] = m2
    return (d0g, d1g, d0d, d1d, p0, p1, c0, c1, p, c, k, m,
            (k0, k1, k2), (m0, m1, m2))


def test_full_complex_trace_quotient_is_a_chain_map_and_exact_kernel():
    d0g, d1g, d0d, d1d, p0, p1, c0, c1, p, c, *_ = _full_hodge_data()
    assert np.array_equal(d1g @ d0g, np.zeros((5, 12), dtype=np.int64))
    assert np.array_equal(d1d @ d0d, np.zeros((5, 20), dtype=np.int64))
    assert np.array_equal(d0d @ p0, p1 @ d0g)
    assert np.array_equal(d1d @ p1, d1g)
    assert np.array_equal(c0 @ p0, np.zeros((8, 12), dtype=np.int64))
    assert np.array_equal(c1 @ p1, np.zeros((4, 16), dtype=np.int64))
    assert np.linalg.matrix_rank(c0) == 8
    assert np.linalg.matrix_rank(c1) == 4
    assert np.linalg.matrix_rank(p0) == 12
    assert np.linalg.matrix_rank(p1) == 16
    assert np.linalg.matrix_rank(p) == 33
    assert np.linalg.matrix_rank(c) == 12
    assert np.allclose(c @ p, 0.0)
    assert 45 - np.linalg.matrix_rank(c) == np.linalg.matrix_rank(p)


def test_full_hodge_stiffnesses_are_mass_adjoint_and_have_expected_betti_kernels():
    *_, k_blocks, m_blocks = _full_hodge_data()
    spectra = [_generalized_spectrum(k, m) for k, m in zip(k_blocks, m_blocks)]
    # The five-page book is contractible: b0=1, b1=b2=0.
    assert np.count_nonzero(np.abs(spectra[0]) < 1e-10) == 1
    assert np.count_nonzero(np.abs(spectra[1]) < 1e-10) == 0
    assert np.count_nonzero(np.abs(spectra[2]) < 1e-10) == 0
    assert all(np.min(s) >= -1e-10 for s in spectra)
    assert all(np.all(np.isfinite(s)) for s in spectra)


def test_simultaneous_soft_penalty_recovers_full_quotient_hodge_spectrum():
    *_, p, c, k, m, k_blocks, m_blocks = _full_hodge_data()
    # R is a left inverse of the local-copy injection; A extends the quotient
    # Hodge form by zero on the Euclidean orthogonal complement of im(P).
    r = np.linalg.solve(m, p.T)
    a = r.T @ k @ r
    assert np.allclose(a, a.T, atol=1e-12)
    assert np.allclose(p.T @ a @ p, k, atol=1e-11)
    assert np.allclose(p.T @ p, m, atol=1e-12)
    assert np.allclose(c @ p, 0.0, atol=0.0)
    target = np.sort(np.concatenate([
        _generalized_spectrum(kk, mm) for kk, mm in zip(k_blocks, m_blocks)
    ]))
    # C0 and C1 constraints are softened simultaneously. There are no C2
    # jumps because each page has its own face and no face is identified.
    jump_slopes = np.linalg.eigvalsh(c @ c.T)
    assert np.allclose(jump_slopes, [1] * 9 + [5] * 3, atol=1e-12)
    for eta in (1.0e2, 1.0e3, 1.0e4):
        values = np.linalg.eigvalsh(a + eta * (c.T @ c))
        assert np.allclose(values[:33], target, atol=2e-9)
        assert np.allclose(values[33:], eta * np.array([1] * 9 + [5] * 3),
                           atol=2e-8)
        assert np.count_nonzero(values > 10.0) == 12



def _whitney_mass_data():
    """Assemble Euclidean cubical tensor-product Whitney masses on five unit squares."""
    d0g, d1g = _complex(True)
    p0, p1, c0, c1 = _trace_data()
    p2 = np.eye(5, dtype=np.int64)

    # 1D linear Whitney 0-form mass on [0, 1].
    m = np.array([[1.0 / 3.0, 1.0 / 6.0],
                  [1.0 / 6.0, 1.0 / 3.0]])
    # Vertex order (00, 10, 01, 11): tensor-product Q1 basis.
    m0_local = np.kron(m, m)

    # Edge order (bottom, left, top, right). The right edge is oriented
    # downward in _complex(), hence the negative off-diagonal vertical block.
    m1_local = np.zeros((4, 4))
    m1_local[np.ix_([0, 2], [0, 2])] = m
    m1_local[np.ix_([1, 3], [1, 3])] = np.array(
        [[1.0 / 3.0, -1.0 / 6.0],
         [-1.0 / 6.0, 1.0 / 3.0]]
    )
    # The unit 2-form basis is dx wedge dy, with unit L2 mass.
    m2_local = np.ones((1, 1))

    m0_dec = np.zeros((20, 20))
    m1_dec = np.zeros((20, 20))
    m2_dec = np.eye(5)
    for page in range(5):
        sl = slice(4 * page, 4 * page + 4)
        m0_dec[sl, sl] = m0_local
        m1_dec[sl, sl] = m1_local

    m_dec = np.zeros((45, 45))
    m_dec[:20, :20] = m0_dec
    m_dec[20:40, 20:40] = m1_dec
    m_dec[40:, 40:] = m2_dec

    p = np.zeros((45, 33))
    p[:20, :12] = p0
    p[20:40, 12:28] = p1
    p[40:45, 28:33] = p2
    c = np.zeros((12, 45))
    c[:8, :20] = c0
    c[8:12, 20:40] = c1

    # Geometric quotient masses are assembled by pullback, not by counting DOFs.
    m_q = p.T @ m_dec @ p
    m0_q, m1_q, m2_q = m_q[:12, :12], m_q[12:28, 12:28], m_q[28:, 28:]

    k0 = d0g.T @ m1_q @ d0g
    delta1 = np.linalg.solve(m0_q, d0g.T @ m1_q)
    k1 = m1_q @ d0g @ delta1 + d1g.T @ m2_q @ d1g
    delta2 = np.linalg.solve(m1_q, d1g.T @ m2_q)
    k2 = m2_q @ d1g @ delta2

    k = np.zeros((33, 33))
    k[:12, :12] = k0
    k[12:28, 12:28] = k1
    k[28:, 28:] = k2
    return (p, c, m_dec, m_q, k, (k0, k1, k2),
            (m0_q, m1_q, m2_q), (m0_local, m1_local, m2_local))


def _whitney_generalized_spectrum(stiffness, mass):
    """Symmetric reduction of K x = lambda M x for SPD M."""
    chol = np.linalg.cholesky(mass)
    left = np.linalg.solve(chol, stiffness)
    symmetric = np.linalg.solve(chol, left.T).T
    return np.linalg.eigvalsh(0.5 * (symmetric + symmetric.T))


def test_cubical_whitney_local_masses_are_geometric_and_positive():
    *_, local_masses = _whitney_mass_data()
    m0, m1, m2 = local_masses
    one_d = np.array([[1.0 / 3.0, 1.0 / 6.0],
                      [1.0 / 6.0, 1.0 / 3.0]])
    expected_m1 = np.array([
        [1.0 / 3.0, 0.0, 1.0 / 6.0, 0.0],
        [0.0, 1.0 / 3.0, 0.0, -1.0 / 6.0],
        [1.0 / 6.0, 0.0, 1.0 / 3.0, 0.0],
        [0.0, -1.0 / 6.0, 0.0, 1.0 / 3.0],
    ])
    assert np.allclose(m0, np.kron(one_d, one_d), atol=1e-14)
    assert np.allclose(m1, expected_m1, atol=1e-14)
    assert np.allclose(m2, [[1.0]], atol=1e-14)
    assert np.min(np.linalg.eigvalsh(m0)) > 0.0
    assert np.min(np.linalg.eigvalsh(m1)) > 0.0


def test_whitney_assembled_quotient_has_mass_adjoint_hodge_spectra():
    p, c, m_dec, m_q, k, k_blocks, m_blocks, _ = _whitney_mass_data()
    assert np.allclose(m_q, p.T @ m_dec @ p, atol=1e-14)
    assert np.min(np.linalg.eigvalsh(m_dec)) > 0.0
    assert np.min(np.linalg.eigvalsh(m_q)) > 0.0
    assert np.allclose(c @ p, 0.0, atol=0.0)

    spectra = [
        _whitney_generalized_spectrum(kk, mm)
        for kk, mm in zip(k_blocks, m_blocks)
    ]
    assert np.count_nonzero(np.abs(spectra[0]) < 1e-9) == 1
    assert np.count_nonzero(np.abs(spectra[1]) < 1e-9) == 0
    assert np.count_nonzero(np.abs(spectra[2]) < 1e-9) == 0
    assert all(np.min(values) >= -1e-9 for values in spectra)
    assert all(np.all(np.isfinite(values)) for values in spectra)


def test_whitney_full_complex_penalty_uses_geometric_generalized_mass():
    p, c, m_dec, m_q, k, k_blocks, m_blocks, _ = _whitney_mass_data()
    # M-dec-orthogonal left inverse; its restriction to im(P) is identity.
    r = np.linalg.solve(m_q, p.T @ m_dec)
    a = r.T @ k @ r
    assert np.allclose(r @ p, np.eye(33), atol=1e-12)
    assert np.allclose(p.T @ a @ p, k, atol=1e-10)
    assert np.allclose(a, a.T, atol=1e-10)

    target = np.sort(np.concatenate([
        _whitney_generalized_spectrum(kk, mm)
        for kk, mm in zip(k_blocks, m_blocks)
    ]))
    # The penalty is measured in the ambient geometric Hilbert space:
    # (A + eta C^T C)x = lambda M_dec x.
    slopes = np.linalg.eigvalsh(c @ np.linalg.solve(m_dec, c.T))
    expected_slopes = np.array([4, 4, 4, 8, 8, 8, 20, 24, 24, 24, 40, 120])
    assert np.allclose(slopes, expected_slopes, atol=1e-10)

    for eta in (1.0e2, 1.0e3, 1.0e4):
        values = _whitney_generalized_spectrum(
            a + eta * (c.T @ c), m_dec
        )
        assert np.allclose(values[:33], target, atol=2e-7)
        assert np.allclose(values[33:], eta * expected_slopes, atol=2e-6)



def test_whitney_rational_hodge_spectra_and_penalty_slopes_exact():
    import sympy as sp

    g = sp.Matrix([[sp.Rational(1, 3), sp.Rational(1, 6)],
                   [sp.Rational(1, 6), sp.Rational(1, 3)]])
    m0_local = sp.kronecker_product(g, g)
    m1_local = sp.zeros(4)
    vertical = sp.Matrix([[sp.Rational(1, 3), -sp.Rational(1, 6)],
                          [-sp.Rational(1, 6), sp.Rational(1, 3)]])
    for indices, block in (([0, 2], g), ([1, 3], vertical)):
        for i, ii in enumerate(indices):
            for j, jj in enumerate(indices):
                m1_local[ii, jj] = block[i, j]

    m0_dec, m1_dec = sp.zeros(20), sp.zeros(20)
    for page in range(5):
        for i in range(4):
            for j in range(4):
                m0_dec[4 * page + i, 4 * page + j] = m0_local[i, j]
                m1_dec[4 * page + i, 4 * page + j] = m1_local[i, j]
    m_dec = sp.diag(m0_dec, m1_dec, sp.eye(5))

    p0, p1, c0, c1 = _trace_data()
    p = sp.zeros(45, 33)
    p[:20, :12] = sp.Matrix(p0.tolist())
    p[20:40, 12:28] = sp.Matrix(p1.tolist())
    p[40:45, 28:33] = sp.eye(5)
    c = sp.zeros(12, 45)
    c[:8, :20] = sp.Matrix(c0.tolist())
    c[8:12, 20:40] = sp.Matrix(c1.tolist())

    d0, d1 = _complex(True)
    d0, d1 = sp.Matrix(d0.tolist()), sp.Matrix(d1.tolist())
    m_q = p.T * m_dec * p
    m0_q, m1_q, m2_q = m_q[:12, :12], m_q[12:28, 12:28], m_q[28:33, 28:33]
    k0 = d0.T * m1_q * d0
    delta1 = m0_q.inv() * d0.T * m1_q
    k1 = m1_q * d0 * delta1 + d1.T * m2_q * d1
    delta2 = m1_q.inv() * d1.T * m2_q
    k2 = m2_q * d1 * delta2

    lam = sp.symbols("lam")
    assert sp.factor((k0 - lam * m0_q).det()) == (
        sp.Rational(25, 2821109907456) * lam * (lam - 24)
        * (lam - 15)**4 * (lam - 12)**2 * (lam - 3)**4
    )
    assert sp.factor((k1 - lam * m1_q).det()) == (
        sp.Rational(5, 241864704) * (lam - 24)**2
        * (lam - 15)**8 * (lam - 12)**2 * (lam - 3)**4
    )
    assert sp.expand(
        sp.factor((k2 - lam * m2_q).det())
        + (lam - 24) * (lam - 15)**4
    ) == 0
    assert sp.factor((c * m_dec.inv() * c.T).charpoly(lam).as_expr()) == (
        (lam - 120) * (lam - 40) * (lam - 24)**3
        * (lam - 20) * (lam - 8)**3 * (lam - 4)**3
    )
