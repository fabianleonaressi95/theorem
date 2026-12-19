# Jitterbug vertex circumradius and candidate areal-radius profile

## Source kinematics

Robert W. Gray, *The Jitterbug Motion* (2002), pp. 4–11, derives the vertex
ellipse and explicitly distinguishes the triangle rotation angle \(\gamma\)
about the V-axis from the ellipse sweep angle \(\theta\) about the X-axis.
In particular, \(\gamma\ne\theta\), with
\[
\cos\theta=\frac{\sqrt3\cos\gamma}{\sqrt{1+2\cos^2\gamma}},
\]
and
\[
Y=\frac{EL\sin\theta}{\sqrt{3-2\cos^2\theta}},\qquad
Z=\frac{EL\cos\theta}{\sqrt{3-2\cos^2\theta}}.
\]
The vertex radius from the ellipse centre is therefore
\[
r_J(\gamma)=\sqrt{Y^2+Z^2}
=\frac{EL}{\sqrt{3-2\cos^2\theta}}
=EL\sqrt{\frac{1+2\cos^2\gamma}{3}}.
\]
This is the radial distance of a vertex, distinct from Gray's face-centre
displacement
\[
V(\gamma)=\sqrt{\frac23}EL\cos\gamma.
\]

## Candidate spherical area

For the symmetric 12-vertex configuration, if the vertices lie on the same
sphere (as in the regular polyhedral checkpoints), the sphere through them
has area
\[
A_J(\gamma)=4\pi r_J(\gamma)^2
=\frac{4\pi EL^2}{3}(1+2\cos^2\gamma).
\]
This is a **circumsphere area**, not the polyhedral surface area and not yet
a Frolov spatial section derived from a continuous mechanism.

## Checkpoints

On Gray's standard interval \(-\pi/3\le\gamma\le\pi/3\):
- Octahedral endpoints: \(r_J/EL=1/\sqrt2\).
- Vector-equilibrium position \(\gamma=0\): \(r_J/EL=1\).
- Icosahedral checkpoint: using the unit-edge icosahedron circumradius
  \(\sqrt{10+2\sqrt5}/4\), the kinematic formula gives
  \[
  \gamma_I=\arccos\sqrt{\frac{3r_I^2-1}{2}}
  \simeq22.23875609^\circ.
  \]
  The test compares the two radius expressions numerically.

## Minkowski/Frolov interpretation

The angular link metric can be placed on each sphere of radius \(r_J\):
\[
a_J(\gamma)=r_J(\gamma)\sqrt{2-\frac2{\sqrt5}}.
\]
This provides a concrete scale law for the icosahedral angular mesh. In flat
Minkowski space, a spherical radial foliation has
\[
ds^2=-c^2dt^2+dR^2+R^2d\Omega_2^2.
\]
A Frolov wormhole would instead require
\[
ds^2=-\alpha(l)^2c^2dt^2+dl^2+r(l)^2d\Omega_2^2.
\]
The Jitterbug law has a maximum at \(\gamma=0\) and minima at the two
octahedral endpoints. It does **not** by itself give a smooth throat:
a proper-radial parameter \(l\), a two-sided gluing/continuation, the
conditions \(r'(0)=0,r''(0)>0\), and a positive lapse \(\alpha(l)\)
must be independently specified and justified. No physical wormhole or
PSU interpretation follows from this radius law alone.

## Epistemic status

- **EXACT_SYMBOLIC_REDUCTION:** the displayed \(r_J(\gamma)\) and
  \(A_J(\gamma)\) follow algebraically from Gray's ellipse equations.
- **NUMERIC_CHECK:** checkpoint values and the icosahedral radius comparison.
- **OPEN:** smooth two-sided proper-radial throat, lapse, stress-energy/Israel
  junction data, and a physical PSU/Anti-Twin realization.
