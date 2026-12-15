# C60-native cellular complex and binocular sheaf programme

**Status:** exact combinatorial construction implemented; binocular learning and
connection/curvature experiments remain OPEN. This document is a research
specification, not a claim of predictive improvement.

## 1. Separation from the existing Q6--C60 results

The repository already contains a distinct Q6--C60 programme:

- `docs/Q6_C60_V4_EQUIVARIANCE.md`: a verified 64-dimensional representation
  equivalence after restriction to (V_4), with an explicit orthogonal
  intertwiner. This is not a canonical assignment of Q6 states to C60 faces.
- `docs/Q6_C60_V4_LOCALITY.md`: optimization over the (O(16)^4) commutant
  reaches a near-local numerical candidate, but exact locality remains OPEN.
- `docs/Q6_C60_EQUIVARIANCE_CONSOLIDATED_2026-11-26.md`: the actual 32-face
  tangent-bundle representation has an order-three character obstruction to
  the tested (A_4) equivalence; spectral comparison is not authorized.

The present branch studies the **native 60-vertex / 90-edge / 32-face C60
cell complex**. It does not silently identify it with the 64-dimensional
Q6 state space or the 32-face direct sum of tangent planes.

## 2. Exact construction

The icosahedron has 12 vertices, 30 edges and 20 triangular faces. The
truncated-icosahedron vertices are its 60 directed edges ((u,v)). The
truncation edges consist of:

1. 30 edges joining ((u,v)) to ((v,u));
2. 60 edges joining ((u,v)) and ((u,w)) around the link of each
   original icosahedron vertex.

The 32 polygonal faces consist of 12 pentagonal vertex links and 20
hexagons obtained by truncating the original triangles.

The implementation `src/c60_cell_complex.py` constructs integer incidence
matrices
[
d_0:C^0\to C^1,\qquad d_1:C^1\to C^2
]
with shapes (90\times60) and (32\times90), and checks exactly that
(d_1d_0=0). It also checks the f-vector, face sizes, 3-regularity,
two-face incidence of every edge, and Euler characteristic.

Expected exact inventory:
[
(f_0,f_1,f_2)=(60,90,32),qquad
60-90+32=2.
]

## 3. Sheaf connection to be added after the cell audit

The first binocular model should place a fixed-dimensional real stalk at
each native C60 vertex and use edge transport maps
[
T_{uv}:\mathbb R^k\to\mathbb R^k,qquad
T_{vu}=T_{uv}^{-1}.
]
For (k=2), the edge disagreement is
[
r_{uv}=x_v-T_{uv}x_u,
qquad
E_0(x)=\sum_{\{u,v\}\in E(C60)}\|r_{uv}\|^2.
]
For each oriented polygonal face (f), the ordered product of transports
around its boundary gives the discrete holonomy (H_f). The flat-connection
condition is (H_f=I); nontrivial holonomy is a measured obstruction, not
something to erase by forcing (d_1d_0=0) for an arbitrary learned connection.

This distinction matters: the exact cellular incidence identity (d_1d_0=0)
is topological, whereas a general learned connection can have curvature.
The eventual covariant Hodge/Weitzenbock operator must be derived from a
consistent cellular-sheaf differential and its adjoint, with all stalk maps
and inner products specified. It must not be asserted by simply adding an
informal “curvature term”.

## 4. Binocular experiment

Use the same binocular observations, train/validation/test protocol and
metrics as the current Q6 D6 experiment. Compare:

- continuous baseline;
- graph neural network on C60;
- C60 sheaf model with identity transport;
- C60 sheaf model with geometry-initialized transport;
- C60 sheaf model with learned transport;
- existing Q6 SNN baseline.

Control parameter count, data split, random seeds, optimization budget and
hyperparameter selection. Fit all preprocessing on training data only.
Report paired test differences with confidence intervals; no claim of
improvement from sub-percentage-point differences without a suitable
uncertainty analysis.

The C60 and Q6 models do not have the same number of vertices or edges, so
parameter matching and receptive-field matching must be reported separately.

## 5. Status labels

- **EXACT_CERTIFICATE:** integer cell inventory and incidence identities
  emitted by the deterministic constructor and regression tests.
- **OPEN:** binocular learning, transport learning, curvature prediction,
  Hodge/Weitzenbock decomposition and any superiority claim.
- **NOT_AUTHORIZED:** spectral identification with Q6 unless a separately
  defined and verified operator intertwiner is supplied.

## 6. Reproduction

```bash
python -m unittest discover -s tests -p 'test_c60_cell_complex.py'
python -m src.c60_cell_complex
```
