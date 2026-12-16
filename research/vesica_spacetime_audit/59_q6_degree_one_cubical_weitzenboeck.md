# Q6 degree-one covariant cubical Weitzenboeck audit

**Status (2026-12-16):** focused CI passed (run [#49893131251](https://github.com/fabianleonaressi95/theorem/actions/runs/49893131251)); 4 tests passed and the reproducible audit completed. Numerical values are committed in `audits/Q6_DEGREE_ONE_CUBICAL_WEITZENBOECK.json`. No Cartan identification claimed.

## Construction

The cubical 2-skeleton has 64 vertices, 192 edges and 240 square faces. A rank-two orthogonal transport (T_{u\to v}\in O(2)) is assigned to every oriented edge, with reverse transport (T_{v\to u}=T_{u\to v}^{-1}).

Use canonical edge orientation (u<v), and store a 1-cochain in the target stalk (v). Define

\[
(D_0x)_{uv}=x_v-T_{u\to v}x_u.
\]

For an oriented square (f=(v_0,v_1,v_2,v_3)), define (D_1y) by transporting each oriented edge-cochain value back to (v_0) along the preceding boundary path and summing with boundary signs. This gives a concrete matrix (D_1:C^1(Q_6;\mathbb R^2)\to C^2(Q_6;\mathbb R^2)).

The key point is that this is generally **not a cochain complex**:

\[
D_1D_0\ne 0
\]

when square holonomy is nontrivial. The facewise obstruction is the difference between transport along the three-edge boundary path and the direct closing edge. For a flat connection it vanishes. This is the discrete curvature obstruction, not yet Cartan torsion or Riemann curvature.

## Degree-one Hodge/Bochner operator

With Euclidean cell masses, define the positive semidefinite degree-one operator

\[
\Delta_1=D_0D_0^*+D_1^*D_1
\]

on the 384-dimensional rank-two edge-cochain space. The code applies the existing block Bochner--Forman decomposition to \(\Delta_1\), retaining the exact reconstruction residual and the spectra of the Bochner and Forman terms.

This is an operator-level decomposition. Calling the Forman block a geometric curvature tensor is not justified by this identity alone.

## 3-cell incidence check

The exact cubical incidence counts are 240 square faces, 160 three-cells, six square facets per 3-cell and four 3-cells incident to each square:

\[
240\cdot4=160\cdot6=960.
\]

This verifies the underlying face/cube incidence bookkeeping. It is **not** a covariant Bianchi identity. A genuine non-abelian lattice Bianchi test, including the required face-basepoint conjugations and orientation ordering, remains OPEN.

## Status taxonomy

- **EXACT_CERTIFICATE:** cell counts and face/3-cell incidence balance (combinatorial).
- **NUMERIC:** generic orthogonal-connection matrices, \(D_1D_0\), spectra, and degree-one Bochner--Forman split, subject to floating-point tolerances.
- **OPEN:** coordinate-free identification of the degree-one Forman term with Cartan curvature; a covariant Bianchi identity on all 160 cubes; continuum convergence / physical interpretation.

## Reproduction

```bash
python -m unittest tests.test_q6_degree_one_cubical_weitzenboeck
python scripts/audit_q6_degree_one_cubical_weitzenboeck.py
```

## Verified numerical outcome (CI run #49893131251)

For the flat connection:
- \(\|D_1D_0\|_F=0\), and the aggregate face-holonomy defect is 0.
- \(\Delta_1\) has minimum eigenvalue approximately 2.
- The block decomposition reconstructs exactly to floating-point output (reported residual 0); the Forman remainder is nonzero, with minimum eigenvalue 2.

For the deterministic generic curved edge connection:
- \(\|D_1D_0\|_F=16.909960478653595\).
- The aggregate face-holonomy defect has the same Frobenius norm; the independently checked difference is 0 at reported precision.
- \(\lambda_{\min}(\Delta_1)=1.5847625203072726\), while the Bochner part has minimum eigenvalue 1.203980994865491.
- The Forman remainder is indefinite: minimum eigenvalue -2.0404365167625587. This is a concrete warning against identifying the Forman block with a positive curvature tensor.

In both cases, the matrices have dimensions \(D_0:384\times128\), \(D_1:480\times384\), and \(\Delta_1:384\times384\). The exact combinatorial count is 240 square faces, 160 cubes and 960 face/cube incidences; every square belongs to four 3-cubes and every 3-cube has six square facets.

## What this establishes — and what it does not

The face operator is now internally consistent: its covariant composition \(D_1D_0\) agrees in norm with the independently evaluated square-holonomy defect. This validates the chosen degree-zero-to-one discrete covariant curl for the tested orthogonal connections.

It does **not** establish a full degree-one Weitzenboeck identity in the differential-geometric sense, a covariant Bianchi identity on 3-cells, or an identification with Cartan curvature/torsion. In particular, the face/cube incidence count is only combinatorial. The non-abelian lattice Bianchi construction with basepoint conjugations and orientation ordering remains **OPEN**.
