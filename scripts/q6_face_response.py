"""Exact 120/240/1/2 response profile for Q6 face-audit observables.

This module defines a bounded scalar map. It does not define consensus
weights, validator voting power, cryptographic entropy, or a security claim.
"""
from __future__ import annotations

from fractions import Fraction
import math
from typing import Iterable

Q6_FACE_COUNT = 240
Q6_HALF_FACE_COUNT = 120
RESPONSE_BASE = Fraction(1, 2)


class FaceResponseError(ValueError):
    """Invalid normalized face observable."""


def _as_fraction(x: int | float | Fraction) -> Fraction:
    if isinstance(x, bool):
        raise FaceResponseError("boolean is not a face observable")
    if isinstance(x, Fraction):
        value = x
    elif isinstance(x, int):
        value = Fraction(x, 1)
    elif isinstance(x, float):
        if not math.isfinite(x):
            raise FaceResponseError("observable must be finite")
        value = Fraction(str(x))
    else:
        raise FaceResponseError("observable must be int, float, or Fraction")
    if value < -1 or value > 1:
        raise FaceResponseError("normalized observable must lie in [-1, 1]")
    return value


def q6_face_response(x: int | float | Fraction) -> Fraction:
    """Return f(x)=1/2 + x/120 + x^2/240 exactly."""
    value = _as_fraction(x)
    return RESPONSE_BASE + value / Q6_HALF_FACE_COUNT + (
        value * value / Q6_FACE_COUNT
    )


def q6_face_response_profile(
    observables: Iterable[int | float | Fraction],
) -> tuple[Fraction, ...]:
    """Apply the response independently to 240 ordered face observables.

    No isotropic averaging is performed: face order and anisotropy are kept.
    """
    values = tuple(observables)
    if len(values) != Q6_FACE_COUNT:
        raise FaceResponseError(
            f"expected {Q6_FACE_COUNT} ordered face observables, got {len(values)}"
        )
    return tuple(q6_face_response(value) for value in values)
