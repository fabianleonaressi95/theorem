"""Tests for the Q6 Dynamic Binocular Sheaf scaffold (issue #1434).

Synthetic-only: verifies algebraic identities, encoding consistency
with the certified zone->T->Q6 map, ridge-head learnability on a
planted rule, coherence ordering, and determinism. No physiological
claim is tested or implied.
"""
import numpy as np
import pytest

from src.q6_d6_binocular import q6_encode, zone_index
from src.q6_dynamic_sheaf import (
    N_STATES, Q6DynamicSheaf, RestrictionHead, one_hot,
    q6_graph_laplacian, sheaf_energy, softmax_ce_fit,
    softmax_ce_probs, temperature_scale,
)

EDGES = np.array([0.17213258, 0.3258972, 0.5186336])


def test_graph_laplacian_structure():
    L = q6_graph_laplacian()
    assert L.shape == (64, 64)
    assert np.allclose(L, L.T)                       # symmetric
    assert np.allclose(L.sum(axis=1), 0.0)           # row sums zero
    assert np.allclose(np.diag(L), 6.0)              # 6-regular
    # 192 undirected edges -> 384 nonzero off-diagonal entries
    assert int(np.count_nonzero(L)) == 64 + 384


def test_sheaf_energy_nonnegative_and_zero_for_flat():
    # energy p^T L p vanishes iff the state distribution is uniform
    # (flat across the Q6 graph); peaked distributions cost energy.
    p_flat = np.tile(np.full(64, 1.0 / 64), (5, 1))
    assert sheaf_energy(p_flat) == pytest.approx(0.0, abs=1e-12)
    p_peak = np.tile(np.eye(64)[0], (5, 1))
    assert sheaf_energy(p_peak) > 0.0
    rng = np.random.default_rng(0)
    q = rng.dirichlet(np.ones(64), size=7)
    assert sheaf_energy(q) > 0.0


def test_restriction_head_recovers_planted_rule():
    """A linear restriction map must recover a planted linear code:
    q = parity-style function of two feature bits."""
    rng = np.random.default_rng(1)
    n = 20000
    X = rng.normal(size=(n, 3))
    # planted: state = (bit0*8 + bit1) style encoding of signs
    q = (X[:, 0] > 0).astype(int) * 8 + (X[:, 1] > 0).astype(int) * 4 \
        + (X[:, 2] > 0).astype(int) * 2 + 1
    head = RestrictionHead.fit(X, q, alpha=1e-6)
    pred = head.logits(X).argmax(1)
    # ridge-to-onehot is a least-squares approximation, not a maximum-
    # likelihood classifier: boundary samples near the sign threshold
    # are the expected error floor. >0.9 demonstrates recoverability.
    assert (pred == q).mean() > 0.90


def test_joint_posterior_is_product_of_experts():
    rng = np.random.default_rng(2)
    n = 500
    Xl = rng.normal(size=(n, 2))
    Xr = rng.normal(size=(n, 2))
    zl = np.array([zone_index(a, b, EDGES) for a, b in Xl])
    zr = np.array([zone_index(a, b, EDGES) for a, b in Xr])
    q = np.array([q6_encode(int(a), int(b)) for a, b in zip(zl, zr)])
    qn = np.roll(q, 1)
    ch = (q != qn).astype(int)
    model = Q6DynamicSheaf.fit(Xl, Xr, q, qn, ch, Xl, Xr,
                               alpha_state=1.0, alpha_gate=1.0,
                               alpha_trans=1.0)
    post = model.state_posterior(Xl[:8], Xr[:8])
    assert post.shape == (8, 64)
    assert np.allclose(post.sum(1), 1.0)
    # logits must equal sum of the two per-eye logits
    s = model.rho_left.logits(Xl[:8]) + model.rho_right.logits(Xr[:8])
    s = s - s.max(1, keepdims=True)
    e = np.exp(s)
    assert np.allclose(post, e / e.sum(1, keepdims=True))


def test_coherence_orders_compatible_above_incompatible():
    rng = np.random.default_rng(3)
    n = 300
    Xl = rng.normal(size=(n, 2))
    Xr = rng.normal(size=(n, 2))
    zl = np.array([zone_index(a, b, EDGES) for a, b in Xl])
    zr = np.array([zone_index(a, b, EDGES) for a, b in Xr])
    q = np.array([q6_encode(int(a), int(b)) for a, b in zip(zl, zr)])
    qn = np.roll(q, 1)
    ch = (q != qn).astype(int)
    model = Q6DynamicSheaf.fit(Xl, Xr, q, qn, ch, Xl, Xr,
                               alpha_state=1.0, alpha_gate=1.0,
                               alpha_trans=1.0)
    # coherent pairing: same underlying signal -> low JS
    base = rng.normal(size=(50, 2))
    coh_same = model.coherence(base, base + rng.normal(0, 0.01, base.shape))
    # incompatible: independent eyes -> higher JS on average
    Xa = rng.normal(size=(50, 2))
    Xb = rng.normal(size=(50, 2))
    coh_diff = model.coherence(Xa, Xb)
    assert coh_same.mean() < coh_diff.mean()


def test_gate_probabilities_in_unit_interval():
    rng = np.random.default_rng(4)
    n = 200
    Xl = rng.normal(size=(n, 2))
    Xr = rng.normal(size=(n, 2))
    zl = np.array([zone_index(a, b, EDGES) for a, b in Xl])
    zr = np.array([zone_index(a, b, EDGES) for a, b in Xr])
    q = np.array([q6_encode(int(a), int(b)) for a, b in zip(zl, zr)])
    qn = np.roll(q, 1)
    ch = (q != qn).astype(int)
    model = Q6DynamicSheaf.fit(Xl, Xr, q, qn, ch, Xl, Xr,
                               alpha_state=1.0, alpha_gate=1.0,
                               alpha_trans=1.0)
    g = model.gate_prob(Xl[:10], Xr[:10], Xl[1:11], Xr[1:11])
    assert g.shape == (10,)
    assert np.all((g >= 0.0) & (g <= 1.0))


def test_fit_is_deterministic():
    rng = np.random.default_rng(5)
    n = 300
    Xl = rng.normal(size=(n, 2))
    Xr = rng.normal(size=(n, 2))
    zl = np.array([zone_index(a, b, EDGES) for a, b in Xl])
    zr = np.array([zone_index(a, b, EDGES) for a, b in Xr])
    q = np.array([q6_encode(int(a), int(b)) for a, b in zip(zl, zr)])
    qn = np.roll(q, 1)
    ch = (q != qn).astype(int)
    kw = dict(alpha_state=1.0, alpha_gate=1.0, alpha_trans=1.0)
    m1 = Q6DynamicSheaf.fit(Xl, Xr, q, qn, ch, Xl, Xr, **kw)
    m2 = Q6DynamicSheaf.fit(Xl, Xr, q, qn, ch, Xl, Xr, **kw)
    assert np.allclose(m1.rho_left.W, m2.rho_left.W)
    assert np.allclose(m1.gate_W, m2.gate_W)


def test_next_posterior_shape_and_normalization():
    rng = np.random.default_rng(6)
    n = 200
    Xl = rng.normal(size=(n, 2))
    Xr = rng.normal(size=(n, 2))
    zl = np.array([zone_index(a, b, EDGES) for a, b in Xl])
    zr = np.array([zone_index(a, b, EDGES) for a, b in Xr])
    q = np.array([q6_encode(int(a), int(b)) for a, b in zip(zl, zr)])
    qn = np.roll(q, 1)
    ch = (q != qn).astype(int)
    model = Q6DynamicSheaf.fit(Xl, Xr, q, qn, ch, Xl, Xr,
                               alpha_state=1.0, alpha_gate=1.0,
                               alpha_trans=1.0)
    P = model.next_posterior(Xl[:5], Xr[:5], q[:5])
    assert P.shape == (5, 64)
    assert np.allclose(P.sum(1), 1.0)


def test_n_states_constant():
    assert N_STATES == 64


def test_one_hot():
    oh = one_hot(np.array([0, 5, 63]), 64)
    assert oh.shape == (3, 64)
    assert oh[1, 5] == 1.0 and oh.sum() == 3.0


def test_softmax_ce_fit_recovers_separable_rule():
    rng = np.random.default_rng(7)
    n = 3000
    F = rng.normal(size=(n, 6))
    y = (F[:, 0] + F[:, 1] > 0).astype(int) * 32 + \
        (F[:, 2] - F[:, 3] > 0).astype(int) * 16 + 7
    W = softmax_ce_fit(F, y, l2=1e-3, epochs=30, lr=0.1,
                       batch=1024, seed=0)
    P = softmax_ce_probs(F, W)
    assert (P.argmax(1) == y).mean() > 0.9
    assert np.allclose(P.sum(1), 1.0)


def test_temperature_scale_improves_or_matches_nll():
    rng = np.random.default_rng(8)
    n = 500
    logits = rng.normal(size=(n, 64)) * 3.0   # overconfident
    y = rng.integers(0, 64, size=n)
    T, P = temperature_scale(logits, y)
    assert T > 0.0
    # calibrated NLL must not exceed the T=1 NLL
    Z1 = logits - logits.max(1, keepdims=True)
    p1 = np.exp(Z1) / np.exp(Z1).sum(1, keepdims=True)
    nll1 = -np.mean(np.log(np.clip(p1[np.arange(n), y], 1e-12, 1)))
    nllT = -np.mean(np.log(np.clip(P[np.arange(n), y], 1e-12, 1)))
    assert nllT <= nll1 + 1e-6
