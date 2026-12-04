# Vesica–Liouville–gradient/barycentre bridge and quadratic spectral response

**Date:** 4 December 2026  
**Status:** exact component identities are separated from the proposed coupling. This note does not claim that the polynomial response is derived from the Vesica or from the Liouville density.  
**Dependencies:** T068–T070 (barycentric moments), T079–T080 (structured gradient and discrete Stokes), T097 (barycentric–kinematic Frank–Burgers reconstruction), T098 (two-circle positive-gradient / negative-barycentre duality), and the B,D5 Liouville-chart identity recorded in the RGS–PSU work.

## 1. The three objects and their correct roles

There are three mathematically different layers:

1. **Vesica geometry:** two equal-radius disks with centres \(C_1,C_2\), \(|C_2-C_1|=r\), define the lens
   \[
   \mathcal V=D(C_1,r)\cap D(C_2,r).
   \]
   Its two circle-intersection points are
   \(P_\pm=M\pm(\sqrt3r/2)u^\perp\), with
   \(M=(C_1+C_2)/2\) and \(u=(C_2-C_1)/r\).
   The inscribed equilateral triangles
   \(\Delta_\pm=\operatorname{conv}(C_1,C_2,P_\pm)\)
   are paired by the orientation-reversing reflection of T098.
   The triangles are paired sampling cells inside the lens; they are not the entire curved Vesica.

2. **Liouville measure:** in the stated \(B,D_5\) chart,
   \[
   \Phi(q,p)=\frac{\sqrt\omega\,q+i\,p/\sqrt\omega}{\sqrt{20}},
   \qquad
   N(z)=1-2z^*z+|z^Tz|^2,
   \]
   \[
   \boxed{\Phi^*(dV_{B,D_5})=N(\Phi(q,p))^{-5}\,d\mu_L,\qquad
   d\mu_L=\frac{\omega_{\rm can}^{\,5}}{5!}.}
   \tag{1}
   \]
   This is an exact pullback density in the specified chart. It is not, by itself, a proof that \(\Phi\) is globally symplectic or that an arbitrary Vesica reflection preserves the \(B,D_5\) density.

3. **Quadratic response:** the scalar polynomial
   \[
   \boxed{f(x)=\frac12+\frac{x}{120}+\frac{x^2}{240}
   =\frac12+\frac{x(x+2)}{240}}
   \tag{2}
   \]
   is the exact quadratic interpolant on the reduced spectral set
   \(\{0,4,6\}\):
   \[
   f(0)=\frac12,\qquad f(4)=\frac35,\qquad f(6)=\frac7{10}.
   \]
   Equivalently, if the reduced operator \(X\) has spectrum contained in
   \(\{0,4,6\}\), then \(f(X)\) assigns these three multipliers to its
   corresponding eigenspaces. The interpolation is exact; the choice of
   \(X\), and the geometric origin of its coefficients, require separate
   identification.

These are not three names for one law. The bridge below specifies how they can be coupled without conflating their proven content.

## 2. Vesica parity and the two-sheet projectors

Let the two local branches be represented by
\(\mathscr H_+\oplus\mathscr H_-\), with sheet exchange
\[
S=\begin{pmatrix}0&I\\I&0\end{pmatrix},\qquad S^2=I.
\]
The parity projectors are
\[
\boxed{P_\pm=\frac{I\pm S}{2}},\qquad
P_+P_-=0,\quad P_++P_-=I.
\tag{3}
\]
The factor \(1/2\) in (3) is forced by the normalization of the
\(\mathbb Z_2\) projectors. It is conceptually distinct from the constant
term \(f(0)=1/2\) in (2), even though the same number appears.

For T098, the geometric involution is the reflection
\[
\mathcal R(x)=M+Q(x-M),\qquad Q=2uu^T-I,\qquad Q^TQ=I,\quad\det Q=-1.
\]
It maps \(\Delta_+\) to \(\Delta_-\), sends
\(B_+-B_-=(r/\sqrt3)u^\perp\) to its reflected counterpart, and transports
the mean gradient by \(Q\). The abstract sheet swap \(S\) is the branch
representation of this pairing. Identifying \(S\) with a physical
orientation-reversing operation on phase space requires a specified lift
of \(\mathcal R\) to the phase-space variables \((q,p)\).

## 3. Gradient–barycentre operator as the spectral input

T098 gives, on the positive triangle,
\[
\mathcal G_+[g]=\frac1{|\Delta_+|}\int_{\Delta_+}\nabla g\,dA
=\frac1{|\Delta_+|}\int_{\partial\Delta_+}g\,n_+\,ds,
\tag{4}
\]
and its reflected transport
\[
\mathcal G_-[g\circ\mathcal R^{-1}]
=Q\,\mathcal G_+[g].
\tag{5}
\]
T068–T070 give the barycentric covariance correction. For a smooth
cell density \(\rho\),
\[
\mathbb E[\rho(X)]
=\rho(B)+\frac12D^2\rho(B):\Sigma+R,
\tag{6}
\]
with the stated third-derivative remainder; the full covariance tensor
\(\Sigma\), not only its trace, retains anisotropy.

T097 then separates the two kinematic defect channels:
\[
\nabla g=G+\mathsf D,\qquad
\omega_G=R_G^T dR_G,\qquad
b_\gamma=\oint_\gamma\mathsf D\,t\,ds
=\int_V\operatorname{Curl}\mathsf D.
\tag{7}
\]
Thus the rotation is gradient-derived, translation is mismatch-circulation-derived,
and barycentric moments control cell sampling. A centroid displacement alone
is not a Burgers vector.

For the proposed spectral bridge, define a dimensionless, self-adjoint
reduced operator \(X\) from a declared discretization of these gradient and
barycentric channels. A valid construction must state:
- the underlying cell/edge inner products and mass matrix;
- the normalization that makes \(X\) dimensionless;
- the operator domain and boundary/seam conditions;
- the sheet action \(S\) and whether \([X,S]=0\);
- the spectral reduction producing the eigenvalues \(0,4,6\).

Only after these choices are fixed is \(f(X)\) an operator-valued response
rather than a polynomial applied to an unspecified scalar.

## 4. The coupled Liouville–Vesica response

Let \(\widetilde{\mathcal R}\) be a proposed lift of the T098 reflection to
the phase-space chart, and let \(S\) denote its induced action on the
two-sheet state space. Write
\[
w_L(q,p)=N(\Phi(q,p))^{-5}.
\]
The natural candidate for the two-sheet weighted response is
\[
\boxed{
\mathcal A_f
=\sum_{\sigma=\pm}
\int_{\Gamma_\sigma}
\left\langle\psi_\sigma,
f(X_\sigma)\psi_\sigma\right\rangle
\,w_L(q,p)\,d\mu_L,
}
\tag{8}
\]
where \(\Gamma_\pm\) are the two lifted branch domains and
\(X_\pm\) are the corresponding reduced gradient–barycentre operators.
Equation (8) is a definition of a candidate observable, not a theorem
that it is invariant.

There are two distinct invariance tests:

**(i) Sheet-exchange covariance.** The lift must satisfy
\[
\widetilde{\mathcal R}^{\,2}=I,\qquad
X_-=S X_+ S^{-1},
\]
and the field/state must transform in the same representation. If the
operator is sheet symmetric, \([X,S]=0\), it decomposes into the parity
sectors (3).

**(ii) Liouville-density compatibility.** Under the lifted map, the
Jacobian and density must obey
\[
w_L(\widetilde{\mathcal R}z)\,
\left|\det D\widetilde{\mathcal R}(z)\right|
=w_L(z).
\tag{9}
\]
Equation (9), not the Euclidean fact \(|\det Q|=1\) alone, is the
condition for preservation of the pulled-back \(B,D_5\) volume.
If the lift is canonical, preservation follows for \(d\mu_L\), but the
additional \(N^{-5}\) factor still has to transform consistently.
If (9) fails, the two branches carry different Liouville weights and
the weighted response must retain that asymmetry rather than project it
away.

The proposed synthesis is therefore:
\[
\boxed{
\text{Vesica involution}
\ \longrightarrow\ (P_+,P_-)
\ \longrightarrow\ X_{\rm grad/bary}
\ \longrightarrow\ f(X)
\quad\text{integrated with}\quad
N(\Phi)^{-5}d\mu_L.
}
\tag{10}
\]
The arrows in (10) become a derived physical law only after the lift,
operator \(X\), and invariance condition (9) are verified.

## 5. What the coefficients do—and do not—mean

The three coefficients have different immediate origins:

- \(1/2\) in \(P_\pm\): exact \(\mathbb Z_2\) projector normalization.
- \(1/2\) in \(f(0)\): exact interpolation datum at the zero spectral sector.
- \(1/120\): exact linear coefficient of the selected quadratic interpolant. The count of 120 dodecahedral flags is a possible normalization hypothesis, not a derivation.
- \(1/240\): the quadratic coefficient, equal to half of \(1/120\); the number 240 also matches the Q6 square count, but this numerical coincidence does not prove that Q6 faces generate the coefficient.
- \(1/80\): in the earlier discrete-integration formulation, this was a separate assumed first forward difference, not \(f'(0)\). Do not conflate \(\Delta f(0)=1/80\) with \(f'(0)=1/120\).

The previous canonical flag-graph/Laplacian test did not establish
\(\Delta^2 f=1/120\). Therefore neither the 120 flags nor the 240 Q6
squares may be advertised as the proven geometric source of (2).

## 6. Falsifiable checks

The bridge should be advanced by the following independent checks:

1. **Polynomial check:** verify exactly that \(f(0),f(4),f(6)\) equal
   \(1/2,3/5,7/10\), and verify the minimal polynomial relation on the
   reduced spectral subspace.
2. **Gradient/barycentre check:** construct \(X\) from the T097/T098
   quantities and the T068–T070 covariance, then establish self-adjointness,
   dimensionless normalization and its spectrum. Do not select \(X\) merely
   because it has the desired eigenvalues.
3. **Sheet check:** construct the lifted involution and verify
   \(S^2=I\), \(P_\pm^2=P_\pm\), \(P_+P_-=0\), and the covariance of \(X\).
4. **Liouville check:** evaluate the two sides of (9) on a symbolic
   chart or a controlled numerical grid, including the \(N^{-5}\) factor.
5. **Coupled observable check:** compare (8) with direct branchwise
   integration, including the covariance correction and its remainder.
6. **Continuum check:** only after mesh refinement, test whether the
   weighted response converges and whether the two branch limits agree
   or retain a measurable anisotropic difference.

## 7. Epistemic classification

- **PROVED in T098:** Euclidean two-circle/Vesica intersection geometry,
  paired equilateral triangles, reflected barycentres, mean-gradient
  boundary flux and reflected gradient transformation.
- **PROVED in T068–T070/T097 under their hypotheses:** barycentric moment
  correction, structured-gradient split, gradient-derived rotation,
  mismatch-derived translational closure and their stated discrete/continuum
  identities.
- **EXACT in the specified \(B,D_5\) chart:** Liouville pullback density
  (1); this is not a global symplecticity claim.
- **EXACT ALGEBRA:** polynomial (2) and its values on \(\{0,4,6\}\);
  projectors (3).
- **CANDIDATE:** coupling (8)–(10), including the interpretation of
  \(f(X)\) as the Vesica two-sheet response.
- **OPEN:** derive \(X\) from the actual gradient/barycentre complex;
  construct and verify the phase-space lift; prove Liouville compatibility
  (9); derive rather than assume the coefficients \(1/120\) and \(1/240\);
  test convergence and anisotropic branch response.

**Conclusion.** The coherent connection is not “the Vesica equals the
Liouville measure” or “240 automatically gives the quadratic coefficient”.
It is a two-sheet geometric sampling construction, equipped with the
T097/T098 gradient–barycentre kinematics, weighted by the exact
chart-level Liouville density, and evaluated by the exact reduced
quadratic spectral response. Its invariance and physical interpretation
are concrete, falsifiable open problems.


### 6.1 An explicit canonical lift and a proved Liouville-invariance subcase

There is a natural candidate lift for the planar T098 reflection. Choose coordinates
so that the line of centres is the first coordinate axis, and extend the planar
reflection to the five real configuration coordinates by
\[
R_5=\operatorname{diag}(1,-1,1,1,1).
\]
On the cotangent phase space set
\[
\widetilde{\mathcal R}(q,p)=(R_5q,R_5p).
\tag{11}
\]
Then \(R_5^TR_5=I\), \(R_5^2=I\), and the block map
\(A=\operatorname{diag}(R_5,R_5)\) is symplectic:
\[
A^T\begin{pmatrix}0&I\\-I&0\end{pmatrix}A
=\begin{pmatrix}0&I\\-I&0\end{pmatrix}.
\]
It is also an involution and \(|\det A|=|\det R_5|^2=1\).

For the stated chart
\[
\Phi(q,p)=\frac{\sqrt\omega q+i\,p/\sqrt\omega}{\sqrt{20}},
\]
the lift satisfies \(\Phi(\widetilde{\mathcal R}(q,p))=R_5\Phi(q,p)\).
Because \(R_5\) is real orthogonal,
\[
(R_5z)^*(R_5z)=z^*z,\qquad
|(R_5z)^T(R_5z)|^2=|z^Tz|^2.
\]
Therefore \(N(R_5z)=N(z)\), and equation (9) holds exactly for this
cotangent lift. Thus the \(N^{-5}d\mu_L\) density is invariant under this
specific extension of the Vesica reflection.

This closes the *existence* and algebraic-invariance subcase of the Liouville
test. It does not yet prove that this is the physically correct action on
the actual \(B,D_5\) variables, nor that the model's gradient/barycentre
operator \(X\) is covariant under it. Those remain separate tests.

The executable regression script at scripts/audit_vesica_liouville_spectral_response.py
checks the two-circle barycentre reflection, the quadratic response values,
the \(\mathbb Z_2\) projectors, symplecticity of the cotangent lift, and
invariance of \(N\) and the pulled-back density on a nontrivial sample.
