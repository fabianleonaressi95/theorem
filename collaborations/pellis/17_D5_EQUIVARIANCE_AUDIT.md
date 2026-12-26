# D5-equivariance audit for the icosahedron–Q6 comparison

**Date:** 26 December 2026  
**Programme:** Baldi–Borgi–Guadagnuolo–Naressi (BBGN) / RIFOR  
**Parent:** `collaborations/pellis/15_VESICA_TRIPHASE_ICOSAHEDRAL_Q6.md`  
**Related audit:** `collaborations/pellis/16_A5_EQUIVARIANCE_OBSTRUCTION.md`  
**Status:** exact representation-theoretic obstruction for the specified coordinate-permutation action; general (GL(6,2)) actions remain open.

## 1. The subgroup and its action

Let (D_5=\langle r,s\mid r^5=s^2=1, srs=r^{-1}\rangle), of order 10. Let it act on six Q6 coordinate labels by the usual symmetries of a regular pentagon on the first five labels, fixing the sixth label. This induces an action on Walsh characters and preserves their weight.

The antipodal Q6 odd sector is the direct sum of weight spaces
\[
H_{Q_6}^-=W_1\oplus W_3\oplus W_5,
\qquad \dim(W_1,W_3,W_5)=(6,20,6).
\]

The conjugacy classes of (D_5) have sizes (1,2,2,5): identity, the two nontrivial rotation classes, and the reflections. The one-dimensional sign representation (arepsilon) is trivial on rotations and equals (-1) on reflections.

## 2. Exact fixed-subset counts

A rotation fixes only the empty or full five-cycle, with the sixth coordinate independently selected. Thus the number of fixed (k)-subsets is 1 for (k=0,1,5,6), and 0 otherwise.

A reflection has cycle type (1^2 2^2) on the six coordinate labels. Its fixed-subset generating polynomial is
\[
(1+x)^2(1+x^2)^2.
\]
Consequently the reflection-fixed subset counts at odd weights (k=1,3,5) are (2,4,2).

The multiplicity of (arepsilon) in the weight-(k) permutation module is therefore
\[
m_\varepsilon(W_k)
=\frac1{10}\left(\binom6k+4R_k-5F_k\right),
\]
where (R_k) and (F_k) are the rotation- and reflection-fixed subset counts. Substitution gives
\[
m_\varepsilon(W_1)=m_\varepsilon(W_3)=m_\varepsilon(W_5)=0.
\]
Hence
\[
\boxed{\operatorname{Hom}_{D_5}(\varepsilon,H_{Q_6}^-)=0.}
\]

For completeness, each of the two real two-dimensional irreducibles of (D_5) occurs with multiplicities (1,3,1) in (W_1,W_3,W_5), respectively. The obstruction is not a shortage of two-dimensional rotation modes; it is the complete absence of the reflection-sign line.

## 3. Restriction of the icosahedral odd module

Each of the two real three-dimensional irreducible representations (mathbf3,mathbf3') of the rotational icosahedral group (A_5), restricted to the dihedral subgroup (D_5) stabilising an unoriented fivefold axis, has the form
\[
\mathbf3\downarrow_{D_5}\cong\varepsilon\oplus\rho_1,
\qquad
\mathbf3'\downarrow_{D_5}\cong\varepsilon\oplus\rho_2,
\]
where (ho_1,ho_2) are the two inequivalent real two-dimensional irreducibles of (D_5). Geometrically, the line along the fivefold axis changes sign under the perpendicular half-turns, while the orthogonal plane carries one of the two pentagonal rotation types.

Therefore the six-dimensional icosahedral odd module restricts as
\[
H_I^-\downarrow_{D_5}
\cong 2\varepsilon\oplus\rho_1\oplus\rho_2.
\]
But the Q6 odd coordinate-permutation module contains no copy of (arepsilon). It follows that
\[
\boxed{\operatorname{Hom}_{D_5}(H_I^-,H_{Q_6}^-)=0.}
\]

**NO-GO (specific action).** There is no nonzero (D_5)-equivariant linear map from the icosahedral antipodally odd six-dimensional module into the antipodally odd Q6 Walsh module when (D_5) acts by pentagon permutations on five coordinates and fixes the sixth.

This rules out the proposed (D_5)-equivariant rescue for this natural coordinate action, even if the intertwiner is allowed to use all three odd Walsh weights (1,3,5), not merely weights 1 and 5.

## 4. Scope and remaining options

This is not a no-go theorem for every representation (D_5\to GL(6,2)). A non-permutation linear action on (V=(\mathbb Z_2)^6) could induce a different module structure on functions on (V). That question remains open and should be treated as a separate finite-group representation problem.

The next options are:

1. enumerate or classify six-dimensional (mathbb F_2[D_5])-modules and compute their induced action on Walsh/Fourier sectors;
2. test a different subgroup embedding or a different Q6 action, with the antipodal translation kept invariant;
3. if no natural equivariant construction is found, retain the spectral matching only as a noncanonical operator comparison, not as an icosahedral symmetry correspondence.

## 5. Epistemic status

| Statement | Status |
|---|---|
| Fixed-subset counts for the 5+1 coordinate action | PROVED |
| No sign representation in the Q6 odd sector | EXACT_CERTIFICATE |
| Restrictions of (mathbf3,mathbf3') to the fivefold (D_5) | PROVED |
| No (D_5)-equivariant map for this coordinate action | PROVED |
| Other homomorphisms (D_5\to GL(6,2)) | OPEN |
| Canonical icosahedron–Q6 intertwiner | OPEN |

No physical derivation of the Pellis expression follows from this obstruction.
