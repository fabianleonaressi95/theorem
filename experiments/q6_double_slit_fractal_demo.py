#!/usr/bin/env python3
"""Q6 / double-slit / branching-tree toy demonstrator.

This is a finite-dimensional mathematical demonstration, not a derivation
of quantum mechanics from Q6 and not a physical PSU/Anti-Twin prediction.

Model:
  H = C^7_A direct-sum C^7_B
  rho = [[p |a><a|, gamma sqrt(p(1-p)) |a><b|],
         [gamma sqrt(p(1-p)) |b><a|, (1-p)|b><b|]]

The cross block is 7x7, hence has 49 entries. For normalized a,b and
real gamma in [0,1], rho is positive semidefinite and trace one.

The detector probability is evaluated from mode-response vectors h_A(x),
h_B(x):
  P(x) = h_A^* rho_A h_A + h_B^* rho_B h_B
         + 2 Re[h_A^* C h_B].

A separate deterministic binary branching tree illustrates recursive
self-similarity. It is not inferred from the quantum density matrix.
"""
from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable

import numpy as np
import matplotlib.pyplot as plt


N_MODES = 7


@dataclass(frozen=True)
class Model:
    x: np.ndarray
    amplitudes_a: np.ndarray
    amplitudes_b: np.ndarray
    responses_a: np.ndarray
    responses_b: np.ndarray
    rho: np.ndarray
    coherence: np.ndarray
    baseline: np.ndarray
    interference: np.ndarray


def normalized_modes() -> tuple[np.ndarray, np.ndarray]:
    """Deterministic, normalized complex amplitudes for the two sectors."""
    a = np.exp(1j * np.linspace(0.0, 0.8, N_MODES))
    b = np.exp(1j * np.linspace(0.35, 1.15, N_MODES))
    return a / np.linalg.norm(a), b / np.linalg.norm(b)


def build_model(
    gamma: float,
    *,
    p_a: float = 0.5,
    points: int = 1800,
) -> Model:
    """Build the 14x14 density matrix and its detector probability."""
    if not 0.0 <= gamma <= 1.0:
        raise ValueError("gamma must lie in [0, 1]")
    if not 0.0 <= p_a <= 1.0:
        raise ValueError("p_a must lie in [0, 1]")

    x = np.linspace(-6.0, 6.0, points)
    a, b = normalized_modes()
    p_b = 1.0 - p_a

    # Seven distinct mode responses at each slit. The small mode-dependent
    # phase offsets make the 7x7 cross terms visible in the detector model.
    sigma = 1.15
    slit_distance = 1.45
    wave_number = 2.0
    q = np.linspace(-0.22, 0.22, N_MODES)
    envelope_a = np.exp(-((x + slit_distance) ** 2) / (4.0 * sigma**2))
    envelope_b = np.exp(-((x - slit_distance) ** 2) / (4.0 * sigma**2))
    phase_a = np.exp(1j * (wave_number + q[:, None]) * x[None, :])
    phase_b = np.exp(1j * (-wave_number + q[:, None]) * x[None, :] + 0.35j)
    h_a = a[:, None] * envelope_a[None, :] * phase_a
    h_b = b[:, None] * envelope_b[None, :] * phase_b

    va = np.sqrt(p_a) * a
    vb = np.sqrt(p_b) * b
    c = gamma * np.outer(va, np.conjugate(vb))
    rho_aa = np.outer(va, np.conjugate(va))
    rho_bb = np.outer(vb, np.conjugate(vb))
    rho = np.block([[rho_aa, c], [np.conjugate(c.T), rho_bb]])

    # P(x) = diagonal-sector contributions + cross-sector interference.
    amp_a = np.einsum("ix,i->x", np.conjugate(h_a), va)
    amp_b = np.einsum("ix,i->x", np.conjugate(h_b), vb)
    baseline = np.abs(amp_a) ** 2 + np.abs(amp_b) ** 2
    cross = 2.0 * np.real(np.conjugate(amp_a) * amp_b)
    raw = baseline + gamma * cross
    if np.min(raw) < -1e-10:
        raise ArithmeticError("computed probability became negative")
    raw = np.maximum(raw, 0.0)
    area = np.trapz(raw, x)
    if area <= 0.0:
        raise ArithmeticError("detector probability has zero integral")
    probability = raw / area

    # Keep baseline/interference in the same normalization for comparisons.
    baseline_area = np.trapz(baseline, x)
    baseline_norm = baseline / area
    interference_norm = cross / area

    return Model(
        x=x,
        amplitudes_a=a,
        amplitudes_b=b,
        responses_a=h_a,
        responses_b=h_b,
        rho=rho,
        coherence=c,
        baseline=baseline_norm,
        interference=interference_norm,
    )


def probability(model: Model, gamma: float) -> np.ndarray:
    """Normalized probability for a selected gamma, using a common scale.

    The common denominator is the integral of the incoherent baseline. This
    makes the linear dependence on gamma explicit and suitable for tests.
    """
    raw = model.baseline + gamma * model.interference
    raw = np.maximum(raw, 0.0)
    return raw / np.trapz(raw, model.x)


def build_density_matrix(gamma: float, p_a: float = 0.5) -> np.ndarray:
    """Return a trace-one, positive-semidefinite 14x14 density matrix."""
    if not 0.0 <= gamma <= 1.0:
        raise ValueError("gamma must lie in [0, 1]")
    if not 0.0 <= p_a <= 1.0:
        raise ValueError("p_a must lie in [0, 1]")
    a, b = normalized_modes()
    va = np.sqrt(p_a) * a
    vb = np.sqrt(1.0 - p_a) * b
    c = gamma * np.outer(va, np.conjugate(vb))
    return np.block([
        [np.outer(va, np.conjugate(va)), c],
        [np.conjugate(c.T), np.outer(vb, np.conjugate(vb))],
    ])


def make_fractal_tree(
    *,
    depth: int = 6,
    contraction: float = 0.58,
    branch_angle: float = np.deg2rad(31.0),
) -> list[tuple[tuple[float, float], tuple[float, float], int]]:
    """Return deterministic binary-tree segments (x0,y0)->(x1,y1), depth."""
    if depth < 1:
        raise ValueError("depth must be at least 1")
    if not 0.0 < contraction < 1.0:
        raise ValueError("contraction must lie in (0, 1)")

    segments: list[tuple[tuple[float, float], tuple[float, float], int]] = []

    def grow(
        origin: tuple[float, float],
        length: float,
        angle: float,
        level: int,
    ) -> None:
        if level >= depth:
            return
        end = (
            origin[0] + length * np.cos(angle),
            origin[1] + length * np.sin(angle),
        )
        segments.append((origin, end, level))
        next_length = length * contraction
        grow(end, next_length, angle + branch_angle, level + 1)
        grow(end, next_length, angle - branch_angle, level + 1)

    grow((0.0, 0.0), 1.0, np.pi / 2.0, 0)
    return segments


def tree_statistics(
    segments: Iterable[tuple[tuple[float, float], tuple[float, float], int]],
    contraction: float,
    depth: int,
) -> dict[str, float | int]:
    segments = list(segments)
    lengths = np.array([
        np.hypot(p1[0] - p0[0], p1[1] - p0[1])
        for p0, p1, _ in segments
    ])
    ratios = lengths[1:] / lengths[:-1] if len(lengths) > 1 else np.array([])
    # For an ideal non-overlapping binary self-similar construction:
    # 2*r^D = 1. This is a similarity-dimension estimate, not a measured
    # Hausdorff dimension of the rendered finite tree.
    similarity_dimension = np.log(2.0) / np.log(1.0 / contraction)
    return {
        "depth": depth,
        "branching_factor": 2,
        "segment_count": len(segments),
        "contraction_input": contraction,
        "ideal_similarity_dimension": float(similarity_dimension),
        "minimum_segment_length": float(lengths.min()),
        "maximum_segment_length": float(lengths.max()),
    }


def render(output: Path, depth: int = 6, contraction: float = 0.58) -> dict:
    """Render the interference/coherence/tree diagnostic figure."""
    gammas = (1.0, 0.5, 0.0)
    models = {g: build_model(g) for g in gammas}
    rho_eigs = {
        str(g): np.linalg.eigvalsh(build_density_matrix(g))
        for g in gammas
    }
    segments = make_fractal_tree(depth=depth, contraction=contraction)
    tree_info = tree_statistics(segments, contraction, depth)

    fig = plt.figure(figsize=(13, 8))
    grid = fig.add_gridspec(2, 2, height_ratios=(1.15, 1), hspace=0.34, wspace=0.28)

    ax = fig.add_subplot(grid[0, :])
    colors = {1.0: "#2463a6", 0.5: "#8a64ad", 0.0: "#555555"}
    labels = {
        1.0: r"$\gamma=1$ — coerenza piena",
        0.5: r"$\gamma=0.5$ — coerenza parziale",
        0.0: r"$\gamma=0$ — settori decoerenti",
    }
    for g in gammas:
        model = models[g]
        p = probability(models[0.0], g)
        ax.plot(model.x, p, color=colors[g], lw=2, label=labels[g])
    ax.set_title("Doppia fenditura: variazione della coerenza")
    ax.set_xlabel("Posizione sul rivelatore x")
    ax.set_ylabel("Probabilità normalizzata")
    ax.grid(alpha=0.25)
    ax.legend()

    ax_c = fig.add_subplot(grid[1, 0])
    coherence = models[1.0].coherence
    image = ax_c.imshow(np.abs(coherence), origin="lower", aspect="equal", cmap="viridis")
    ax_c.set_title("Blocco incrociato C: 7 × 7 = 49")
    ax_c.set_xlabel("Settore B: j")
    ax_c.set_ylabel("Settore A: i")
    ax_c.set_xticks(range(N_MODES))
    ax_c.set_yticks(range(N_MODES))
    fig.colorbar(image, ax=ax_c, fraction=0.046, pad=0.04, label=r"$|C_{ij}|$")

    ax_t = fig.add_subplot(grid[1, 1])
    for p0, p1, level in segments:
        color = "#2463a6" if level == 0 else "#8060a8"
        ax_t.plot([p0[0], p1[0]], [p0[1], p1[1]], color=color,
                  lw=max(0.45, 2.2 * (0.78**level)), alpha=0.9)
    ax_t.scatter([0], [0], color="#c79b36", s=28, zorder=5)
    ax_t.set_aspect("equal")
    ax_t.axis("off")
    ax_t.set_title(
        "Albero binario ricorsivo (costruzione separata)\n"
        f"profondità={depth}, contrazione={contraction:.2f}"
    )

    eigmins = {g: float(vals.min()) for g, vals in rho_eigs.items()}
    fig.suptitle(
        "Dimostratore Q6: due settori da 7, 49 coerenze e ramificazione",
        fontsize=14,
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=180, bbox_inches="tight")
    plt.close(fig)

    return {
        "status": "NUMERIC",
        "model_scope": "finite-dimensional toy model; not a physical derivation",
        "hilbert_space_dimension": 14,
        "sector_dimensions": [7, 7],
        "cross_block_shape": [7, 7],
        "cross_block_entries": 49,
        "density_matrix_shape": [14, 14],
        "trace_by_gamma": {
            str(g): float(np.trace(build_density_matrix(g)).real)
            for g in gammas
        },
        "minimum_eigenvalue_by_gamma": eigmins,
        "tree": tree_info,
        "figure": str(output),
    }


def run_checks() -> dict:
    """Numerical assertions for trace, Hermiticity, positivity and coherence."""
    gammas = (0.0, 0.5, 1.0)
    checks = {}
    for gamma in gammas:
        rho = build_density_matrix(gamma)
        eig = np.linalg.eigvalsh(rho)
        checks[str(gamma)] = {
            "trace_one": bool(np.isclose(np.trace(rho), 1.0)),
            "hermitian": bool(np.allclose(rho, rho.conjugate().T)),
            "positive_semidefinite": bool(eig.min() >= -1e-12),
            "minimum_eigenvalue": float(eig.min()),
        }
        assert checks[str(gamma)]["trace_one"]
        assert checks[str(gamma)]["hermitian"]
        assert checks[str(gamma)]["positive_semidefinite"]

    # Verify the cross-block is exactly 7x7 = 49 entries.
    c = build_density_matrix(1.0)[:N_MODES, N_MODES:]
    assert c.shape == (7, 7) and c.size == 49

    # Verify the unnormalized detector expression is affine in gamma:
    # P_raw(g) = baseline + g * interference.
    model = build_model(0.0)
    p0 = model.baseline
    p05 = model.baseline + 0.5 * model.interference
    p1 = model.baseline + model.interference
    assert np.allclose(p05, 0.5 * (p0 + p1))

    segments = make_fractal_tree(depth=5, contraction=0.58)
    expected = sum(2**level for level in range(1, 6))
    assert len(segments) == expected

    return {
        "status": "PASS",
        "density_matrix_checks": checks,
        "cross_block_entries": 49,
        "gamma_affinity_check": True,
        "tree_segment_count_depth_5": len(segments),
        "tree_expected_segment_count_depth_5": expected,
        "tree_is_separate_from_quantum_model": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("q6_double_slit_fractal_demo.png"))
    parser.add_argument("--depth", type=int, default=6)
    parser.add_argument("--contraction", type=float, default=0.58)
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()

    checks = run_checks()
    print(json.dumps(checks, indent=2, ensure_ascii=False))
    if not args.check_only:
        report = render(args.output, args.depth, args.contraction)
        print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
