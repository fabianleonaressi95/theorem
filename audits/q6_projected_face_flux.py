"""Q6 -> R3 projected square-face geometry and uniform-field flux.

Uses an explicit user-chosen linear cut/projection P: R^6 -> R^3.
No unique physical embedding is asserted. The 240 coordinate squares
are projected as ordered planar parallelograms; flux uses a supplied
uniform magnetic phasor and explicit integer turn counts.
"""
from itertools import combinations, product
import numpy as np

def q6_square_faces():
    """Return 240 oriented coordinate squares, orientation +e_i wedge +e_j."""
    faces = []
    for i, j in combinations(range(6), 2):
        for bits in product((0, 1), repeat=4):
            faces.append((i, j, tuple(bits)))
    return tuple(faces)

def q6_face_vertices(face):
    """Four unit-cube vertices in positive (i,j) boundary order."""
    i, j, bits = face
    fixed_axes = [k for k in range(6) if k not in (i, j)]
    base = np.zeros(6, dtype=float)
    base[fixed_axes] = bits
    ei, ej = np.eye(6)[i], np.eye(6)[j]
    return np.stack((base, base + ei, base + ei + ej, base + ej))

def project_q6_square_faces(projection, *, scale=1.0, origin=None):
    """Project all 240 Q6 squares to R3 using a finite 3x6 matrix.

    Returns a dict with face descriptors, projected vertices (240,4,3),
    oriented area vectors (240,3), and metadata. One Q6 edge has physical
    length scale. Orientation follows +e_i wedge +e_j.
    """
    p = np.asarray(projection, dtype=float)
    if p.shape != (3, 6) or not np.all(np.isfinite(p)):
        raise ValueError("projection must be a finite 3x6 matrix")
    scale = float(scale)
    if not np.isfinite(scale) or scale <= 0:
        raise ValueError("scale must be finite and positive")
    o = np.zeros(3) if origin is None else np.asarray(origin, dtype=float)
    if o.shape != (3,) or not np.all(np.isfinite(o)):
        raise ValueError("origin must be a finite 3-vector")
    faces = q6_square_faces()
    vertices = np.empty((len(faces), 4, 3), dtype=float)
    area_vectors = np.empty((len(faces), 3), dtype=float)
    metadata = []
    for n, face in enumerate(faces):
        i, j, fixed = face
        vertices[n] = scale * (q6_face_vertices(face) @ p.T) + o
        area_vectors[n] = scale**2 * np.cross(p[:, i], p[:, j])
        if np.linalg.norm(area_vectors[n]) <= 1e-14 * scale**2:
            raise ValueError(f"projection collapses Q6 face {n} (axes {i},{j})")
        metadata.append({"axes": (i, j), "fixed_bits": fixed})
    return {"faces": faces, "vertices": vertices,
            "area_vectors": area_vectors, "metadata": tuple(metadata)}

def q6_face_flux_linkages(projected, magnetic_field_phasor, *, turns=1):
    """Return N_f A_f dot Bhat (Wb-turn) for all 240 faces."""
    b = np.asarray(magnetic_field_phasor, dtype=complex)
    if b.shape != (3,) or not np.all(np.isfinite(b)):
        raise ValueError("magnetic_field_phasor must be a finite complex 3-vector")
    nfaces = len(projected["area_vectors"])
    t = np.asarray(turns)
    if t.ndim == 0:
        if isinstance(turns, (bool, np.bool_)) or int(t) != t or int(t) < 1:
            raise ValueError("turns must be a positive integer")
        t = np.full(nfaces, int(t), dtype=int)
    elif t.shape == (nfaces,):
        if not np.all(np.isfinite(t)) or not np.all(t == np.floor(t)) or np.any(t < 1):
            raise ValueError("each turn count must be a positive integer")
        t = t.astype(int)
    else:
        raise ValueError("turns must be scalar or have one value per Q6 face")
    return t * (projected["area_vectors"] @ b)

def q6_face_emf_phasors(projected, magnetic_field_phasor, omega, *, turns=1):
    """Faraday emf phasors -i omega times Q6 face flux linkages."""
    omega = float(omega)
    if not np.isfinite(omega) or omega < 0:
        raise ValueError("omega must be finite and non-negative")
    return -1j * omega * q6_face_flux_linkages(
        projected, magnetic_field_phasor, turns=turns)
