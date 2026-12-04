# Cross-domain synthesis — 4 December 2026

**Purpose.** Consolidate today's Vesica, Case-3/Jitterbug, Q6–D5, M3/D4, Maxwell and symmetry results without duplicating their implementations. This is a provenance and dependency map, not a claim that all branches form one already-proved physical theory.

**Epistemic labels.**
- **EXACT / PROVED:** symbolic or algebraic identity with a stated domain and assumptions.
- **CERTIFIED LOCAL:** exact algebra plus interval certificate, restricted to the named configuration/tangent/model.
- **NUMERICALLY VERIFIED:** reproducible floating-point or solver evidence; not a global theorem.
- **CONDITIONAL:** follows only under stated modelling assumptions.
- **OPEN / CANDIDATE:** required map, feasibility, or interpretation not yet established.

## 1. Vesica, square root of three, equilateral panels

### 1.1 Exact local geometry

For two circles of radius (r=2/3), with centre separation (d=2/3), the common-chord half-height is
[
h=\sqrt{r^2-(d/2)^2}=\sqrt{4/9-1/9}=1/\sqrt3.
]
Three Vesica orientations separated by (120^\circ) generate the vertices of an equilateral triangle of side one; its circumradius is (1/\sqrt3).

**Status:** EXACT for the stated circle geometry and three-orientation construction. This is the panel-level identity implemented and tested in [PR #782](https://github.com/fabianleonaressi95/theorem/pull/782). It does not by itself close the eight-panel mechanism.

### 1.2 Barycentre and first gradient moment

For a measurable planar face (F) with area (|F|>0), centroid
[
c_F=\frac1{|F|}\int_F x\,dA
]
satisfies
[
\int_F(x-c_F)\,dA=0.
]
Consequently, for an affine scalar field (g(x)=g(c_F)+\nabla g\cdot(x-c_F)),
[
\int_F g(x)\,dA=|F|g(c_F).
]
The centred linear-gradient contribution vanishes exactly. This is a first-moment identity; higher moments, non-affine fields, nonuniform weights and moving/deformed domains require additional terms.

**Status:** EXACT as a centroid identity. The broader proposed law linking Vesica geometry, (\sqrt3), gradient transport and barycentric/moment dynamics is **OPEN**. Keep the lineage linked to T068/T079/T098/T099 and the Vesica–Morandotti audit [PR #386](https://github.com/fabianleonaressi95/theorem/pull/386); do not infer a universal gradient law from the first-moment cancellation.

## 2. Case-3: panel geometry, cycle closure and spherical algebra

### 2.1 Exact panel reduction

Each labelled panel is an equilateral triangle of side one in its prescribed plane. Its circumradius is (1/\sqrt3). Eliminating the eight panel translations converts shared-joint compatibility into five independent vector cycle equations, i.e. 15 scalar phase equations, for each of 256 chirality assignments.

Sources:
- [PR #782](https://github.com/fabianleonaressi95/theorem/pull/782): Vesica/equilateral panel identity.
- [PR #794](https://github.com/fabianleonaressi95/theorem/pull/794): exact cycle-closure reformulation.
- [PR #816](https://github.com/fabianleonaressi95/theorem/pull/816): (15\times16) phase-kernel formulation in eight ((\cos\phi_p,\sin\phi_p)) pairs, retaining all eight unit-circle constraints.

**Status:** EXACT reformulation. Reported ranks 15/14/13/12 at named samples are NUMERICALLY VERIFIED screens, not a uniform rank theorem or a feasibility certificate. No nondegenerate global closure or global nonexistence has been proved by these reductions.

### 2.2 Local second-order obstruction

[PR #805](https://github.com/fabianleonaressi95/theorem/pull/805) and its documentation follow-up [#809](https://github.com/fabianleonaressi95/theorem/pull/809) certify, for the specified exact Case-3 configuration and internal tangent of the ideal 20-body/24-revolute model, exact kernel identities and interval-nonzero minors establishing that the second-order acceleration equation has no solution.

**Status:** CERTIFIED LOCAL obstruction for that configuration/tangent/model. It is not a global rigidity theorem and does not exclude other configurations or tangents.

### 2.3 Rational spherical parameterization and metric feasibility

[PR #810](https://github.com/fabianleonaressi95/theorem/pull/810) (merged) supplies (s=\tan(\theta/2)>0) coordinates for the spherical four-bar normals over (\mathbb Q(\sqrt2)), an exact generic incidence chart with (AB=0), ranks 24 and 20, and the cleared 24-polynomial system in 22 unknowns after multiplication by (72L^2).

For the special equal-bar spherical quadrilateral, direct algebra gives
[
C(s_C)\cdot D(s_D)=1/3\quad\Longrightarrow\quad s_C=s_D
\qquad(s_C,s_D>0).
]
This does not select the silver ratio. The silver-ratio parameter is a special value, not a consequence of the present constraints.

**Status:** EXACT parameterization and incidence/nullspace certificate; REAL FEASIBILITY OPEN. The 24-equation system is not solved, and no nondegenerate-locus emptiness certificate exists. [Issue #768](https://github.com/fabianleonaressi95/theorem/issues/768) remains the canonical gate. [PR #812](https://github.com/fabianleonaressi95/theorem/pull/812) was closed as an empty duplicate and contributes no additional theorem.

## 3. M3 orbit complex, three harmonic modes and Anti-Twin

The orbit-edge complex used in the harmonic calculation has 64 vertices, 256 edges and 384 labelled square 2-cells. Exact ranks are
[
\operatorname{rank} B_1=63,\qquad
\operatorname{rank} B_2=190,\qquad
\dim(\ker B_1\cap\ker B_2^T)=3.
]
The D4 representation on this three-dimensional harmonic space has
[
\rho(R)=-I_3,\qquad \rho(S)=I_3,\qquad H^1_{orb}\cong 3B_1.
]
These results are established in [PR #803](https://github.com/fabianleonaressi95/theorem/pull/803). [PR #808](https://github.com/fabianleonaressi95/theorem/pull/808) adds the exact Anti-Twin parity split (1+2), the restricted quadratic variational model and its symbolic frequency factors.

**Gauge/physics boundary:** the three coordinates are global cohomological modes of this finite complex. The proposed full-edge Hessian fails the finite Maxwell Ward identity; the pure-Maxwell magnetic stiffness restricted to (H^1) is exactly zero. They are not thereby photon polarizations or propagating modes. A full-edge gauge-covariant completion and a refinement/continuum limit remain OPEN.

## 4. Distinct Q6 cubical Maxwell complex

The original cubical Q6 2-skeleton has (D_0\) of size (192\times64), (D_1\) of size (240\times192), and
[
D_1D_0=0,\qquad K_{Q6}=D_1^TD_1,\qquad K_{Q6}D_0=0.
]
The Gram form makes (K_{Q6}) symmetric positive semidefinite. Its exact gauge sector has dimension 63, coexact sector dimension 129 and harmonic 1-sector dimension zero ((\beta_1=0)). The coexact spectrum has been numerically verified as ({4:15,6:40,8:45,10:24,12:5}). The quotient action identity (S_K=S_{edge}/12) is part of the finite construction.

This is the subject of active [PR #820](https://github.com/fabianleonaressi95/theorem/pull/820).

**Critical distinction:** the three harmonic modes in §3 belong to the M3 orbit complex, not this cubical Q6 complex. The two complexes must not be identified. The needed bridge is an explicit chain/cochain map, with commutative boundary/coboundary diagrams and induced maps on cohomology.

## 5. Factor 12: two statements, not yet one explanation

There are two exact statements that currently carry a factor 12:
1. In the Gaussian fibre minimization problem, every minimizer lies in the eigenvalue-12 eigenspace of the relevant operator; this follows from the complete linear-algebraic minimization argument.
2. In the finite Q6 Maxwell quotient, the plaquette action obeys (S_K=S_{edge}/12), as audited in #820.

**Status:** each statement has its own derivation in its own setting. A common origin is **not established**. Do not infer that the minimizer theorem explains the Maxwell action normalization until a map between the quadratic forms, measures and subspaces is explicitly constructed.

## 6. S4, cuboctahedral symmetry and Q6 actions

The abstract identification (W(D_3)\cong S_4) and the order-24 rotational symmetry group of the cuboctahedron do not, by themselves, identify their actions on the relevant geometric or graph objects. [PR #779](https://github.com/fabianleonaressi95/theorem/pull/779) records the first (W(D5))-on-Q6 step as exact, while the action-level identification in the reduction to (W(D3)\cong S_4) remains OPEN. A flex curve is not a group orbit.

For the signed octahedral action on Q6, preserve the distinction between all 48 abstract (O_h) maps and the subgroup that preserves the chosen Q6 adjacency structure; the recorded adjacency-preserving count is 16. Stabilizers, exceptional elements and the induced action on orbit parameters must be computed in the specific representation being used. Do not transfer cuboctahedral symmetry automatically to the Case-3 parameter family or to the Q6 graph.

## 7. 64-TG / Jitterbug: static, local and continued lifts

- The rigid-cell adjacency argument in [PR #787](https://github.com/fabianleonaressi95/theorem/pull/787) is a conditional no-flex result only when all audited cells are rigid and shared triangular faces are held pointwise.
- [PR #802](https://github.com/fabianleonaressi95/theorem/pull/802) gives a numerical orientation-constrained lift on the returned pre-collapse segment; it does not certify continuation through or beyond anchor collapse.
- [Issue #401](https://github.com/fabianleonaressi95/theorem/issues/401) remains the canonical dynamic-immersion task.

A static incidence reconstruction, a local tangent, a finite sampled continuation and a global kinematic embedding are different mathematical claims.

## 8. Dependency graph and next proof obligations

The current justified dependency structure is:

[
\text{Vesica circle geometry}
\longrightarrow \text{equilateral panel of circumradius }1/\sqrt3
\longrightarrow \text{Case-3 cycle-closure equations}.
]

[
\text{M3 orbit chain complex}
\longrightarrow H^1_{orb}\cong\mathbb Q^3
\longrightarrow \text{D4 / Anti-Twin restricted operators}.
]

[
\text{cubical Q6 chain complex}
\longrightarrow K_{Q6}
\longrightarrow \text{D5 quotient / Schur reduction}.
]

[
\text{centroid first-moment identity}
\longrightarrow \text{affine-gradient cancellation on a face}.
]

[
\text{Q6--D5 fibre minimization}
\quad\text{and}\quad
\text{Q6 Maxwell action quotient}
\]
remain parallel results until a common operator/lattice map is proved.

### Priority proof obligations

1. **Real Case-3 feasibility (#768):** exploit the exact polynomial/phase-cycle descriptions; any candidate must pass all 24 metric equations, all physical-joint separation checks and the later DAP closure gates. No-root numerical search is not nonexistence.
2. **Vesica–gradient law:** derive the precise weighted moment expansion, identify the first nonzero correction after centroid cancellation, and test whether (\sqrt3) enters as a geometric normalization or is merely a separate scale.
3. **M3–Q6 bridge:** construct chain maps or a common parent complex and verify boundary commutation, rank, cohomology and symmetry equivariance.
4. **Factor-12 bridge:** identify the exact operator and measure transformation, or document that the two factors have unrelated origins.
5. **S4 exceptional actions:** list each representation, its domain, generators, stabilizers and preserved incidence relation; prove equivariance rather than relying on abstract group isomorphism.
6. **Maxwell–Cartan:** add the independent connection/coframe and discrete torsion/curvature maps only after the finite gauge-covariant Maxwell operator is specified; keep the continuum limit open.

## 9. Coordination / provenance

- Central provenance and dependency issue: [#402](https://github.com/fabianleonaressi95/theorem/issues/402).
- Case-3 real feasibility: [#768](https://github.com/fabianleonaressi95/theorem/issues/768).
- Vesica phase/frame and Ehresmann field: [#398](https://github.com/fabianleonaressi95/theorem/issues/398), [#399](https://github.com/fabianleonaressi95/theorem/issues/399).
- Cartan/torsion: [#400](https://github.com/fabianleonaressi95/theorem/issues/400).
- Dynamic 64-TG/Jitterbug immersion: [#401](https://github.com/fabianleonaressi95/theorem/issues/401).
- Finite Q6 Maxwell kernel: [#820](https://github.com/fabianleonaressi95/theorem/pull/820).

This note is an index and synthesis. It does not replace the source derivations, tests, machine-readable certificates or the open issue acceptance criteria.