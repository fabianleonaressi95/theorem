# C60-native cellular complex and binocular sheaf programme

**Status:** exact C60 cell construction and rank-k orthogonal edge-connection
operators implemented; regression CI added. Binocular learning and any
performance claim remain **OPEN**.

## 1. Separation from existing Q6--C60 results

The repository already contains a distinct Q6--C60 programme:

- \`docs/Q6_C60_V4_EQUIVARIANCE.md\`: verified 64-dimensional representation
  equivalence after restriction to \(V_4\), not a canonical assignment of
  Q6 states to C60 faces.
- \`docs/Q6_C60_V4_LOCALITY.md\`: near-local numerical candidate over the
  \(O(16)^4\) commutant; exact locality remains OPEN.
- \`docs/Q6_C60_EQUIVARIANCE_CONSOLIDATED_2026-11-26.md\`: an order-three
  character obstruction for the tested \(A_4\) action on the actual
  32-face tangent-fibre representation; spectral comparison is unauthorized.

This branch studies the **native 60-vertex / 90-edge / 32-face C60 complex**.
It does not conflate that complex with the 64-dimensional Q6 state space or
the direct sum of 32 face-tangent planes.

## 2. Exact native C60 complex

The icosahedron has 12 vertices, 30 edges and 20 triangular faces. The
truncated-icosahedron vertices are its 60 directed edges \((u,v)\). The
truncation edges consist of 30 pairs joining \((u,v)\) to \((v,u)\), plus
60 edges around the links of the original icosahedron vertices.

The 32 polygonal faces consist of 12 pentagonal vertex links and 20
hexagons obtained by truncating the original triangles.

\`src/c60_cell_complex.py\` constructs integer incidence matrices
\(d_0:C^0\to C^1\) and \(d_1:C^1\to C^2\), of shapes \(90\times60\) and
\(32\times90\). It checks exactly \(d_1d_0=0\), the f-vector, face sizes,
3-regularity, two-face incidence of every edge, and Euler characteristic.

\[
(f_0,f_1,f_2)=(60,90,32),\qquad 60-90+32=2.
\]

## 3. Implemented sheaf connection

\`src/c60_sheaf_connection.py\` implements a rank-\(k\) orthogonal connection
on the C60 1-skeleton. For a canonical oriented edge \(u<v\), the stored
matrix \(T_{uv}\in SO(k)\) maps the stalk at \(u\) to the stalk at \(v\);
reverse transport is \(T_{vu}=T_{uv}^{T}=T_{uv}^{-1}\).

The vertex-to-edge covariant coboundary has block row
\[
(D_0x)_{uv}=x_v-T_{uv}x_u,
\]
and the positive semidefinite sheaf Hodge 0-Laplacian is
\[
\Delta_0^{\mathcal F}=D_0^TD_0.
\]
For rank two, a constructor accepts one \(SO(2)\) angle per edge.

For each oriented polygon \(f=(v_0,\ldots,v_{m-1})\), the code computes the
ordered loop transport \(H_f\) and the curvature diagnostic
\[
\kappa_f=\|H_f-I\|_F.
\]
Identity transports give zero face holonomy. General learned transports may
have nonzero holonomy.

**Important mathematical distinction:** for a non-flat connection, face
holonomy is curvature; it is not a license to assert a flat cellular
differential or \(d_1D_0=0\). The present implementation therefore does not
invent a face coboundary. A covariant higher-degree complex and a
Weitzenbock identity remain future work and must be derived with explicit
stalks, restriction maps, inner products and flatness/curvature assumptions.

## 4. Regression and CI

Workflow: \`.github/workflows/c60-native-sheaf.yml\`.

It runs the C60 complex and sheaf regression tests and emits the exact
inventory. The tests cover:
- \((60,90,32)\), 12 pentagons and 20 hexagons;
- exact chain identity \(d_1d_0=0\);
- 3-regularity and two faces per edge;
- sheaf coboundary and Laplacian dimensions \((180,120)\), \((120,120)\)
  for rank two;
- symmetry and positive semidefiniteness of \(\Delta_0^{\mathcal F}\);
- inverse reverse transports;
- zero holonomy for the identity connection and nonzero curvature for a
  deliberately perturbed edge connection.

Reproduce locally:
\`\`\`bash
python -m unittest discover -s tests -p 'test_c60_*.py' -v
python -m src.c60_cell_complex
\`\`\`

## 5. Binocular experiment still OPEN

The next learning stage must use the same binocular observations,
train/validation/test protocol and metrics as the existing Q6 D6 experiment.
Compare continuous baseline, C60 GNN, C60 SNN with identity transport,
C60 SNN with learned transport, and Q6 SNN. Geometry-initialized transport
must wait until a reproducible 3D embedding and orientation convention are
added.

Control data splits, seeds, parameter count, receptive field, optimization
budget and hyperparameter selection. Fit preprocessing on training data
only. Report paired test differences with confidence intervals.

No predictive gain, Weitzenbock decomposition, or Q6--C60 spectral
identification is claimed by this scaffold.
