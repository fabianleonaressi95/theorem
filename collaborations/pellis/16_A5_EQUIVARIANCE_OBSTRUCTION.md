# A5-equivariance audit for the icosahedron–Q6 comparison

**Date:** 26 December 2026  
**Programme:** Baldi–Borgi–Guadagnuolo–Naressi (BBGN) / RIFOR  
**Parent note:** `collaborations/pellis/15_VESICA_TRIPHASE_ICOSAHEDRAL_Q6.md`  
**Status:** exact obstruction for the coordinate-permutation action described below; the general linear-action problem remains open.

## 1. The action being tested

Let (V=(\mathbb Z_2)^6). Embed (A_5) into (S_6) by its natural action on five letters, fixing the sixth coordinate. This gives an action on (V) by coordinate permutations and hence on Walsh characters
\[
\chi_S(v)=(-1)^{\sum_{i\in S}v_i}.
\]

The weight-one character space is the six-dimensional permutation module on the six coordinate labels. As an (A_5)-module it is
\[
\mathbf 1\oplus \mathbf 1\oplus \mathbf 4,
\]
because the first five labels give the natural five-point permutation representation (\mathbf 1\oplus\mathbf 4), and the sixth label is fixed.

The weight-five space is naturally isomorphic to the weight-one space: the complement map (S\mapsto S^c) is (A_5)-equivariant because every coordinate permutation preserves complements. Thus it has the same decomposition
\[
\mathbf 1\oplus\mathbf 1\oplus\mathbf 4.
\]

## 2. Why this cannot contain the icosahedral odd module

For the rotational icosahedral action, the six-dimensional antipodally odd vertex-function module decomposes over the reals as
\[
H_I^-\cong \mathbf 3\oplus\mathbf 3',
\]
the two inequivalent three-dimensional irreducible representations of (A_5).

Neither (\mathbf 3) nor (\mathbf 3') occurs in (\mathbf 1\oplus\mathbf 1\oplus\mathbf 4). One can see this directly from the (A_5) character table. On conjugacy classes of sizes (1,15,20,12,12), the character of (2\mathbf1\oplus\mathbf4) is
\[
(6,2,3,1,1).
\]
The two three-dimensional characters are
\[
(3,-1,0,\varphi,\varphi^{-1}(-1))
\quad\text{and}\quad
(3,-1,0,\varphi^{-1}(-1),\varphi),
\]
where the final entry notation here means the algebraic conjugate (1-\varphi=-\varphi^{-1}). Their inner products with ((6,2,3,1,1)) are zero. Hence there is no nonzero (A_5)-equivariant map from either three-dimensional summand into the weight-one or weight-five coordinate-permutation modules.

Therefore:

**NO-GO (specific action).** The proposed embedding of (H_I^-) into selected weight-one and weight-five spaces is not (A_5)-equivariant when (A_5) acts on Q6 by permuting five coordinates and fixing one.

This is stronger than a failure of a particular numerical fit: it is a representation-theoretic obstruction.

## 3. What the obstruction does not say

It does **not** prove that no (A_5)-action on (V) can work. A different homomorphism
\[
\rho:A_5\longrightarrow GL(6,2)
\]
need not be conjugate to the coordinate-permutation action above. Such actions require a separate classification or explicit construction. Nor does the obstruction rule out equivariance under a smaller subgroup such as (C_5) or (D_5).

The next mathematically clean options are:

1. classify candidate six-dimensional (\mathbb F_2[A_5])-modules and test their induced action on Walsh characters;
2. test a (D_5)-equivariant embedding, retaining the antipodal involution;
3. keep the current spectral matching explicitly conditional and avoid calling it an icosahedral symmetry intertwiner.

## 4. Exact matrix audit

The companion script
`scripts/audits/vesica_icosahedral_q6_exact_audit.py`
uses only the Python standard library. It represents coordinates in (\mathbb Z[\varphi]), with (\varphi^2=\varphi+1), builds the icosahedral graph from exact dot products, constructs the antipodal permutation and Laplacian, and recovers the characteristic polynomials on the two parity spaces using Newton identities.

Expected certificates:
\[
\chi_{L|H_I^+}(x)=x(x-6)^5,
\qquad
\chi_{L|H_I^-}(x)=(x^2-10x+20)^3.
\]
The same script checks the exact tight-frame sum before normalisation:
\[
\sum_i v_i v_i^T=4(\varphi+2)I_3,
\]
which becomes (4I_3) after dividing each vertex by (\sqrt{\varphi+2}), and checks the Q6 parity count (32+32).

## 5. Epistemic status

| Statement | Status |
|---|---|
| (A_5\to S_6) acting on five coordinates and fixing one | PROVED |
| Weight-one and weight-five modules are each (2\mathbf1\oplus\mathbf4) | PROVED |
| (H_I^-\cong\mathbf3\oplus\mathbf3') | PROVED (icosahedral representation) |
| No (A_5)-equivariant embedding into those weight spaces | PROVED (character obstruction) |
| Existence/nonexistence for arbitrary (A_5\to GL(6,2)) | OPEN |
| (D_5)-equivariant alternative | OPEN |

No physical interpretation or derivation of the Pellis expression follows from this representation-theoretic audit.
