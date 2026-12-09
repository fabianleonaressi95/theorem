# Minimal resolution and Kähler structure of the \(A_1\) surface singularity

**Status:** exact global complex-geometric construction for the noncompact local model. It proves that the minimal resolution is a smooth quasi-projective Kähler surface with an integral Kähler class. It does **not** construct a compact smooth family over the smoothing parameter or identify its Bergman kernel with an AHK degree current.

## 1. The central singularity as a quotient

Let
\[
X_0=\{(x,y,z)\in\mathbb C^3:x^2+yz=0\}.
\]
The involution \(\iota(s,t)=(-s,-t)\) on \(\mathbb C^2\) has invariant ring
\[
\mathbb C[s,t]^{\{\pm1\}}=\mathbb C[s^2,st,t^2].
\]
The map
\[
x=st,\qquad y=s^2,\qquad z=-t^2
\]
identifies this invariant ring with
\[
\mathbb C[x,y,z]/(x^2+yz).
\]
Thus \(X_0\cong\mathbb C^2/\{\pm1\}\), the surface rational double point of type \(A_1\).

## 2. Explicit minimal resolution

Let
\[
B=\operatorname{Bl}_0(\mathbb C^2)
=\{((s,t),[u:v])\in\mathbb C^2\times\mathbb P^1:sv=tu\}.
\]
The blow-up is the total space of the tautological line bundle
\(\mathcal O_{\mathbb P^1}(-1)\). The involution \((s,t)\mapsto(-s,-t)\) lifts to \(B\), acts trivially on the base \(\mathbb P^1\), and acts by multiplication by \(-1\) on each fiber. Its quotient is therefore the total space
\[
Y=B/\{\pm1\}\cong\operatorname{Tot}\bigl(\mathcal O_{\mathbb P^1}(-2)\bigr).
\]
The quotient map induces a proper birational morphism
\[
\pi:Y\longrightarrow X_0
\]
which is an isomorphism away from the origin. Its exceptional locus is the zero section
\[
E\cong\mathbb P^1.
\]
The normal bundle of the zero section in the total space of a line bundle is that line bundle itself, hence
\[
N_{E/Y}\cong\mathcal O_{\mathbb P^1}(-2),
\qquad E^2=\deg N_{E/Y}=-2.
\]
There are no exceptional \((-1)\)-curves: the exceptional locus consists of this single irreducible curve of self-intersection \(-2\). Thus \(\pi\) is the minimal resolution of the \(A_1\) singularity.

## 3. Quasi-projectivity and a Kähler form

The Hirzebruch surface
\[
\mathbb F_2=\mathbb P_{\mathbb P^1}
\bigl(\mathcal O_{\mathbb P^1}\oplus\mathcal O_{\mathbb P^1}(-2)\bigr)
\]
is a smooth projective surface. The total space
\(\operatorname{Tot}(\mathcal O_{\mathbb P^1}(-2))\) is the complement of the infinity section in \(\mathbb F_2\). Consequently \(Y\) is a smooth quasi-projective surface.

Choose an ample line bundle \(A\) on \(\mathbb F_2\) and a positive Hermitian metric on \(A\) whose Chern curvature form represents \(2\pi c_1(A)\). Restrict that curvature form to \(Y\):
\[
\omega_Y=\left.\frac{i}{2\pi}\,\Theta(A)\right|_Y
\]
(with the curvature convention chosen so that a positive line bundle has positive curvature). Then
\[
d\omega_Y=0,\qquad \omega_Y>0,
\]
so \(\omega_Y\) is a Kähler form. Moreover,
\[
[\omega_Y]=c_1(A|_Y)\in H^2(Y,\mathbb Z)\subset H^2(Y,\mathbb R).
\]
In particular, this is not merely a real Kähler class: it is integral in the stated normalization.

The total space \(Y\) deformation retracts onto its zero section \(E\), since scalar multiplication in the fibers contracts it to the zero section. Hence
\[
H^2(Y,\mathbb Z)\cong H^2(\mathbb P^1,\mathbb Z)\cong\mathbb Z.
\]
The restriction \(A|_E\) has positive degree because \(A\) is ample, and
\[
\int_E\omega_Y=\deg(A|_E)>0.
\]
This verifies positivity on the compact exceptional curve and shows that the Kähler class is nonzero.

## 4. Consequences and limits

1. The singular central fiber \(X_0\) admits an explicit smooth minimal resolution \(Y\).
2. The resolution is Kähler and quasi-projective; its Kähler class can be chosen integral.
3. The exceptional curve has self-intersection \(-2\), as required for the \(A_1\) resolution.
4. Since \(Y\) is noncompact, the compact Kodaira embedding theorem is not the theorem being applied here. Its quasi-projective embedding follows instead from its realization as an open subset of the projective surface \(\mathbb F_2\).
5. This construction does not produce a proper smooth family whose fibers include both \(Y\) and the affine smoothings
   \[
   X_\mu=\{x^2+yz=\mu\},\qquad \mu\ne0.
   \]
   Those smooth affine quadrics inherit the standard Kähler form from \(\mathbb C^3\), but that fact alone does not identify them with the resolution or establish a simultaneous resolution.
6. No conclusion about a Bergman-kernel residue, the Q6 piecewise-polynomial algebra, or the signed AHK degree current follows without an additional comparison theorem.

## 5. Proof of the Kähler assertion

The projective bundle \(\mathbb F_2\) is projective because it is the projectivization of a vector bundle over the projective base \(\mathbb P^1\). Every projective manifold admits an ample line bundle with a positive Hermitian metric; its Chern curvature is a closed positive \((1,1)\)-form. Restriction of a closed positive \((1,1)\)-form to a complex submanifold or open complex submanifold remains closed and positive. Applying this to the open inclusion \(Y\hookrightarrow\mathbb F_2\) proves the Kähler assertion. The integral cohomology statement follows from the curvature representative of \(c_1(A)\) and the deformation retraction \(Y\simeq E\simeq\mathbb P^1\).

## 6. Next theorem required for a family-level bridge

To connect the smoothing parameter \(\mu\) to this resolution, one must construct and analyze a simultaneous-resolution diagram, allowing a finite base change if necessary:
\[
\begin{array}{ccc}
\widetilde{\mathcal X}&\longrightarrow&\mathcal X\\
\downarrow&&\downarrow\\
S'&\longrightarrow&S.
\end{array}
\]
The required claims are: (i) the map \(\widetilde{\mathcal X}\to S'\) is smooth and proper over a specified compact region or admits a stated noncompact substitute; (ii) its central fiber contains the \((-2)\)-curve above; (iii) a relative closed positive \((1,1)\)-form exists with controlled restriction to the fibers. None of these family-level claims is asserted by the present theorem.
