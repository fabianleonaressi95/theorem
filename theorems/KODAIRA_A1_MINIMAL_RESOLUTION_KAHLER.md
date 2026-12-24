# Minimal resolution and Kähler structure of the \(A_1\) surface singularity

**Status:** exact construction for the noncompact local model. The minimal resolution is a smooth quasi-projective Kähler surface with an integral Kähler class. This result does not construct a simultaneous resolution of the smoothing family or identify a Bergman kernel with an AHK degree current.

## 1. Quotient description

Let
\[
X_0=\{(x,y,z)\in\mathbb C^3:x^2+yz=0\}.
\]
The involution \((s,t)\mapsto(-s,-t)\) on \(\mathbb C^2\) has invariant ring
\[
\mathbb C[s,t]^{\{\pm1\}}=\mathbb C[s^2,st,t^2].
\]
The assignments \(x=st,\ y=s^2,\ z=-t^2\) identify this ring with
\[
\mathbb C[x,y,z]/(x^2+yz).
\]
Thus \(X_0\cong\mathbb C^2/\{\pm1\}\), the \(A_1\) rational double point.

## 2. Minimal resolution

The blow-up
\[
B=\operatorname{Bl}_0(\mathbb C^2)
=\{((s,t),[u:v]):sv=tu\}
\]
is \(\operatorname{Tot}(\mathcal O_{\mathbb P^1}(-1))\). The involution lifts to \(B\), acts trivially on the base \(\mathbb P^1\), and by \(-1\) on each fiber. Its quotient is
\[
Y=B/\{\pm1\}\cong\operatorname{Tot}(\mathcal O_{\mathbb P^1}(-2)).
\]
The quotient induces a proper birational map \(\pi:Y\to X_0\), an isomorphism off the origin. Its exceptional locus is the zero section \(E\cong\mathbb P^1\). Since the normal bundle of the zero section in the total space of a line bundle is that line bundle,
\[
N_{E/Y}\cong\mathcal O_{\mathbb P^1}(-2),\qquad E^2=-2.
\]
There is no exceptional \((-1)\)-curve, so this is the minimal resolution.

## 3. Integral Kähler class

The Hirzebruch surface
\[
\mathbb F_2=\mathbb P_{\mathbb P^1}
\bigl(\mathcal O_{\mathbb P^1}\oplus\mathcal O_{\mathbb P^1}(-2)\bigr)
\]
is smooth and projective. The total space \(Y=\operatorname{Tot}(\mathcal O_{\mathbb P^1}(-2))\) is the complement of its infinity section, hence is a smooth quasi-projective open surface.

Choose an ample line bundle \(A\) on \(\mathbb F_2\) with a positive Hermitian metric. In the convention where its Chern curvature \(\Theta(A)\) is positive, set
\[
\omega_Y=\left.\frac{i}{2\pi}\Theta(A)\right|_Y.
\]
Curvature is closed, and positivity is preserved under restriction to an open complex submanifold. Therefore
\[
d\omega_Y=0,\qquad \omega_Y>0,\qquad
[\omega_Y]=c_1(A|_Y)\in H^2(Y,\mathbb Z).
\]
Thus \(Y\) is Kähler with an integral Kähler class.

Fiberwise scalar multiplication contracts \(Y\) onto its zero section, so \(Y\simeq E\simeq\mathbb P^1\) homotopically and
\[
H^2(Y,\mathbb Z)\cong\mathbb Z.
\]
Since \(A\) is ample, \(\deg(A|_E)>0\), and
\[
\int_E\omega_Y=\deg(A|_E)>0.
\]
In particular the Kähler class is nonzero and has positive area on the exceptional curve.

## 4. Exact scope

- The central \(A_1\) surface singularity has an explicit smooth minimal resolution with exceptional self-intersection \(-2\).
- The resolution is quasi-projective and carries a closed positive \((1,1)\)-form with integral cohomology class.
- This is not an application of the compact Kodaira embedding theorem to \(Y\), since \(Y\) is noncompact. Its quasi-projectivity follows from its explicit realization as an open subset of \(\mathbb F_2\).
- For \(\mu\ne0\), the affine quadric \(X_\mu=\{x^2+yz=\mu\}\) is smooth and inherits the standard Kähler form from \(\mathbb C^3\). This alone does not identify it with \(Y\), nor does it construct a simultaneous resolution.
- No Bergman–AHK comparison follows from this resolution theorem.

## 5. Proof of the Kähler assertion

A projective bundle over a projective base is projective, so \(\mathbb F_2\) admits an ample line bundle with a positive Hermitian metric. Its Chern curvature is a closed positive \((1,1)\)-form representing \(2\pi c_1(A)\). Restriction to the open complex submanifold \(Y\) remains closed and positive. The integral class statement follows from the Chern-Weil representative, while the homotopy retraction to \(E\) identifies \(H^2(Y,\mathbb Z)\) with \(\mathbb Z\).

## 6. Next family-level theorem

A separate theorem is needed to relate the smoothing parameter \(\mu\) to this resolution. It must construct a simultaneous-resolution diagram, possibly after a finite base change, and prove the relevant smoothness, properness (or explicitly stated noncompact replacement), central exceptional \((-2)\)-curve, and existence of a relative closed positive \((1,1)\)-form. None of those family-level assertions is made here.
