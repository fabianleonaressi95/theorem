#!/usr/bin/env python3
"""Spherical retinal coordinates and a parameterized Panum tolerance audit. NumPy only."""
from __future__ import annotations
import json
import math
import numpy as np


def unit(v):
    v = np.asarray(v, dtype=float)
    n = float(np.linalg.norm(v))
    if n == 0.0:
        raise ValueError("zero vector has no visual direction")
    return v / n


def eye_frame(center, fixation):
    c = np.asarray(center, dtype=float)
    f = unit(np.asarray(fixation, dtype=float) - c)
    world_up = np.array([0.0, 1.0, 0.0])
    world_right = np.array([1.0, 0.0, 0.0])
    right = unit(world_right - np.dot(world_right, f) * f)
    up = unit(np.cross(f, right))
    return right, up, f


def visual_direction(point, center):
    return unit(np.asarray(point, dtype=float) - np.asarray(center, dtype=float))


def stereographic_south_chart(direction):
    """S^2 minus the south pole -> R^2; conformal chart."""
    d = unit(direction)
    den = 1.0 + d[2]
    if den <= 1e-14:
        raise ValueError("south-pole chart singularity")
    return np.array([d[0] / den, d[1] / den])


def gnomonic_chart(direction, frame):
    """Central projection of a direction onto the tangent plane at fixation."""
    right, up, forward = frame
    d = unit(direction)
    den = float(np.dot(d, forward))
    if den <= 1e-14:
        raise ValueError("direction lies on or behind the gnomonic horizon")
    return np.array([np.dot(d, right) / den, np.dot(d, up) / den])


def horizontal_retinal_angle(point, center, frame):
    right, _, forward = frame
    d = visual_direction(point, center)
    return math.atan2(float(np.dot(d, right)), float(np.dot(d, forward)))


def vieth_muller_circle(a=0.032, fixation_z=1.0, count=361):
    """Circle through both eye centers and fixation in the horizontal x-z plane."""
    c = (fixation_z**2 - a**2) / (2.0 * fixation_z)
    radius = math.hypot(a, c)
    t = np.linspace(0.0, 2.0 * math.pi, count)
    return np.column_stack((radius*np.cos(t), np.zeros_like(t), c+radius*np.sin(t)))


def binocular_disparity(point, left, right, fixation):
    """Signed horizontal disparity; zero on the ideal symmetric horopter."""
    frame_l = eye_frame(left, fixation)
    frame_r = eye_frame(right, fixation)
    alpha_l = horizontal_retinal_angle(point, left, frame_l)
    alpha_r = horizontal_retinal_angle(point, right, frame_r)
    return alpha_l - alpha_r


def panum_weight(disparity_rad, sigma_rad):
    """Gaussian tolerance kernel; sigma is fitted, not a universal constant."""
    if sigma_rad <= 0.0:
        raise ValueError("sigma_rad must be positive")
    return math.exp(-0.5 * (disparity_rad / sigma_rad) ** 2)


def run():
    a, f = 0.032, 1.0
    left = np.array([-a, 0.0, 0.0])
    right = np.array([a, 0.0, 0.0])
    fixation = np.array([0.0, 0.0, f])
    circle = vieth_muller_circle(a, f)
    visible_circle = [p for p in circle if p[2] >= 0.0]
    disparities = [abs(binocular_disparity(p, left, right, fixation)) for p in visible_circle]
    off = [np.array([x, 0.0, 1.25]) for x in (-0.12, 0.12)]
    off_disparities = [binocular_disparity(p, left, right, fixation) for p in off]
    d = visual_direction(np.array([0.1, 0.0, 1.0]), left)
    frame = eye_frame(left, fixation)
    return {
        "scope": "ideal two-eye spherical direction geometry; parameterized Panum kernel",
        "parameters": {"half_baseline_m": a, "fixation_z_m": f,
                       "panum_sigma_arcmin_example": 5.0},
        "sphere_direction_norm_error": abs(float(np.linalg.norm(d)) - 1.0),
        "stereographic_chart_example": stereographic_south_chart(d).tolist(),
        "gnomonic_chart_example": gnomonic_chart(d, frame).tolist(),
        "vieth_muller_max_abs_disparity_rad": max(disparities),
        "off_horopter_disparities_rad": off_disparities,
        "illustrative_panum_weights_sigma_5_arcmin": [
            panum_weight(x, math.radians(5.0/60.0)) for x in off_disparities
        ],
        "limitations": [
            "Spherical directions are ideal rays, not a model of retinal anatomy.",
            "Panum Gaussian is illustrative; sigma must be measured psychophysically.",
            "No Zernike PSF-to-retina image formation or neural correspondence is included.",
            "Horizontal symmetric geometry only; vertical horopter and eye rotations are omitted."
        ]
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
