# Q6 Hierarchical Quasiperiodic Network — Model M1

**Status:** finite construction and implementation specification. The code defines a classical weighted graph; it is not a quantum neural network and has not been tested on neural recordings or learning tasks.

## 1. Research question

Does combining (i) Q6 local state geometry, (ii) nested scale copies, and (iii) an octagonal cut-and-project coupling graph create dynamical or representational properties that are absent from periodic, hierarchical-only, and quasiperiodic-only controls?

The hypothesis is comparative and falsifiable. No performance advantage is assumed.

## 2. Local Q6 fibre

Each selected site carries one copy of the six-cube graph:

- 64 states (q\in\{0,1\}^6);
- 192 internal edges;
- degree six within each fibre.

The local Q6 state label is preserved by inter-fibre transport: an inter-site edge joins state (q) to the same state (q) in the neighbouring fibre. This is a deliberately simple baseline; learned or symmetry-twisted transport can be added as a separate condition.

## 3. Octagonal cut-and-project support

Start from the integer lattice (\mathbb Z^4). For (j=0,1,2,3), define complementary projection matrices by

\[
P_{\parallel}=
\begin{pmatrix}
\cos(j\pi/4)\\
\sin(j\pi/4)
\end{pmatrix}_{j=0}^3,
\qquad
P_{\perp}=
\begin{pmatrix}
\cos(3j\pi/4)\\
\sin(3j\pi/4)
\end{pmatrix}_{j=0}^3.
\]

For (n\in\mathbb Z^4), let
(x=P_{\parallel}n\) and (y=P_{\perp}n\). Retain points whose physical projection lies in a disk of radius (R) and whose perpendicular projection lies in a regular octagonal acceptance window:

\[
\max_{m=0,\ldots,7}
\left|u_m\cdot y\right|\le w,
\qquad
u_m=(\cos(m\pi/4),\sin(m\pi/4)).
\]

This is an eightfold cut-and-project construction. A finite patch is a truncation of the infinite construction; finite data alone do not prove aperiodicity. The implementation rejects an integer search bound that clips selected points.

Neighbouring support sites are defined by accepted pairs (n,n+e_j), (j=0,\ldots,3). Adjacency is inherited from the integer lattice, not estimated by rounded floating-point distances.

## 4. Matryoshka hierarchy

Choose increasing physical radii (R_0<R_1<\cdots<R_{s-1}), using the same acceptance window. The selected point sets are nested. Every site at every level carries a Q6 fibre.

Three edge families are distinguished:

1. **Q6 fibre edges:** the 192 internal Q6 edges in every local copy, weight (a>0).
2. **Quasiperiodic lateral edges:** same-Q6-label links between neighbouring cut-and-project sites at one level, weight (b\ge0).
3. **Inter-scale edges:** same-site, same-Q6-label links between adjacent nested levels, weight (c\ge0).

The weighted graph Laplacian is

\[
L=D-A,\qquad
x^\mathsf TLx=\sum_{\{i,j\}\in E}w_{ij}(x_i-x_j)^2\ge0.
\]

Thus (L\) is symmetric positive semidefinite for nonnegative edge weights. This identity is the structural energy check; it does not imply a particular neural computation.

## 5. Implemented module

- `src/q6_quasiperiodic.py`: cut-and-project patch generator, Q6-fibre lift, nested scale links, weighted edge list, and sparse weighted Laplacian.
- `tests/test_q6_quasiperiodic.py`: deterministic construction, unit-step adjacency, nested patch counts, edge-type accounting, Laplacian symmetry/positivity, constant null mode, and invalid-parameter checks.

The finite patch test at (R=2), (w=1), and integer search bound 4 contains 17 support sites. The nested pair (R=(1.5,2)) contains 9 and 17 sites respectively. These are implementation-specific finite counts, not universal quasicrystal invariants.

## 6. Four-way experimental design

The intended controlled comparison has four conditions:

| Condition | Local fibre | Inter-fibre support | Scale links |
|---|---|---|---|
| Q6 periodic control | Q6 | periodic regular support | off |
| Q6 hierarchical control | Q6 | periodic regular support | on |
| Q6 quasiperiodic control | Q6 | octagonal cut-and-project support | off |
| Q6 hierarchical-quasiperiodic | Q6 | octagonal cut-and-project support | on |

The current implementation realizes the fourth condition and exposes the cut-and-project patch primitive needed for the third. The periodic controls and matched-budget experiment remain **OPEN**; they must be implemented before claiming a four-way benchmark.

Matching requirements:
- equal numbers of Q6 fibres and state vertices, or an explicitly reported matched-subgraph protocol;
- equal internal Q6 weights and total inter-fibre weight budget;
- same initial-signal families and solver tolerances;
- multiple patch radii and window parameters;
- report degree distributions, connected components, spectral density, heat traces, mixing, localization, and perturbation sensitivity;
- compare against degree-preserving and geometry-destroying null models.

A single finite patch or one initial signal is not enough to establish a representation advantage.

## 7. Neural-representation bridge

The first neural experiment should remain classical: assign a feature vector to each lifted node or Q6 state, apply graph diffusion or a learnable message-passing operator, and measure task performance, robustness, and equivariance error. The relevant tests are whether local Q6 symmetries and cross-scale links yield useful inductive biases under matched parameter and data budgets.

No biological claim follows from the graph construction. Neural recordings, a specified population dataset, and a defensible observation model would be needed for neuroscience claims.

## 8. Quantum extension — deliberately not implemented

A quantum version would require a declared Hilbert space, complex state amplitudes, a self-adjoint Hamiltonian or open-system generator, and explicit tensor-product or entangling couplings between fibres and scales. A weighted graph Laplacian can be used as a Hamiltonian candidate only after units, normalization, and physical interpretation are specified. The current classical graph is not itself quantum and has no entanglement.

## 9. Evidence labels

- **PROVED (construction-level):** for nonnegative weights, the assembled combinatorial weighted Laplacian is symmetric positive semidefinite and annihilates constants.
- **NUMERICALLY-VERIFIED (implementation):** finite patch counts, deterministic generation, nestedness, edge uniqueness, and sparse-matrix identities are checked by tests/CI.
- **OPEN:** four-way matched comparison, spectral and dynamical advantages, learned neural representations, biological relevance, and any quantum realization.

The project is a benchmark proposal and software construction, not evidence that quasiperiodicity improves neural computation.
