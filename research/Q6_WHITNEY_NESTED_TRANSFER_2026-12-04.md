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

## 2. Exact rational certificate for the nested kernel statement

The row-space criterion is not left at floating-point SVD/QR. For the unit-square cubical Whitney masses, every entry of \(6M_1\) is integral, and the degree-one nested inclusion at level \(n\) has entries in \((1/n^2)\mathbb Z\). Thus define integer matrices
\[
B_{\mathbb Z}=d_{0,c}^{T}(6M_{1,c}),\qquad
A_{\mathbb Z}=d_{0,f}^{T}(6M_{1,f})(n^2I_1).
\]
Their row spaces over \(\mathbb Q\) are the same as those of \(B\) and \(A\). The exact criterion is
\[
\operatorname{row}_{\mathbb Q}(A)\subseteq\operatorname{row}_{\mathbb Q}(B)
\iff
\operatorname{rank}_{\mathbb Q}
\begin{pmatrix}B_{\mathbb Z}\\A_{\mathbb Z}\end{pmatrix}
=
\operatorname{rank}_{\mathbb Q}(B_{\mathbb Z}).
\]
SymPy DomainMatrix evaluates these ranks exactly over \(\mathbb Q\), not with a numerical tolerance.

The CI certificate gives:

| Refinement | \(\operatorname{rank}_{\mathbb Q}(B)\) | \(\operatorname{rank}_{\mathbb Q}([B;A])\) | Result |
|---|---:|---:|---|
| \(1\to2\) | 63 | 63 | exact inclusion |
| \(1\to3\) | 63 | 192 | exact obstruction, rank excess 129 |

Therefore, for the specified finite cubical Whitney complexes, the \(1\to2\) kernel inclusion is **PROVED by an exact rational rank certificate**, and the corresponding \(1\to3\) inclusion is **exactly false**. This does not establish a general theorem for all refinements.

## 3. Structural probe: face interior versus original-edge strata

The weighted flux matrix
\[
A=d_{0,f}^{T}M_{1,f}I_1
\]
has zero face-interior rows to roundoff at both levels: 240 of 240 at \(n=2\), and 960 of 960 at \(n=3\). This is consistent with the in-cell divergence-free structure of lowest-order tensor-product Nedelec 1-forms, whose components on an original square have the form \(a(y)\,dx+b(x)\,dy\).

The discriminating rows lie in the interiors of the original Q6 edges:

- \(n=2\): 192 edge-midpoint rows;
- \(n=3\): 384 off-midpoint rows.

For each such row, the audit solves the best representation using coarse divergence rows on an expanding graph neighbourhood of the five incident original faces. The maximum relative residuals are:

| Coarse Q6 graph radius | Max support size | \(1\to2\) residual | \(1\to3\) residual |
|---:|---:|---:|---:|
| 0 (five-face star) | 12 | 0.0407697 | 0.1691660 |
| 1 | 32 | 0.0095543 | 0.1647355 |
| 2 | 52 | 0.0018498 | 0.1639565 |
| 3 | 62 | \(3.77\times10^{-15}\) | 0.1639440 |

This is the key structural finding:

- the \(n=2\) identity is not cell-local and is not explained by the five-face edge star alone;
- it becomes exact only after the support expands to radius 3, covering 62 of the 64 coarse vertices;
- the \(n=3\) edge rows retain a residual of about 0.164 even at the same radius.

So the exceptional \(1\to2\) property is a **near-global algebraic cancellation associated with the midpoint refinement**, not a simple cell-by-cell flux conservation law. The exact rank certificate proves that the cancellation exists at \(n=2\); the radius study localizes where it fails to be local. A symbolic derivation of the midpoint/global cancellation remains open.

At graph radius 3 the edge-star test is now also exact. For the representative coarse edge \((0,0,0,0,0,0)\)--\((1,0,0,0,0,0)\), use the fine point \((1,0,0,0,0,0)\), i.e. the midpoint for \(n=2\) and the one-third point for \(n=3\). The radius-3 support has 62 coarse vertices. Exact rational ranks are:

| Refinement | Local-star rank | Rank after adding target flux row | Result |
|---|---:|---:|---|
| \(1\to2\) | 62 | 62 | exact local edge-row inclusion |
| \(1\to3\) | 62 | 63 | exact obstruction |

The Q6 hyperoctahedral automorphism group is transitive on the 192 original edges and preserves the cubical Whitney masses and prolongation. For \(n=3\), reflection along the edge exchanges the one-third and two-thirds points. Therefore the representative-edge certificate extends to every original edge-interior point at these two refinement levels. Combined with the vanishing face-interior rows and the exact global rank certificate, this gives a finite-dimensional proof of the midpoint-versus-trisection distinction. The support is still near-global (62/64 vertices), not a local law on one page or one edge star.

## 4. Correct \(2\to3\) comparison: common-refinement L2 transfer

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

## 5. Implementation and reproducibility

Run:
~~~bash
python -m scripts.audit_q6_whitney_nested_transfer
python -m pytest -q tests/test_q6_whitney_nested_transfer.py
~~~

The script writes:
results/json/q6_whitney_nested_transfer_2026-12-04.json.

## Epistemic status

- **PROVED (exact finite-dimensional rational certificate):** the \(1\to2\) co-closed kernel inclusion for the specified Whitney masses; exact failure at \(1\to3\), with rank excess 129; and the radius-3 representative edge-star inclusion at \(n=2\) versus its exact failure at \(n=3\), extended by Q6 hyperoctahedral symmetry.
- **PROVED (linear algebra):** the kernel-inclusion/row-space equivalence and the common-refinement transfer criterion.
- **NUMERICALLY VERIFIED:** nested \(2\to6\) and \(3\to6\) commuting and mass-isometry identities; edge-star residuals by graph radius; the \(2\to3\) common-refinement L2-transfer defect (relative residual about 0.12310).
- **OPEN:** whether the radius-3/62-vertex mechanism persists at larger dimensions or refinements; a closed-form expression for the rational edge-star coefficients; the physical acceptability of the fine-scale codifferential defect; continuum Maxwell convergence.
- **PROVED (linear algebra):** the kernel-inclusion/row-space equivalence above, and the common-refinement transfer criterion.
- **NUMERICALLY VERIFIED if CI passes:** nested inclusions \(2\to6\), \(3\to6\); their commuting and mass-isometry identities; the measured row-space and local-star residuals.
- **CANDIDATE MECHANISM:** midpoint/reflection symmetry as the source of the exceptional \(1\to2\) local flux relation. It is not promoted to a theorem unless the local-star certificate supports it and an exact local derivation is supplied. Note (see `Q6_WHITNEY_REFINEMENT_DEFECT_AUDIT_2026-12-04.md`): the nested pair \(2\to4\) has the same ratio \(r=2\), the same symmetric \(1/4\)-weights, valid commutation and isometries — and the factorization fails there (intertwining residual ~0.47). Midpoint symmetry is therefore at most necessary, not sufficient; whatever makes \(1\to2\) special lies elsewhere in the combinatorics of the unrefined complex.
- **OPEN:** an exact symbolic local proof of the \(1\to2\) exceptional identity; the physical acceptability of the fine-scale codifferential defect; continuum Maxwell convergence.
