# T243 — Covariance-support geometry and the discrete Hodge baseline on the Johnson surface

**Status:** OPEN — exact rational support-space and Hodge ranks are encoded in the audit; a covariant connection and Weitzenböck curvature term remain unconstructed.  
**Depends on:** [T171](T171-covariance-mediated-barycentric-response-law.md), [T218](T218-q6-gradient-barycenter-dual-susceptibility.md), [T228](T228-nonorientable-johnson-surface.md), [T242](T242-barycentric-response-johnson-h1.md).  
**Audit path:** audits/q6_t243_covariant_weitzenbock.py.  
**Test path:** tests/test_q6_t243_covariant_weitzenbock.py.

## 1. Why the covariance is not itself a metric

At each of the 20 vertices \(v\) of the T228 Johnson surface, take its nine adjacent vertices as equal-weight landmarks in \(\mathbb Q^6\). Their covariance is
\[
\Sigma_v=\frac1{9}\sum_{w\sim v}(x_w-c_v)(x_w-c_v)^T,\qquad
c_v=\frac1{9}\sum_{w\sim v}x_w.
\]
The audit computes these matrices over \(\mathbb Q\), without floating-point tolerances. Every \(\Sigma_v\) has rank 4 and kernel dimension 2. Thus \(\Sigma_v\) is positive semidefinite but degenerate on the ambient six-dimensional space; it cannot be inverted to define a Riemannian metric on \(\mathbb R^6\).

## 2. Exact adjacent-support incidence

Let \(U_v=\operatorname{im}\Sigma_v\), a four-dimensional support subspace. For every edge \(vw\) of the Johnson graph, the audit obtains
\[
\dim(U_v+U_w)=5,\qquad \dim(U_v\cap U_w)=4+4-5=3.
\]
This holds on all 90 edges. Consequently, adjacent support spaces share a three-dimensional hyperplane, and each has a one-dimensional orthogonal complement to that shared hyperplane within its support.

This is useful structure for a discrete connection, but it does not yet specify parallel transport. An isometry fixing the common three-dimensional subspace has two possible extensions on the remaining one-dimensional normal line (the two signs). A coherent edgewise choice, together with a vertex-frame/gauge convention and compatibility around faces, is additional data. The audit deliberately does not choose it silently.

## 3. Exact Hodge baseline

With the canonical simplicial orientations and unweighted Euclidean cochain inner products, let \(D_0:C^0\to C^1\) and \(D_1:C^1\to C^2\) be the coboundary matrices. The audit verifies
\[
D_1D_0=0,\quad \operatorname{rank}D_0=19,\quad
\operatorname{rank}D_1=60.
\]
The ordinary 1-form Hodge Laplacian is
\[
\Delta_1=D_0D_0^T+D_1^TD_1.
\]
It is a \(90\times90\) symmetric rational matrix of rank 79, hence has an 11-dimensional kernel, matching \(\dim H^1(\Sigma_J;\mathbb Q)=11\).

This is the combinatorial Hodge Laplacian, **not** a Weitzenböck decomposition. In particular, the audit has not constructed a covariant derivative \(\nabla\), a connection Laplacian \(\nabla^*\nabla\), or a curvature endomorphism \(\mathcal R\) satisfying \(\Delta_1=\nabla^*\nabla+\mathcal R\).

## 4. Next mathematical obligation

The next step is to choose a coherent transport of the one-dimensional normal complements across all 90 edges, then compute its face holonomies and the resulting covariant Laplacian. Only after fixing the metric on cochains and the sign conventions can one define and test a candidate curvature term. A successful identity must be an exact matrix equality, not a naming convention for \(\Delta_1\).

## 5. Scope

This card records exact finite rational linear algebra for the specified T228 embedding and equal-weight link landmarks. It establishes a rank-four support bundle with three-dimensional adjacent overlaps and an ordinary Hodge baseline. It does not claim Levi-Civita geometry, teleparallel geometry, torsion, curvature, or a continuum PSU/Anti-Twin realization.
