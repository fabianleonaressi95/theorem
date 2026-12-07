"""Demonstrate non-identifiability of a Q6 -> Sym(3) map from Vesica data alone."""
from __future__ import annotations
import json
import numpy as np

def vesica_points(radius: float = 1.0):
    R = float(radius)
    if R <= 0:
        raise ValueError("radius must be positive")
    return {
        "center_left": np.array([-R / 2, 0.0]),
        "center_right": np.array([R / 2, 0.0]),
        "intersection_upper": np.array([0.0, np.sqrt(3) * R / 2]),
        "intersection_lower": np.array([0.0, -np.sqrt(3) * R / 2]),
    }

def rotation_01(theta: float):
    Q = np.eye(6)
    c, s = np.cos(theta), np.sin(theta)
    Q[0, 0], Q[0, 1] = c, -s
    Q[1, 0], Q[1, 1] = s, c
    return Q

def run_audit():
    p = vesica_points()
    height = float(p["intersection_upper"][1] - p["intersection_lower"][1])
    width = float(p["center_right"][0] - p["center_left"][0])
    assert abs(height / width - np.sqrt(3)) < 1e-14
    t = np.array([1., 1., 1., 0., 0., 0.]) / np.sqrt(3.)
    QA, QB = np.eye(6), rotation_01(np.pi / 4)
    P = np.eye(6) - np.outer(t, t)
    ka, kb = QA.T @ t, QB.T @ t
    ka, kb = ka / np.linalg.norm(ka), kb / np.linalg.norm(kb)
    ranks = [int(np.linalg.matrix_rank(P @ Q)) for Q in (QA, QB)]
    defects = [float(np.linalg.norm(Q.T @ Q - np.eye(6))) for Q in (QA, QB)]
    alignment = float(abs(ka @ kb))
    assert ranks == [5, 5]
    assert alignment < 1.0 - 1e-6
    return {
        "vesica_width": width, "vesica_height": height,
        "height_width_ratio": height / width,
        "orthogonality_defects": defects, "trace_free_ranks": ranks,
        "kernel_A": ka.tolist(), "kernel_B": kb.tolist(),
        "absolute_kernel_alignment": alignment,
        "status": "PASS: same Vesica data, distinct FEEC trace kernels"
    }

if __name__ == "__main__":
    print(json.dumps(run_audit(), indent=2))
