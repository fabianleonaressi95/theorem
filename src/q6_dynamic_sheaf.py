"""Q6 Dynamic Binocular Sheaf Network — model scaffold (issue #1434).

Spec: ``research/vesica_spacetime_audit/52_q6_dynamic_binocular_sheaf.md``.

This is a *scaffold*, not a result. All heads are closed-form ridge
regressions (numpy only, no autograd), matching the repo convention of
auditable fixed-complexity models. Nothing here claims physiological
validity; benchmark outputs are NUMERIC on declared ensembles.

Components
----------
RestrictionHead   learned per-eye maps rho_E : x_E -> R^64 (compatibility
                  logits over joint Q6 states); joint posterior is the
                  product-of-experts softmax(s_L + s_R).
coherence         Jensen-Shannon divergence between the two per-eye
                  posteriors -- the sheaf inconsistency measure.
TemporalGate       ridge head predicting P(state change) from
                  consecutive-observation features.
TransitionHead     ridge head predicting the next Q6 state from
                  current features + current state one-hot.
q6_graph_laplacian 6-regular cubical graph Laplacian on the 64 states;
sheaf_energy(p) = p^T L p is the Dirichlet/Hodge diagnostic.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from src.q6_d6_binocular import q6_decode, q6_encode
from src.q6_sheaf_vision import q6_edges

N_STATES = 64


# ---------------------------------------------------------------------
# Q6 graph Laplacian (Hodge diagnostic)
# ---------------------------------------------------------------------
def q6_graph_laplacian() -> np.ndarray:
    """Dense 64x64 Laplacian of the Q6 cubical graph (6-regular)."""
    adj = np.zeros((N_STATES, N_STATES))
    for u, v, _ in q6_edges():
        adj[u, v] = adj[v, u] = 1.0
    return 6.0 * np.eye(N_STATES) - adj


def sheaf_energy(posterior: np.ndarray) -> float:
    """Dirichlet energy p^T L p of a (n,64) or (64,) posterior cochain."""
    p = np.atleast_2d(np.asarray(posterior, dtype=float))
    L = q6_graph_laplacian()
    return float(np.mean(np.einsum("ni,ij,nj->n", p, L, p)))


# ---------------------------------------------------------------------
# Closed-form ridge regression
# ---------------------------------------------------------------------
def _ridge_fit(X: np.ndarray, Y: np.ndarray, alpha: float) -> np.ndarray:
    """Ridge weights W with X_aug @ W ~= Y; returns (d+1, n_outputs)."""
    Xa = np.hstack([X, np.ones((X.shape[0], 1))])
    A = Xa.T @ Xa + alpha * np.eye(Xa.shape[1])
    return np.linalg.solve(A, Xa.T @ Y)


def _softmax(Z: np.ndarray) -> np.ndarray:
    Z = Z - Z.max(axis=-1, keepdims=True)
    E = np.exp(Z)
    return E / E.sum(axis=-1, keepdims=True)


@dataclass
class RestrictionHead:
    """Learned restriction map rho_E: local features -> 64-state logits."""

    W: np.ndarray  # (d+1, 64)

    @classmethod
    def fit(cls, X: np.ndarray, q_index: np.ndarray,
            alpha: float = 1.0) -> "RestrictionHead":
        Y = np.zeros((X.shape[0], N_STATES))
        Y[np.arange(X.shape[0]), q_index] = 1.0
        return cls(_ridge_fit(X, Y, alpha))

    def logits(self, X: np.ndarray) -> np.ndarray:
        return np.hstack([X, np.ones((X.shape[0], 1))]) @ self.W

    def posterior(self, X: np.ndarray) -> np.ndarray:
        return _softmax(self.logits(X))


# ---------------------------------------------------------------------
# Dynamic sheaf model
# ---------------------------------------------------------------------
@dataclass
class Q6DynamicSheaf:
    """Learned binocular sheaf: restrictions + gate + transition head.

    Fit on paired per-eye feature matrices. ``x_left``/``x_right`` are
    (n, d_E) continuous observation features; ``q``/``q_next`` are the
    certified Q6 indices; ``change`` marks s' != s transitions.
    """

    rho_left: RestrictionHead
    rho_right: RestrictionHead
    gate_W: np.ndarray      # (d_gate+1, 1)
    trans_W: np.ndarray     # (d_trans+1, 64)

    # -- restriction / coherence -------------------------------------
    def state_logits(self, x_left: np.ndarray,
                     x_right: np.ndarray) -> np.ndarray:
        """Product-of-experts joint logits s_L(q) + s_R(q)."""
        return self.rho_left.logits(x_left) + self.rho_right.logits(x_right)

    def state_posterior(self, x_left: np.ndarray,
                        x_right: np.ndarray) -> np.ndarray:
        return _softmax(self.state_logits(x_left, x_right))

    @staticmethod
    def _js_divergence(p: np.ndarray, q: np.ndarray) -> np.ndarray:
        m = 0.5 * (p + q)

        def kl(a, b):
            mask = a > 0
            return np.where(mask, a * (np.log(a) - np.log(b)), 0.0)

        return 0.5 * kl(p, m) + 0.5 * kl(q, m)

    def coherence(self, x_left: np.ndarray,
                  x_right: np.ndarray) -> np.ndarray:
        """Per-sample JS divergence between per-eye posteriors (n,)."""
        return self._js_divergence(self.rho_left.posterior(x_left),
                                   self.rho_right.posterior(x_right)).sum(-1)

    # -- temporal gate -----------------------------------------------
    @staticmethod
    def gate_features(x_left, x_right, x_left_prev, x_right_prev):
        d = []
        for cur, prev in ((x_left, x_left_prev), (x_right, x_right_prev)):
            d.append(np.hstack([cur, prev, cur - prev]))
        return np.hstack(d)

    def gate_prob(self, x_left, x_right, x_left_prev, x_right_prev):
        F = self.gate_features(x_left, x_right, x_left_prev, x_right_prev)
        return _softmax(np.hstack([F, np.ones((F.shape[0], 1))])
                        @ self.gate_W)[:, 1]

    # -- transition head ----------------------------------------------
    def _trans_features(self, x_left, x_right, q):
        oh = np.zeros((x_left.shape[0], N_STATES))
        oh[np.arange(x_left.shape[0]), q] = 1.0
        return np.hstack([x_left, x_right, oh])

    def next_logits(self, x_left, x_right, q):
        F = self._trans_features(x_left, x_right, q)
        return np.hstack([F, np.ones((F.shape[0], 1))]) @ self.trans_W

    def next_posterior(self, x_left, x_right, q):
        return _softmax(self.next_logits(x_left, x_right, q))

    # -- fitting -------------------------------------------------------
    @classmethod
    def fit(cls, x_left, x_right, q, q_next, change,
            x_left_prev=None, x_right_prev=None,
            alpha_state: float = 1.0, alpha_gate: float = 1.0,
            alpha_trans: float = 1.0) -> "Q6DynamicSheaf":
        """Closed-form fit. ``change``/``q_next`` may cover all samples or
        only the change subset depending on the caller's protocol."""
        x_left = np.asarray(x_left, dtype=float)
        x_right = np.asarray(x_right, dtype=float)
        q = np.asarray(q, dtype=int)
        rho_l = RestrictionHead.fit(x_left, q, alpha_state)
        rho_r = RestrictionHead.fit(x_right, q, alpha_state)

        if x_left_prev is None:
            x_left_prev = np.zeros_like(x_left)
            x_right_prev = np.zeros_like(x_right)
        Fg = cls.gate_features(x_left, x_right,
                               np.asarray(x_left_prev, dtype=float),
                               np.asarray(x_right_prev, dtype=float))
        Yg = np.zeros((Fg.shape[0], 2))
        Yg[np.arange(Fg.shape[0]), np.asarray(change, dtype=int)] = 1.0
        gate_W = _ridge_fit(Fg, Yg, alpha_gate)

        mask = np.asarray(change, dtype=bool)
        Ft = cls._trans_features_static(x_left[mask], x_right[mask],
                                        q[mask]) if mask.any() else None
        if Ft is not None and q_next is not None:
            qn = np.asarray(q_next, dtype=int)[mask]
            Yt = np.zeros((Ft.shape[0], N_STATES))
            Yt[np.arange(Ft.shape[0]), qn] = 1.0
            trans_W = _ridge_fit(Ft, Yt, alpha_trans)
        else:
            Ft0 = cls._trans_features_static(x_left, x_right, q)
            Yt0 = np.zeros((Ft0.shape[0], N_STATES))
            trans_W = _ridge_fit(Ft0, Yt0, alpha_trans)
        return cls(rho_l, rho_r, gate_W, trans_W)

    @staticmethod
    def _trans_features_static(x_left, x_right, q):
        """Feature matrix for the transition head (no self-reference)."""
        oh = np.zeros((x_left.shape[0], N_STATES))
        oh[np.arange(x_left.shape[0]), np.asarray(q, dtype=int)] = 1.0
        return np.hstack([x_left, x_right, oh])


# ---------------------------------------------------------------------
# Calibrated softmax-CE head (multinomial logistic regression, Adam)
# ---------------------------------------------------------------------
def softmax_ce_fit(F: np.ndarray, y: np.ndarray, *, l2: float = 1e-3,
                   epochs: int = 60, lr: float = 0.05,
                   batch: int = 4096, seed: int = 0) -> np.ndarray:
    """Full-batch-minibatch Adam fit of W (d,64) for CE on one-hot y.

    Returns weights; predictions via ``softmax_ce_probs``. Deterministic
    given ``seed``. Used to replace the uncalibrated ridge transition
    head when log-loss matters (issue #1434 control 3).
    """
    F = np.asarray(F, dtype=float)
    y = np.asarray(y, dtype=int)
    n, d = F.shape
    rng = np.random.default_rng(seed)
    W = np.zeros((d, N_STATES))
    m = np.zeros_like(W)
    v = np.zeros_like(W)
    b1, b2, eps = 0.9, 0.999, 1e-8
    step = 0
    for _ in range(epochs):
        perm = rng.permutation(n)
        for lo in range(0, n, batch):
            idx = perm[lo:lo + batch]
            Fb, yb = F[idx], y[idx]
            Z = Fb @ W
            Z -= Z.max(1, keepdims=True)
            P = np.exp(Z)
            P /= P.sum(1, keepdims=True)
            P[np.arange(len(yb)), yb] -= 1.0
            G = Fb.T @ P / len(yb) + l2 * W
            step += 1
            m = b1 * m + (1 - b1) * G
            v = b2 * v + (1 - b2) * G * G
            W -= lr * (m / (1 - b1 ** step)) / (np.sqrt(v / (1 - b2 ** step)) + eps)
    return W


def softmax_ce_probs(F: np.ndarray, W: np.ndarray) -> np.ndarray:
    Z = np.asarray(F, dtype=float) @ W
    Z -= Z.max(1, keepdims=True)
    E = np.exp(Z)
    return E / E.sum(1, keepdims=True)


def temperature_scale(logits: np.ndarray, y: np.ndarray,
                     ) -> tuple[float, np.ndarray]:
    """Fit scalar temperature T minimizing CE of softmax(logits/T).

    Returns (T, calibrated probabilities on the same rows). Cheap
    calibration for ridge heads whose scores are uncalibrated.
    """
    logits = np.asarray(logits, dtype=float)
    y = np.asarray(y, dtype=int)

    def nll(t):
        Z = logits / np.exp(t[0])
        Z -= Z.max(1, keepdims=True)
        lse = np.log(np.exp(Z).sum(1))
        return float(np.mean(lse - Z[np.arange(len(y)), y]))

    # golden-section search on log-T in [-3, 3]
    a, b = -3.0, 3.0
    gr = (np.sqrt(5) - 1) / 2
    c, d = b - gr * (b - a), a + gr * (b - a)
    for _ in range(80):
        if nll([c]) < nll([d]):
            b = d
        else:
            a = c
        c, d = b - gr * (b - a), a + gr * (b - a)
    T = float(np.exp((a + b) / 2))
    Z = logits / T
    Z -= Z.max(1, keepdims=True)
    E = np.exp(Z)
    return T, E / E.sum(1, keepdims=True)


def one_hot(idx: np.ndarray, n_classes: int) -> np.ndarray:
    out = np.zeros((len(idx), n_classes))
    out[np.arange(len(idx)), np.asarray(idx, dtype=int)] = 1.0
    return out
