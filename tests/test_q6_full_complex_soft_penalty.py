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
