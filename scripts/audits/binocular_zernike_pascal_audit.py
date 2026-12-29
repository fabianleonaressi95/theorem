#!/usr/bin/env python3
"""Synthetic binocular geometry and Zernike pupil-PSF audit; NumPy only."""
from __future__ import annotations
import json
import math
import numpy as np


def unit(v):
    v = np.asarray(v, dtype=float)
    n = np.linalg.norm(v)
    if n == 0:
        raise ValueError("zero vector")
    return v / n


def camera_basis(center, target):
    forward = unit(np.asarray(target, float) - np.asarray(center, float))
    world_up = np.array([0.0, 1.0, 0.0])
    right = unit(np.cross(world_up, forward))
    up = unit(np.cross(forward, right))
    return right, up, forward


def project_point(point, center, target, focal=1.0):
    right, up, forward = camera_basis(center, target)
    v = np.asarray(point, float) - np.asarray(center, float)
    x, y, z = np.dot(v, right), np.dot(v, up), np.dot(v, forward)
    if z <= 0:
        raise ValueError("point lies behind camera")
    return np.array([focal*x/z, focal*y/z]), (x, y, z)


def conic_points(center=(0.0, 0.0, 4.0), radius=0.8, count=6):
    cx, cy, cz = center
    t = 2*np.pi*np.arange(count)/count
    return np.column_stack((cx+radius*np.cos(t), cy+radius*np.sin(t), np.full(count, cz)))


def fit_conic_residual(points2d):
    x, y = points2d[:, 0], points2d[:, 1]
    A = np.column_stack((x*x, x*y, y*y, x, y, np.ones_like(x)))
    _, _, vh = np.linalg.svd(A)
    coeff = vh[-1]
    return float(np.max(np.abs(A @ coeff))/max(np.linalg.norm(coeff), 1e-15))


def line_through(p, q):
    return np.cross(np.array([p[0], p[1], 1.0]), np.array([q[0], q[1], 1.0]))


def pascal_residual(points2d):
    """Normalized collinearity residual of intersections of opposite hexagon sides."""
    p = np.asarray(points2d, float)
    if p.shape != (6, 2):
        raise ValueError("Pascal test requires six ordered 2D points")
    pairs = [((0, 1), (3, 4)), ((1, 2), (4, 5)), ((2, 3), (5, 0))]
    intersections = []
    for e1, e2 in pairs:
        h = np.cross(line_through(p[e1[0]], p[e1[1]]),
                     line_through(p[e2[0]], p[e2[1]]))
        intersections.append(h/max(np.linalg.norm(h), 1e-15) if abs(h[2]) < 1e-14 else h/h[2])
    H = np.vstack(intersections)
    return float(abs(np.linalg.det(H))/max(np.prod([np.linalg.norm(row) for row in H]), 1e-15))


def radial_zernike(n, m, r):
    m = abs(m)
    if (n-m) % 2:
        return np.zeros_like(r)
    out = np.zeros_like(r, dtype=float)
    for k in range((n-m)//2+1):
        c = ((-1)**k*math.factorial(n-k) /
             (math.factorial(k)*math.factorial((n+m)//2-k)*math.factorial((n-m)//2-k)))
        out += c*r**(n-2*k)
    return out


def zernike(n, m, r, theta):
    R = radial_zernike(n, m, r)
    if m == 0:
        return math.sqrt(n+1)*R
    return math.sqrt(2*(n+1))*R*(np.cos(m*theta) if m > 0 else np.sin(abs(m)*theta))


def psf_metrics(coefficients, grid=128):
    """Fraunhofer PSF for Zernike coefficients in waves."""
    axis = np.linspace(-1.0, 1.0, grid, endpoint=False)
    xx, yy = np.meshgrid(axis, axis)
    r, theta = np.sqrt(xx*xx+yy*yy), np.arctan2(yy, xx)
    pupil = r <= 1.0
    W = np.zeros_like(r)
    for (n, m), a in coefficients.items():
        W += float(a)*zernike(int(n), int(m), r, theta)
    field = np.zeros((grid, grid), dtype=complex)
    field[pupil] = np.exp(2j*np.pi*W[pupil])
    amp = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(field)))
    intensity = np.abs(amp)**2
    intensity /= intensity.sum()
    freq = np.fft.fftshift(np.fft.fftfreq(grid, d=2.0/grid))
    fx, fy = np.meshgrid(freq, freq)
    ideal = np.zeros((grid, grid), dtype=complex)
    ideal[pupil] = 1.0
    ideal_amp = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(ideal)))
    return {
        "strehl_ratio": float(np.max(np.abs(amp)**2)/np.max(np.abs(ideal_amp)**2)),
        "centroid_fx": float((intensity*fx).sum()),
        "centroid_fy": float((intensity*fy).sum())
    }


def horopter_circle(a=0.032, fixation_z=1.0, samples=181):
    """Ideal Vieth-Muller circle in the horizontal x-z section."""
    c = (fixation_z**2-a**2)/(2*fixation_z)
    radius = math.sqrt(a*a+c*c)
    t = np.linspace(0, 2*np.pi, samples)
    return np.column_stack((radius*np.cos(t), np.zeros_like(t), c+radius*np.sin(t)))


def run():
    a = 0.032
    fixation = np.array([0.0, 0.0, 1.0])
    eyes = {"L": np.array([-a, 0.0, 0.0]), "R": np.array([a, 0.0, 0.0])}
    scene = conic_points(center=(0.0, 0.0, 1.25), radius=0.12, count=6)
    images = {eye: np.array([project_point(X, C, fixation)[0] for X in scene])
              for eye, C in eyes.items()}
    epi = []
    for X in scene:
        dL, dR = unit(X-eyes["L"]), unit(X-eyes["R"])
        epi.append(abs(float(np.dot(eyes["R"]-eyes["L"], np.cross(dL, dR)))))
    coeff_L = {(2, 0): 0.08, (3, 1): 0.035, (2, 2): 0.02}
    coeff_R = {(2, 0): 0.05, (3, 1): -0.025, (2, -2): 0.03}
    c = (1.0-a*a)/2.0
    radius = math.sqrt(a*a+c*c)
    circle = horopter_circle(a, 1.0)
    return {
        "scope": "synthetic ideal central projection plus monochromatic pupil Fraunhofer PSF",
        "parameters": {"half_baseline_m": a, "fixation_z_m": 1.0, "conic_plane_z_m": 1.25,
                       "conic_radius_m": 0.12, "pupil_grid": 128},
        "epipolar_max_abs_residual": max(epi),
        "conic_fit_max_residual": {e: fit_conic_residual(images[e]) for e in ("L", "R")},
        "pascal_collinearity_residual": {e: pascal_residual(images[e]) for e in ("L", "R")},
        "optical_psf": {"L": psf_metrics(coeff_L), "R": psf_metrics(coeff_R)},
        "horopter_circle_checks": {
            "left_eye_radial_error": abs(np.linalg.norm(eyes["L"][[0, 2]]-[0.0, c])-radius),
            "right_eye_radial_error": abs(np.linalg.norm(eyes["R"][[0, 2]]-[0.0, c])-radius),
            "fixation_radial_error": abs(np.linalg.norm(fixation[[0, 2]]-[0.0, c])-radius),
            "sample_count": int(len(circle))
        },
        "limitations": [
            "Synthetic Zernike coefficients in waves, not measured ocular data.",
            "Monochromatic scalar Fraunhofer propagation through a circular pupil.",
            "No retinal sampling, neural matching, or calibrated Panum threshold.",
            "Pascal is certified only for ideal central projections, not aberrated image contours."
        ]
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
