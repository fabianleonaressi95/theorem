# BARYCENTER-GRADIENT-001 on the soccer-ball dual geometry

## Preserved law

This implementation uses the repository's existing law without changing it.
For finite landmarks \(v_i\in\mathbb R^3\), positive reference weights
\(a_i\), and an externally specified gradient \(g\),

\[
p_i(\tau)=\frac{a_i e^{\tau g\cdot v_i}}
{\sum_j a_j e^{\tau g\cdot v_j}},\qquad
c(\tau)=\sum_i p_i(\tau)v_i,
\]
\[
\Sigma(\tau)=\sum_i p_i(\tau)(v_i-c)(v_i-c)^T,
\qquad
\boxed{\dot c(\tau)=\Sigma(\tau)g}.
\]

The identity is exact for every finite support. It is not a new law and
does not alter `axioms/BARYCENTER-GRADIENT-001.md` or `EXT-MASS-001`.

## Soccer-ball specialization

- Global support: the 32 polygon-face centroids.
- Positive reference weights: Euclidean polygon areas (pentagons and
  hexagons are therefore not assigned equal prior mass).
- Local support at each primal vertex: the three centroids of its incident
  faces. This is a modelling choice based on the trivalent vertex figure.
- The report evaluates three Cartesian gradients and one generic unit
  gradient. These are controlled probes, not inferred physical fields.

For every global and local support, the code computes probabilities,
barycenter, covariance and \(\Sigma g\). Finite differences check the
analytic response. Translation covariance is tested independently.

## Relation to teleparallelism: a null/potential control

At each primal vertex v, let \(c_v(\tau)\) be the local barycenter and
\(d_v=c_v(\tau)-c_v(0)\). Define the induced edge cochain by

\[
\eta_{vw}=d_w-d_v.
\]

This is an exact discrete 1-cochain: around every polygonal face,

\[
\sum_{(v,w)\in\partial f}\eta_{vw}=0
\]

by telescoping. Thus the barycenter-gradient law supplies a controlled
vertex displacement field and a covariance-governed response, but this
potential-derived edge cochain alone has zero Burgers circulation. It does
not turn the 12-degree Regge disclination into teleparallel torsion.

This is a valuable negative control: a nonzero Burgers vector must arise
from a genuinely connection-covariant affine development/path dependence,
not from relabelling a gradient potential. The next theoretical task is to
define that development using the discrete Cartan/Pereira–Vargas framework,
while retaining the local identity \(\dot c_v=\Sigma_v g_v\).

## Scope and epistemic labels

- Finite-landmark identity \(\dot c=\Sigma g\): **PROVED analytically**,
  inherited unchanged from BARYCENTER-GRADIENT-001.
- Soccer-ball face geometry and area weights: **NUMERIC**.
- Finite-difference agreement and covariance diagnostics: **NUMERIC**.
- Zero circulation of \(\eta=\delta d\): **EXACT_CERTIFICATE** (coboundary
  identity), with numerical residual checks.
- Physical interpretation of \(g\) as solar gravity: **NOT ASSUMED**.
  The existing law distinguishes the reweighted-landmark barycenter from
  the actual solar center of mass.
- Conversion of Regge curvature to nonzero teleparallel torsion:
  **OPEN**.
- Q6 extension and comparison with the weighted cubical Weitzenboeck
  operator: **OPEN**.

## Literature interface

The discrete Regge-teleparallel comparison should follow Pereira–Vargas
(2002), with defect interpretation checked against Katanaev–Volovich
(1992) and the later geometric theory of defects. The barycenter law is
an independent exponential-family identity; the cited teleparallel
literature does not establish that it generates torsion. The proposed
connection-covariant development is therefore a research question, not
a result borrowed from those papers.
