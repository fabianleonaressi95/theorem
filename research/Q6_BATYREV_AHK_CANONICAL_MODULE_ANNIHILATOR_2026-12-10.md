# Batyrev–AHK: canonical-module annihilator reduction

**Status: structural reduction proved; existence of the required generator OPEN.**

## 1. The correct module

Let \(S_\Delta\) be the normal Ehrhart semigroup ring of the rank-five standard permutohedron \(\Delta=\Pi_6-b\), and let \(F_0,\ldots,F_5\) be the six logarithmic Jacobian generators. They form a regular sequence in the Cohen–Macaulay semigroup ring. By the Danilov–Stanley description, the canonical module \(\omega_{S_\Delta}\) is spanned by lattice monomials in the relative interior of the cone over \(\Delta\). Therefore
\[
\omega_{R_{f_A}}\cong
\omega_{S_\Delta}/(F_0,\ldots,F_5)\omega_{S_\Delta}.
\]
Its degree-\(k\) component is
\[
D_{\Delta,f_A}^k=
L^*(k\Delta)\big/
(F_0,\ldots,F_5)L^*((k-1)\Delta).
\]

**Important distinction.** This canonical module is not Giesler's smaller \(R_{\mathrm{Int},f_A}\). The latter additionally quotients by the facet contributions in the face resolution. In degree two:
\[
\dim D_{\Delta,f_A}^2=27281-6(560)=23921,
\]
whereas
\[
\dim R_{\mathrm{Int},f_A}^2=23921-632=23289.
\]
Using 23289 in the canonical-module calculation would be incorrect.

The exact initial canonical-module dimensions are
\[
\dim D_{\Delta,f_A}^1=560,\qquad
\dim D_{\Delta,f_A}^2=23921,\qquad
\dim D_{\Delta,f_A}^3=83006.
\]
The full Artinian Jacobian ring has Hilbert vector
\[
(1,2926,45106,83006,23921,560),
\]
and its canonical module has the reversed Hilbert vector
\[
(560,23921,83006,45106,2926,1)
\]
in degrees \(1,\ldots,6\).

## 2. Every canonical-module element gives a Gorenstein quotient

For any nonzero homogeneous \(\eta\in\omega_{R_{f_A}}^1\), set
\[
I_\eta=\operatorname{Ann}_{R_{f_A}}(\eta)
=\{r\in R_{f_A}:r\eta=0\},\qquad
A_\eta=R_{f_A}/I_\eta.
\]
Then \(A_\eta\) is an Artinian Gorenstein quotient.

Indeed, the canonical module of the quotient is
\[
\omega_{A_\eta}
=\operatorname{Ann}_{\omega_{R_{f_A}}}(I_\eta).
\]
There is an inclusion
\[
\eta R_{f_A}\subseteq
\operatorname{Ann}_{\omega_{R_{f_A}}}(I_\eta).
\]
The map \(A_\eta\to\eta R_{f_A}\), \(r+I_\eta\mapsto r\eta\), is an isomorphism of \(A_\eta\)-modules. Both sides of the inclusion have dimension \(\dim_K A_\eta\), because
\[
\operatorname{Ann}_{\omega_{R_{f_A}}}(I_\eta)
\cong\operatorname{Hom}_K(A_\eta,K).
\]
Thus the inclusion is equality, and \(\omega_{A_\eta}\cong A_\eta\), up to the grading shift.

The quotient Hilbert function is the rank profile of multiplication by \(\eta\):
\[
\dim_K(A_\eta)^k
=
\operatorname{rank}_K\!\left(
\mu_{\eta,k}:R_{f_A}^k\longrightarrow
D_{\Delta,f_A}^{k+1}
\right).
\]

## 3. Exact target rank profile

The braid-fan AHK Chow ring has Eulerian Hilbert vector
\[
\operatorname{Hilb}(A_{\mathrm{br}}^*;t)
=1+57t+302t^2+302t^3+57t^4+t^5.
\]
Consequently, a necessary condition for
\[
A_\eta\cong A_{\mathrm{br}}^*
\]
is the exact rank profile
\[
\boxed{
(\operatorname{rank}\mu_{\eta,0},\ldots,
\operatorname{rank}\mu_{\eta,5})
=(1,57,302,302,57,1).
}
\]
This is a finite and much sharper target than an arbitrary 2926-by-57 linear map. It is not sufficient by itself: after finding \(\eta\), the quotient multiplication must still be identified with the AHK linear and Stanley–Reisner presentation.

## 4. First symmetry-reduced search space

The 560 lattice points of \(\operatorname{Int}(\Delta)\) split into exactly seven \(S_6\)-orbits. Their sorted coordinate multisets and orbit sizes are:
\[
\begin{array}{c|r}
(1,1,2,3,4,4)&180\\
(1,2,2,3,3,4)&180\\
(1,1,3,3,3,4)&60\\
(1,2,2,2,4,4)&60\\
(1,2,3,3,3,3)&30\\
(2,2,2,2,3,4)&30\\
(2,2,2,3,3,3)&20
\end{array}
\]
The orbit sizes sum to 560. If the desired quotient is \(S_6\)-equivariant and its canonical generator is invariant, the search for \(\eta\) reduces to linear combinations of these seven orbit sums. This symmetry condition is an additional hypothesis; the unrestricted search remains open.

The exact orbit decomposition and rank target are serialized by:
- \`scripts/q6_batyrev_ahk_canonical_module.py\`
- \`tests/test_q6_batyrev_ahk_canonical_module.py\`

These tests verify the lattice-point orbit counts and canonical-module dimensions only. They deliberately do not claim that a candidate \(\eta\) with the required multiplication ranks has been found.

## 5. Macaulay-dual / volume-polynomial formulation

Choose a linear functional \(\lambda:\omega_{R_{f_A}}^6\to K\) on the one-dimensional top canonical component. For \(\eta\in\omega_{R_{f_A}}^1\), define the degree-five polynomial on \(R_{f_A}^1\)
\[
\mathcal V_\eta(u)=\lambda(\eta\,u^5).
\]
The annihilator quotient \(A_\eta\) is the apolar algebra of this polynomial: its relations are precisely the constant-coefficient differential operators that annihilate \(\mathcal V_\eta\), after passing to the degree-one quotient coordinates.

The AHK Chow ring of the braid fan is likewise the apolar algebra of the permutohedral volume polynomial. Thus the strongest form of the conjecture is to find \(\eta\) and a linear identification
\[
\iota:A_{\mathrm{br}}^1\longrightarrow
(R_{f_A}/I_\eta)^1
\]
such that
\[
\mathcal V_\eta\circ\iota
=c\,\operatorname{Vol}_{\mathrm{perm}}
\]
for a nonzero scalar \(c\), with the standard normalization of the permutohedral volume polynomial. If this identity is proved, the AHK linear and Stanley–Reisner relations follow from the apolar presentation; one no longer needs to guess 62 unrelated images and verify every product separately.

This is a reformulation of the open existence problem, not a proved identification. In particular, the polynomial \(\mathcal V_\eta\), the element \(\eta\), and the linear map \(\iota\) have not yet been computed.

## 6. Next exact computation

1. Construct the six multiplication maps \(\mu_{\eta,k}\) over the universal coefficient field.
2. First test the seven-dimensional invariant orbit-sum family.
3. Certify the ranks exactly, not by floating-point rank.
4. If the rank profile is Eulerian, construct \(A_\eta\) and compute its degree-one generators.
5. Verify the five AHK linear relations and every incomparable-pair Stanley–Reisner relation in the quotient.
6. If no \(\eta\) attains the profile, prove a rank obstruction.

**Epistemic boundary**
- **PROVED:** the canonical module is the interior semigroup reduction \(D_{\Delta,f_A}\), distinct from the face-quotiented \(R_{\mathrm{Int},f_A}\).
- **PROVED:** every nonzero degree-one canonical-module element defines an Artinian Gorenstein annihilator quotient.
- **PROVED:** the AHK comparison requires the boxed Eulerian multiplication-rank profile.
- **OPEN:** existence of \(\eta\) with that profile.
- **OPEN:** identification of the resulting quotient with the AHK Chow ring.


## References

- J. Giesler, *Jacobian rings and the infinitesimal Torelli Theorem*, arXiv:2601.17765v5 (2026), Definition 2.5 and Remark 2.6 for \(D_f^k\) and the duality with the full Batyrev ring; Proposition 3.4 for the additional face contributions defining \(R_{\mathrm{Int},f}\).
- V. I. Danilov, *The geometry of toric varieties*, Russian Mathematical Surveys 33 (1978), 97–154; and R. P. Stanley, *Hilbert functions of graded algebras*, Advances in Mathematics 28 (1978), 57–83, for the canonical-module description of normal affine semigroup rings.
- K. Adiprasito, J. Huh, E. Katz, *Hodge theory for combinatorial geometries*, Annals of Mathematics 188 (2018), 381–452, for the matroid Chow ring and its Poincaré-duality structure.
