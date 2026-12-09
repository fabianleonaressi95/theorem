# Q6 — Higher-Order Network Dynamics
## Research programme, Line A

**Status:** research programme and reproducibility specification. This document does not claim new numerical results.
**Scope:** the six-dimensional hypercube graph and its cubical 2-skeleton, collectively denoted **Q6**.
**Explicit exclusion:** ZPE, PSU/Anti-Twin, gravitational interpretations, Planck-scale claims, and physical vacuum-energy claims are outside this programme.

## 1. Research objective

Establish Q6 as a mathematically explicit benchmark for higher-order network dynamics. The programme studies signals and flows on vertices, edges, and square faces; compares graph-only and cell-complex descriptions; and tests what is gained by Hodge operators and cellular-sheaf models.

The central question is:

> Which dynamical and signal-processing phenomena on Q6 are determined by its 1-skeleton, and which require the square-face incidence structure or additional sheaf transport data?

The aim is not to claim that Q6 is universally superior to other networks. It is to provide a reproducible finite benchmark with exact combinatorial structure, known reference spectra, and clearly separated open questions.

## 2. Fixed combinatorial object and conventions

Let
\[
V(Q_6)=\{0,1\}^6.
\]
Two vertices are adjacent when they differ in exactly one coordinate. The graph is 6-regular and has:

- 64 vertices;
- 192 unoriented edges;
- 240 square 2-cells in the cubical 2-skeleton.

Orient every edge and square once and for all. Let
\[
C^0\cong\mathbb R^{64},\qquad
C^1\cong\mathbb R^{192},\qquad
C^2\cong\mathbb R^{240}.
\]
The coboundary matrices are
\[
D_0:C^0\to C^1,\qquad D_1:C^1\to C^2,
\]
with shapes 192×64 and 240×192. The incidence convention must satisfy
\[
D_1D_0=0.
\]
Changing cell orientations conjugates the associated operators by diagonal orthogonal sign matrices and must not change their spectra.

For the standard cubical 2-skeleton:
\[
\operatorname{rank}D_0=63,\qquad
\operatorname{rank}D_1=129.
\]
The graph cycle rank is
\[
192-64+1=129.
\]
Thus the 240 square boundaries span the graph cycle space and the first cohomology of this 2-skeleton vanishes. These are exact finite-combinatorial reference facts, not empirical observations.

**Important distinction:** the graph Laplacian, the full degree-one Hodge Laplacian, and the upper degree-one Laplacian are different operators:
\[
L_0=D_0^\mathsf TD_0,
\]
\[
\Delta_1=D_0D_0^\mathsf T+D_1^\mathsf TD_1,
\qquad
L_1^{\mathrm{up}}=D_1^\mathsf TD_1.
\]
They must never be conflated. In particular, \(L_1^{\mathrm{up}}\) has the gradient subspace \(\operatorname{im}D_0\) in its kernel, whereas the full \(\Delta_1\) has no harmonic 1-cochains for this contractible cubical complex.

## 3. Exact baselines already available

### 3.1 Vertex graph spectrum

For the unweighted six-cube graph,
\[
\operatorname{spec}(L_0)
=\{2k\text{ with multiplicity }\binom 6k:
k=0,\ldots,6\}.
\]
Explicitly:
\[
0:1,\;2:6,\;4:15,\;6:20,\;8:15,\;10:6,\;12:1.
\]
The heat trace is exactly
\[
K_0(t)=\operatorname{Tr}(e^{-tL_0})=(1+e^{-2t})^6.
\]
This gives a reference against which numerical eigensolvers, heat solvers, and graph-signal filters can be checked.

### 3.2 Degree-one cubical Hodge spectrum

For the standard Euclidean cubical cochain inner product, the full degree-one Hodge spectrum is
\[
\operatorname{spec}(\Delta_1):
\quad
2:6,\;4:30,\;6:60,\;8:60,\;10:30,\;12:6.
\]
The multiplicities sum to 192. This is the spectrum of the full Hodge Laplacian, not of \(L_1^{\mathrm{up}}\) alone.

### 3.3 Existing Q6 research assets

The repository already contains relevant, separate work:
- research/Q6_CUBICAL_HODGE_SPECTRAL_PRODUCTS_2026-12-01.md: exact cubical spectra, heat traces, ranks, Betti numbers, and spectral products;
- docs/Q6_CELLULAR_SHEAF_BOCHNER_FORMAN_BRIDGE.md: a degree-zero spinorial graph-sheaf construction and a proved obstruction to combining arbitrary nontrivial square holonomy with invertible restrictions in an ordinary cellular sheaf on the filled square complex;
- src/q6_gsh_dynamics.py and tests/test_q6_gsh_dynamics.py: a separate finite-time lattice gauge-dynamics model.

These assets are starting points, not evidence that every proposed experiment below has already been implemented or passed.

## 4. Work package A1 — Graph signal processing on vertices

A scalar graph signal is \(x(t)\in C^0\). Begin with the heat equation
\[
\dot x(t)=-\kappa L_0x(t),\qquad \kappa\ge0,
\]
whose exact solution is
\[
x(t)=e^{-\kappa tL_0}x(0).
\]
Study:
1. spectral filtering and frequency response on the exact Q6 spectrum;
2. heat-kernel localization from impulses at vertices;
3. mixing and convergence to the constant component;
4. robustness under edge-weight perturbations and degree-preserving rewiring;
5. comparison with random 6-regular graphs on 64 vertices and rewired Q6 instances.

For every experiment, report the initial signal class, normalization, solver tolerance, time horizon, and whether the result is exact, numerical, or statistical.

**Null models:** (i) random 6-regular graphs on the same number of vertices; (ii) degree-preserving edge-swap rewires of Q6; (iii) where relevant, weighted perturbations with fixed support. Use multiple seeds and report distributions, not a single favorable realization.

## 5. Work package A2 — Edge flows and discrete Hodge dynamics

An edge signal or flow is \(a(t)\in C^1\). Its discrete curl on square faces is
\[
b(t)=D_1a(t)\in C^2.
\]
Its divergence is represented by \(D_0^\mathsf Ta\), subject to the chosen orientation convention.

Study the orthogonal Hodge decomposition
\[
C^1=\operatorname{im}D_0
\oplus\ker\Delta_1
\oplus\operatorname{im}D_1^\mathsf T.
\]
For Q6 the harmonic summand is zero in the standard cubical complex. The gradient and coexact dimensions are 63 and 129 respectively.

Compare:
- lower Laplacian \(D_0D_0^\mathsf T\);
- upper Laplacian \(D_1^\mathsf TD_1\);
- full Hodge Laplacian \(\Delta_1\).

Candidate dissipative dynamics are
\[
\dot a=-\nu\Delta_1a
\]
and, separately,
\[
\dot a=-\nu L_1^{\mathrm{up}}a.
\]
The second equation preserves the gradient kernel and must not be described as full Hodge diffusion. Quantify energy decay and component-wise decay using the exact orthogonal decomposition.

## 6. Work package A3 — Wave and oscillatory network dynamics

For vertex signals, use the damped wave equation
\[
\ddot x+\gamma\dot x+c^2L_0x=0,
\qquad \gamma\ge0,\ c>0.
\]
For each graph eigenvalue \(\lambda\), the modal amplitude obeys
\[
\ddot q_\lambda+\gamma\dot q_\lambda+c^2\lambda q_\lambda=0.
\]
Classify underdamped, critically damped, and overdamped regimes from the discriminant
\[
\gamma^2-4c^2\lambda.
\]
The constant mode \(\lambda=0\) is treated separately; it is not an oscillatory mode.

For edge cochains, formulate wave dynamics using the full \(\Delta_1\), and compare with first-order diffusion. State clearly which inner product and mass matrix are used. If a non-identity mass matrix is introduced, solve the generalized eigenproblem rather than silently replacing it with the Euclidean spectrum.

Research questions:
- How does the six-cube's exact degeneracy pattern shape transient synchronization and modal energy transfer?
- Which features survive small weight perturbations?
- Which observations are specific to the cube and which are generic consequences of regularity or spectral gap?

No claim of a universal propagation speed or continuum wave equation is made.

## 7. Work package A4 — Higher-order signals on square faces

A face signal is \(y(t)\in C^2\). The coboundary \(D_1a\) maps edge flows to oriented face circulation. Candidate face-level observables include:
- face-curl energy \(\|D_1a\|^2\);
- face diffusion using a specified degree-two Laplacian;
- coupling between edge and face signals through \(D_1\) and its adjoint.

Every proposed operator must be dimensionally explicit and derived from the declared inner products. Compare a graph-only model with the 2-skeleton model while holding the 1-skeleton fixed. This is the key controlled experiment for identifying the additional information carried by higher-order incidence.

Do not infer a 2-dimensional manifold structure from the presence of square faces: the Q6 2-skeleton is not a combinatorial 2-manifold.

## 8. Work package A5 — Cellular sheaves and transported signals

A graph cellular sheaf assigns stalks to vertices and edges and restriction maps to incidences. Its degree-zero coboundary \(\delta_0^{\mathcal F}\) defines
\[
H_0^{\mathcal F}=(\delta_0^{\mathcal F})^*
\delta_0^{\mathcal F}.
\]
This enables vector-valued signals and locally transported comparisons, rather than only scalar differences.

A proved Q6 graph-level construction in docs/Q6_CELLULAR_SHEAF_BOCHNER_FORMAN_BRIDGE.md uses rank-four realifications of \(SU(2)\) transports and positive scalar edge weights. Under those hypotheses, the degree-zero Forman residual vanishes and the sheaf Laplacian is the covariant graph energy.

There is also a proved modelling obstruction: on the filled square complex, an ordinary functorial cellular sheaf with invertible restrictions along all face-poset incidences forces square holonomy to be trivial. Therefore:
- graph-sheaf transport with nontrivial cycle holonomy is admissible on the 1-skeleton;
- it cannot automatically be promoted to an ordinary invertible cellular sheaf on the filled squares while retaining nontrivial plaquette curvature;
- a curved higher-order generalization requires a separately defined mathematical structure and new proofs.

This distinction is a central research question, not a technical footnote.

## 9. Work package A6 — Benchmark protocol and reproducibility

Every benchmark should include:
1. exact construction of Q6 vertices, edges, oriented squares, and incidence matrices;
2. checks of matrix dimensions, ranks, and \(D_1D_0=0\);
3. orientation-reversal invariance;
4. comparison of numerical spectra with exact reference spectra;
5. residual norms for every reported eigenpair;
6. energy monotonicity checks for dissipative dynamics;
7. convergence checks under time-step refinement;
8. deterministic seeds and machine-readable result files;
9. null-model distributions and uncertainty summaries;
10. an explicit evidence label: **PROVED**, **EXACT-COMPUTED**, **NUMERICALLY-VERIFIED**, **CONDITIONAL**, or **OPEN**.

Suggested metrics:
- spectral error and eigenpair residual;
- heat-kernel trace error;
- energy decay and conservation residual;
- modal participation and localization;
- synchronization error;
- sensitivity to perturbation and rewiring;
- sheaf-Laplacian kernel dimension and holonomy dependence.

No metric should be reported without its definition and normalization.

## 10. Research questions for external collaboration

The programme is suitable for discussion with researchers in graph signal processing, geometric/topological deep learning, cellular sheaves, and complex systems.

1. Which Q6 experiments would be meaningful baselines for modern graph signal processing?
2. Which higher-order observables are lost when the square complex is replaced by its 1-skeleton?
3. Can the exact Q6 spectra support analytically controlled tests of graph filters and diffusion?
4. Which cellular-sheaf constructions permit nontrivial transport while remaining compatible with higher-order incidence?
5. What null models best separate effects of hypercube symmetry, degree regularity, and square-cell topology?
6. Can neural or learned dynamics be benchmarked against the exact linear operators without confusing empirical performance with a theorem?

## 11. Deliverables and acceptance gates

**A1 — Reference implementation:** construct Q6 and verify incidence identities and exact graph spectrum.

**A2 — Hodge benchmark:** verify the degree-one decomposition and distinguish lower, upper, and full Hodge Laplacians.

**A3 — Dynamics suite:** heat, damped-wave, and edge-flow simulations with energy and convergence audits.

**A4 — Higher-order comparison:** graph-only versus square-complex models with matched 1-skeleton.

**A5 — Sheaf benchmark:** scalar and vector-valued graph sheaves; document the filled-square flatness obstruction and do not claim a curved cellular extension prematurely.

**A6 — External benchmark package:** deterministic scripts, tests, machine-readable outputs, and a concise methods note.

Acceptance requires all exact identities to pass, all numerical results to include residuals and tolerances, and all open constructions to remain explicitly labelled open. A passing software test is evidence for the implementation under test, not a proof of a broader mathematical theorem.

## 12. Scope boundary

This is Line A: a self-contained programme in discrete geometry, network science, graph signal processing, Hodge theory, and sheaf-based dynamics. It does not depend on any physical interpretation of Q6. Any later connection to ZPE or gravitational models would require a separate research line, separate assumptions, and independent evidence.
