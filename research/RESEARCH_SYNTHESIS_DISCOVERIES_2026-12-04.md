# Research synthesis — discoveries and dependency map (2026-12-04)

**Status:** synthesis / research index, not a new theorem.
**Baseline:** \`main\` at the time this note is opened.
**Purpose:** connect today's exact finite-complex results, geometric reductions, numerical searches, and open physical interpretations without conflating distinct complexes or evidence levels.

## 1. Executive map

Today's work has produced three mathematically distinct but potentially connectable tracks:

1. **Q6 / orbit-edge topology and harmonic sector.** Exact chain-complex computations identify a three-dimensional first cohomology sector in the 64-vertex M3 orbit-edge complex, its D4 representation, and its Anti-Twin parity. A separate 64-vertex cubical Q6 complex has its own 192-edge / 240-face chain data and should not be silently identified with the orbit-edge complex.
2. **Case-3 / Jitterbug / Vesica geometry.** The 24 panel metric equations have been reduced through line-intersection coordinates, equilateral-panel phases, and rational spherical parameters. Exact degenerate closures are known; nondegenerate real feasibility is still open. The Vesica construction explains the \(1/\sqrt3\) panel circumradius exactly.
3. **Maxwell / effective dynamics / physical bridge.** The three harmonic coordinates support an exact finite-dimensional restricted oscillator ansatz, but the pure Maxwell stiffness vanishes on harmonic cochains. They are global cohomological zero modes, not photon modes. A gauge-invariant full-edge action and a discrete Cartan constitutive construction remain open.

The proposed higher-level chain is therefore a **research programme**, not yet a derived physical theory:
\[
\text{Q6 / orbit complex}
\longrightarrow \text{cohomology and symmetry}
\longrightarrow \text{geometric realization}
\longrightarrow \text{discrete fields / action}
\longrightarrow \text{continuum and physical interpretation}.
\]
Each arrow requires its own map, compatibility proof, and (where relevant) refinement limit.

## 2. Q6 complexes: keep the two chain models separate

### 2.1 Cubical Q6 complex

The cubical chain complex used in the Maxwell-kernel audit has
\[
D_0\in\mathbb Z^{192\times64},\qquad
D_1\in\mathbb Z^{240\times192},\qquad D_1D_0=0.
\]
For \(K=D_1^TD_1\), the audit establishes symmetry, positive semidefiniteness, \(KD_0^T=0\) in the corresponding convention, and the exact coexact spectrum \(\{4,6,8,10,12\}\). The reported decomposition is 63 exact / 129 coexact / 0 harmonic for this particular 1-cochain Laplacian. The normalization \(S_K=S/12\) is exact in that audit.

**Source-link audit still needed:** the exact script/test path for this separate cubical-kernel computation has not yet been cross-linked here. Do not cite PR #779 for this result: #779 is the separate Wyler-bridge ledger below.

**Boundary:** this 192-edge cubical complex is not the 256-edge M3 orbit-edge complex below. The zero harmonic count here does not contradict \(\beta_1=3\) for the other complex.

### 2.2 M3 orbit-edge complex

The orbit-edge complex has
\[
|V|=64,\quad |E|=256,\quad |F|=384,
\]
with
\[
\operatorname{rank}B_1=63,\qquad
\operatorname{rank}B_2=190,\qquad
\beta_1=256-63-190=3.
\]
Its Euler characteristic is \(\chi=64-256+384=192\), and the reported \(\beta_2=194\) is consistent with that finite complex.

The three harmonic 1-cochains carry the exact D4 representation
\[
\rho(R)=-I_3,\qquad \rho(S)=I_3,\qquad
\mathcal H^1_{\rm orb}\cong 3B_1,
\]
with character \((3,-3,3,-3,3,-3,3,-3)\) in the ordered group elements
\(1,R,R^2,R^3,S,SR,SR^2,SR^3\).

Bitwise complement on Q6 induces an orthogonal Anti-Twin involution on this harmonic space with parity dimensions \(1\) even and \(2\) odd. The D4 × Anti-Twin action partitions the 256 edges into 23 orbits; the selected first nonzero orbit has 16 edges. The projected constitutive matrix has generalized eigenvalues \(\{0,1/8,1/4\}\) relative to \(M=H^TH\).

References:
- [PR #803](https://github.com/fabianleonaressi95/theorem/pull/803) — exact D4 representation and CI report.
- [PR #808](https://github.com/fabianleonaressi95/theorem/pull/808) — Anti-Twin, restricted action, and Maxwell audit.

**Interpretation boundary:** \(\beta_1=3\) and its representation are exact topological/algebraic facts for this finite complex. They do not, by themselves, identify three physical polarizations, gauge fields, photons, or propagating degrees of freedom.

## 3. Maxwell and effective dynamics on the three-mode sector

Let \(H\) be a basis matrix for the three harmonic cochains and \(a=Hq\). The explicitly declared restricted oscillator ansatz is
\[
L_{\rm edge}=\frac12\dot a^T\dot a
-\frac{\kappa}{2}a^T(I+\epsilon W_{\mathcal O}+\eta\Pi_-^{(1)})a.
\]
Its exact restriction is
\[
L_{\rm eff}=\frac12\dot q^TM\dot q
-\frac{\kappa}{2}q^T(M+\epsilon Q+\eta MP_-)q,
\qquad M=H^TH.
\]
The three exact squared-frequency factors are
\[
\omega_1^2=\kappa(1+\eta),\quad
\omega_2^2=\kappa(1+\epsilon/8),\quad
\omega_3^2=\kappa(1+\epsilon/4+\eta).
\]
The Anti-Twin decomposition separates one even and two odd directions.

This is a variational model **after restriction to the harmonic subspace**. Its proposed full-edge Hessian does not satisfy the Maxwell Ward condition \(A B_1^T=0\); already at \(\epsilon=\eta=0\), the residual has rank 63. It is therefore not a gauge-invariant full-edge Maxwell action.

For the pure Maxwell constitutive choice
\[
C_1=I+\alpha W_{\mathcal O},\qquad C_2=I,\qquad D_1=B_2^T,
\]
the harmonic condition \(D_1H=0\) gives
\[
H^TD_1^TC_2D_1H=0_{3\times3}.
\]
The reduced equation is \(M_\alpha\ddot q=0\): the three coordinates are global/flat cohomological zero modes in this pure-Maxwell restriction, not finite-frequency photon polarizations.

**Open bridge:** derive a full-edge gauge-covariant action satisfying the Ward identity, then specify the internal-vector-valued coframe, independent Lie-algebra-valued connection, oriented cup/wedge product, and discrete face torsion/curvature maps. Refinement and continuum convergence are not yet tested.

Reference: [PR #808](https://github.com/fabianleonaressi95/theorem/pull/808), merged; its latest audit explicitly records the gauge boundary and Cartan/refinement open items.

## 4. Case-3 / Jitterbug: equivalent formulations of the same static closure problem

### 4.1 Line-intersection chart and 24 metric equations

The panel-plane incidence system is \(24\times44\), with rank 24 and a 20-dimensional null chart. The exact reduction uses 20 variables (eight plane offsets plus twelve line-intersection parameters); the 24 unit-edge constraints become
\[
y^TH_k(s_C,s_D)y=1,\qquad k=1,\ldots,24.
\]
The line-chart residual and nullspace-projector comparisons were numerically at machine precision in the reported audit. This is a coordinate reduction, not yet a feasibility proof.

Reference note: \`research/CASE3_LINE_INTERSECTION_COORDINATES_2026-12-04.md\` (branch/commit reported as \`research/case3-line-intersection-reduction\` / \`772319f\`; check current merge status before treating it as main).

### 4.2 Exact equilateral-panel / Vesica representation

Each labelled panel is an equilateral triangle of side 1, hence circumradius
\[
R=\frac{1}{\sqrt3}.
\]
The Vesica construction realizes this exactly: two circles of radius \(2/3\), with centre separation \(2/3\), intersect at offsets
\[
h=\sqrt{(2/3)^2-(1/3)^2}=\frac1{\sqrt3}.
\]
Three Vesica orientations separated by \(120^\circ\) generate the three vertices of the unit equilateral panel triangle. A single Vesica is not itself the triangle.

Replacing the panel metric constraints by panel centres/phases makes the within-panel edge and planarity constraints automatic; the remaining problem is the twelve shared-joint vector closures.

Reference: [PR #782](https://github.com/fabianleonaressi95/theorem/pull/782), merged.

### 4.3 Phase-cycle reduction

Eliminating the eight panel centroids by integrating the edge-difference 1-cochain on the cube panel graph yields five independent graph-cycle closure conditions, represented as a \(15\times16\) linear system in the eight \((\cos\phi_p,\sin\phi_p)\) pairs, together with eight unit-circle constraints. The 256 chirality patterns are discrete cases.

Reported floating-point rank screens:
- two generic parameter pairs: all 256 matrices rank 15;
- diagonal sample \(\theta_C=\theta_D=1.2446686345\): 16 patterns rank 14;
- \(\theta_C=\theta_D=2\pi/3\): 160 rank 15, 92 rank 14, 2 rank 13, 2 rank 12.

These are sample-specific numerical ranks, not uniform rank theorems or feasibility certificates.

Reference: [PR #816](https://github.com/fabianleonaressi95/theorem/pull/816), merged.

### 4.4 Exact degenerate closure and static local isolation

At \(\theta_C=\theta_D=2\pi/3\), an exact phase vector was reported:
\[
(-2\pi/3,-\pi/3,0,-\pi/3,-5\pi/6,2\pi/3,\pi,-\pi/2).
\]
All 24 panel edges have length 1 and all 12 vector closures hold exactly, but three coincidences collapse the twelve labelled joints to nine distinct positions. This proves an exact **degenerate** closure, not a nondegenerate assembly.

A separate static candidate has a \(48\times46\) Jacobian of rank 43, with a three-dimensional kernel accounted for by translations. After fixing translation gauge, the \(48\times43\) Jacobian has rank 43. PR #814 strengthens the interval certificate: a \(43\times43\) determinant enclosure excludes zero. This certifies local rank/isolation for that candidate under the stated constraints; it does not prove global uniqueness, finite integrability, or a continuous mechanism.

References:
- [PR #771](https://github.com/fabianleonaressi95/theorem/pull/771) — metric solver and exact degenerate phase closure; merged.
- [PR #814](https://github.com/fabianleonaressi95/theorem/pull/814) — interval local-isolation certificate; merged, CI run 47352430278 passed.
- [PR #816](https://github.com/fabianleonaressi95/theorem/pull/816) — phase-cycle reduction; merged.

### 4.5 Rational spherical parameterization

With \(s=\tan(\theta/2)>0\), the spherical quadrilateral normals are
\[
A=(0,0,1),\quad B=(2\sqrt2/3,0,1/3),
\]
\[
C(s)=\left(\frac{2\sqrt2(1-s^2)}{3(1+s^2)},
\frac{4\sqrt2s}{3(1+s^2)},\frac13\right),
\]
\[
D(s)=\left(\frac{4\sqrt2}{s^2+9},
\frac{4\sqrt2s}{s^2+9},\frac{s^2-7}{s^2+9}\right).
\]
In the cyclic order \(A-B-D-C-A\), all four side dot products are exactly \(1/3\). For two independent quadrilaterals, imposing the cross condition \(C(s_C)\cdot D(s_D)=1/3\) gives
\[
-32s_C(s_C-s_D)=0,
\]
so for \(s_C,s_D>0\), \(s_C=s_D\). This equality is a consequence of that additional cross-dot constraint, not a universal silver-ratio law.

The existing generator builds the exact 24 polynomial metric equations in 22 unknowns over \(\mathbb Q\), with normal-coordinate coefficients in \(\mathbb Q(\sqrt2)\), clearing denominators by \(72L^2\). The exact rational parameterization and its regression checks are established; the real nondegenerate feasibility of the 24-equation system remains OPEN.

Reference note: [Case-3 rational spherical parameterization](https://github.com/fabianleonaressi95/theorem/blob/main/research/CASE3_RATIONAL_SPHERICAL_PARAMETERIZATION_2026-12-04.md). PR #812 was closed unmerged as an empty duplicate; it did not solve or certify feasibility.

## 5. Q6–D5–Bergman–Liouville / Wyler route: separate exact identities from missing arrows

The exact finite group action \(W(D_5)\) of order 1920 on Q6 and the established Bergman–Liouville pullback identity are separate results. The type-IV domain of complex dimension five has automorphism group \(SO_0(2,5)\), not \(SO^*(10)\). The Euclidean type-IV volume \(\pi^5/1920\) is not, without an additional argument, the required Bergman volume or a physical coupling.

The audit distinguishes:
- exact group action and finite representation facts;
- exact Bergman–Liouville density identity and the explicit five-mode chart;
- an exact no-go for the two specified five-dimensional D4 modules to admit an invertible intertwiner;
- OPEN: a Q6-to-domain representation map, a Wilson-to-Bergman weak limit, normalization/quotient conventions, Maxwell kinetic normalization, and derivation of a physical running \(\alpha\).

References:
- [PR #779](https://github.com/fabianleonaressi95/theorem/pull/779) — four-step Wyler bridge ledger.
- [PR #790](https://github.com/fabianleonaressi95/theorem/pull/790) — Q6–D5–D4–Liouville–Wyler synthesis.

No numerical coincidence or volume identity alone establishes a fine-structure constant.

## 6. Dependency graph and work order

The following dependency graph is the intended order of proof obligations:

\[
\begin{array}{c}
\text{(A) finite chain complexes and boundary identities}\\
\downarrow\\
\text{(B) exact cohomology, symmetry modules, Anti-Twin parity}\\
\downarrow\\
\text{(C) explicit geometric realization / panel lift}\\
\downarrow\\
\text{(D) nondegenerate real feasibility and mechanical compatibility}\\
\downarrow\\
\text{(E) full-edge gauge-covariant constitutive action}\\
\downarrow\\
\text{(F) discrete Cartan coframe + independent connection}\\
\downarrow\\
\text{(G) refinement maps, convergence, continuum limit}\\
\downarrow\\
\text{(H) physical interpretation and empirical calibration}
\end{array}
\]

Important non-implications:
- \(\beta_1=3\) does not imply three photons.
- A restricted oscillator action does not imply a gauge-invariant full-edge action.
- A static panel closure does not imply mobility or second-order integrability.
- A local interval rank certificate does not imply global uniqueness.
- A rational parametrization does not solve the resulting real algebraic feasibility problem.
- The \(1/\sqrt3\) Vesica identity does not by itself prove a global 12-panel closure.
- \(W(D_5)\), a Bergman density identity, and \(\pi^5/1920\) do not derive \(\alpha\) without the missing maps and normalization.

## 7. Priority list for the next mathematical passes

1. **Case-3 real feasibility:** use the exact 24 polynomial equations and the phase-cycle formulation together. Eliminate the linear phase kernel where possible; enforce all eight unit-circle equations and explicit joint-separation/nondegeneracy inequalities. Seek an exact algebraic or certified interval conclusion. Do not interpret finite search failure as nonexistence.
2. **Mechanical lift:** only after a nondegenerate static configuration is certified, test the full constraint Jacobian, second-order compatibility, and finite integrability. Keep rigid-cell no-go assumptions explicit.
3. **Maxwell completion:** construct a full-edge Hessian/operator satisfying the discrete Ward identity before assigning dynamics to the three harmonic coordinates. Then derive, rather than postulate, the Cartan coframe/connection coupling.
4. **Complex comparison:** document explicit chain maps (or prove no map exists) between the 192-edge cubical Q6 complex and the 256-edge M3 orbit-edge complex. Do not transfer Betti numbers, spectra, or representation data across them without such a map.
5. **Continuum and physics:** specify a nested family, transfer maps, stability estimates, and convergence theorem before interpreting the finite model as a continuum field theory. Only then address Sakharov/SUSY/supertrace or electromagnetic coupling claims.

## 8. Evidence ledger (as of 2026-12-04)

| Item | Status | What is actually established |
|---|---|---|
| Cubical Q6 \(D_1D_0=0\), \(K=D_1^TD_1\), spectrum and \(S_K=S/12\) | EXACT_CERTIFICATE | Exact finite integer/rational audit for the 192-edge complex |
| M3 orbit complex \(64/256/384\), ranks and \(\beta_1=3\) | EXACT_CERTIFICATE | Exact finite chain-complex computation |
| D4 module \(3B_1\), Anti-Twin \(1+2\) parity | EXACT_CERTIFICATE | Exact finite representation calculations |
| Restricted three-mode oscillator frequencies | EXACT_CERTIFICATE (for ansatz) | Exact variational restriction; not a full gauge theory |
| Pure Maxwell stiffness on \(\mathcal H^1\) | EXACT_CERTIFICATE | Exactly zero for the stated constitutive choice |
| Case-3 Vesica \(1/\sqrt3\) panel radius | PROVED | Exact Euclidean identity and three-orientation construction |
| Case-3 rational normal parameterization | PROVED / exact algebra | Exact coordinates and dot-product identities |
| 24 metric equations / 22 unknowns | EXACT_FORMULATION | Polynomial system generated; feasibility not solved |
| Phase-cycle ranks at sampled parameters | NUMERICALLY_VERIFIED | Only named samples and chirality patterns |
| \(2\pi/3\) degenerate closure | PROVED (degenerate) | Exact closure with three joint coincidences |
| PR #814 local rank certificate | EXACT_CERTIFICATE (local) | Interval determinant excludes zero; not global uniqueness/integrability |
| Nondegenerate Case-3 static assembly | OPEN | No proof of existence or nonexistence |
| Mechanical mobility / second-order integrability | OPEN | Static solution is insufficient |
| Full-edge gauge-invariant Maxwell action | OPEN | Ward identity currently fails for the restricted ansatz |
| Discrete Cartan coupling and continuum limit | OPEN | Cochain operations, refinement, convergence remain unspecified |
| Q6/Wyler/\(\alpha\) physical bridge | OPEN | Several required representation and normalization maps are absent |

---

**Editorial rule:** every future theorem card and PR should cite the exact source PR/script/test, state its assumptions, and label its result using the strongest justified epistemic category only. This synthesis is an index and dependency map; it does not upgrade the underlying evidence.
