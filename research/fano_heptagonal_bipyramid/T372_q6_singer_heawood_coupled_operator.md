# T372 — GL(3,2)-symmetrized Q6/Fano–Heawood coupled operator

## 1. Exact quotient of the 6-cube

Write a cube vertex as \((x,y)\in\mathbb F_2^3\times\mathbb F_2^3\) and define
\[
\delta(x,y)=x+y.
\]
There are eight fibers, each of size eight. Let \(P\) prolong a function on \(\mathbb F_2^3\) to a fiber-constant function on the 64 cube vertices, and let \(A\) average over each fiber. Then \(AP=I_8\), and direct computation of the cube graph Laplacian gives
\[
A\,L_{\mathrm{cube}}\,P=2L(Q_3).
\]
This is an equitable quotient identity.

Set the zero fiber to Dirichlet value zero. On the seven nonzero Fano points, the resulting 7x7 principal block is
\[
(L_0)_{pp}=6,\qquad
(L_0)_{pq}=-2\ \text{if }p+q\text{ is a coordinate unit vector},
\]
and zero otherwise. The raw block retains the coordinate/Hamming anisotropy.

## 2. Full-group Reynolds average (not Singer-only averaging)

The raw operator \(L_0\) is not Singer invariant. We enumerate the 168 permutations of the seven nonzero vectors that preserve the Fano lines; these are precisely the induced permutations from \(GL(3,2)\). The Reynolds average used in the code is
\[
\overline L_Q=\frac1{168}\sum_{g\in GL(3,2)}\rho(g)L_0\rho(g)^{-1}.
\]
It simplifies exactly to
\[
\boxed{\overline L_Q=\frac{48}{7}I_7-\frac67J_7.}
\]
Because Singer \(C_7\) is a subgroup of \(GL(3,2)\), this average commutes with Singer (indeed with all of \(GL(3,2)\)). It is a symmetrized quotient operator, not the original cube Laplacian.

## 3. Fano incidence and the coupled 14x14 operator

Let \(B\) be the 7x7 point-line incidence matrix of the Fano plane, with \(B_{pL}=1\) iff \(p\in L\). Its exact incidence identity is
\[
BB^{\mathsf T}=2I_7+J_7.
\]
Define the coupled operator on point potentials \(u\in\mathbb R^7\) and line potentials \(v\in\mathbb R^7\):
\[
\boxed{
\mathcal H_{Q6,F}=
\begin{pmatrix}
\overline L_Q&-\frac13B\\[2pt]
-\frac13B^{\mathsf T}&3I_7
\end{pmatrix}.}
\]
This is a new, explicit Q6/Fano–Heawood coupled operator. It is not the ordinary Heawood graph Laplacian and not the ordinary cubical Q6 Laplacian.

## 4. Positive definiteness: exact Schur complement

Since the lower-right block is \(3I\), the Schur complement is
\[
\overline L_Q-\frac1{27}BB^{\mathsf T}
=\frac{1282}{189}I_7-\frac{169}{189}J_7.
\]
Its eigenvalues are
\[
\frac{11}{21}\quad(\text{multiplicity }1),\qquad
\frac{1282}{189}\quad(\text{multiplicity }6).
\]
Both are strictly positive. Therefore
\[
\boxed{\mathcal H_{Q6,F}>0.}
\]
The 14-dimensional coupled system has no zero mode. This is a strict positive-definiteness statement, not a claim about graph homology.

## 5. Exact spectrum

The Singer symmetry splits point and line potentials into the constant direction and its six-dimensional orthogonal complement. On the constant sector, the 2x2 block has eigenvalues
\[
\lambda_{0,\pm}=\frac{27\pm\sqrt{421}}{14}.
\]
On the six-dimensional sector, the two eigenvalues each have multiplicity six:
\[
\lambda_{6,\pm}=\frac{207\pm\sqrt{6953}}{42}.
\]

## 6. Interpretation and limits

This gives an operator-level bridge with three exact ingredients:

1. the 64-state Q6 cube graph is compressed exactly to an eight-fiber quotient;
2. the nonzero seven-point Dirichlet block is averaged under \(GL(3,2)\), hence is Singer invariant;
3. Fano point-line incidence couples the seven quotient potentials to the seven line potentials of Heawood.

The full-group Reynolds average deliberately removes the coordinate anisotropy of the raw quotient in order to obtain \(GL(3,2)\)-symmetry. The raw and averaged operators must therefore be kept distinct in future physical or spectral interpretations.

This construction does **not** give a chain map from the cubical 2-skeleton to Heawood and does not contradict T371's obstruction on induced \(H_1\). It is a separate, finite-dimensional operator model. Any claim of physical meaning, continuum limit, or equivalence with a Q6 Hodge operator remains open pending an independently specified metric, dynamics and validation.
