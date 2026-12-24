> **CORRECTION — 2026-12-10:** The previous FEEC replay treated the 192 rows of Q_tangent as if they were the 192 Q6 edges. This is false: they are 64 vertex-major Cartesian displacement triples. All FEEC numerical tables and symmetry/spectral conclusions below that were derived from the direct identification Q_tangent J_A/B are **SUPERSEDED / INVALID PENDING REPLAY**. The archive-level J_A/J_B and K0 diagnostics in R^188 remain valid. The corrected edge frame is obtained by integrating the piecewise-linear nodal vector field along each oriented Q6 edge, (B_1 u)_e = 1/2 (u_i+u_j) dot (X_j-X_i); implementation: scripts/audit_rgs_q6_anisotropic_triplets.py. This correction does not yet supply the separate bridge from the 64-point Q6 model to the 538-vertex relative métro.

# RGS–Q6 anisotropic triplets in the FEEC metric: formal framework

## Status and scope

This note formalizes the finite-dimensional objects used by
`scripts/audit_rgs_q6_anisotropic_triplets.py`. It does not assert that the
archived RGS subspaces are invariant eigenspaces of the Q6 Hodge operator, that
the two triplets are symmetry irreducibles, or that a continuum limit exists.
Numerical conclusions remain conditional on the supplied archive files and
their internally checked dimensions, ordering, and hashes.

The two three-dimensional sectors are retained as distinct objects throughout:
`J_A` and `J_B`. Their anisotropy is not replaced by a scalar or averaged
away.

## 1. Transport and FEEC metric

Let
\[
J_A,J_B\in\mathbb R^{188\times3},\qquad
J=[J_A\;J_B]\in\mathbb R^{188\times6},
\]
and let \(Q\in\mathbb R^{192\times188}\) be the archived tangent embedding
into 64 vertex-major Cartesian displacement triples. Let \(X\in\mathbb
R^{64\times3}\) be the reconstructed point cloud and let the oriented Q6
edges be \(e=(i,j)\). Define the edge-integral map
\[
(\mathcal B_1u)_e=\tfrac12(u_i+u_j)\cdot(x_j-x_i),
\qquad
Y_A=\mathcal B_1QJ_A,\quad Y_B=\mathcal B_1QJ_B.
\]
Only these \(192\)-component objects are degree-one edge cochains.
At refinement level \(n\), let \(I_1^{(n)}\) denote the edge-cochain
prolongation used by the FEEC implementation and set
\[
Y_A^{(n)}=I_1^{(n)}Y_A,\quad
Y_B^{(n)}=I_1^{(n)}Y_B,\quad
Y^{(n)}=[Y_A^{(n)}\;Y_B^{(n)}].
\]
For the assembled positive-definite edge mass matrix \(M_1^{(n)}\), the
actual Gram matrix is
\[
G^{(n)}=(Y^{(n)})^T M_1^{(n)}Y^{(n)}
=\begin{pmatrix}G_{AA}&G_{AB}\\G_{BA}&G_{BB}\end{pmatrix}.
\]
All orthogonality, projection, and normalization statements are with respect
to \(\langle u,v\rangle_{M_1}=u^TM_1v\), not the Euclidean inner product.
The off-diagonal block \(G_{AB}\) is measured, not assumed zero.

If \(G^{(n)}\) is positive definite, the metric-orthogonal projector onto
\(\mathcal V=\operatorname{im}Y^{(n)}\) is
\[
P_{\mathcal V}^{(M_1)}
=Y^{(n)}(G^{(n)})^{-1}(Y^{(n)})^TM_1^{(n)}.
\]
For either three-dimensional sector separately,
\[
P_A^{(M_1)}=Y_A^{(n)}G_{AA}^{-1}(Y_A^{(n)})^TM_1^{(n)},\quad
P_B^{(M_1)}=Y_B^{(n)}G_{BB}^{-1}(Y_B^{(n)})^TM_1^{(n)}.
\]
These are distinct sector projectors. Unless \(G_{AB}=0\), they are not
mutually orthogonal and their sum is not the projector onto \(\mathcal V\).

## 2. Metric whitening and anisotropy

For a sector \(s\in\{A,B\}\), let \(G_{ss}=L_sL_s^T\) be a Cholesky
factorization, or use the symmetric positive inverse square root
\(W_s=G_{ss}^{-1/2}\). For a symmetric quadratic form \(H_s\) on its
three-dimensional coefficient space, define
\[
\widehat H_s=W_s^T H_s W_s.
\]
Its three generalized eigenvalues are equivalently the eigenvalues of
\[
H_s c=\lambda G_{ss}c.
\]
Define the traceless anisotropy tensor
\[
D_s=\widehat H_s-\tfrac13\operatorname{tr}(\widehat H_s)I_3.
\]
The rotationally invariant scalar diagnostics are
\[
I_{2,s}=\operatorname{tr}(D_s^2),\qquad
I_{3,s}=\det D_s,
\]
alongside the three eigenvalues and principal eigendirections. A nonzero
\(I_{2,s}\) certifies that the form is not scalar in this metric. The sign
and magnitude of \(I_{3,s}\) distinguish patterns of eigenvalue splitting;
neither invariant alone identifies a physical mechanism.

For the FEEC Hodge quadratic form, keep exact and coexact contributions
separate:
\[
H_s^{\rm ex}=(Y_s)^TM_1d_0M_0^{-1}d_0^TM_1Y_s,\qquad
H_s^{\rm co}=(d_1Y_s)^TM_2(d_1Y_s),
\]
with the level index suppressed. Then
\(H_s=H_s^{\rm ex}+H_s^{\rm co}\). Report the three forms independently
before interpreting their sum.

## 3. Coupling between the two triplets

The cross-Gram block \(G_{AB}=Y_A^TM_1Y_B\) measures metric overlap. The
cross-energy block
\[
H_{AB}=Y_A^T A_1Y_B
\]
measures Hodge coupling, where
\[
A_1=M_1d_0M_0^{-1}d_0^TM_1+d_1^TM_2d_1.
\]
Whiten each sector with its own \(W_A,W_B\) and report
\[
C_G=W_A^TG_{AB}W_B,\qquad C_H=W_A^TH_{AB}W_B.
\]
Their Frobenius norms and scale-relative versions distinguish metric overlap
from operator coupling. Neither should be silently set to zero. A vanishing
cross block is a testable decoupling result, not a definition of the two
sectors.

## 4. Group action and representation test

Let \(T\) be a discrete symmetry action on edge cochains. First verify the
full-space metric and operator identities
\[
T^TM_1T=M_1,\qquad T^TA_1T=A_1,
\]
or equivalently the corresponding commutators when \(T\) is invertible and
the action convention is fixed. These full-complex identities do not by
themselves establish invariance of either archived triplet.

For the combined six-dimensional space, define the induced coefficient map
\[
R=G^{-1}Y^TM_1TY.
\]
The metric leakage is measured from the residual
\[
E=TY-YR,\qquad
\ell_{\mathcal V}=
\frac{\|E\|_{M_1,F}}{\|TY\|_{M_1,F}},
\quad
\|Z\|_{M_1,F}^2=\operatorname{tr}(Z^TM_1Z).
\]
Repeat with \(Y_A\) and \(Y_B\) to test separate invariance. If the combined
space is invariant, the block structure of \(R\) decides whether the group
preserves the sectors individually (off-diagonal blocks vanish) or exchanges/
mixes them. Only after invariance and metric compatibility are verified may
\(R\) be treated as a representation matrix. Irreducibility and inequivalence
require additional invariant-subspace/commutant analysis; they do not follow
from anisotropy.

## 5. Relation to the generalized FEEC spectrum

Solve
\[
A_1x=\lambda M_1x
\]
with eigenvectors normalized in the \(M_1\) metric. For a computed spectral
cluster with basis \(X\), use its measured Gram
\(G_X=X^TM_1X\) and projector
\[
P_X^{(M_1)}=XG_X^{-1}X^TM_1.
\]
Compare the triplet spaces with spectral clusters through metric principal
angles, equivalently singular values of the appropriately whitened cross-Gram
matrices. Report cluster completeness and eigenvalue gaps. A six-dimensional
span assembled from two archived triplets need not coincide with the first
six eigenvectors; this is a numerical question, not an assumption.

The symmetry of a complete isolated spectral cluster follows from an
equivariant generalized eigenproblem. A truncated selection that cuts through
a degenerate cluster need not be invariant. Therefore the audit must compare
the complete cluster projector, not just individual eigenvectors or an
arbitrary six-vector truncation.

## 6. Required audit table

For every refinement level and every tested generator, record:

1. ranks and smallest eigenvalues of \(G_{AA},G_{BB},G\);
2. \(\|G_{AB}\|_F\), \(\|C_G\|_F\), and the corresponding relative overlap;
3. exact, coexact, and total \(3\times3\) forms for A and B, their generalized
   eigenvalues, \(I_2\), and \(I_3\);
4. \(\|C_H\|_F\) and relative Hodge coupling;
5. separate and combined metric leakage under each generator;
6. induced six-dimensional action blocks, orthogonality defects, and group
   composition defects;
7. metric principal angles between A, B, A+B and complete generalized
   eigenspace clusters, with eigenvalue gaps and residuals.

## Epistemic status

- **NUMERICALLY_VERIFIED** only for finite-level identities and diagnostics
  actually executed with archived inputs and stated tolerances.
- **CONDITIONAL** for results depending on the supplied RGS/A13 archives and
  their provenance.
- **OPEN** for identifying the two triplets as invariant irreducible
  representations, matching them to complete FEEC spectral clusters, and
  proving refinement/continuum convergence.

No isotropy, Schur-scalar conclusion, physical interpretation, or continuum
claim is implied by this framework.


## 7. Cross-refinement anisotropy and principal-axis transport

The archive replay emits a separate transport summary for the requested refinement levels. For each sector and level it records total-Hodge generalized eigenvalues, tr(D_s^2), det(D_s), relative anisotropy, and the minimum relative eigenvalue gap.

Eigenvectors of the whitened form live in a level-dependent orthonormal frame. They are mapped back to the fixed archived coefficient coordinates using c = W_s u, where u is a whitened eigenvector and W_s = G_ss^(-1/2). Adjacent levels are compared by maximizing the absolute axis-overlap assignment (Hungarian matching); eigenvector signs are immaterial. The report records matched overlaps and angles, as well as relative changes in tr(D_s^2) and relative anisotropy.

If the minimum relative eigenvalue gap is below tolerance, individual principal axes are flagged as unidentifiable: a nearly degenerate eigenspace can rotate internally without changing the tensor. In that case scalar invariants and eigenvalue clusters remain meaningful, but an individual-axis interpretation is withheld.

A/B metric overlap and Hodge energy-coupling norms are reported at each level alongside sector diagnostics. This separates persistence of anisotropy within each triplet, transport of principal directions in the archived coefficient basis, and coupling between the two triplets.

This is a finite-level diagnostic, not a continuum theorem. It does not establish convergence, a physical preferred frame, or an invariant representation. Reproduce the full numerical output with: `python -m scripts.audit_rgs_q6_anisotropic_triplets --rgs-bundle 188D_FINAL_BUNDLE.zip --a13-bundle A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip --n 1 2 3 4 --output reports/RGS_Q6_ANISOTROPY_AXIS_TRANSPORT_2026-12-04.json`.


## 8. Independent archive replay at n = 1, 2, 3, 4

An independent replay using the two hash-identified Library archives has now evaluated the exact/coexact forms and A/B cross blocks at all four levels. The machine-readable result is `reports/RGS_Q6_ANISOTROPY_AXIS_TRANSPORT_2026-12-04.json`. Its n=1 values reproduce the previously committed actual-archive audit to numerical precision, and the archived A13 edge ordering matches the Q6 FEEC coarse edge order.

The relative anisotropy of A is 0.0726, 0.0717, 0.0783, 0.0842; for B it is 0.0436, 0.0512, 0.0767, 0.0934. Thus both remain anisotropic, but the scalar strength is not constant across refinement. The coexact eigenvalues are constant to numerical precision across n=1..4, whereas the exact eigenvalues increase with refinement.

In the fixed archived coefficient basis, A's axes move by about 3-8 degrees over n=1->2 and n=2->3, but two axes move by about 25-27 degrees over n=3->4. B moves more over n=1->3 (about 7-23 degrees, with an optimal first/second-axis matching swap at n=2->3) and then by about 3-5 degrees over n=3->4. The B minimum relative eigenvalue gaps at n=2 and n=3 are below 1%; A at n=4 is also below 1%, so those individual directions are sensitive to small perturbations.

The whitened metric cross norm remains 0.033866, while relative Hodge coupling rises from 0.04017 to 0.08514 over n=1..4. This distinguishes a stable metric overlap from a growing operator coupling. The principal-axis angles are basis-dependent diagnostics after mapping W_n V_n back to the fixed archived coefficient coordinates; they are not invariant physical angles.

The four-level replay is still only finite-level evidence. In particular, the A-axis change at n=3->4 and the changing anisotropy/coupling scalars prevent a continuum-limit claim.
