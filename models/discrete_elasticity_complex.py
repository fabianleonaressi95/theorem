"""Periodic-grid prototype of the 2D elasticity differential complex.

The operators act on arrays of shape (ny, nx), with periodic boundary
conditions and commuting forward differences.  The construction is designed
so that inc(symgrad(u)) == 0 algebraically (up to floating-point roundoff).

This is a compatible finite-difference complex, not yet a full FEEC method:
it has no boundary trace spaces, no perforated-domain topology, and no
singular Volterra core.  See the accompanying documentation.
"""
from __future__ import annotations

from dataclasses import dataclass
import numpy as np
from numpy.typing import NDArray

Array = NDArray[np.float64]


def _check_scalar(field: Array, name: str = "field") -> Array:
    value = np.asarray(field, dtype=float)
    if value.ndim != 2 or min(value.shape) < 2:
        raise ValueError(f"{name} must be a 2D array with each dimension >= 2")
    return value


def _check_pair(vector: tuple[Array, Array]) -> tuple[Array, Array]:
    if len(vector) != 2:
        raise ValueError("a displacement must have two components")
    ux = _check_scalar(vector[0], "ux")
    uy = _check_scalar(vector[1], "uy")
    if ux.shape != uy.shape:
        raise ValueError("displacement components must have the same shape")
    return ux, uy


@dataclass(frozen=True)
class PeriodicElasticityComplex:
    """Commuting-difference elasticity complex on a periodic rectangular grid."""

    nx: int
    ny: int
    hx: float = 1.0
    hy: float = 1.0

    def __post_init__(self) -> None:
        if self.nx < 2 or self.ny < 2:
            raise ValueError("nx and ny must both be >= 2")
        if self.hx <= 0 or self.hy <= 0:
            raise ValueError("grid spacings must be positive")

    @property
    def shape(self) -> tuple[int, int]:
        return (self.ny, self.nx)

    def _field(self, f: Array, name: str = "field") -> Array:
        value = _check_scalar(f, name)
        if value.shape != self.shape:
            raise ValueError(f"expected shape {self.shape}, got {value.shape}")
        return value

    def dx(self, f: Array) -> Array:
        f = self._field(f)
        return (np.roll(f, -1, axis=1) - f) / self.hx

    def dy(self, f: Array) -> Array:
        f = self._field(f)
        return (np.roll(f, -1, axis=0) - f) / self.hy

    def dx_adjoint(self, f: Array) -> Array:
        f = self._field(f)
        return (np.roll(f, 1, axis=1) - f) / self.hx

    def dy_adjoint(self, f: Array) -> Array:
        f = self._field(f)
        return (np.roll(f, 1, axis=0) - f) / self.hy

    def symgrad(self, displacement: tuple[Array, Array]) -> tuple[Array, Array, Array]:
        ux, uy = _check_pair(displacement)
        if ux.shape != self.shape:
            raise ValueError(f"expected displacement shape {self.shape}")
        return self.dx(ux), self.dy(uy), 0.5 * (self.dy(ux) + self.dx(uy))

    def incompatibility(self, strain: tuple[Array, Array, Array]) -> Array:
        exx, eyy, exy = (self._field(v, n) for v, n in zip(strain, ("exx", "eyy", "exy")))
        return self.dy(self.dy(exx)) + self.dx(self.dx(eyy)) - 2.0 * self.dx(self.dy(exy))

    def symgrad_adjoint(self, stress: tuple[Array, Array, Array]) -> tuple[Array, Array]:
        sxx, syy, sxy = (self._field(v, n) for v, n in zip(stress, ("sxx", "syy", "sxy")))
        return (self.dx_adjoint(sxx) + self.dy_adjoint(sxy),
                self.dy_adjoint(syy) + self.dx_adjoint(sxy))

    def incompatibility_adjoint(self, q: Array) -> tuple[Array, Array, Array]:
        q = self._field(q, "q")
        bx, by = self.dx_adjoint, self.dy_adjoint
        return by(by(q)), bx(bx(q)), -bx(by(q))

    def airy_stress(self, potential: Array) -> tuple[Array, Array, Array]:
        phi = self._field(potential, "potential")
        return self.dy(self.dy(phi)), self.dx(self.dx(phi)), -self.dx(self.dy(phi))

    def divergence(self, stress: tuple[Array, Array, Array]) -> tuple[Array, Array]:
        sxx, syy, sxy = (self._field(v, n) for v, n in zip(stress, ("sxx", "syy", "sxy")))
        return self.dx(sxx) + self.dy(sxy), self.dx(sxy) + self.dy(syy)


def plane_strain_stress(
    strain: tuple[Array, Array, Array], lam: float = 1.0, mu: float = 1.0
) -> tuple[Array, Array, Array]:
    """Isotropic plane-strain constitutive law in (xx, yy, xy) storage."""
    if mu <= 0 or lam + mu <= 0:
        raise ValueError("stability requires mu > 0 and lam + mu > 0")
    exx, eyy, exy = strain
    trace = exx + eyy
    return (lam * trace + 2.0 * mu * exx,
            lam * trace + 2.0 * mu * eyy,
            2.0 * mu * exy)


def elastic_energy(
    strain: tuple[Array, Array, Array], lam: float = 1.0, mu: float = 1.0
) -> float:
    """Grid-sum of 1/2 sigma:epsilon using the tensor Frobenius product."""
    sxx, syy, sxy = plane_strain_stress(strain, lam=lam, mu=mu)
    exx, eyy, exy = strain
    return float(np.sum(0.5 * (sxx * exx + syy * eyy + 2.0 * sxy * exy)))
