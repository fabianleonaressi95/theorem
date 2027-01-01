# Explicit curved-spacetime test: spherical vierbein and Q6 holonomy

## Purpose

This is the first explicit non-flat test of GEOM-BB-14. We choose a product spacetime with a round two-sphere of radius \(R\), a flat time direction and a flat longitudinal direction:
\[
ds^2=-dt^2+R^2d\theta^2+R^2\sin^2\theta\,d\phi^2+dz^2.
\]
The calculation is local on \(0<\theta<\pi\); the usual spherical frame is singular at the poles.

## 1. Nonconstant vierbein

Choose the orthonormal coframe
\[
e^0=dt,\qquad e^1=R\,d\theta,\qquad
e^2=R\sin\theta\,d\phi,\qquad e^3=dz.
\]
It is nonconstant because \(e^2\) depends on \(\theta\). Its exterior derivatives are
\[
de^0=de^1=de^3=0,\qquad
de^2=R\cos\theta\,d\theta\wedge d\phi
=\frac{\cot\theta}{R}e^1\wedge e^2.
\]

## 2. Levi-Civita spin connection

The torsion-free Cartan equation is
\[
de^a+\omega^a{}_b\wedge e^b=0,\qquad
\omega_{ab}=-\omega_{ba}.
\]
The unique nonzero spatial connection forms are
\[
\boxed{\omega^2{}_1=\cos\theta\,d\phi,\qquad
\omega^1{}_2=-\cos\theta\,d\phi.}
\]
Indeed, for \(a=2\), the two terms are
\(R\cos\theta\,d\theta\wedge d\phi+
R\cos\theta\,d\phi\wedge d\theta=0\);
the \(a=1\) equation is also satisfied. All time and \(z\) components vanish.

The curvature two-form is
\[
\mathscr R^2{}_1=d\omega^2{}_1
=-\sin\theta\,d\theta\wedge d\phi,
\]
with magnitude \(1/R^2\) in the orthonormal \(e^1\wedge e^2\) frame. This is the constant positive Gaussian curvature of the round sphere; the displayed sign is tied to the order of the frame indices and curvature convention.

## 3. Induced Q6 connection

Using the dualization convention fixed in GEOM-BB-14,
\[
\varpi^3=-\frac12\epsilon^3{}_{ij}\omega^{ij}
=\cos\theta\,d\phi,\qquad
\varpi^1=\varpi^2=0.
\]
Thus
\[
\boxed{\Omega^{Q6}=\cos\theta\,L_z\,d\phi,}
\qquad
L_z=-\frac12(\gamma_1\gamma_2+\gamma_4\gamma_5).
\]
Its curvature is
\[
\boxed{\mathcal R^{Q6}
=d\Omega^{Q6}+\Omega^{Q6}\wedge\Omega^{Q6}
=-\sin\theta\,L_z\,d\theta\wedge d\phi.}
\]
The wedge-square vanishes because the connection has only one Lie-algebra component.

## 4. Exact latitude holonomy

Take the closed latitude \(c_{\theta_0}\) at fixed \(t,z,\theta=\theta_0\), with \(\phi:0\to2\pi\). Since the connection is proportional to the fixed generator \(L_z\), path ordering is unnecessary:
\[
\boxed{U_{Q6}(c_{\theta_0})
=\exp[-2\pi\cos\theta_0\,L_z].}
\]
This is generally nontrivial. For example, at \(\theta_0=\pi/3\),
\[
U_{Q6}=\exp[-\pi L_z]\ne I.
\]
It is the same holonomy as the curvature-flux expression for the northern cap:
\[
U_{Q6}
=\exp[2\pi(1-\cos\theta_0)L_z],
\]
because
\[
\exp[-2\pi L_z]
=\exp[\pi\gamma_1\gamma_2]\,
 \exp[\pi\gamma_4\gamma_5]
=(-I)(-I)=I.
\]
The angle \(2\pi(1-\cos\theta_0)\) is the cap area divided by \(R^2\). The two expressions differ by a full \(2\pi\) rotation, which acts trivially on this doubled-triplet Q6 Fock representation. This is precisely where the two Majorana triplets matter.

Checks:
- At the equator \(\theta_0=\pi/2\), \(U_{Q6}=I\).
- At the limiting north-pole circle \(\theta_0\to0\), \(U_{Q6}\to I\), consistently with a shrinking loop (the spherical frame itself is singular at the pole).
- At \(\theta_0=\pi/3\), the holonomy is nontrivial and unitary.

## 5. What the example proves

- **EXACT_CERTIFICATE (analytic geometry):** the nonconstant vierbein, its torsion-free spatial spin connection, its curvature, and the induced Q6 connection are computed explicitly.
- **EXACT_CERTIFICATE (holonomy formula):** the latitude transport is \(e^{-2\pi\cos\theta_0L_z}\), equal to the cap-flux expression in the Q6 representation.
- **NUMERIC_REGRESSION:** an explicit \(8\times8\) complex Clifford representation checks the Majorana anticommutation relations, the two commuting bivectors, unitarity, equatorial identity, and a nontrivial \(\theta_0=\pi/3\) holonomy.
- **Not claimed:** this product geometry is not a cosmological solution or a model of a particular gravitational source. No boost-sector representation, CSS code-space protection, Q6 graph discretization, or Fano/Singer identification is established.

## References

- M. Fecko, *Differential Geometry and Lie Groups for Physicists*, §15.6, orthonormal frames, spin connection and Cartan structure equations, [PDF](https://davinci.fmph.uniba.sk/~fecko1/book/chapter15.pdf).
- *Lecture 17: Curvature*, §17.6, Cartan calculation for the round sphere, [online notes](https://matfiz.github.io/topologija/en/lectures/17/).
- *Lecture 18: Holonomy and Gauss–Bonnet*, latitude holonomy and spherical cap area, [online notes](https://matfiz.github.io/topologija/en/lectures/18/present/).
