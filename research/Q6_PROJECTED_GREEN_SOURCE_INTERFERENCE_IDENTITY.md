# Exact projected-Green identity for FEEC source interference

## Theorem

Let (M\in\mathbb R^{N\times N}) be symmetric positive definite and let (A\in\mathbb R^{N\times r}) have full column rank. Define the (M)-orthogonal projector onto \(\operatorname{im}A\) by

\[
P_A=A(A^TMA)^{-1}A^TM,
\]

and the projected inverse (coarse-deflated Green operator)

\[
H_A=M^{-1}-A(A^TMA)^{-1}A^T.
\]

Then:

1. (H_A=H_A^T\succeq0\).
2. For every source matrix (B\), the projected codifferential is
   \[
   (I-P_A)M^{-1}B=H_AB.
   \]
3. Its exact (M)-Gram matrix is
   \[
   \big((I-P_A)M^{-1}B\big)^TM
   \big((I-P_A)M^{-1}B\big)=B^TH_AB.
   \]
4. For a split source (B=B_c+B_f), the exact energy identity is
   \[
   \|H_A(B_c+B_f)\|_M^2
   =\operatorname{tr}(B_c^TH_AB_c)
   +\operatorname{tr}(B_f^TH_AB_f)
   +2\operatorname{tr}(B_c^TH_AB_f).
   \]

The last term is signed. It is negative precisely when the two projected source families have negative aggregate pairing in the (H_A)-inner product. It is not a new force or an independent physical interaction: it is the cross term of an exact orthogonal-deflation identity.

## Proof

Since (M\) is SPD, (A^TMA\) is SPD and invertible. Direct multiplication gives

\[
H_A=(I-P_A)M^{-1}=M^{-1}(I-P_A)^T.
\]

Therefore (H_A\) is symmetric. For any (z\),

\[
z^TH_Az
=\|(I-P_A)M^{-1}z\|_M^2\geq0,
\]

which proves positive semidefiniteness. The same expression gives the projected codifferential formula:
\[
(I-P_A)M^{-1}B
=M^{-1}B-A(A^TMA)^{-1}A^TB
=H_AB.
\]
Consequently,
\[
(H_AB)^TM(H_AB)=B^TH_AMH_AB=B^TH_AB,
\]
using (H_AMH_A=H_A\), which follows from idempotence of (I-P_A\). Finally expand the quadratic form for (B_c+B_f\); symmetry of (H_A\) makes the two cross traces equal. This proves all four claims.

## Kernel and equality case

\[
\ker H_A=\operatorname{im}(MA).
\]
Indeed (z^TH_Az=0\) iff \((I-P_A)M^{-1}z=0\), iff \(M^{-1}z\in\operatorname{im}A\). Thus a source has zero projected residual exactly when it is a coarse-image source in the dual (M\)-weighted sense.

## Meaning for the Q6 residual audit

Take (M=M_{0,f}\), (A=I_0\), and (B=d_{0,f}^TM_{1,f}I_1Y\). Then (H_A\) is the exact coarse-deflated Green operator for the fine codifferential. Splitting (B\) into coarse-one-skeleton and parent-face-interior source contributions yields the observed signed interference without any approximation in the algebraic identity.

This theorem explains the structure of the cancellation but does **not** prove that the measured source blocks have a universal geometric formula, that the sign is fixed for all data/refinements, or that a continuum limit exists. Those remain separate questions. The archived n=2,3,4 values are finite-level numerical observations, not part of this theorem.
