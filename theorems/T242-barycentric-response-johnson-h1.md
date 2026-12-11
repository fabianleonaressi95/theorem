# T242 — Covariance-mediated barycentric response and the Johnson-surface H¹ map

**Status:** OPEN — exact-rational audit output is available; strengthened CI confirmation is pending.  
**Depends on:** [T171](T171-covariance-mediated-barycentric-response-law.md) (covariance-mediated barycentric response), [T218](T218-q6-gradient-barycenter-dual-susceptibility.md) (Q6 susceptibility application), [T201](T201-q6-kernel-mixed-identification.md) (49-dimensional Q6 mixed sector), [T228](T228-nonorientable-johnson-surface.md) (Johnson surface), [T241](T241-johnson-mixed-h1-representation.md) (vertex-gradient obstruction).  
**Audit:** `audits/q6_t242_barycentric_response_johnson_h1.py`.  
**Tests:** `tests/test_q6_t242_barycentric_response_johnson_h1.py`.

## 1. The gradient–barycenter law

For landmarks (x_i\in\mathbb R^6), positive weights (a_i), and a linear potential with gradient (g), define
\[
p_i(\lambda)=\frac{a_i e^{\lambda g\cdot x_i}}{\sum_j a_j e^{\lambda g\cdot x_j}},
\qquad c(\lambda)=\sum_i p_i(\lambda)x_i.
\]
Then
\[
\left.\frac{dc}{d\lambda}\right|_{\lambda=0}
=\Sigma g,\qquad
\Sigma=\sum_i p_i(0)(x_i-c(0))(x_i-c(0))^T.
\]
The construction below applies this exact susceptibility identity pointwise.

## 2. Local data on the T228 Johnson surface

The T228 surface has 20 vertices, 90 edges and 60 triangular faces. Its 1-skeleton is (J(6,3)), so every vertex has exactly nine surface-neighbors. At each vertex (v), those nine neighboring Q6 vertices are the landmarks, with equal weights (1/9):
\[
c_v=\frac1{9}\sum_{w\sim v}x_w,\qquad
\Sigma_v=\frac1{9}\sum_{w\sim v}(x_w-c_v)(x_w-c_v)^T.
\]
Here (x_v\in\{0,1\}^6) is the standard Q6 embedding.

For each of the 49 T201 mixed basis functions (f), use its multilinear extension to the six-cube and its exact ambient gradient
\[
(g_f(v))_k=f(v_1,\ldots,1,\ldots,v_6)
-f(v_1,\ldots,0,\ldots,v_6).
\]
The local response is (u_f(v)=\Sigma_v g_f(v)).

## 3. Edge cochains and curvature

For the canonical lexicographic orientation of an edge ([v,w]), define the symmetric trapezoidal line integral
\[
\alpha_f([v,w])=\frac12\big(u_f(v)+u_f(w)\big)\cdot(x_w-x_v).
\]
This defines (A:\mathbb Q^{49}\to C^1(\Sigma_J;\mathbb Q)). Its curvature is the exact simplicial coboundary (D_1A). Only parameters in \(\ker(D_1A)\) define closed cochains and descend to cohomology. The induced image rank is computed modulo exact cochains:
\[
\operatorname{rank}\big(\operatorname{im}D_0+A(\ker D_1A)\big)
-\operatorname{rank}(D_0).
\]

## 4. Exact-rational audit output (CI confirmation pending)

The exact-rational audit has reported the following ranks. The previous CI attempt executed the audit but failed one strengthened assertion because the test expected twenty explicit covariance ranks while the output had been compressed to a single distinct value. The audit now returns all twenty ranks; the corrected assertion is awaiting a fresh CI run.

| Quantity | Exact result |
|---|---:|
| Rank of each local covariance \(\Sigma_v\) | 4 |
| Rank of the edge-response matrix (A) | 14 |
| Rank of the face-curvature matrix (D_1A) | 0 |
| Dimension of \(\ker(D_1A)\) | 49 |
| Rank of the closed edge-cochain image | 14 |
| Rank of the induced image in (H^1(\Sigma_J;\mathbb Q)), modulo \(\operatorname{im}D_0\) | **0** |
| Dimension of (H^1(\Sigma_J;\mathbb Q)) | 11 |

Thus the computed construction has 49 closed parameter directions, and their span in (C^1) has dimension 14. The current CI run must reproduce these values before this card can be promoted from OPEN. The computed induced map to (H^1) has rank zero, so the resulting closed cochains are exact in this finite model. The response is nonzero at the cochain level, but it does not detect a nontrivial Johnson-surface cohomology class.

## 5. Scope

This is an exact finite combinatorial-geometric certificate for the specified six-cube embedding, equal-weight link landmarks, multilinear gradients, covariance response, and trapezoidal edge integral. It does not rule out other landmark choices or other geometric constructions, and it does not assert a continuum physical field or a PSU/Anti-Twin realization.
