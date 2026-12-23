# T307 — Analytic Jitterbug panel path and continuous Spin lift

## Scope

T307 separates (1) the continuous motion of one rigid triangular panel,
(2) the lift of its rotational part from SO(3) to Spin(3)=SU(2), and
(3) the discrete Fano cocycle of T306. The first two admit an analytic
description; their identification with T306 frames and complete linkage
closure remain open.

## 1. Gray's equations

Robert W. Gray, *The Jitterbug Motion* (2002), pp. 4–11, derives the
vertex path from the fact that a rigid triangle moves radially and rotates
around a fixed axis. With edge length EL, his equations give

\[
3Y^2+Z^2=EL^2,\quad W=Z/\sqrt{3},\quad V=\sqrt{2/3}\,Z.
\]

For panel rotation angle gamma,

\[
Z=EL\cos\gamma,\quad
Y=(EL/\sqrt{3})\sin\gamma,\quad
W=(EL/\sqrt{3})\cos\gamma,\quad
V=\sqrt{2/3}\,EL\cos\gamma.
\]

Therefore

\[
W^2+Y^2=EL^2/3,
\]

so each vertex lies on a cylinder of radius EL/sqrt(3), and on the
meridian ellipse 3Y^2+Z^2=EL^2.

Gray distinguishes the panel rotation gamma from the ellipse sweep theta:

\[
\tan\gamma=\sqrt{3}\tan\theta.
\]

They are not equal angles and their ratio is not constant. In particular,
gamma=pi/8 does not imply theta=pi/12. This only rules out identifying
the proposed 3/2 angle ratio with this specific Gray conversion; it does
not rule out another geometric source for such a ratio.

## 2. Eight panels

The audit uses four unoriented tetrahedral axes and both directions on
each, giving eight triangular panels. For each panel, its three vertices
have azimuths gamma, gamma+2pi/3, gamma+4pi/3 on the cylinder and common
axial coordinate V=sqrt(2/3)*EL*cos(gamma). Their three edge lengths
remain EL. The numerical audit checks 1,201 parameter values on
[-pi/3,+pi/3], all eight panels, and 28,824 panel-edge instances.

The endpoints gamma=+/-pi/3 are the two octahedral positions; gamma=0
is the cuboctahedral/vector-equilibrium position.

## 3. Continuous Spin(3) lift

For a fixed panel axis n, the rotational part lifts continuously as

\[
q(\gamma)=\cos(\gamma/2)+n\sin(\gamma/2)\in SU(2).
\]

Across the ordinary Jitterbug interval [-pi/3,+pi/3], the relative
rotation is 2pi/3 and

\[
q(-pi/3)^{-1}q(+pi/3)=\cos(pi/3)+n\sin(pi/3).
\]

Its scalar part is 1/2, not -1. A full 2pi rotation loop in SO(3), by
contrast, lifts from +1 to -1. The ordinary single-panel interval does
not by itself establish a 720-degree spinorial return.

This is compatible with T303d's separate sampled four-cycle result; it
does not identify the two paths or remove the gauge dependence recorded
there.

## 4. Verification boundary

- PROVED_FROM_STATED_PARAMETRIZATION: cylinder, ellipse, angle conversion,
  and constant panel edge lengths follow algebraically from the displayed
  coordinates.
- NUMERIC: 1,201 parameter values and all eight panels checked to 1e-10.
- EXACT_STANDARD_SU2_LIFT: the quaternion path and endpoint comparison.
- OPEN: complete bar-and-joint linkage closure.
- OPEN: canonical identification with T306's induced Fano cocycle frames.
- NOT DERIVED: a physical 720-degree cycle from this single-panel interval.

## References

1. Robert W. Gray, *The Jitterbug Motion* (2002), especially pp. 4–11,
   equations (1)–(3):
   https://rwgrayprojects.com/rbfnotes/polyhed/jitterbug/paper01/jbCurve.pdf
2. Joseph D. Clinton, “Intersecting Cylinders and the Jitterbug,”
   BRIDGES 2004, pp. 345 ff.:
   https://archive.bridgesmathart.org/2004/bridges2004-345.pdf

## Reproduction

python scripts/audit_t307_analytic_jitterbug_spin_lift.py
python -m unittest tests.test_t307_analytic_jitterbug_spin_lift -v
