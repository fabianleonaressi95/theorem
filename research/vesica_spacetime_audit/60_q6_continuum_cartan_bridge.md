# Q6 continuum and discrete Cartan bridge — corrective audit

## Scope and correction

PR #1451 accidentally treated a periodic grid with two points per axis as the
64-vertex Q6 complex. That identification is false. The Q6 cubical complex is
the unit six-cube with one interval per axis, namely the non-periodic grid
\(K_1\) in dimension six.

The corrected family is
\[
K_h = [0,1]^d \text{ subdivided into } n^d \text{ cubes},\qquad h=1/n,
\]
with vertices \(\{0,\ldots,n\}^d\) and no periodic identifications.
For \(d=6,n=1\), the exact counts are 64 vertices, 192 edges, 240 squares,
and 160 three-cells. For \(d=3,n=4\), the counts are 125, 300, 240, and 64.

## Connection and holonomy

A smooth Lie-algebra-valued connection is sampled on each positively oriented
edge using ordered midpoint exponentials
\[
U_e \approx \prod_k \exp[-(h/m)A_\mu(x_k)].
\]
Reverse links are defined as exact matrix inverses. With the stated loop
orientation, the local face expansion being tested is
\[
U_f = I-h^2F_{\mu\nu}(x_f)+O(h^3),\qquad
F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu+[A_\mu,A_\nu].
\]

## Bianchi

The six-face cube product is an integrated, path-ordered groupoid identity.
The implementation returns one residual per elementary 3-cell. It is not a
proof of an analytic continuum limit. Both abelian SO(2) and non-abelian SO(3)
controls are required; the latter detects ordering errors invisible in SO(2).

## Curvature shadow and spectrum

The transported curvature shadow and the Dirichlet covariant graph-Laplacian
spectrum are numerical refinement experiments. A constant SO(2) connection
on the simply connected cube is gauge-equivalent to zero; the continuum
comparison is therefore the Dirichlet spectrum
\(\sum_\mu (\pi k_\mu)^2\), \(k_\mu\geq1\), with real rank-two
multiplicity. These tests do not establish operator-norm or spectral
convergence theorems.

## Cartan / SE(3)

The existing SE(3) construction carries rotational links and translational
coframe increments. Its cube identity is an integrated affine-group identity.
The separate infinitesimal identities
\[
D_\omega\Omega=0,\qquad D_\omega T=\Omega\wedge e
\]
and their convergence from the lattice remain OPEN. In particular, the
numerical lattice identity does not by itself prove a continuum Cartan
structure, a spacetime interpretation, TEGR, or a binocular-physiology model.

## Reproducibility

Run:

```bash
python -m pytest -q tests/test_q6_continuum_limit.py tests/test_q6_discrete_cartan.py
python scripts/audit_q6_continuum_cartan_bridge.py --output audits/Q6_CONTINUUM_CARTAN_BRIDGE.json
```

All reported numerical values must be regenerated from the script and committed
with the code that produced them. No stale numbers from PR #1451 are accepted.
