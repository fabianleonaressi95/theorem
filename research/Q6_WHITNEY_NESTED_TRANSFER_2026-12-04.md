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

## 2. Structural probe: local parent-face flux balance

For \(1\to2\) and \(1\to3\), the audit additionally restricts each fine-vertex flux row to the coarse divergence rows at the four vertices of its parent original square. Only fine vertices strictly interior to an original square are included; these are the clean comparison points:

- \(n=2\): one face-centre point per original square;
- \(n=3\): four off-centre points per original square.

The resulting local-star residual distinguishes two possibilities:

- if it is at roundoff for \(n=2\), the exceptional intertwining has a genuinely local parent-face representation;
- if it is not, the \(n=2\) identity is only a global row-space relation, and “cell-by-cell flux conservation” is not its explanation.

The \(n=3\) result tests whether the same local representation survives away from the midpoint. The candidate mechanism is the reflection symmetry of the \(2\times2\) subdivision: the face centre is fixed by both coordinate reflections, whereas the \(3\times3\) subdivision has off-centre interior nodes. This is a structural hypothesis to be judged by the computed local-star residual, not assumed as a theorem.

The earlier \(1\to3\) falsification remains decisive against a general Whitney co-closed-preservation law. The local-star test only identifies the mechanism of the exceptional \(1\to2\) instance.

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
- **CANDIDATE MECHANISM:** midpoint/reflection symmetry as the source of the exceptional \(1\to2\) local flux relation. It is not promoted to a theorem unless the local-star certificate supports it and an exact local derivation is supplied.
- **OPEN:** an exact symbolic local proof of the \(1\to2\) exceptional identity; the physical acceptability of the fine-scale codifferential defect; continuum Maxwell convergence.
