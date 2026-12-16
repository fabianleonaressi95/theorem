#!/usr/bin/env python3
"""Cross-audit of PRs #1374-#1376. Requires NumPy."""
import json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "audits" / "ROADMAP_CROSS_AUDIT_1374_1376.json"


def zstr(n):
    fib = [1, 2, 3, 5, 8, 13]
    bits = [0] * len(fib)
    for f in reversed(fib):
        if f <= n:
            bits[fib.index(f)] = 1
            n -= f
    return "".join(map(str, bits)).lstrip("0") or "0"


def audit_zeckendorf():
    codes = {n: zstr(n) for n in range(8)}
    table = {(a, b): a ^ b for a in range(8) for b in range(8)}
    assert len(table) == 64

    def influence(a, b):
        n = max(len(a), len(b))
        a, b = a.rjust(n, "0"), b.rjust(n, "0")
        for i, (x, y) in enumerate(zip(a, b)):
            if x != y:
                return n - i
        return 0

    max_influence = max(
        influence(codes[a ^ c], codes[(a ^ 1) ^ c])
        for a in range(8) for c in range(8)
    )
    return {
        "status": "NO_GO_NOT_ESTABLISHED",
        "codes_0_to_7": codes,
        "max_code_length": max(map(len, codes.values())),
        "finite_operation_table_entries": len(table),
        "observed_influence_on_fixed_domain": max_influence,
        "conclusion": (
            "A finite maximum on the fixed 0..7 domain is not evidence of "
            "unbounded propagation. Any operation on 8 symbols has a finite "
            "lookup transducer; with 3-bit F2^3 labels, XOR is letter-to-letter. "
            "A nontrivial theorem must specify an unbounded Zeckendorf domain "
            "and one uniform transducer model."
        ),
        "still_open": [
            "canonical zone-to-F2^3 map preserving the desired ANOVA sectors",
            "constrained/minimal transducer preserving sector structure",
            "uniform transducer for an explicitly unbounded Zeckendorf relation",
        ],
    }


def audit_cyclopean():
    labels = np.array([0, 3, 2, 7, 1, 4, 6, 5])
    z_left, z_right = labels.copy(), labels.copy()
    match = float(np.mean(z_left == z_right))
    assert match == 1.0

    d2 = np.array([[0.3, 1.2, 0.7], [2.0, 0.2, 1.0], [0.8, 0.4, 1.4]])
    disp = np.array([0.01, 0.12, 0.4])[:, None]
    lambda_labels = {}
    for lam in (0.0, 0.5, 2.0, 8.0):
        weights = 1.0 + lam * disp
        lambda_labels[str(lam)] = np.argmin(d2 * weights, axis=1).tolist()
    assert len({tuple(v) for v in lambda_labels.values()}) == 1
    return {
        "status": "COORDINATE_IDENTITY_CONFIRMED_PHYSIOLOGICAL_PANUM_OPEN",
        "cyclopean_zone_match": match,
        "match_interpretation": (
            "The 1.000 score follows from copying the same cyclopean labels "
            "to both eyes. It certifies coordinate-label consistency, not "
            "independent validation of Panum fusional tolerance."
        ),
        "lambda_sweep_labels": lambda_labels,
        "lambda_sweep_finding": (
            "The code multiplies every centroid distance for a given sample "
            "by the same positive scalar. The argmin is invariant, so this "
            "lambda sweep does not explore a genuine Pareto trade-off."
        ),
        "stability": "NOT_TESTED_IN_CYCLOPEAN_SCRIPT",
        "q6_zone_to_T_map": "OPEN",
        "panum_physiology": "OPEN: no calibrated fusional-area validation.",
    }


def audit_metamerism():
    lam = np.linspace(380.0, 780.0, 81)
    dl = lam[1] - lam[0]

    def tri(x, a, b, c, h):
        return np.clip(np.minimum((x-a)/(b-a), (c-x)/(c-b)), 0, None) * h

    L = tri(lam, 500, 570, 640, 1.0) + 0.4 * tri(lam, 555, 585, 630, 1.0)
    M = tri(lam, 470, 540, 610, 1.0) + 0.5 * tri(lam, 500, 555, 615, 1.0)
    S = tri(lam, 400, 445, 540, 1.0)
    for curve in (L, M, S):
        curve /= curve.sum() * dl
    sens = np.array([L, M, S])
    _, _, vt = np.linalg.svd(sens * dl, full_matrices=True)
    rank = int(np.linalg.matrix_rank(sens * dl))
    null = vt[-1]
    if null[np.argmax(np.abs(null))] < 0:
        null = -null

    def spectrum(mu, sigma, amp=1.0):
        return amp * np.exp(-0.5 * ((lam-mu)/sigma)**2)

    base = spectrum(550, 60) + 0.3 * spectrum(650, 30)
    alt = base + 0.5 * null * np.linalg.norm(base) / np.linalg.norm(null)
    cone = lambda spec: sens @ (spec * dl)
    cone_delta = float(np.linalg.norm(cone(alt) - cone(base)))
    spectral_delta = float(np.linalg.norm(alt - base))
    assert rank == 3 and alt.min() >= 0.0
    assert spectral_delta > 0.0 and cone_delta < 1e-12
    return {
        "status": "EXACT_LINEAR_MODEL_METAMER_CERTIFICATE__INFORMATION_THEORY_OPEN",
        "spectral_samples": 81,
        "lms_output_dimension": 3,
        "matrix_rank": rank,
        "kernel_dimension": 81 - rank,
        "alternative_spectrum_minimum": round(float(alt.min()), 12),
        "spectral_l2_difference": round(spectral_delta, 12),
        "lms_difference_norm": round(cone_delta, 12),
        "exact_claim": (
            "For the specified 3x81 model sensitivity matrix, rank is 3 "
            "and kernel dimension is 78. The constructed pair is nonnegative, "
            "spectrally distinct, and LMS-identical to numerical precision."
        ),
        "not_established": [
            "3/81 is a rank ratio, not a Shannon-information fraction",
            "image formation is not modeled; zero chromatic information in images is not proved",
            "the Fisher-like scalar is not calibrated ideal-observer information without a noise model and parameter derivative",
            "the model sensitivities are not measured observer-specific fundamentals",
        ],
    }


def main():
    report = {
        "scope": "cross-audit of submitted PR heads #1374, #1375, #1376",
        "pr_heads": {
            "1374": "9aafe0ecbdd120667264691bdbe4f1b51c06493d",
            "1375": "851fc8c8bac5dd5900c04c594aeb41f8b857961c",
            "1376": "dab4db1d7ee5e375ee3521b5cc2dff3df5404dc1",
        },
        "cyclopean_zone_rule": audit_cyclopean(),
        "zeckendorf_automaton": audit_zeckendorf(),
        "spectral_information": audit_metamerism(),
        "workflow_status": (
            "No pull_request workflow runs were returned for the three "
            "original PR head commits at audit time."
        ),
        "overall": {
            "certified_within_model": [
                "shared cyclopean labels yield exact left/right label equality by construction",
                "the 81-to-3 LMS linear map has rank 3 and kernel dimension 78",
                "a nonnegative metamer pair exists for the submitted model sensitivity curves",
                "the fixed 8-zone XOR operation admits a finite lookup implementation",
            ],
            "must_be_revised": [
                "remove the unbounded-carry NO-GO conclusion from the fixed-width 0..7 test",
                "do not call the cyclopean match score an independent Panum validation",
                "do not interpret 3/81 as an information-theoretic survival fraction",
                "do not claim zero chromatic information in images from the cone-map rank calculation",
            ],
            "open": [
                "stability under independently perturbed scenes and eye geometry",
                "a physically calibrated Panum/oropter validation",
                "canonical zone-to-T mapping and sector preservation",
                "uniform transducer properties for an explicitly unbounded Zeckendorf domain",
                "noise-calibrated ideal-observer analysis and end-to-end image/Q6 information transport",
                "full Hodge k>=1 and continuum convergence",
            ],
        },
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report["overall"], indent=2))


if __name__ == "__main__":
    main()
