"""Numerical audit for T171: covariance-mediated barycentric response.

This script checks finite-dimensional identities; it does not certify a
mechanical branch or any dynamical/Green--Kubo interpretation.
"""
from __future__ import annotations

import json
import numpy as np


def probabilities(v, theta, weights):
    logits = np.log(weights) + v @ theta
    logits -= np.max(logits)
    p = np.exp(logits)
    return p / p.sum()


def moments(v, p):
    c = p @ v
    centered = v - c
    covariance = (centered * p[:, None]).T @ centered
    return c, covariance


def audit(seed: int = 171, n: int = 19, d: int = 3):
    rng = np.random.default_rng(seed)
    v = rng.normal(size=(n, d))
    weights = np.exp(rng.normal(size=n))
    theta = rng.normal(size=d)
    eps = 1.0e-6

    p = probabilities(v, theta, weights)
    c, sigma = moments(v, p)

    # Hessian(log Z) equals covariance; gradient(log Z) equals barycentre.
    def logz(x):
        z = np.log(weights) + v @ x
        m = np.max(z)
        return m + np.log(np.exp(z - m).sum())

    grad_fd = np.empty(d)
    grad_fd = np.empty(d)
    for j in range(d):
        ej = np.eye(d)[j]
        grad_fd[j] = (logz(theta + eps * ej) - logz(theta - eps * ej)) / (2 * eps)

    hess_fd = np.empty((d, d))
    # A second difference at eps=1e-6 amplifies roundoff. Use a
    # separately scaled step; first-derivative checks retain eps=1e-6.
    eps_hess = 2.0e-4
    for j in range(d):
        ej = np.eye(d)[j]
        for k in range(d):
            ek = np.eye(d)[k]
            hess_fd[j, k] = (
                logz(theta + eps_hess * ej + eps_hess * ek)
                - logz(theta + eps_hess * ej - eps_hess * ek)
                - logz(theta - eps_hess * ej + eps_hess * ek)
                + logz(theta - eps_hess * ej - eps_hess * ek)
            ) / (4 * eps_hess**2)

    # Along theta(t)=theta+t*g, dc/dt = Sigma*g.
    g = rng.normal(size=d)
    p_plus = probabilities(v, theta + eps * g, weights)
    p_minus = probabilities(v, theta - eps * g, weights)
    c_plus, _ = moments(v, p_plus)
    c_minus, _ = moments(v, p_minus)
    derivative_fd = (c_plus - c_minus) / (2 * eps)
    derivative_exact = sigma @ g

    # Moving-landmark derivative with q-dependent weights and potential.
    velocity = rng.normal(size=(n, d))
    dlog_a = rng.normal(size=n)
    dphi = rng.normal(size=n)
    tau = 0.37
    # Current p is treated as the normalized distribution at q=0.
    score = dlog_a + tau * dphi
    # Since phi0(q)=theta·v(q), its derivative includes theta·v_dot.
    score = dlog_a + velocity @ theta + tau * dphi
    moving_exact = p @ velocity + ((v - c) * p[:, None]).T @ score
    # Reconstruct a smooth one-parameter family and compare by centered FD.
    phi0 = v @ theta / tau
    a0 = weights

    def moving_barycentre(q):
        vq = v + q * velocity
        aq = a0 * np.exp(q * dlog_a)
        phiq = vq @ theta / tau + q * dphi
        logits = np.log(aq) + tau * phiq
        logits -= np.max(logits)
        pq = np.exp(logits)
        pq /= pq.sum()
        return pq @ vq

    moving_fd = (moving_barycentre(eps) - moving_barycentre(-eps)) / (2 * eps)

    # Covariance PSD and diameter bound.
    eig = np.linalg.eigvalsh((sigma + sigma.T) / 2)
    diameter = np.max(np.linalg.norm(v[:, None, :] - v[None, :, :], axis=2))
    bound = diameter**2 / 4

    result = {
        "seed": seed,
        "n_landmarks": n,
        "dimension": d,
        "gradient_log_partition_error": float(np.linalg.norm(grad_fd - c)),
        "hessian_log_partition_error": float(np.linalg.norm(hess_fd - sigma)),
        "affine_response_error": float(np.linalg.norm(derivative_fd - derivative_exact)),
        "moving_configuration_error": float(np.linalg.norm(moving_fd - moving_exact)),
        "minimum_covariance_eigenvalue": float(eig.min()),
        "operator_norm_covariance": float(np.linalg.norm(sigma, 2)),
        "diameter_squared_over_four": float(bound),
        "diameter_bound_holds": bool(np.linalg.norm(sigma, 2) <= bound + 1e-10),
    }
    return result


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
