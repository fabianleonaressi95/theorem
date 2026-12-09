import sys, itertools; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import numpy as np
from math import comb
from theorem_engine.q6_dirac import operators as op, gammas, gamma5, refinement, Level
from theorem_engine.q6_dirac import analysis as an

def test_clifford():
    for d in (2, 4, 6):
        g = gammas(d); G = gamma5(d); s = 2 ** (d // 2)
        for i in range(d):
            assert np.allclose(g[i], g[i].conj().T) and np.allclose(G @ g[i] + g[i] @ G, 0)
            for j in range(d): assert np.allclose(g[i] @ g[j] + g[j] @ g[i], 2 * (i == j) * np.eye(s))
        assert np.allclose(G @ G, np.eye(s)) and np.allclose(G, G.conj().T)

def test_refinement_isometry_and_projection():
    for d, n in [(2, 0), (2, 1), (3, 0)]:
        R = refinement(d, n).toarray()
        assert np.allclose(R.T @ R, 2 ** d * np.eye(R.shape[1]))     # isometria con i pesi a^d
        P = R @ R.T / 2 ** d; assert np.allclose(P @ P, P)            # speranza condizionata
    assert Level(6, 0).nsites == 64 and Level(6, 3).N == 16

def test_realspace_equals_symbol_spectrum():
    key = lambda x: np.lexsort((np.round(x.imag, 6), np.round(x.real, 6)))
    for kind, d, N in [("naive", 2, 6), ("wilson", 2, 6), ("overlap", 2, 6), ("naive", 4, 4), ("wilson", 4, 4)]:
        ev = np.linalg.eigvals(op.build(kind, d, N)); es = op.spectrum_by_momentum(kind, d, N)
        assert np.abs(ev[key(ev)] - es[key(es)]).max() < 1e-8, (kind, d, N)

def test_q6_level0_degenerate():
    # (Z/2)^6: derivata centrata nulla; Wilson: autovalori 2|eta| con molteplicita' 8*C(6,|eta|)
    assert an.kernel_dim(op.build("naive", 6, 2)) == 512
    assert an.kernel_dim(op.build("staggered", 6, 2)) == 64
    ev = np.linalg.eigvals(op.build("wilson", 6, 2)).real
    for w in range(7): assert int((np.abs(ev - 2 * w) < 1e-9).sum()) == 8 * comb(6, w)

def test_naive_doubling_independent_of_refinement():
    for d in (2, 4):
        for N in (2, 4, 6, 8) if d == 2 else (2, 4):
            assert an.kernel_dim(op.build("naive", d, N)) == 2 ** d * 2 ** (d // 2)
    for N in (2, 4, 8, 16): assert an.symbol_zero_count(6, N) == 64

def test_chiral_charge_balance():
    for d in (2, 4, 6): assert sum(an.corner_charges(d)) == 0 and an.corner_charges(d).count(1) == 2 ** (d - 1)
    for d, N in [(2, 4), (4, 4)]:
        assert abs(an.chirality_trace_on_kernel(op.build("naive", d, N), d, N)) < 1e-9
    # Wilson: un solo zero, carica +1 (nessun vincolo: {Gamma,D}!=0)
    for d, N in [(2, 4), (4, 4)]:
        D = op.build("wilson", d, N); assert an.kernel_dim(D) == 2 ** (d // 2)

def test_finite_dimensional_index_zero():
    # {Gamma,D}=0 e dim V+ = dim V-  =>  index = 0 (PROVED, banale); verifica per naive
    d, N = 2, 6; D = op.build("naive", d, N); G = np.kron(np.eye(N ** d), gamma5(d))
    assert np.allclose(G @ D + D @ G, 0) and abs(np.trace(G)) < 1e-12

def test_wilson_gamma5_hermiticity_and_doublers_massive():
    d = 4; G = gamma5(d)
    for th in ([0.3, 1.1, 2.0, -0.7], [0, 0, 0, 0]):
        D = op.symbol("wilson", d, th); assert np.allclose(G @ D @ G, D.conj().T)
    Dg = op.symbol("wilson", d, [0.3, 1.1, 2.0, -0.7]); assert np.linalg.norm(G @ Dg + Dg @ G) > 0.1  # simmetria chirale rotta
    for eta in itertools.product([0, 1], repeat=d):
        ev = np.linalg.eigvals(op.symbol("wilson", d, np.pi * np.array(eta)))
        assert np.allclose(ev.real, 2 * sum(eta)) and np.allclose(ev.imag, 0)

def test_overlap_ginsparg_wilson():
    d = 4; G = gamma5(d)
    for th in op.momenta(d, 6)[::41]:
        D = op.symbol("overlap", d, th)
        assert np.linalg.norm(G @ D + D @ G - D @ G @ D) < 1e-10
        assert np.allclose(G @ D @ G, D.conj().T, atol=1e-10)
        assert abs(np.abs(np.linalg.eigvals(D) - 1).max() - 1) < 1e-10 and abs(np.abs(np.linalg.eigvals(D) - 1).min() - 1) < 1e-10
    D = op.build("overlap", 2, 6); assert an.kernel_dim(D) == 2     # una sola specie (campo libero, 0<rho<2)

def test_staggered():
    for d, N in [(2, 4), (2, 6), (4, 4)]:
        D = op.build("staggered", d, N); E = an.staggered_epsilon(d, N)
        assert np.allclose(D, -D.conj().T) and np.allclose(E @ D + D @ E, 0)
        assert an.kernel_dim(D) == 2 ** d                     # 2^(d/2) gusti x 2^(d/2) componenti
        th = op.momenta(d, N); pred = np.sort(np.sqrt((np.sin(th) ** 2).sum(1)))
        assert np.allclose(np.sort(np.abs(np.linalg.eigvals(D))), pred, atol=1e-7)   # |lambda| = sqrt(sum sin^2)/a
        assert abs(np.trace(E @ an.kernel_projector(D))) < 1e-9   # carica epsilon bilanciata

def test_domain_wall_free():
    d = 6; s = 8
    sv = lambda Ls, th=[0] * 6: np.linalg.svd(op.dw_block(d, th, Ls, 0.5), compute_uv=False)[::-1]
    a, b = sv(8), sv(12)
    assert (a[:s] < 0.01).all() and a[s] > 0.4              # s modi quasi zero, poi gap
    assert 0.4 < (b[0] / a[0]) ** 0.25 < 0.6                # decadimento ~ (1-M5)^Ls
    for eta in ([1, 0, 0, 0, 0, 0], [1, 1, 1, 0, 0, 0]): assert sv(16, np.pi * np.array(eta)).min() > 1.0

def test_slac_nonlocal_and_nyquist_zero_modes():
    K = an.slac_kernel_1d(256); xs = np.arange(4, 40)
    r = xs * np.abs(K[xs]); assert r.min() > 0.9 and r.max() < 1.01  # |K| ~ 1/x: decadimento a potenza
    assert an.kernel_dim(op.build("slac", 2, 4)) == 2 * 4          # N pari: 2^d punti a p=0 per oddita' del simbolo
    assert an.kernel_dim(op.build("slac", 2, 5)) == 2              # N dispari: solo p=0

def test_locality_overlap_vs_wilson():
    norms, slope = an.kernel_decay_overlap_2d(64)
    assert slope < -0.5 and norms[13] < 1e-3 * norms[0]            # esponenziale (campo libero, d=2, rho=1)
    N, d = 16, 2; sym = np.array([op.symbol("wilson", d, t) for t in op.momenta(d, N)]).reshape(N, N, 2, 2)
    K = np.fft.ifft2(sym, axes=(0, 1)); assert np.linalg.norm(K[2, 0]) < 1e-12 and np.linalg.norm(K[3, 3]) < 1e-12

def test_convergence_rates_free_torus():
    k = [1, 1, 0, 0, 0, 0]
    for kind, order in [("naive", 2), ("wilson", 1), ("overlap", 1)]:
        e = [an.physical_branch_error(kind, k, n) for n in range(3, 7)]
        ratios = [e[i] / e[i + 1] for i in range(len(e) - 1)]
        assert all(abs(np.log2(r) - order) < 0.15 for r in ratios), (kind, ratios)
    assert an.physical_branch_error("slac", k, 5) < 1e-9
