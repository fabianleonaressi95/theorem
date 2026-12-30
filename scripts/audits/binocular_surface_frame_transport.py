#!/usr/bin/env python3
"""Intrinsic tangent-frame transport audit on a non-planar binocular surface.

The surface is a Monge patch. Tangent vectors are represented in a shared
orthonormal frame (e1,e2), parallel-transported with the Levi-Civita
connection, and projected into two convergent pinhole cameras. This avoids
the arbitrary minimum-norm lift in J_R @ pinv(J_L).

This is a geometry audit, not a correspondence matcher and not a validation
of a biological Citti-Sarti implementation.
"""
from __future__ import annotations

import argparse
import json
import math
from dataclasses import asdict, dataclass

import numpy as np


@dataclass(frozen=True)
class Surface:
    z0: float = 4.0
    k1: float = 0.8
    k2: float = -0.45
    twist: float = 0.25

    def point(self, uv: np.ndarray) -> np.ndarray:
        u, v = np.asarray(uv, dtype=float)
        return np.array([u, v, self.z0 + 0.5*self.k1*u*u
                         + 0.5*self.k2*v*v + self.twist*u*v])

    def derivatives(self, uv: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        u, v = np.asarray(uv, dtype=float)
        xu = np.array([1.0, 0.0, self.k1*u + self.twist*v])
        xv = np.array([0.0, 1.0, self.k2*v + self.twist*u])
        return xu, xv

    def frame(self, uv: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        xu, xv = self.derivatives(uv)
        e1 = xu / np.linalg.norm(xu)
        normal = np.cross(xu, xv)
        normal /= np.linalg.norm(normal)
        e2 = np.cross(normal, e1)
        e2 /= np.linalg.norm(e2)
        return e1, e2, normal

    def connection(self, uv: np.ndarray, h: float = 1e-5) -> np.ndarray:
        """omega_i = <e2, partial_i e1>, in coordinate basis (u,v)."""
        e1, e2, _ = self.frame(uv)
        out = []
        for axis in range(2):
            step = np.zeros(2)
            step[axis] = h
            ep = self.frame(np.asarray(uv) + step)[0]
            em = self.frame(np.asarray(uv) - step)[0]
            de1 = (ep - em) / (2*h)
            out.append(float(np.dot(e2, de1)))
        return np.asarray(out)


@dataclass(frozen=True)
class Camera:
    center: tuple[float, float, float]
    target: tuple[float, float, float]
    focal: float = 1.0

    def basis(self) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        c = np.asarray(self.center, dtype=float)
        forward = np.asarray(self.target, dtype=float) - c
        forward /= np.linalg.norm(forward)
        up0 = np.array([0.0, 1.0, 0.0])
        right = np.cross(up0, forward)
        right /= np.linalg.norm(right)
        up = np.cross(forward, right)
        return right, up, forward

    def project(self, p: np.ndarray) -> np.ndarray:
        c = np.asarray(self.center, dtype=float)
        right, up, forward = self.basis()
        q = np.asarray(p, dtype=float) - c
        depth = float(np.dot(q, forward))
        if depth <= 0:
            raise ValueError("point lies behind camera")
        return self.focal * np.array([np.dot(q, right), np.dot(q, up)]) / depth

    def jacobian(self, p: np.ndarray, h: float = 1e-6) -> np.ndarray:
        p = np.asarray(p, dtype=float)
        cols = []
        for i in range(3):
            d = np.zeros(3)
            d[i] = h
            cols.append((self.project(p+d)-self.project(p-d))/(2*h))
        return np.column_stack(cols)


def parallel_transport(surface: Surface, path: np.ndarray,
                       vector_components: np.ndarray) -> tuple[np.ndarray, float]:
    """Transport a tangent vector along a sampled UV path.

    In the oriented orthonormal frame, components rotate by the integral of
    the Levi-Civita connection. The returned angle is the accumulated frame
    connection, not a camera-dependent image angle.
    """
    path = np.asarray(path, dtype=float)
    angle = 0.0
    for p0, p1 in zip(path[:-1], path[1:]):
        mid = 0.5*(p0+p1)
        angle += float(np.dot(surface.connection(mid), p1-p0))
    c, s = math.cos(-angle), math.sin(-angle)
    rotation = np.array([[c, -s], [s, c]])
    return rotation @ np.asarray(vector_components, dtype=float), angle


def projected_frame_map(surface: Surface, camera: Camera,
                        uv: np.ndarray) -> np.ndarray:
    """2x2 map from intrinsic tangent-frame components to image displacement."""
    p = surface.point(uv)
    e1, e2, _ = surface.frame(uv)
    return camera.jacobian(p) @ np.column_stack([e1, e2])


def audit() -> dict:
    surface = Surface()
    left = Camera(center=(-0.06, 0.0, 0.0), target=(0.0, 0.0, 4.0))
    right = Camera(center=(0.06, 0.0, 0.0), target=(0.0, 0.0, 4.0))
    uv = np.array([0.22, -0.16])
    path = np.array([[0.22, -0.16], [0.12, -0.10], [0.02, 0.02],
                     [-0.08, 0.10], [-0.16, 0.02]])
    initial = np.array([0.6, 0.8])
    transported, connection_angle = parallel_transport(surface, path, initial)

    A_left = projected_frame_map(surface, left, uv)
    A_right = projected_frame_map(surface, right, uv)
    image_left = A_left @ initial
    image_right = A_right @ initial
    recovered_left = np.linalg.solve(A_left, image_left)
    recovered_right = np.linalg.solve(A_right, image_right)

    # A closed loop exposes non-zero holonomy on a curved surface.
    loop = np.array([[0.0, 0.0], [0.18, 0.0], [0.18, 0.16],
                     [0.0, 0.16], [0.0, 0.0]])
    _, loop_angle = parallel_transport(surface, loop, np.array([1.0, 0.0]))
    e1, e2, normal = surface.frame(uv)
    return {
        "surface": asdict(surface),
        "camera_centers": [left.center, right.center],
        "uv": uv.tolist(),
        "frame_orthonormality_error": float(np.linalg.norm(
            np.column_stack([e1, e2, normal]).T @
            np.column_stack([e1, e2, normal]) - np.eye(3))),
        "left_tangent_map_condition": float(np.linalg.cond(A_left)),
        "right_tangent_map_condition": float(np.linalg.cond(A_right)),
        "intrinsic_vector_norm_before": float(np.linalg.norm(initial)),
        "intrinsic_vector_norm_after_transport": float(np.linalg.norm(transported)),
        "transport_connection_angle_rad": connection_angle,
        "closed_loop_holonomy_rad": loop_angle,
        "left_intrinsic_recovery_error": float(np.linalg.norm(recovered_left-initial)),
        "right_intrinsic_recovery_error": float(np.linalg.norm(recovered_right-initial)),
        "camera_image_vector_difference": float(np.linalg.norm(image_left-image_right)),
        "interpretation": (
            "The two image vectors differ because projection Jacobians differ; "
            "their intrinsic tangent-frame coordinates agree. Closed-loop "
            "holonomy records surface curvature. This is not a matching score."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    result = audit()
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        for key, value in result.items():
            print(f"{key}: {value}")


if __name__ == "__main__":
    main()
