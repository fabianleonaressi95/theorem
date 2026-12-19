# Jitterbug–600-cell metric identification and radial-profile audit

**Branch:** `research/jitterbug-radial-profile-bridge-2026-12-19`  
**Scope:** independent icosahedral metric comparison and original Jitterbug radius reduction. This is not a completed Frolov/PSU spacetime model.

## 1. Independent constructions, same angular metric

The 600-cell vertex-link construction starts with a unit quaternion (q_0in S^3). Its twelve nearest neighbours satisfy (q_0\cdot q_i=c=\varphi/2). Their tangent projections are

\[
u_i=\frac{q_i-cq_0}{\sqrt{1-c^2}}\in T_{q_0}S^3\cong\mathbb R^3.
\]

For each edge (ij) of the vertex link, (q_i\cdot q_j=c), so

\[
u_i\cdot u_j=\frac{c-c^2}{1-c^2}
=\frac{c}{1+c}=\frac1{\sqrt5}.
\]

Independently, construct the standard regular icosahedron in \(\mathbb R^3\) from the twelve cyclic coordinate points ((0,\pm1,\pm\varphi)), ((\pm1,\pm\varphi,0)), ((\pm\varphi,0,\pm1)), normalized to unit circumradius. Its adjacent vertex dot product is also (1/\sqrt5).

The audit finds a graph isomorphism between the two icosahedral edge graphs and compares the **entire 12×12 Gram matrices**, not only the edge lengths. A vanishing Gram discrepancy up to floating-point tolerance certifies congruence up to vertex permutation and an orthogonal transformation. The common unit-sphere edge chord is

\[
a_0=\sqrt{2-\frac2{\sqrt5}}.
\]

On a spherical shell of radius (r), the corresponding chord is (a(r)=r a_0). This is an exact angular metric identification; it does not assert a refined or convergent spherical finite-element scheme.

## 2. Original Jitterbug vertex circumradius

From Gray's original Jitterbug parameterization,

\[
Y=\frac{EL\sin\theta}{\sqrt{3-2\cos^2\theta}},\qquad
Z=\frac{EL\cos\theta}{\sqrt{3-2\cos^2\theta}},
\]

and

\[
\cos\theta=\frac{\sqrt3\cos\gamma}{\sqrt{1+2\cos^2\gamma}},
\]

the radius of a moving vertex from the Jitterbug centre is

\[
r_J(\gamma)=\sqrt{Y^2+Z^2}
=EL\sqrt{\frac{1+2\cos^2\gamma}{3}}.
\]

Its derivative is

\[
r'_J(\gamma)=
-\frac{2EL\sin\gamma\cos\gamma}
{\sqrt{3(1+2\cos^2\gamma)}}.
\]

At the cuboctahedral/VE checkpoint (gamma=0),

\[
r_J(0)=EL,\qquad r'_J(0)=0,\qquad r''_J(0)=-\frac{2EL}{3}<0.
\]

Thus the VE checkpoint is a **strict maximum**, not a minimum. At the octahedral endpoints (gamma=\pm\pi/3), (r_J=EL/\sqrt2), but (r'_J\ne0) in the native parameter. The icosahedral checkpoint is recovered at approximately (22.23875609^\circ), matching Gray's reported checkpoint and the standard unit-edge icosahedral circumradius after the same scale normalization.

This rules out the direct identification (r(l)=r_J(\gamma(l))) with the VE checkpoint as a Frolov throat. A different section-area observable or a mechanically/physically derived continuation would be needed. An arbitrary reparameterization cannot by itself supply a two-ended proper-radial geometry, a lapse, or Einstein source data.

## 3. Minkowski and Frolov separation

Minkowski space supplies the flat reference

\[
ds^2=-c^2dt^2+dR^2+R^2d\Omega_2^2.
\]

A Frolov-type two-ended geometry instead requires

\[
ds^2=-\alpha(l)^2c^2dt^2+dl^2+r(l)^2d\Omega_2^2,
\]

with a throat satisfying (r'(0)=0), (r''(0)>0), and (alpha(l)>0), plus appropriate asymptotic ends and matter/junction conditions. The Jitterbug radius formula supplies none of (alpha(l)), the proper-radial coordinate (l), a two-sided gluing, or a stress tensor.

The PSU/Anti-Twin sheets are therefore **not needed** to prove the icosahedral metric congruence. They become relevant only after a two-ended radial manifold and an involution exchanging its ends have been independently defined. The finite Q6 Anti-Twin certificate is a discrete algebraic result and is not, by itself, a spacetime sheet construction.

## 4. Epistemic status

- **EXACT ALGEBRAIC REDUCTION:** the formula for (r_J(\gamma)) from Gray's coordinate equations and its local maximum at (gamma=0).
- **NUMERICALLY CHECKED EXACT FORM:** full Gram-matrix congruence of the tangent 600-cell link and an independently generated regular icosahedron.
- **OPEN:** a physical/kinematic section-area observable for the extended Jitterbug; proper-radial map (\gamma(l)); two-ended Frolov gluing; lapse, stress-energy, and PSU/Anti-Twin isometry.

## 5. Reproduction

```bash
python scripts/audits/jitterbug_600cell_link_metric_and_radius.py --output docs/research/JITTERBUG_600CELL_LINK_METRIC_AUDIT.json
python -m pytest -q tests/test_jitterbug_600cell_link_metric_and_radius.py
```

Source for the original motion equations: Robert W. Gray, *The Jitterbug Motion* (2002), https://rwgrayprojects.com/rbfnotes/polyhed/jitterbug/paper01/jbCurve.pdf.


## 6. CI verification

GitHub Actions run #50479149811 completed successfully on commit `23259176765fb5b9899929b543cf8078dda70092`. The dedicated test suite reports **3 passed in 0.14s**, and the standalone audit script completed successfully. The full Gram-matrix maximum absolute residual was (2.220446049250313\times10^{-16}); the icosahedral checkpoint is recovered at (22.238756092964977^\circ). This verifies the numerical implementation of the stated exact-form comparison and the radial-profile obstruction. It does not promote the Frolov throat identification beyond OPEN.

An earlier run failed at direct script execution because the import assumed package-style invocation. The audit now supports both repository-root direct execution and package import; the successful run above tests the corrected commit.
