#!/usr/bin/env python3
"""SU(2) link connection and covariant Laplacian on the 6-cube Q6=T x T.

Model convention: each trigram vertex s in {+/-1}^3 is represented by
u_s=s/sqrt(3) in a common oriented R^3 frame. An edge flips one sign.
Its SO(3) link is the shortest rotation carrying u_source to u_target;
the SU(2) link is its canonical continuous lift with angle in (0, pi).
For T x T, either factor uses this same identified frame representation.
This is an explicit discrete connection model, not yet derived from the
continuous FPS Kerr spin connection.
"""
import json
import math
from pathlib import Path
import numpy as np

I2 = np.eye(2, dtype=complex)
SIGMA = (
    np.array([[0, 1], [1, 0]], dtype=complex),
    np.array([[0, -1j], [1j, 0]], dtype=complex),
    np.array([[1, 0], [0, -1]], dtype=complex),
)


def signs(bits):
    return np.array([1.0 if b else -1.0 for b in bits], dtype=float)


def unit_direction(bits3):
    return signs(bits3) / math.sqrt(3.0)


def spin_link(u, v):
    """SU(2) lift of the shortest SO(3) rotation taking unit u to unit v."""
    dot = float(np.clip(np.dot(u, v), -1.0, 1.0))
    angle = math.acos(dot)
    cross = np.cross(u, v)
    norm = float(np.linalg.norm(cross))
    if norm < 1e-14:
        if dot > 0:
            return I2.copy()
        raise ValueError("antipodal link has no unique shortest lift")
    axis = cross / norm
    n_sigma = sum(axis[k] * SIGMA[k] for k in range(3))
    return math.cos(angle/2)*I2 - 1j*math.sin(angle/2)*n_sigma


def vertex_bits(index):
    return tuple((index >> k) & 1 for k in range(6))


def factor_direction(bits, factor):
    start = 3*factor
    return unit_direction(bits[start:start+3])


def edge_link(bits, coordinate):
    target = list(bits)
    target[coordinate] ^= 1
    factor = coordinate // 3
    return spin_link(factor_direction(bits, factor),
                     factor_direction(tuple(target), factor))


def edge_key(bits, coordinate):
    target = list(bits)
    target[coordinate] ^= 1
    return sum(b << k for k, b in enumerate(bits)), sum(
        b << k for k, b in enumerate(target))


def all_edges():
    edges = []
    for index in range(64):
        bits = vertex_bits(index)
        for k, bit in enumerate(bits):
            if bit == 0:
                edges.append((index, index | (1 << k), k,
                              edge_link(bits, k)))
    return edges


def square_holonomies():
    records = []
    for i in range(6):
        for j in range(i+1, 6):
            for index in range(64):
                bits = vertex_bits(index)
                if bits[i] or bits[j]:
                    continue
                v0 = index
                v1 = index | (1 << i)
                v2 = index | (1 << i) | (1 << j)
                v3 = index | (1 << j)
                U01 = edge_link(bits, i)
                U12 = edge_link(vertex_bits(v1), j)
                U23 = edge_link(vertex_bits(v2), i).conj().T
                U30 = edge_link(vertex_bits(v3), j).conj().T
                H = U01 @ U12 @ U23 @ U30
                records.append({
                    "vertices": [v0, v1, v2, v3],
                    "trace_real": float(np.trace(H).real),
                    "trace_imag": float(np.trace(H).imag),
                    "distance_from_identity_frobenius":
                        float(np.linalg.norm(H-I2)),
                })
    return records


def covariant_laplacian(edges):
    L = np.zeros((128, 128), dtype=complex)
    for v, w, _, U in edges:
        sv, sw = slice(2*v, 2*v+2), slice(2*w, 2*w+2)
        L[sv, sv] += I2
        L[sw, sw] += I2
        L[sv, sw] -= U
        L[sw, sv] -= U.conj().T
    return L


def audit():
    edges = all_edges()
    reverse_errors = []
    unitarity_errors = []
    for v, w, k, U in edges:
        reverse = edge_link(vertex_bits(w), k)
        reverse_errors.append(float(np.linalg.norm(reverse-U.conj().T)))
        unitarity_errors.append(float(np.linalg.norm(U.conj().T@U-I2)))

    squares = square_holonomies()
    L = covariant_laplacian(edges)
    hermitian_error = float(np.linalg.norm(L-L.conj().T))
    eigenvalues = np.linalg.eigvalsh(L)
    return {
        "configuration_vertices": 64,
        "spinor_fibre_dimension": 2,
        "lifted_dimension_complex": 128,
        "Q6_edges": len(edges),
        "Q6_square_faces": len(squares),
        "link_model": "shortest SO(3) rotation between signed trigram radial directions, lifted to SU(2); same R3 frame identification on both T factors",
        "max_link_unitarity_error": max(unitarity_errors),
        "max_reverse_link_error": max(reverse_errors),
        "square_holonomy_count": len(squares),
        "square_holonomy_trace_real_min": min(x["trace_real"] for x in squares),
        "square_holonomy_trace_real_max": max(x["trace_real"] for x in squares),
        "square_holonomy_nontrivial_count": sum(
            x["distance_from_identity_frobenius"] > 1e-10 for x in squares),
        "max_square_holonomy_distance_from_identity": max(
            x["distance_from_identity_frobenius"] for x in squares),
        "covariant_laplacian_hermitian_error": hermitian_error,
        "covariant_laplacian_min_eigenvalue": float(eigenvalues[0]),
        "covariant_laplacian_max_eigenvalue": float(eigenvalues[-1]),
        "covariant_laplacian_nonnegative_within_tolerance":
            bool(eigenvalues[0] > -1e-10),
        "status": "NUMERIC for this explicit discrete connection and spectrum; not a continuum FPS-derived Dirac operator or a physical PSU-Anti-Twin solution",
        "square_holonomies": squares,
        "laplacian_eigenvalues": [float(x) for x in eigenvalues],
    }


if __name__ == "__main__":
    result = audit()
    out = Path("research/data/Q6_SU2_LINK_LAPLACIAN_2026-12-13.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    summary = {k:v for k,v in result.items()
               if k not in ("square_holonomies", "laplacian_eigenvalues")}
    print(json.dumps(summary, indent=2))
