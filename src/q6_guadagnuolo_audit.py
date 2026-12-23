"""Audit of Q6 cellular sheaves against Guadagnuolo et al. (2026):
- arXiv:2610.28455v3 (Bochner-Weitzenboeck, Forman curvature, holonomy kernel,
  Cheeger/frustration bounds, anisotropic Gremban random walk, conviction score)
- arXiv:2604.08386v2 (Discrete harmonic morphisms and network renormalization)

All claims are strictly scoped to Q6 and do not claim new theorems on general complexes.
"""
from __future__ import annotations

from typing import Sequence
import numpy as np
from scipy.optimize import minimize

from src.q6_sheaf_vision import q6_edges
from src.q6_vector_sheaf import Q6VectorSheaf
from src.q6_weitzenbock import block_bochner_weitzenboeck


def bochner_forman_q6_audit(sheaf: Q6VectorSheaf, degree: int = 0) -> dict:
    """Apply block Bochner-Weitzenboeck split A = B + F to Q6VectorSheaf Laplacian."""
    laps = sheaf.assemble_laplacians()
    L = laps[degree]
    split = block_bochner_weitzenboeck(L, block_size=sheaf.rank)
    ev_L = np.linalg.eigvalsh(L)
    ev_B = np.linalg.eigvalsh(split.bochner)
    ev_F = np.linalg.eigvalsh(split.forman)
    return {
        "degree": degree,
        "rank": sheaf.rank,
        "dim": int(L.shape[0]),
        "kernel_dim": int(np.sum(ev_L <= 1e-9)),
        "laplacian_min_eig": float(ev_L.min()),
        "bochner_min_eig": float(ev_B.min()),
        "forman_min_eig": float(ev_F.min()),
        "forman_max_eig": float(ev_F.max()),
        "reconstruction_error_fro": split.reconstruction_error,
    }


def _qk_adjacency(k: int) -> np.ndarray:
    n = 1 << k
    A = np.zeros((n, n), dtype=int)
    for u in range(n):
        for b in range(k):
            A[u, u ^ (1 << b)] = 1
    return A


def harmonic_morphism_audit(
    kept_axes: Sequence[int] = (0, 1, 2),
) -> dict:
    """Check Urakawa / Guadagnuolo et al. (arXiv:2604.08386) horizontal conformality
    for the hypercube coordinate projection pi: Q6 -> Q_k.
    """
    axes = tuple(kept_axes)
    k = len(axes)
    if k < 1 or k >= 6 or len(set(axes)) != k:
        raise ValueError("kept_axes must be 1..5 distinct axes in 0..5")

    A6 = _qk_adjacency(6)
    Ak = _qk_adjacency(k)

    def proj(v: int) -> int:
        out = 0
        for idx, ax in enumerate(axes):
            if (v >> ax) & 1:
                out |= 1 << idx
        return out

    phi = [proj(v) for v in range(64)]
    weak_hom = True
    multiplicities_match = True

    for u in range(64):
        pu = phi[u]
        nbrs_u = np.nonzero(A6[u])[0]
        for v in nbrs_u:
            pv = phi[v]
            if pv != pu and Ak[pu, pv] != 1:
                weak_hom = False
        adj_macro = np.nonzero(Ak[pu])[0]
        counts = [int(sum(1 for v in nbrs_u if phi[v] == yp)) for yp in adj_macro]
        if len(set(counts)) != 1 or counts[0] != 1:
            multiplicities_match = False

    D6 = np.eye(64) - A6.astype(float) / 6.0
    Dk = np.eye(1 << k) - Ak.astype(float) / float(k)
    P_pullback = np.zeros((64, 1 << k), dtype=float)
    for u, pu in enumerate(phi):
        P_pullback[u, pu] = 1.0
    intertwine_err = float(np.linalg.norm(D6 @ P_pullback - (k / 6.0) * (P_pullback @ Dk), ord="fro"))

    return {
        "map": f"Q6 -> Q{k}",
        "kept_axes": list(axes),
        "weak_homomorphism": weak_hom,
        "horizontally_conformal": weak_hom and multiplicities_match,
        "constant_exit_multiplicity": 1 if multiplicities_match else None,
        "rw_laplacian_intertwining_fro": intertwine_err,
        "time_rescaling_factor": k / 6.0,
    }


def random_partition_conformality_audit(seed: int = 20261223, k: int = 3) -> dict:
    """Full negative control, retaining zero exit counts and non-neighbor images."""
    if not 1 <= k < 6:
        raise ValueError("k must be in 1..5")
    rng = np.random.default_rng(seed)
    A6 = _qk_adjacency(6)
    Ak = _qk_adjacency(k)
    labels = np.repeat(np.arange(1 << k), 64 >> k)
    rng.shuffle(labels)
    variances, spreads = [], []
    nonconformal_vertices = 0
    nonadjacent_image_edges = 0
    for u in range(64):
        nbrs_u = np.nonzero(A6[u])[0]
        y = int(labels[u])
        target_neighbors = np.nonzero(Ak[y])[0]
        counts = [int(np.sum(labels[nbrs_u] == z)) for z in target_neighbors]
        variances.append(float(np.var(counts)))
        spreads.append(int(max(counts) - min(counts)))
        if len(set(counts)) > 1:
            nonconformal_vertices += 1
        nonadjacent_image_edges += sum(
            1 for v in nbrs_u
            if labels[v] != y and Ak[y, int(labels[v])] == 0
        )
    return {
        "seed": seed,
        "target_dimension": k,
        "balanced_fiber_size": 64 >> k,
        "mean_exit_count_variance_including_zeros": float(np.mean(variances)),
        "nonconformal_vertices": nonconformal_vertices,
        "nonadjacent_image_edges": int(nonadjacent_image_edges),
        "max_exit_count_spread": int(max(spreads)),
        "horizontally_conformal": nonconformal_vertices == 0 and nonadjacent_image_edges == 0,
    }


def random_partition_conformality_residual(seed: int = 20261223, k: int = 3) -> float:
    """Backward-compatible scalar: mean variance with zero counts retained."""
    return float(
        random_partition_conformality_audit(seed=seed, k=k)[
            "mean_exit_count_variance_including_zeros"
        ]
    )


def _polar_factors(B: np.ndarray, r: int) -> tuple[dict[tuple[int, int], np.ndarray], dict[tuple[int, int], np.ndarray], list[np.ndarray]]:
    """Extract M_{vu} = |B_{vu}|, W_{vu} in O(r), and D_v = sum_u M_{vu} from Bochner matrix B."""
    M_map: dict[tuple[int, int], np.ndarray] = {}
    W_map: dict[tuple[int, int], np.ndarray] = {}
    D_list = [np.zeros((r, r), dtype=float) for _ in range(64)]

    for u, v, _ in q6_edges():
        # B_{uv} = -M_{uv} W_{uv}^T => -B_{uv} = U S V^T
        neg_Buv = -B[u * r:(u + 1) * r, v * r:(v + 1) * r]
        U, S, Vt = np.linalg.svd(neg_Buv)
        M_uv = (U * S) @ U.T
        W_uv = (U @ Vt).T  # so M_uv @ W_uv^T = U S Vt = neg_Buv
        M_vu = (Vt.T * S) @ Vt
        W_vu = W_uv.T

        M_map[(u, v)] = M_uv
        W_map[(u, v)] = W_uv
        M_map[(v, u)] = M_vu
        W_map[(v, u)] = W_vu
        D_list[u] += M_uv
        D_list[v] += M_vu

    return M_map, W_map, D_list


def cheeger_frustration_audit(sheaf: Q6VectorSheaf, seed: int = 20261223) -> dict:
    """Compute normalized Bochner spectrum, Q6 Cheeger constant h(Q6)=1/6,
    and sphere frustration constant eta_B = min_{||x_v||=1} (x^T B x)/(x^T D x).
    """
    r = sheaf.rank
    L0 = sheaf.assemble_laplacians()[0]
    split = block_bochner_weitzenboeck(L0, block_size=r)
    B = split.bochner
    D_diag = np.zeros_like(B)
    for v in range(64):
        D_diag[v * r:(v + 1) * r, v * r:(v + 1) * r] = B[v * r:(v + 1) * r, v * r:(v + 1) * r]

    # Symmetric normalization D^{-1/2} B D^{-1/2}
    ev_D, vec_D = np.linalg.eigh(D_diag)
    inv_sqrt_D = (vec_D / np.sqrt(np.maximum(ev_D, 1e-12))) @ vec_D.T
    Delta_B = 0.5 * (inv_sqrt_D @ B @ inv_sqrt_D + (inv_sqrt_D @ B @ inv_sqrt_D).T)
    ev_Delta = np.linalg.eigvalsh(Delta_B)
    lambda_min_B = float(ev_Delta[0])
    lambda_max_B = float(ev_Delta[-1])

    # Optimize sphere frustration eta_B over x_v in S^{r-1}
    rng = np.random.default_rng(seed)
    best_eta = float("inf")
    for _ in range(5):
        z0 = rng.normal(size=(64, r))
        z0 /= np.linalg.norm(z0, axis=1, keepdims=True)

        def obj(z_flat: np.ndarray) -> float:
            z = z_flat.reshape(64, r)
            z = z / np.linalg.norm(z, axis=1, keepdims=True)
            zf = z.reshape(-1)
            return float((zf @ (B @ zf)) / (zf @ (D_diag @ zf) + 1e-15))

        res = minimize(obj, z0.reshape(-1), method="BFGS", options={"maxiter": 120})
        best_eta = min(best_eta, float(res.fun))

    # Rayleigh quotient gives lambda_min_B <= eta_B (up to optimization/tolerance)
    return {
        "epistemic_status": (
            "PARTIAL / OPEN (normalized spectrum in [0,2] and BFGS sphere frustration "
            "upper bound verified; full Theorems 4.2-4.4 anisotropy/companion/O(d) bounds OPEN)"
        ),
        "rank": r,
        "q6_combinatorial_cheeger_h": 1.0 / 6.0,
        "lambda_min_normalized_B": lambda_min_B,
        "lambda_max_normalized_B": lambda_max_B,
        "sphere_frustration_eta_B": best_eta,
        "rayleigh_bound_satisfied": lambda_min_B <= best_eta + 1e-7,
        "spectrum_in_0_2": (lambda_min_B >= -1e-10) and (lambda_max_B <= 2.0 + 1e-10),
    }


def anisotropic_bochner_sheaf_example(seed: int = 26102) -> Q6VectorSheaf:
    """Construct a genuinely anisotropic Q6 vector sheaf (GL(2) restrictions, M_vu not proportional to I)."""
    rng = np.random.default_rng(seed)
    d0_int, d1_int, _ = __import__(
        "src.q6_cubical_complex", fromlist=["cubical_coboundaries_exact"]
    ).cubical_coboundaries_exact()
    edge_r: dict[tuple[int, int], np.ndarray] = {}
    for ei, (u, v, _) in enumerate(q6_edges()):
        # Distinct anisotropic scaling + rotation at each endpoint
        s_u = np.diag(rng.uniform(0.6, 1.8, size=2))
        q_u, _ = np.linalg.qr(rng.normal(size=(2, 2)))
        s_v = np.diag(rng.uniform(0.6, 1.8, size=2))
        q_v, _ = np.linalg.qr(rng.normal(size=(2, 2)))
        edge_r[(u, ei)] = s_u @ q_u
        edge_r[(v, ei)] = s_v @ q_v
    face_r = {
        (int(ei), fi): np.eye(2)
        for fi in range(d1_int.shape[0])
        for ei in np.nonzero(d1_int[fi])[0]
    }
    return Q6VectorSheaf(rank=2, edge_restrictions=edge_r, face_restrictions=face_r)


def anisotropic_gremban_walk_audit(
    sheaf: Q6VectorSheaf,
    n_steps: int = 20,
    seed: int = 20261223,
) -> dict:
    """Verify the generalized Gremban random walk on V x S^{r-1} (arXiv:2610.28455v3 Sec 4.3).

    Uses the exact paper transition matrix:
        P_{vu} = D_v^{-1/2} M_{vu} D_v^{-1/2},
        p(u | v, xi) = xi^T P_{vu} xi,
    and parallel-transport orientation xi' = W_{vu} xi.
    """
    r = sheaf.rank
    L0 = sheaf.assemble_laplacians()[0]
    B = block_bochner_weitzenboeck(L0, block_size=r).bochner
    M_map, W_map, D_list = _polar_factors(B, r)

    # Precompute D_v^{-1/2} and P_{vu} = D_v^{-1/2} M_{vu} D_v^{-1/2}
    D_inv_sqrt = []
    for v in range(64):
        ev, vec = np.linalg.eigh(0.5 * (D_list[v] + D_list[v].T))
        D_inv_sqrt.append((vec / np.sqrt(np.maximum(ev, 1e-12))) @ vec.T)
    P_map = {
        (v, u): D_inv_sqrt[v] @ M_map[(v, u)] @ D_inv_sqrt[v]
        for (v, u) in M_map
    }

    adj: list[list[int]] = [[] for _ in range(64)]
    for u, v, _ in q6_edges():
        adj[u].append(v)
        adj[v].append(u)

    rng = np.random.default_rng(seed)
    max_prob_sum_err = 0.0
    max_norm_drift = 0.0

    v_curr = 0
    xi_curr = rng.normal(size=r)
    xi_curr /= np.linalg.norm(xi_curr)

    x_test = rng.normal(size=(64, r))
    for _ in range(n_steps):
        nbrs = adj[v_curr]
        probs = np.array([
            float(xi_curr @ (P_map[(v_curr, u)] @ xi_curr))
            for u in nbrs
        ])
        max_prob_sum_err = max(max_prob_sum_err, abs(float(np.sum(probs)) - 1.0))
        probs = np.clip(probs, 0.0, None)
        probs /= np.sum(probs)

        idx = int(rng.choice(len(nbrs), p=probs))
        u_next = nbrs[idx]
        xi_next = W_map[(v_curr, u_next)] @ xi_curr
        max_norm_drift = max(max_norm_drift, abs(float(np.linalg.norm(xi_next)) - 1.0))
        v_curr, xi_curr = u_next, xi_next

    # Check anisotropy: whether D_v is non-scalar
    ev_D = np.linalg.eigvalsh(D_list[0])
    is_isotropic_Dv = bool(np.allclose(D_list[0], ev_D[0] * np.eye(r), atol=1e-9))

    # Exact expectation check in isotropic case: sum_u p(u|v,xi) x_u^T (W_{vu} xi) == ((I - Delta_B) x)_v^T xi
    iso_expectation_err = None
    if is_isotropic_Dv:
        xi0 = rng.normal(size=r)
        xi0 /= np.linalg.norm(xi0)
        v0 = 5
        exp_val = sum(
            float(xi0 @ (P_map[(v0, u)] @ xi0)) * float(x_test[u] @ (W_map[(v0, u)] @ xi0))
            for u in adj[v0]
        )
        B_row_x = sum(
            B[v0 * r:(v0 + 1) * r, u * r:(u + 1) * r] @ x_test[u]
            for u in adj[v0]
        )
        pred = float((np.linalg.solve(D_list[v0], -B_row_x)) @ xi0)
        iso_expectation_err = abs(exp_val - pred)

    return {
        "state_space": f"V(Q6) x S^{r - 1}",
        "is_isotropic_Dv": is_isotropic_Dv,
        "steps_simulated": n_steps,
        "max_transition_prob_sum_error": max_prob_sum_err,
        "max_orientation_norm_drift": max_norm_drift,
        "isotropic_expectation_match_error": iso_expectation_err,
    }


def train_q6_sheaf_mpnn_conviction_audit(seed: int = 20261223) -> dict:
    """Train a compact 1-layer Sheaf-MPNN on a synthetic heterophilic Q6 task,
    compute the node-level conviction score & Forman profile (arXiv:2610.28455 Sec 6),
    and evaluate frozen-model node-removal interventions (top-k vs random vs bottom-k).
    """
    rng = np.random.default_rng(seed)
    edges = q6_edges()
    # Synthetic heterophilic node classification on Q6:
    # target y_v = parity(v) in {0, 1}; input features X in R^{64 x 2} are noisy
    # twisted embeddings where neighbor signals flip sign along edges.
    y = np.array([bin(v).count("1") % 2 for v in range(64)], dtype=float)
    X = np.zeros((64, 2), dtype=float)
    for v in range(64):
        sign = 1.0 if y[v] == 1 else -1.0
        X[v] = sign * np.array([1.0, -0.6]) + rng.normal(0.0, 0.35, size=2)
    # Plant higher signal importance on a subset of vertices (e.g. high-weight hubs)
    for v in range(16):
        X[v] *= 1.8

    # Parameterize 6 axis-wise SO(2) angles (6 params) + readout w (2 params) + bias b (1 param)
    # + diffusion step alpha (1 param) = 10 learnable parameters
    def forward(params: np.ndarray, X_in: np.ndarray):
        angles = params[:6]
        alpha = float(np.tanh(params[6])) * 0.15  # stable step in (-0.15, 0.15)
        w = params[7:9]
        b = params[9]
        transports = {
            (u, v): np.array([
                [np.cos(angles[ax]), -np.sin(angles[ax])],
                [np.sin(angles[ax]), np.cos(angles[ax])],
            ])
            for u, v, ax in edges
        }
        sheaf = Q6VectorSheaf.from_edge_transports(transports, rank=2)
        L0 = sheaf.assemble_laplacians()[0]
        H = X_in.reshape(-1) - alpha * (L0 @ X_in.reshape(-1))
        H = H.reshape(64, 2)
        logits = H @ w + b
        probs = 1.0 / (1.0 + np.exp(-np.clip(logits, -20.0, 20.0)))
        return probs, sheaf, L0, H

    def loss_fn(params: np.ndarray) -> float:
        probs, _, _, _ = forward(params, X)
        eps = 1e-9
        bce = -np.mean(y * np.log(probs + eps) + (1.0 - y) * np.log(1.0 - probs + eps))
        return float(bce + 1e-4 * np.sum(params**2))

    p0 = rng.normal(0.0, 0.2, size=10)
    res = minimize(loss_fn, p0, method="BFGS", options={"maxiter": 80})
    probs_full, sheaf_learned, L0_learned, H_learned = forward(res.x, X)
    acc_full = float(np.mean((probs_full >= 0.5) == y))
    loss_full = loss_fn(res.x)

    # Bochner-Forman decomposition of the learnt operator
    split = block_bochner_weitzenboeck(L0_learned, block_size=2)
    forman_traces = [float(np.trace(blk)) for blk in split.forman_blocks]

    # Node-level conviction score per arXiv:2610.28455v3 Sec 6: c_t(u) = ||X_t[u]||_F
    conviction = np.linalg.norm(H_learned, axis=1)

    # Frozen-model intervention: zero out top-k vs random-k vs bottom-k nodes in X_in
    k_remove = 12
    order = np.argsort(conviction)
    bottom_idx = order[:k_remove]
    top_idx = order[-k_remove:]
    rand_idx = rng.choice(64, size=k_remove, replace=False)

    def eval_masked(idx: np.ndarray) -> dict:
        X_m = X.copy()
        X_m[idx] = 0.0
        p_m, _, _, _ = forward(res.x, X_m)
        eps = 1e-9
        bce_m = float(-np.mean(y * np.log(p_m + eps) + (1.0 - y) * np.log(1.0 - p_m + eps)))
        acc_m = float(np.mean((p_m >= 0.5) == y))
        return {"bce_loss": bce_m, "accuracy": acc_m, "loss_increase": bce_m - loss_full}

    return {
        "epistemic_status": "NUMERIC / SYNTHETIC (1-layer prototype on synthetic Q6 parity task, not a full benchmark reproduction)",
        "conviction_definition": "c_t(u) = ||H_learned[u]||_F (arXiv:2610.28455v3 Sec 6)",
        "forman_profile_note": "orthogonal SO(2) transports yield zero degree-0 Forman term",
        "task": "synthetic_q6_heterophilic_parity",
        "trained_accuracy": acc_full,
        "trained_loss": loss_full,
        "forman_profile_mean_trace": float(np.mean(forman_traces)),
        "conviction_min": float(conviction.min()),
        "conviction_max": float(conviction.max()),
        "intervention_k": k_remove,
        "remove_top_k_conviction": eval_masked(top_idx),
        "remove_random_k": eval_masked(rand_idx),
        "remove_bottom_k_conviction": eval_masked(bottom_idx),
    }
