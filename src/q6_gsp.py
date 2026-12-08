"""Graph Signal Processing baselines for the six-cube Q6.

The module is intentionally limited to the Q6 1-skeleton (64 vertices,
192 edges). It uses the repository's canonical incidence builder and
NumPy only. Random comparison graphs are produced by degree-preserving
2-switches from Q6; they are a switch-chain null ensemble, not samples
claimed to be uniform over all connected 6-regular graphs.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from src.rgs_q6_equivariant_cochains import build_q6_cochain_complex


N_VERTICES = 64
DEGREE = 6
EXPECTED_SPECTRUM = np.repeat(2 * np.arange(7, dtype=float),
                              [1, 6, 15, 20, 15, 6, 1])


def q6_adjacency(complex_data=None) -> np.ndarray:
    """Return the symmetric 64x64 unweighted adjacency matrix of Q6."""
    c = build_q6_cochain_complex() if complex_data is None else complex_data
    A = np.zeros((N_VERTICES, N_VERTICES), dtype=np.float64)
    for u, v, _axis in c["edges"]:
        A[u, v] = A[v, u] = 1.0
    return A


def graph_laplacian(adjacency: np.ndarray) -> np.ndarray:
    """Combinatorial Laplacian D-A for a finite undirected graph."""
    A = np.asarray(adjacency, dtype=np.float64)
    if A.shape != (N_VERTICES, N_VERTICES):
        raise ValueError("adjacency must have shape (64, 64)")
    if not np.all(np.isfinite(A)) or not np.allclose(A, A.T, atol=0, rtol=0):
        raise ValueError("adjacency must be finite and exactly symmetric")
    if np.any(np.diag(A) != 0) or np.any(A < 0):
        raise ValueError("adjacency must be loop-free and nonnegative")
    if not np.allclose(A, np.rint(A), atol=0, rtol=0):
        raise ValueError("this benchmark expects integer unweighted adjacency")
    return np.diag(A.sum(axis=1)) - A


def exact_q6_spectrum() -> np.ndarray:
    """Return the exact Q6 vertex-Laplacian spectrum as sorted integers."""
    return EXPECTED_SPECTRUM.copy()


def heat_diffusion(adjacency: np.ndarray, signal: np.ndarray,
                   times=(0.0, 0.05, 0.2, 0.5, 1.0),
                   diffusivity: float = 1.0) -> dict:
    """Solve x(t)=exp(-diffusivity*t*L)x(0) by symmetric eigendecomposition.

    Returns the eigenvalues, eigenvectors, evolved signals, and diagnostics.
    The finite-dimensional solution is evaluated spectrally; no time-step
    discretization is used.
    """
    A = np.asarray(adjacency, dtype=np.float64)
    x0 = np.asarray(signal, dtype=np.float64)
    ts = np.asarray(times, dtype=np.float64)
    if x0.shape != (N_VERTICES,) or not np.all(np.isfinite(x0)):
        raise ValueError("signal must be a finite vector of shape (64,)")
    if ts.ndim != 1 or len(ts) == 0 or not np.all(np.isfinite(ts)) or np.any(ts < 0):
        raise ValueError("times must be a nonempty finite nonnegative vector")
    if not np.isfinite(diffusivity) or diffusivity < 0:
        raise ValueError("diffusivity must be finite and nonnegative")
    L = graph_laplacian(A)
    eigenvalues, eigenvectors = np.linalg.eigh(L)
    coefficients = eigenvectors.T @ x0
    states = np.stack([
        eigenvectors @ (np.exp(-diffusivity * t * eigenvalues) * coefficients)
        for t in ts
    ])
    mean = float(np.mean(x0))
    centered0 = x0 - mean
    initial_energy = float(centered0 @ centered0)
    energies = np.sum((states - mean) ** 2, axis=1)
    ratios = (energies / initial_energy if initial_energy > 0
              else np.zeros_like(energies))
    return {
        "times": ts,
        "states": states,
        "eigenvalues": eigenvalues,
        "eigenvectors": eigenvectors,
        "mean": mean,
        "energy": energies,
        "energy_ratio": ratios,
        "mass_drift": np.sum(states, axis=1) - np.sum(x0),
        "energy_monotone": bool(np.all(np.diff(energies) <= 1e-10)),
    }


def _is_connected(adjacency: np.ndarray) -> bool:
    seen = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for v in np.flatnonzero(adjacency[u]):
            v = int(v)
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return len(seen) == N_VERTICES


def degree_preserving_rewire(adjacency: np.ndarray, seed: int,
                             accepted_switches: int = 960,
                             max_attempts: int | None = None) -> dict:
    """Generate a connected 6-regular comparison graph by simple 2-switches.

    Each accepted switch replaces (a,b),(c,d) by (a,d),(c,b), requiring
    four distinct vertices and absent replacement edges. The degree
    sequence is preserved exactly. If the final graph is disconnected,
    the routine raises rather than silently returning a disconnected null.
    """
    A = np.asarray(adjacency, dtype=np.float64).copy()
    graph_laplacian(A)  # validates shape, symmetry, loops and weights
    if not np.all(A.sum(axis=1) == DEGREE):
        raise ValueError("starting graph must be 6-regular")
    if not _is_connected(A):
        raise ValueError("starting graph must be connected")
    if accepted_switches < 0:
        raise ValueError("accepted_switches must be nonnegative")
    rng = np.random.default_rng(seed)
    edges = [tuple(map(int, e)) for e in np.argwhere(np.triu(A, 1))]
    target = int(accepted_switches)
    limit = int(max_attempts if max_attempts is not None
                else max(100, 50 * max(1, target)))
    accepted = attempts = 0
    while accepted < target and attempts < limit:
        attempts += 1
        i, j = rng.integers(0, len(edges), size=2)
        if i == j:
            continue
        a, b = edges[int(i)]
        c, d = edges[int(j)]
        if len({a, b, c, d}) != 4:
            continue
        if A[a, d] or A[c, b]:
            continue
        A[a, b] = A[b, a] = 0.0
        A[c, d] = A[d, c] = 0.0
        A[a, d] = A[d, a] = 1.0
        A[c, b] = A[b, c] = 1.0
        edges[int(i)] = (min(a, d), max(a, d))
        edges[int(j)] = (min(c, b), max(c, b))
        accepted += 1
    if accepted != target:
        raise RuntimeError(f"accepted only {accepted}/{target} switches")
    if not _is_connected(A):
        raise RuntimeError("rewired comparison graph is disconnected")
    if not np.array_equal(A.sum(axis=1), np.full(N_VERTICES, DEGREE)):
        raise ArithmeticError("degree sequence changed during rewiring")
    return {"adjacency": A, "accepted_switches": accepted,
            "attempts": attempts, "connected": True,
            "seed": int(seed)}


def _signal(seed: int = 20261208) -> np.ndarray:
    """Deterministic zero-mean unit-norm random graph signal."""
    rng = np.random.default_rng(seed)
    x = rng.normal(size=N_VERTICES)
    x -= np.mean(x)
    return x / np.linalg.norm(x)


def _graph_summary(adjacency: np.ndarray, signal: np.ndarray,
                   times=(0.05, 0.2, 0.5, 1.0)) -> dict:
    result = heat_diffusion(adjacency, signal, times=times)
    eigenvalues = result["eigenvalues"]
    # For a connected graph, the second eigenvalue is the spectral gap.
    return {
        "spectral_gap": float(eigenvalues[1]),
        "largest_eigenvalue": float(eigenvalues[-1]),
        "heat_energy_ratio": [float(x) for x in result["energy_ratio"]],
        "heat_trace": [
            float(np.sum(np.exp(-float(t) * eigenvalues))) for t in times
        ],
        "mass_drift_max_abs": float(np.max(np.abs(result["mass_drift"]))),
        "energy_monotone": result["energy_monotone"],
    }


def run_q6_gsp_benchmark(seed: int = 20261208,
                         n_null: int = 20,
                         accepted_switches: int = 960) -> dict:
    """Run reproducible Q6-vs-rewired-regular graph GSP baseline."""
    if n_null < 1:
        raise ValueError("n_null must be at least one")
    c = build_q6_cochain_complex()
    A = q6_adjacency(c)
    L = graph_laplacian(A)
    numerical = np.linalg.eigvalsh(L)
    expected = exact_q6_spectrum()
    spectral_error = float(np.max(np.abs(numerical - expected)))
    signal = _signal(seed + 1)
    q6_summary = _graph_summary(A, signal)
    null_summaries = []
    switch_counts = []
    for k in range(n_null):
        rewired = degree_preserving_rewire(
            A, seed=seed + 1000 + k,
            accepted_switches=accepted_switches)
        null_summaries.append(_graph_summary(rewired["adjacency"], signal))
        switch_counts.append(rewired["accepted_switches"])
    gaps = np.asarray([s["spectral_gap"] for s in null_summaries])
    return {
        "schema": "q6-gsp-benchmark-v1",
        "seed": int(seed),
        "n_null": int(n_null),
        "null_model": (
            "connected 6-regular graphs generated by degree-preserving "
            "2-switches starting from Q6; not claimed uniform"
        ),
        "dimensions": {"vertices": 64, "edges": 192},
        "q6": q6_summary,
        "null_model_summary": {
            "spectral_gap_mean": float(np.mean(gaps)),
            "spectral_gap_std": float(np.std(gaps, ddof=1)) if n_null > 1 else 0.0,
            "spectral_gap_min": float(np.min(gaps)),
            "spectral_gap_max": float(np.max(gaps)),
            "replicates": null_summaries,
            "accepted_switches": switch_counts,
        },
        "audit": {
            "degree_six": bool(np.all(A.sum(axis=1) == 6)),
            "connected": _is_connected(A),
            "spectrum_max_abs_error": spectral_error,
            "spectrum_matches_exact": bool(spectral_error < 1e-9),
            "heat_energy_monotone": bool(
                q6_summary["energy_monotone"]
                and all(s["energy_monotone"] for s in null_summaries)),
            "heat_mass_conserved": bool(
                q6_summary["mass_drift_max_abs"] < 1e-10
                and all(s["mass_drift_max_abs"] < 1e-10
                        for s in null_summaries)),
        },
    }


def write_benchmark(path: str | Path, **kwargs) -> dict:
    """Run benchmark and write stable, indented JSON output."""
    report = run_q6_gsp_benchmark(**kwargs)
    Path(path).write_text(json.dumps(report, indent=2, sort_keys=True) + "\n",
                          encoding="utf-8")
    return report


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="results/q6_gsp_benchmark.json")
    parser.add_argument("--seed", type=int, default=20261208)
    parser.add_argument("--n-null", type=int, default=20)
    parser.add_argument("--switches", type=int, default=960)
    args = parser.parse_args()
    report = write_benchmark(args.output, seed=args.seed, n_null=args.n_null,
                             accepted_switches=args.switches)
    print(json.dumps(report, indent=2, sort_keys=True))
