# T242 — Covariance-mediated barycentric response and the Johnson-surface H¹ map

**Status:** OPEN pending reproducible CI execution and interpretation of the exact rank output.  
**Depends on:** T171/T218 (gradient–barycenter susceptibility), T201 (49-dimensional Q6 mixed sector), T228 (Johnson surface), T241 (vertex-gradient obstruction).  
**Audit:** `audits/q6_t242_barycentric_response_johnson_h1.py`.  
**Tests:** `tests/test_q6_t242_barycentric_response_johnson_h1.py`.

## 1. The user's gradient–barycenter law

For landmarks (x_i), positive weights (a_i), and a linear potential with gradient (g), set
[
p_i(lambda)=rac{a_i e^{lambda gcdot x_i}}{sum_j a_j e^{lambda gcdot x_j}},
qquad c(lambda)=sum_i p_i(lambda)x_i.
]
Then
[
oxed{left.rac{dc}{dlambda}ight|_{lambda=0}
=Sigma g,qquad
Sigma=sum_i p_i(x_i-c)(x_i-c)^T.}
]
This is the covariance-mediated barycentric response from T171/T218. It is not replaced here by the ordinary vertex coboundary.

## 2. Canonical local data on the T228 Johnson surface

The T228 surface has 20 vertices, 90 edges and 60 triangular faces. Its 1-skeleton is (J(6,3)), so every vertex has exactly nine surface-neighbors. At each vertex (v), use those nine neighboring Q6 vertices as landmarks, with equal weights (1/9):
[
c_v=rac1{9}sum_{wsim v}x_w,qquad
Sigma_v=rac1{9}sum_{wsim v}(x_w-c_v)(x_w-c_v)^T.
]
Here (x_vin{0,1}^6) is the standard Q6 embedding.

For each of the 49 T201 mixed basis functions (f), use its unique multilinear extension to the six-cube and its exact ambient gradient
[
(g_f(v))_k=f(v_1,ldots,v_{k-1},1,v_{k+1},ldots,v_6)
-f(v_1,ldots,v_{k-1},0,v_{k+1},ldots,v_6).
]
The law gives the local barycenter response
[
u_f(v)=Sigma_v g_f(v).
]
This is a pointwise application of the exact susceptibility identity, with the local link-neighborhood as landmark set.

## 3. From response vectors to edge cochains

For the canonical lexicographic orientation of an edge ([v,w]), define the symmetric trapezoidal line integral
[
alpha_f([v,w])
=rac12ig(u_f(v)+u_f(w)ig)cdot(x_w-x_v).
]
This gives a linear map (A:mathbb Q^{49}	o C^1(Sigma_J;mathbb Q)). Its curvature is the exact simplicial coboundary
[
mathcal F=D_1A:mathbb Q^{49}	o C^2(Sigma_J;mathbb Q).
]
Crucially, (A(f)) induces a cohomology class only when (mathcal F(f)=0). The admissible parameter space is therefore (kermathcal F), not all of the mixed 49-sector.

The audit computes this kernel over exact rationals. For its closed image (Z=A(kermathcal F)), the induced map to cohomology has rank
[
operatorname{rank}ig((operatorname{im}D_0+Z)/operatorname{im}D_0ig)
=operatorname{rank}[D_0; Z]-operatorname{rank}D_0.
]
This is the rank of the image in (H^1), not an assumed identification with all of (H^1).

## 4. Interpretation gate

- If the curvature kernel is zero, this particular local-response construction yields no nonzero closed edge cochain.
- If the kernel is nonzero but the induced rank is zero, every closed response is exact.
- A positive induced rank gives a genuine, explicitly defined subspace of (H^1), with dimension certified by exact rational linear algebra.
- No nonclosed response is projected onto cocycles, and no arbitrary spanning tree, harmonic projection, or fitted map is used to manufacture a class.

The output remains **OPEN** until the audit and tests run reproducibly in CI and the resulting exact ranks are reviewed. This construction is a discrete geometric model based on the stated embedding and equal-weight link landmarks; it does not assert a continuum physical field or a PSU/Anti-Twin realization.
