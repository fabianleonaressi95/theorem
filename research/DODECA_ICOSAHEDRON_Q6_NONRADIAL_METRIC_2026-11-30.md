# Non-radial A5-equivariant Euclidean metric on all 64 Q6 vertices

Date: 2026-11-30

## Construction

The radial extension is impossible, as proved in the companion audit. We now
construct a non-radial global metric without altering the selected 12-point
Reynolds metric.

The signed A5 action partitions Q6 into four vertex orbits of sizes
`12, 12, 20, 20`. On the selected 12-orbit, use the existing centered
six-dimensional realization of the Reynolds distance matrix. On each of the
other three orbits O, use a centered regular simplex:

```
v_i = sqrt(s/2) (e_i - |O|^{-1} 1),  i in O,
```

with its own orthogonal coordinate block and s=1. A5 acts on each simplex
block by the permutation representation restricted to the sum-zero subspace.
On the selected block it acts by the orthogonal representation already
certified in the 12-point metric-lift audit.

The direct sum gives 64 coordinates in R^55: rank 6 on the selected orbit,
plus 19+11+19 dimensions on the remaining orbits. Its Gram matrix is PSD by
construction. Distinct vertices have positive distance. The metric is
A5-invariant and non-radial; the selected 12x12 distance submatrix is
preserved exactly.

## Cubical 2-skeleton audit

All 192 Q6 edges and all 240 square cells are enumerated. For every square,
the four embedded corner points determine four edge lengths and two diagonal
lengths. The signed A5 action is checked on all 64 vertices through its
orthogonal coordinate representation, hence also preserves the induced
metric data on every square.

This is a genuine global Euclidean realization of the Q6 0-skeleton and an
induced metric on all cubical 1- and 2-cell boundaries. It is not a claim that
the square images are planar parallelograms, that their diagonal geometry is
the standard cubical one, or that a Cartan connection/curvature has already
been constructed. Those are the next independent tests.

## Interpretation and limitations

This resolves the existence problem for a non-radial A5-equivariant
squared-Euclidean metric on all 64 vertices while retaining the selected
icosahedral 12-orbit metric. It does not preserve the original anisotropic
3D psi metric, and it does not uniquely determine a physical metric. The
simplex blocks are a canonical transparent existence construction, not a
claim of physical uniqueness.

Next, test whether the 240 square boundaries can be equipped with a local
discrete coframe and face holonomies that are compatible with the dodecahedral
dual chain map. Do not infer curvature or torsion from the vertex embedding
alone.
