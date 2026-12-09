# Q6 Hierarchical Quasiperiodic Networks — Four-Control Protocol

**Status:** executable classical graph construction and finite control comparison. This is not a quantum neural network, has not been trained on a neural task, and is not evidence about biological neural computation.

## 1. Research question

Does combining Q6 local state geometry, nested scale copies, and an octagonal cut-and-project support produce dynamical or representational properties absent from periodic, hierarchical-only, and quasiperiodic-only controls?

The hypothesis is comparative and falsifiable. No performance advantage is assumed.

## 2. Local Q6 fibre

Each selected support site carries one six-cube graph:

- 64 states (q\in\{0,1\}^6);
- 192 internal edges;
- degree six within each fibre.

An inter-fibre edge preserves the Q6 state label: it joins state (q) to the same state (q) in the neighbouring fibre. Learned or symmetry-twisted transport is intentionally deferred.

## 3. Octagonal cut-and-project support

Start from (\mathbb Z^4). For (j=0,1,2,3), define physical and perpendicular projections with column vectors

\[
p_j=(\cos(j\pi/4),\sin(j\pi/4)),\qquad
p_j^\perp=(\cos(3j\pi/4),\sin(3j\pi/4)).
\]

For (n\in\mathbb Z^4), set
(x=\sum_j n_jp_j) and (y=\sum_j n_jp_j^\perp). Retain points with (\lVert x\rVert\le R) and in the regular octagonal acceptance window

\[
\max_{m=0,\ldots,7}|u_m\cdot y|\le w,
\qquad
u_m=(\cos(m\pi/4),\sin(m\pi/4)).
\]

This is an eightfold cut-and-project construction. A finite patch is a finite section of the construction; it does not, by itself, prove aperiodicity of the infinite set. The implementation rejects an integer search bound that clips selected points.

Support adjacency is inherited from accepted pairs (n,n+e_j), not inferred from rounded Euclidean distances.

## 4. Matryoshka hierarchy

Choose increasing radii (R_0<R_1<\cdots<R_{s-1}), using the same acceptance window. The patches are nested. Every support site at every level carries a Q6 fibre.

Three edge families are distinguished:

1. **Q6 fibre edges:** 192 internal edges per local copy, weight 1.
2. **Lateral support edges:** same-Q6-label links between neighbouring support sites, weight (b\ge0).
3. **Inter-scale edges:** same-site, same-Q6-label links between adjacent nested levels, weight (c\ge0).

For nonnegative edge weights the graph Laplacian satisfies

\[
L=D-A,\qquad
z^\mathsf TLz=\sum_{\{i,j\}\in E}w_{ij}(z_i-z_j)^2\ge0.
\]

It is symmetric positive semidefinite and annihilates constants. This is a graph-theoretic identity, not a claim about neural computation.

## 5. Four-way control implementation

The module `src/q6_quasicrystal_controls.py` builds four conditions over exactly the same nested support-site set and Q6 fibres:

| Condition | Lateral support | Inter-scale links |
|---|---|---|
| Periodic | translationally invariant cycle on each level | off |
| Hierarchical | translationally invariant cycle on each level | on |
| Quasiperiodic | octagonal cut-and-project adjacency | off |
| Hierarchical-quasiperiodic | octagonal cut-and-project adjacency | on |

**Matching contract:** all four conditions have exactly the same Q6 fibre count and vertex count. Periodic and quasiperiodic lateral supports are matched in *total lateral coupling weight per level*, not in degree sequence or lateral edge count. The periodic support is a cycle control; it is not claimed to be a degree-matched periodic realization of the octagonal tiling. Those differences must be reported, not hidden.

The hierarchy switch adds the same same-site, same-state inter-scale edges in both hierarchical conditions.

## 6. Implemented files and checks

- `src/q6_quasiperiodic.py`: cut-and-project patch generator and original hierarchical-quasiperiodic lift.
- `src/q6_quasicrystal_controls.py`: four-way controls, matching metadata, and partial low-spectrum diagnostic.
- `tests/test_q6_quasiperiodic.py`: patch determinism, inherited unit-step adjacency, nested counts, and Laplacian checks.
- `tests/test_q6_quasicrystal_controls.py`: four-condition counts, coupling-budget matching, orthogonal hierarchy/quasiperiodicity switches, Laplacian checks, and spectral-summary contract.

For the finite test parameters (R=(1.5,2.0)), (w=1), and integer search bound 4, the levels contain 9 and 17 support sites, respectively: 26 Q6 fibres and 1,664 state vertices. These are implementation-specific finite counts, not universal quasicrystal invariants.

The spectral helper requests a small number of low eigenvalues with an iterative solver. It explicitly does not claim a full spectrum. Full spectral density, heat traces, mixing, localization, and perturbation studies remain future experiments.

## 7. Experimental protocol still required

The four graph conditions now exist as code, but a representation benchmark is not yet complete. Required next steps:

- report degree distributions, connected components, edge counts, and weighted degree distributions for every condition;
- test several patch radii, acceptance-window sizes, and coupling strengths;
- use multiple initial-signal families (impulses, random signals, symmetry orbits, and controlled frequency bands);
- compare heat traces, spectral gaps, mixing, localization, perturbation sensitivity, and equivariance error;
- include degree-preserving and geometry-destroying null models;
- for learned representations, use the same architecture family, parameter count, optimizer, data splits, and compute budget across conditions;
- repeat over multiple seeds and report uncertainty.

The periodic cycle is a transparent baseline, but not a sufficient null model by itself. A degree-matched periodic or rewired control remains a separate requirement.

## 8. Neural-representation bridge

A first classical neural experiment can assign features to lifted vertices or Q6 states, apply graph diffusion or learnable message passing, and measure task accuracy, robustness, and equivariance error. The relevant question is whether local Q6 symmetries and cross-scale links provide useful inductive biases under matched parameter and data budgets.

No biological claim follows from the graph construction. Neural recordings, a specified population dataset, and a defensible observation model are required for neuroscience claims.

## 9. Quantum extension — not implemented

A quantum version requires a declared Hilbert space, complex state amplitudes, a self-adjoint Hamiltonian or open-system generator, and explicit tensor-product or entangling couplings between fibres and scales. A graph Laplacian may be considered as a Hamiltonian candidate only after units, normalization, and physical interpretation are specified. The current classical graph has no quantum amplitudes or entanglement.

## 10. Evidence labels

- **PROVED (construction-level):** nonnegative weighted graph Laplacians are symmetric positive semidefinite and annihilate constants.
- **NUMERICALLY-VERIFIED (implementation):** finite patch counts, nestedness, edge uniqueness, four-way vertex/fibre-count matching, lateral coupling-budget matching, and sparse Laplacian identities, subject to CI.
- **OPEN:** degree-matched periodic controls, full spectral and dynamical comparison, learned neural representations, biological relevance, and any quantum realization.

The current result is a reproducible software construction and experimental protocol, not evidence that quasiperiodicity improves neural computation.
