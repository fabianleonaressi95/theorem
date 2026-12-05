# Q6 Whitney flux structure and the non-nested 2-to-3 transfer

Date: 2026-12-04

## Questions

This audit addresses two separate questions:

1. Why does the codifferential defect annihilate the coarse co-closed subspace for the smallest nested refinement \(1\to2\), while it fails for \(1\to3\)?
2. What is the correct analogue of a \(2\to3\) test when uniform grids with two and three subdivisions are not nested?

No continuum Maxwell, Mosco, norm-resolvent, or refinement-convergence theorem is claimed.

## 1. Flux-row-space criterion

Let \(I_1:C_c^1\to C_f^1\) be a nested Whitney inclusion and let
\[
\delta_c=M_{0,c}^{-1}d_{0,c}^{T}M_{1,c},\qquad
\delta_f=M_{0,f}^{-1}d_{0,f}^{T}M_{1,f}.
\]
Define the weighted flux-divergence matrices
\[
B=d_{0,c}^{T}M_{1,c},\qquad
A=d_{0,f}^{T}M_{1,f}I_1.
\]
Since the mass matrices are invertible,
\[
\ker\delta_c=\ker B,\qquad
\ker(\delta_f I_1)=\ker A.
\]
Therefore
\[
\boxed{\ker\delta_c\subseteq\ker(\delta_f I_1)
\iff \operatorname{row}(A)\subseteq\operatorname{row}(B).}
\]
This is an exact finite-dimensional equivalence. The numerical audit measures the distance of each row of A from the row space of B, using a rank-revealing QR factorization. It does not infer the kernel relation from a few random fields.

## 2. Structural probe: face interior versus original-edge strata

The first CI replay shows that the face-interior rows of
\[
A=d_{0,f}^{T}M_{1,f}I_1
\]
are zero to roundoff at both \(n=2\) and \(n=3\). There are 240 such rows at \(n=2\) and 960 at \(n=3\). This is consistent with the local tensor-product lowest-order Nedelec space: inside each original square its 1-form components have the form \(a(y)\,dx+b(x)\,dy\), whose classical divergence is zero in the cell interior.

Consequently, face-interior points do not explain the difference between the two refinements. The discriminating stratum is the interior of the original Q6 edges:

- \(n=2\): one midpoint per original edge (192 edge-interior vertices);
- \(n=3\): two off-midpoint points per original edge (384 edge-interior vertices).

The audit now computes, for each such fine vertex, the best representation of its weighted flux row using only coarse divergence rows at the vertices of the incident original-face star. The resulting edge-star residual is reported separately for \(n=2\) and \(n=3\). This is the appropriate locality test for the five-page book geometry: each original edge is shared by five original squares, so a single-face patch is too small.

The global row-space results remain: \(1\to2\) has residual at roundoff, while \(1\to3\) has a nonzero residual. The edge-star comparison is the next structural discriminator. Even if it supports a local explanation, an exact rational/local derivation is still needed before promoting it to a formal lemma.

## 3. Correct \(2\to3\) comparison: common-refinement L2 transfer

Uniform \(n=2\) and \(n=3\) subdivisions of the same unit square are not nested: their interior coordinate sets \(\{1/2\}\) and \(\{1/3,2/3\}\) are disjoint. Thus there is no canonical nested Whitney inclusion \(V_2\hookrightarrow V_3\).

Their common uniform refinement is \(n=6\). Let
\[
I_{2,6}^k:V_2^k\hookrightarrow V_6^k,\qquad
I_{3,6}^k:V_3^k\hookrightarrow V_6^k
\]
be the genuine nested Whitney inclusions. Define the mass-orthogonal L2 transfer
\[
T_k=M_{k,3}^{-1}(I_{3,6}^k)^T M_{k,6} I_{2,6}^k,
\qquad k=0,1.
\]
This is a projection transfer, not an injection and not a claim that \(V_2\subset V_3\).

For \(c\in\ker\delta_2\), the term \(T_0\delta_2c\) vanishes. Hence the transferred field is co-closed at level 3 exactly when
\[
\delta_3T_1c=0.
\]
Multiplying by the invertible \(M_{0,3}\), this condition becomes
\[
A_{2,3}c=0,\qquad
A_{2,3}=d_{0,3}^{T}(I_{3,6}^1)^T M_{1,6}I_{2,6}^1.
\]
Since \(\ker\delta_2=\ker B_2\), where \(B_2=d_{0,2}^{T}M_{1,2}\), the exact criterion is
\[
\boxed{\ker\delta_2\subseteq\ker(\delta_3T_1)
\iff \operatorname{row}(A_{2,3})\subseteq\operatorname{row}(B_2).}
\]
The implementation tests this row-space inclusion directly, without forming dense inverse mass matrices. It also checks that both embeddings into \(n=6\) commute with the coboundary.

## 4. Implementation and reproducibility

Run:
~~~bash
python -m scripts.audit_q6_whitney_nested_transfer
python -m pytest -q tests/test_q6_whitney_nested_transfer.py
~~~

The script writes:
results/json/q6_whitney_nested_transfer_2026-12-04.json.

## Epistemic status

- **PROVED (linear algebra):** the kernel-inclusion/row-space equivalence above, and the common-refinement transfer criterion.
- **NUMERICALLY VERIFIED if CI passes:** nested inclusions \(2\to6\), \(3\to6\); their commuting and mass-isometry identities; the measured row-space and local-star residuals.
- **CANDIDATE MECHANISM:** midpoint/reflection symmetry as the source of the exceptional \(1\to2\) local flux relation. It is not promoted to a theorem unless the local-star certificate supports it and an exact local derivation is supplied. Note (see `Q6_WHITNEY_REFINEMENT_DEFECT_AUDIT_2026-12-04.md`): the nested pair \(2\to4\) has the same ratio \(r=2\), the same symmetric \(1/4\)-weights, valid commutation and isometries — and the factorization fails there (intertwining residual ~0.47). Midpoint symmetry is therefore at most necessary, not sufficient; whatever makes \(1\to2\) special lies elsewhere in the combinatorics of the unrefined complex.
- **OPEN:** an exact symbolic local proof of the \(1\to2\) exceptional identity; the physical acceptability of the fine-scale codifferential defect; continuum Maxwell convergence.
