"""Proof-carrying Q6 Cartan face audit.

The 240 signed observables are reconstructed from the repository's existing
PSU-Q6-Fuller discrete Cartan prescription. Each observable combines:
  (i) signed SO(3) plaquette holonomy projected on the oriented face normal;
  (ii) signed developed-coframe closure (Cartan torsion) on the same normal,
       normalized by that face's four-edge perimeter.

The 120/240/1/2 response is then applied face-by-face. This is a deterministic
validity/audit witness, NOT a consensus protocol or a cryptographic proof.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
import hashlib
import json
import math
from typing import Any

import numpy as np

from scripts import psu_q6_fuller_multifractal as cartan
from scripts.q6_face_response import q6_face_response

MODEL_ID = "PSU-Q6-Fuller-Cartan-v1"
SCHEMA = "Q6-CARTAN-FACE-AUDIT-v1"


class GeometryAuditError(ValueError):
    """Invalid or inconsistent Q6 geometric audit."""


@dataclass(frozen=True)
class FaceObservable:
    index: int
    base_vertex: int
    axis_i: int
    axis_j: int
    curvature_signed: float
    torsion_signed: float
    normalized_observable: float
    response_numerator: int
    response_denominator: int


@dataclass(frozen=True)
class Q6GeometryCertificate:
    schema: str
    model_id: str
    face_count: int
    records: tuple[FaceObservable, ...]
    commitment: str


def _vee_skew(matrix: np.ndarray) -> np.ndarray:
    """vee of the skew part (H-H^T)/2; its norm is |sin(rotation angle)|."""
    skew = 0.5 * (matrix - matrix.T)
    return np.array([skew[2, 1], skew[0, 2], skew[1, 0]], dtype=float)


def _face_records() -> tuple[FaceObservable, ...]:
    p = cartan.base_vectors()
    edges = cartan.build_edges(p)
    lookup = cartan.edge_lookup(edges)
    records: list[FaceObservable] = []

    for base in range(64):
        for i in range(6):
            bit_i = 1 << (5 - i)
            if base & bit_i:
                continue
            vi = base | bit_i
            for j in range(i + 1, 6):
                bit_j = 1 << (5 - j)
                if base & bit_j:
                    continue
                vj = base | bit_j
                vij = vi | bit_j

                Oi = cartan.connection((base, vi), lookup)
                Oj = cartan.connection((base, vj), lookup)
                O_j_i = cartan.connection((vi, vij), lookup)
                O_i_j = cartan.connection((vj, vij), lookup)

                path_ij = O_j_i @ Oi
                path_ji = O_i_j @ Oj
                holonomy = path_ji.T @ path_ij

                # Oriented normal from the two distinct Fuller axes.
                normal = np.cross(cartan.M[i], cartan.M[j])
                normal_norm = float(np.linalg.norm(normal))
                if normal_norm <= 1e-14:
                    raise GeometryAuditError("degenerate oriented face normal")
                normal /= normal_norm

                curvature_signed = float(normal @ _vee_skew(holonomy))

                # Developed two-edge path displacements, expressed in the
                # common source frame; their difference is the Cartan closure.
                d_ij = (cartan.coframe((base, vi), lookup)
                        + Oi.T @ cartan.coframe((vi, vij), lookup))
                d_ji = (cartan.coframe((base, vj), lookup)
                        + Oj.T @ cartan.coframe((vj, vij), lookup))
                closure = d_ij - d_ji

                perimeter = sum((
                    float(lookup[(base, vi)][2]),
                    float(lookup[(vi, vij)][2]),
                    float(lookup[(base, vj)][2]),
                    float(lookup[(vj, vij)][2]),
                ))
                if not math.isfinite(perimeter) or perimeter <= 0.0:
                    raise GeometryAuditError("face perimeter must be positive")
                torsion_signed = float(normal @ closure) / perimeter

                # Both signed channels are dimensionless and bounded by one:
                # holonomy's projected sine; closure projection / path perimeter.
                if abs(curvature_signed) > 1.0 + 1e-10:
                    raise GeometryAuditError("holonomy observable outside [-1,1]")
                if abs(torsion_signed) > 1.0 + 1e-10:
                    raise GeometryAuditError("torsion observable outside [-1,1]")
                x = 0.5 * (curvature_signed + torsion_signed)
                x = max(-1.0, min(1.0, x))

                response = q6_face_response(Fraction(str(x)))
                records.append(FaceObservable(
                    index=len(records),
                    base_vertex=base,
                    axis_i=i,
                    axis_j=j,
                    curvature_signed=curvature_signed,
                    torsion_signed=torsion_signed,
                    normalized_observable=x,
                    response_numerator=response.numerator,
                    response_denominator=response.denominator,
                ))

    if len(records) != 240:
        raise GeometryAuditError(f"expected 240 faces, reconstructed {len(records)}")
    return tuple(records)


def _canonical_payload(records: tuple[FaceObservable, ...]) -> bytes:
    payload = {
        "schema": SCHEMA,
        "model_id": MODEL_ID,
        "face_count": len(records),
        "records": [
            {
                "index": r.index,
                "base_vertex": r.base_vertex,
                "axis_i": r.axis_i,
                "axis_j": r.axis_j,
                "curvature_signed": float(r.curvature_signed).hex(),
                "torsion_signed": float(r.torsion_signed).hex(),
                "normalized_observable": float(r.normalized_observable).hex(),
                "response": [r.response_numerator, r.response_denominator],
            }
            for r in records
        ],
    }
    return json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("ascii")


def build_q6_geometry_certificate() -> Q6GeometryCertificate:
    records = _face_records()
    commitment = hashlib.sha256(
        b"Q6-CARTAN-GEOMETRY\x00" + _canonical_payload(records)
    ).hexdigest()
    return Q6GeometryCertificate(
        schema=SCHEMA,
        model_id=MODEL_ID,
        face_count=240,
        records=records,
        commitment=commitment,
    )


def verify_q6_geometry_certificate(certificate: Q6GeometryCertificate) -> bool:
    """Recompute all 240 faces; never trust submitted face values or digest."""
    if not isinstance(certificate, Q6GeometryCertificate):
        return False
    if (certificate.schema, certificate.model_id, certificate.face_count) != (
        SCHEMA, MODEL_ID, 240
    ):
        return False
    try:
        expected = build_q6_geometry_certificate()
    except (ValueError, ArithmeticError, np.linalg.LinAlgError):
        return False
    return certificate == expected


def certificate_summary(certificate: Q6GeometryCertificate) -> dict[str, Any]:
    if not verify_q6_geometry_certificate(certificate):
        raise GeometryAuditError("geometry certificate failed deterministic recomputation")
    xs = [r.normalized_observable for r in certificate.records]
    curv = [r.curvature_signed for r in certificate.records]
    tors = [r.torsion_signed for r in certificate.records]
    responses = [
        Fraction(r.response_numerator, r.response_denominator)
        for r in certificate.records
    ]
    return {
        "schema": certificate.schema,
        "model_id": certificate.model_id,
        "faces": certificate.face_count,
        "commitment_sha256": certificate.commitment,
        "observable_range": [min(xs), max(xs)],
        "curvature_signed_range": [min(curv), max(curv)],
        "torsion_signed_range": [min(tors), max(tors)],
        "response_range": [
            float(min(responses)), float(max(responses))
        ],
        "distinct_observables": len(set(xs)),
    }
