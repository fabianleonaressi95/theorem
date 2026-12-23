import numpy as np

from src.q6_cubical_complex import b6_cell_actions
from src.q6_sheaf_vision import Q6BinocularSheaf, q6_edges
from src.q6_vector_sheaf import Q6VectorSheaf


def _random_orthogonal(rng: np.random.Generator, n: int, r: int) -> list[np.ndarray]:
    out = []
    for _ in range(n):
        q, _ = np.linalg.qr(rng.normal(size=(r, r)))
        out.append(q)
    return out


def _random_gl(rng: np.random.Generator, n: int, r: int) -> list[np.ndarray]:
    out = []
    for _ in range(n):
        m = rng.normal(size=(r, r)) + 2.5 * np.eye(r)
        out.append(m)
    return out


def test_local_to_global_consistency_degrees_0_1_2():
    rng = np.random.default_rng(101)
    r = 3
    gv = _random_gl(rng, 64, r)
    ge = _random_gl(rng, 192, r)
    gf = _random_gl(rng, 240, r)
    gc = _random_gl(rng, 160, r)
    sheaf = Q6VectorSheaf.flat_gauge_sheaf(gv, ge, gf, gc)

    D0, D1, D2 = sheaf.assemble_coboundaries()
    assert np.allclose(D1 @ D0, 0.0, atol=1e-11)
    assert D2 is not None and np.allclose(D2 @ D1, 0.0, atol=1e-11)

    laps = sheaf.assemble_laplacians()
    for deg, n_cells in [(0, 64), (1, 192), (2, 240)]:
        x = rng.normal(size=(n_cells, r))
        y_local = sheaf.apply_laplacian_local(deg, x)
        y_global = (laps[deg] @ x.reshape(-1)).reshape(n_cells, r)
        assert np.allclose(y_local, y_global, atol=1e-10)


def test_connection_sheaf_matches_curved_and_flat_weizenboeck():
    # 1. Abelian coordinate rotations are flat on every square (D1 D0 = 0)
    sheaf_flat = Q6BinocularSheaf.coordinate_rotations(
        [0.13, -0.21, 0.34, -0.08, 0.17, -0.29]
    )
    vs_flat = Q6VectorSheaf.from_edge_transports(sheaf_flat.transports, rank=2)
    D0_f, D1_f, D2_f = vs_flat.assemble_coboundaries()
    assert D2_f is None
    assert np.linalg.norm(D1_f @ D0_f, ord="fro") < 1e-12

    # 2. Generic orthogonal edge transports are genuinely curved (D1 D0 != 0)
    rng = np.random.default_rng(102)
    transports_curved = {
        (u, v): np.linalg.qr(rng.normal(size=(2, 2)))[0]
        for u, v, _ in q6_edges()
    }
    vs = Q6VectorSheaf.from_edge_transports(transports_curved, rank=2)
    D0, D1, _ = vs.assemble_coboundaries()
    assert np.linalg.norm(D1 @ D0, ord="fro") > 10.0

    # Local vs global Delta_1 matches even when curved
    x1 = rng.normal(size=(192, 2))
    laps = vs.assemble_laplacians()
    assert np.allclose(vs.apply_laplacian_local(1, x1),
                       (laps[1] @ x1.reshape(-1)).reshape(192, 2), atol=1e-11)


def test_orthogonal_and_gl_gauge_covariance():
    rng = np.random.default_rng(103)
    r = 2
    # Start from a curved connection sheaf
    transports = {
        (u, v): np.linalg.qr(rng.normal(size=(r, r)))[0]
        for u, v, _ in q6_edges()
    }
    sheaf = Q6VectorSheaf.from_edge_transports(transports, rank=r)

    # 1. Orthogonal gauge O(r): Laplacians transform by conjugation, spectra invariant
    gv_o = _random_orthogonal(rng, 64, r)
    ge_o = _random_orthogonal(rng, 192, r)
    gf_o = _random_orthogonal(rng, 240, r)
    sheaf_o = sheaf.apply_gauge(gv_o, ge_o, gf_o)

    G0 = np.block([[gv_o[i] if i == j else np.zeros((r, r)) for j in range(64)] for i in range(64)])
    G1 = np.block([[ge_o[i] if i == j else np.zeros((r, r)) for j in range(192)] for i in range(192)])
    laps = sheaf.assemble_laplacians()
    laps_o = sheaf_o.assemble_laplacians()
    assert np.allclose(laps_o[0], G0 @ laps[0] @ G0.T, atol=1e-11)
    assert np.allclose(laps_o[1], G1 @ laps[1] @ G1.T, atol=1e-11)

    evals0 = np.linalg.eigvalsh(laps[0])
    evals0_o = np.linalg.eigvalsh(laps_o[0])
    assert np.allclose(evals0, evals0_o, atol=1e-10)

    # 2. General GL(r) gauge with transported inner products M'_k = G_k^{-T} G_k^{-1}
    gv_gl = _random_gl(rng, 64, r)
    ge_gl = _random_gl(rng, 192, r)
    gf_gl = _random_gl(rng, 240, r)
    sheaf_gl = sheaf.apply_gauge(gv_gl, ge_gl, gf_gl)
    D0, _, _ = sheaf.assemble_coboundaries()
    D0_gl, _, _ = sheaf_gl.assemble_coboundaries()

    G0_gl = np.block([[gv_gl[i] if i == j else np.zeros((r, r)) for j in range(64)] for i in range(64)])
    G1_gl = np.block([[ge_gl[i] if i == j else np.zeros((r, r)) for j in range(192)] for i in range(192)])
    assert np.allclose(D0_gl, G1_gl @ D0 @ np.linalg.inv(G0_gl), atol=1e-10)

    M0_inv = G0_gl @ G0_gl.T
    M1_inv = G1_gl @ G1_gl.T
    # Metric-weighted Laplacian M0^{-1} D0_gl^T M1 D0_gl is similar to D0^T D0
    L0_weighted = M0_inv @ D0_gl.T @ np.linalg.inv(M1_inv) @ D0_gl
    assert np.allclose(
        L0_weighted,
        G0_gl @ (D0.T @ D0) @ np.linalg.inv(G0_gl),
        atol=1e-9,
    )


def test_b6_equivariance_constant_vs_broken_generic():
    sheaf_const = Q6VectorSheaf.constant(rank=2)
    laps = sheaf_const.assemble_laplacians()
    p0, p1, p2, p3 = b6_cell_actions((1, 0, 3, 2, 5, 4), (1, 0, 1, 0, 0, 1))
    I2 = np.eye(2)
    R0, R1, R2 = np.kron(p0, I2), np.kron(p1, I2), np.kron(p2, I2)
    assert np.allclose(laps[0] @ R0, R0 @ laps[0], atol=1e-12)
    assert np.allclose(laps[1] @ R1, R1 @ laps[1], atol=1e-12)
    assert np.allclose(laps[2] @ R2, R2 @ laps[2], atol=1e-12)

    # Generic curved sheaf breaks B6 equivariance
    rng = np.random.default_rng(104)
    transports = {
        (u, v): np.linalg.qr(rng.normal(size=(2, 2)))[0]
        for u, v, _ in q6_edges()
    }
    sheaf_generic = Q6VectorSheaf.from_edge_transports(transports, rank=2)
    laps_gen = sheaf_generic.assemble_laplacians()
    assert np.linalg.norm(laps_gen[0] @ R0 - R0 @ laps_gen[0]) > 1.0
