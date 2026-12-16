"""Binocular SO(3) kinematics and midpoint/relative decomposition.

This module models the *orientation configuration* of two eyes. It does not
identify ocular torsion with Cartan torsion, or relative rotation with
curvature. The midpoint/relative factorization is an exact Lie-group
coordinate decomposition, not a physiological claim about independent modes.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import acos, atan2, cos, pi, sin, sqrt
from typing import Sequence

Vec3 = tuple[float, float, float]
Mat3 = tuple[tuple[float, float, float],
             tuple[float, float, float],
             tuple[float, float, float]]
Quat = tuple[float, float, float, float]  # (w, x, y, z)
I3: Mat3 = ((1.0, 0.0, 0.0),
           (0.0, 1.0, 0.0),
           (0.0, 0.0, 1.0))


def _transpose(a: Mat3) -> Mat3:
    return tuple(tuple(a[j][i] for j in range(3)) for i in range(3))  # type: ignore[return-value]


def _mm(a: Mat3, b: Mat3) -> Mat3:
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3))
                       for j in range(3)) for i in range(3))  # type: ignore[return-value]


def _mv(a: Mat3, x: Vec3) -> Vec3:
    return tuple(sum(a[i][j] * x[j] for j in range(3))
                 for i in range(3))  # type: ignore[return-value]


def _det(a: Mat3) -> float:
    return (a[0][0] * (a[1][1]*a[2][2] - a[1][2]*a[2][1])
            - a[0][1] * (a[1][0]*a[2][2] - a[1][2]*a[2][0])
            + a[0][2] * (a[1][0]*a[2][1] - a[1][1]*a[2][0]))


def _skew(v: Vec3) -> Mat3:
    x, y, z = v
    return ((0.0, -z, y), (z, 0.0, -x), (-y, x, 0.0))


def _vee(a: Mat3) -> Vec3:
    return (a[2][1], a[0][2], a[1][0])


def _add_scaled(a: Mat3, b: Mat3, scale: float) -> Mat3:
    return tuple(tuple(a[i][j] + scale*b[i][j] for j in range(3))
                 for i in range(3))  # type: ignore[return-value]


def _scale(a: Mat3, scale: float) -> Mat3:
    return tuple(tuple(scale*a[i][j] for j in range(3))
                 for i in range(3))  # type: ignore[return-value]


def _norm(v: Vec3) -> float:
    return sqrt(sum(x*x for x in v))


def _validate_rotation(r: Mat3, tol: float = 1e-9) -> None:
    if len(r) != 3 or any(len(row) != 3 for row in r):
        raise ValueError("rotation matrix must be 3x3")
    gram = _mm(_transpose(r), r)
    if any(abs(gram[i][j] - I3[i][j]) > tol
           for i in range(3) for j in range(3)):
        raise ValueError("matrix is not orthogonal")
    if abs(_det(r) - 1.0) > tol:
        raise ValueError("rotation matrix must have determinant +1")


def exp_so3(phi: Vec3) -> Mat3:
    """Exponential map Rodrigues formula, with a stable small-angle branch."""
    theta = _norm(phi)
    k = _skew(phi)
    k2 = _mm(k, k)
    if theta < 1e-8:
        # sin(theta)/theta and (1-cos(theta))/theta^2 expansions.
        a = 1.0 - theta*theta/6.0 + theta**4/120.0
        b = 0.5 - theta*theta/24.0 + theta**4/720.0
    else:
        a = sin(theta) / theta
        b = (1.0 - cos(theta)) / (theta*theta)
    return _add_scaled(_add_scaled(I3, k, a), k2, b)


def log_so3(r: Mat3) -> Vec3:
    """Principal rotation vector (angle in [0, pi]); stable near 0 and pi."""
    _validate_rotation(r, tol=1e-7)
    c = max(-1.0, min(1.0, (r[0][0] + r[1][1] + r[2][2] - 1.0) / 2.0))
    theta = acos(c)
    if theta < 1e-7:
        return tuple(0.5*x for x in _vee(_add_scaled(r, _transpose(r), -1.0)))  # type: ignore[return-value]
    if 3.141592653589793 - theta < 1e-6:
        # At pi the skew part vanishes. Recover an axis from (R+I)/2.
        d = [max(0.0, (r[i][i] + 1.0) / 2.0) for i in range(3)]
        k = max(range(3), key=lambda i: d[i])
        axis = [0.0, 0.0, 0.0]
        axis[k] = sqrt(d[k])
        if axis[k] < 1e-8:
            raise ValueError("unstable pi-rotation axis")
        for j in range(3):
            if j != k:
                axis[j] = (r[j][k] + r[k][j]) / (4.0 * axis[k])
        # Choose a deterministic sign using the largest-magnitude component.
        pivot = max(range(3), key=lambda i: abs(axis[i]))
        if axis[pivot] < 0:
            axis = [-x for x in axis]
        return tuple(theta*x for x in axis)  # type: ignore[return-value]
    v = _vee(_add_scaled(r, _transpose(r), -1.0))
    factor = theta / (2.0*sin(theta))
    return tuple(factor*x for x in v)  # type: ignore[return-value]


def quaternion_to_matrix(q: Quat) -> Mat3:
    """Convert a (w,x,y,z) quaternion to SO(3), normalizing its input."""
    n = sqrt(sum(x*x for x in q))
    if n < 1e-14:
        raise ValueError("zero quaternion has no orientation")
    w, x, y, z = (v/n for v in q)
    return (
        (1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)),
        (2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)),
        (2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)),
    )


def matrix_to_quaternion(r: Mat3) -> Quat:
    """Convert SO(3) to a normalized (w,x,y,z) quaternion."""
    _validate_rotation(r, tol=1e-7)
    tr = r[0][0] + r[1][1] + r[2][2]
    if tr > 0.0:
        s = sqrt(tr + 1.0) * 2.0
        q = (0.25*s, (r[2][1]-r[1][2])/s,
             (r[0][2]-r[2][0])/s, (r[1][0]-r[0][1])/s)
    elif r[0][0] > r[1][1] and r[0][0] > r[2][2]:
        s = sqrt(1.0+r[0][0]-r[1][1]-r[2][2])*2.0
        q = ((r[2][1]-r[1][2])/s, 0.25*s,
             (r[0][1]+r[1][0])/s, (r[0][2]+r[2][0])/s)
    elif r[1][1] > r[2][2]:
        s = sqrt(1.0+r[1][1]-r[0][0]-r[2][2])*2.0
        q = ((r[0][2]-r[2][0])/s, (r[0][1]+r[1][0])/s,
             0.25*s, (r[1][2]+r[2][1])/s)
    else:
        s = sqrt(1.0+r[2][2]-r[0][0]-r[1][1])*2.0
        q = ((r[1][0]-r[0][1])/s, (r[0][2]+r[2][0])/s,
             (r[1][2]+r[2][1])/s, 0.25*s)
    n = sqrt(sum(x*x for x in q))
    return tuple(x/n for x in q)  # type: ignore[return-value]


@dataclass(frozen=True)
class BinocularSO3State:
    """Two calibrated eye orientations; each factor contributes 3 DOF."""
    left: Mat3
    right: Mat3

    def __post_init__(self) -> None:
        _validate_rotation(self.left)
        _validate_rotation(self.right)

    @property
    def dimension(self) -> int:
        return 6

    @property
    def relative_rotation(self) -> Mat3:
        """Right-eye orientation relative to the left-eye frame."""
        return _mm(_transpose(self.left), self.right)

    @property
    def midpoint_rotation(self) -> Mat3:
        """Geodesic midpoint on SO(3), using the principal relative logarithm."""
        half = tuple(0.5*x for x in log_so3(self.relative_rotation))
        return _mm(self.left, exp_so3(half))  # type: ignore[arg-type]

    def decompose(self) -> "BinocularModeCoordinates":
        rel = log_so3(self.relative_rotation)
        mid = log_so3(self.midpoint_rotation)
        return BinocularModeCoordinates(mid, rel)


@dataclass(frozen=True)
class BinocularModeCoordinates:
    """Six local coordinates: 3D midpoint orientation + 3D relative rotation.

    These are nonlinear Lie-group coordinates, not componentwise arithmetic
    averages/differences of Euler angles. The relative vector is expressed in
    the left-eye body frame. The principal logarithm has the usual cut locus
    at rotations of angle pi.
    """
    common: Vec3
    differential: Vec3

    @property
    def dimension(self) -> int:
        return 6

    def reconstruct(self) -> BinocularSO3State:
        mid = exp_so3(self.common)
        half_rel = tuple(0.5*x for x in self.differential)
        left = _mm(mid, exp_so3(tuple(-x for x in half_rel)))  # type: ignore[arg-type]
        right = _mm(mid, exp_so3(half_rel))  # type: ignore[arg-type]
        return BinocularSO3State(left, right)


def binocular_state_from_quaternions(left: Quat, right: Quat) -> BinocularSO3State:
    return BinocularSO3State(quaternion_to_matrix(left), quaternion_to_matrix(right))



def ocular_torsion(rotation_delta: Mat3,
                   visual_axis: Vec3 = (0.0, 0.0, 1.0)) -> float:
    """Extract signed swing-twist torsion about a calibrated local visual axis.

    rotation_delta is relative to the calibrated reference and expressed in
    that reference/body frame. visual_axis is expressed in the same frame.
    The principal signed angle lies in [-pi, pi]. This is not Cartan torsion.
    """
    _validate_rotation(rotation_delta, tol=1e-7)
    axis_norm = _norm(visual_axis)
    if axis_norm < 1e-12:
        raise ValueError("visual axis must be nonzero")
    axis = tuple(x / axis_norm for x in visual_axis)
    w, x, y, z = matrix_to_quaternion(rotation_delta)
    projection = x*axis[0] + y*axis[1] + z*axis[2]
    if sqrt(w*w + projection*projection) < 1e-12:
        raise ValueError("twist is undefined for this swing singularity")
    angle = 2.0 * atan2(projection, w)
    angle = (angle + pi) % (2.0*pi) - pi
    if abs(angle + pi) < 1e-12 and projection > 0.0:
        return pi
    return angle


@dataclass(frozen=True)
class BinocularTorsionModes:
    """Common and differential modes under a shared external sign convention."""
    left: float
    right: float

    @property
    def cycloversion(self) -> float:
        return 0.5 * (self.left + self.right)

    @property
    def cyclovergence(self) -> float:
        return 0.5 * (self.left - self.right)


def binocular_torsion_modes(left_delta: Mat3, right_delta: Mat3,
                            left_visual_axis: Vec3 = (0.0, 0.0, 1.0),
                            right_visual_axis: Vec3 = (0.0, 0.0, 1.0)
                            ) -> BinocularTorsionModes:
    """Extract axial twists; both eyes' positive signs must be externally aligned."""
    return BinocularTorsionModes(
        ocular_torsion(left_delta, left_visual_axis),
        ocular_torsion(right_delta, right_visual_axis),
    )


def q6_pair_index(left_zone: int, right_zone: int) -> int:
    """Pair two already-defined 0..7 eye labels; does not quantize SO(3)."""
    if not (0 <= left_zone < 8 and 0 <= right_zone < 8):
        raise ValueError("each eye zone must be in 0..7")
    return 8*left_zone + right_zone


def q6_pair_sector(left_zone: int, right_zone: int) -> str:
    if not (0 <= left_zone < 8 and 0 <= right_zone < 8):
        raise ValueError("each eye zone must be in 0..7")
    if left_zone == 0 and right_zone == 0:
        return "1"
    if right_zone == 0:
        return "7_L"
    if left_zone == 0:
        return "7_R"
    return "49"
