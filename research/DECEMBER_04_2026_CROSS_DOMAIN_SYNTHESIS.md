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


### 2.4 Square root of two, silver ratio, and Kristall/Kathara source geometry

The Case-3 spherical normal chart is defined over \(\mathbb Q(\sqrt2)\); its fixed normal components include \(2\sqrt2/3\) and \(4\sqrt2\). The silver ratio and its inverse are
\[
\delta_S=1+\sqrt2,\qquad \delta_S^{-1}=\sqrt2-1,\qquad
\delta_S-\delta_S^{-1}=2,
\]
with
\[
(1+\sqrt2)^2=3+2\sqrt2,\quad
(\sqrt2-1)^2=3-2\sqrt2,\quad
(1+\sqrt2)(\sqrt2-1)=1.
\]
For \(s=\tan(\theta/2)\), the special values \(s=\sqrt2-1\) and \(s=1+\sqrt2\) correspond respectively to \(\theta=\pi/4\) and \(3\pi/4\). These are exact parameter values, but the Case-3 closure equations do **not** force them; there is no proved silver-ratio law for the full assembly.

The consulted *Kathara Levels 2 & 3 Foundations* manual contains the heading “The Krist Code & Kathara Grid Proportions & Partiki Phasing” (printed page 16), and further Kathara Grid material on page 57. The *Kathara 1 — Diagrams* collection labels a “Kathara Level-2 Crystal Seals Grid” (page 6) and a “9th Silver Star Crystal Seal” (page 13). Primary-source pointers:
- [Kathara Levels 2 & 3 Foundations, page 16](https://krysthl.org/Docs/SR_PartikiPhas.pdf#page=16).
- [Kathara Levels 2 & 3 Foundations, page 57](https://krysthl.org/Docs/SR_KatharaGrid.pdf#page=57).
- [Kathara 1 — Diagrams, page 6](https://krysthl.org/Docs/SR_crystalSeal.pdf#page=5).
- [Kathara 1 — Diagrams, page 13](https://krysthl.org/Docs/SR_crystalSeal.pdf#page=12).

**Source-critical boundary:** in these documents, “Silver” is a diagram/Crystal-Seal label. The cited material does not define that seal by the mathematical silver ratio \(1+\sqrt2\), nor does it establish a map to the Case-3 spherical quadrilateral, Q6, the M3 orbit complex, or the Jitterbug. Statements about Partiki, perpetual motion, dimensional anatomy or particle generation are claims of the source tradition, not scientific results established here.

A falsifiable comparison must begin with the diagram itself: digitize vertices/edges and marked angles, document perspective/scale uncertainty, compute incidence and symmetry invariants, and test exact or interval-certified ratio data. Only then compare with Q6/M3/Vesica/Jitterbug through an explicit incidence-preserving map or metric embedding with a stated error bound. Until such a map is constructed, **Kathara/Kristall-to-Q6 correspondence is OPEN**; the ratio identities are exact algebra, and the source terminology is documented, but they are not yet connected by a theorem.

### 2.5 Rotating magnetic fields: Kathara stage comparison and Maxwell/MHD boundary

The rotating-field module is recorded separately in [KATHARA_ROTATING_MAGNETIC_FIELD_2026-12-04.md](KATHARA_ROTATING_MAGNETIC_FIELD_2026-12-04.md), with an exact symbolic audit and regression tests. For balanced three-phase stator axes at \(0,120,240\) degrees and balanced currents, the Ferraris resultant is
\[
\mathbf B(t)=\frac{3B_m}{2}(\cos\omega_e t,\sin\omega_e t),
\]
with constant magnitude; reversing phase sequence reverses the rotation direction. For \(P\) poles and \(p=P/2\) pole pairs, \(\theta_e=p\theta_m\). In a four-pole machine, 90 mechanical degrees correspond to 180 electrical degrees; the three-phase 120-degree phase separation is electrical, not mechanical.

The normalized Kathara stage rotates by \(-45^\circ\); two stages rotate by \(-90^\circ\). If, conditionally, the Kathara plane is identified with the machine's mechanical field plane, a two-stage Kathara turn maps to \(-180^\circ\) electrical phase in a four-pole machine. This is a geometric phase-step comparison, not a derivation of the stator winding or a physical identification of Kathara centres with coils.

A fixed anisotropic material response can produce a \(2\omega\) scalar modulation under a rotating field, but only through relative rotation between the field and the material axes. The earlier external-\(Q\) torsion ansatz was superseded in merged #209; no claim that magnetic rotation alone generates Cartan torsion is made. S011's \(F_{\mu\nu}\Omega^{\mu\nu}\) term remains a phenomenological candidate, and electromagnetic \(F\), medium vorticity \(\Omega\), and Cartan torsion remain distinct.

The full twelve-centre Kathara diagram has **not** yet been pixel-digitized: only the source-constrained three-centre orbit (6, 9, 12) and the central-axis/width ratios are algebraically reconstructed. The full labelled vertex/edge incidence and coordinate uncertainty are an open extraction task; the new module specifies the required data and does not invent the missing coordinates.

### 2.6 Aquarius: Ohm, Kirchhoff and rotating-flux circuit layer

The earlier Aquarius bridge [PR #701](https://github.com/fabianleonaressi95/theorem/pull/701) already establishes the finite Q6 incidence/Whitney identities for A6–A8, including face-current KCL. The added [AQUARIUS_OHM_KIRCHHOFF_Q6_2026-12-04.md](AQUARIUS_OHM_KIRCHHOFF_Q6_2026-12-04.md) separates the laws that must not be conflated: Ohm is the branch constitutive relation \(v=Ri\); KCL is \(D_0^Ti=b\); KVL is \(D_1v=0\) only in the static zero-flux case, with Faraday correction \(D_1v=-\partial_t\Phi\). The weighted nodal equation and Joule power balance are included with a finite resistor-square audit. This provides a well-defined circuit path from a rotating magnetic flux to induced voltage and current, but it does not derive material resistance, AC impedance, a winding map, or Cartan torsion from Kathara/Kristall geometry.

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

The implementation and research record are in [PR #813](https://github.com/fabianleonaressi95/theorem/pull/813), merged; the verification refinements are in [PR #827](https://github.com/fabianleonaressi95/theorem/pull/827), also merged. Canonical files are src/q6_maxwell_kernel.py, tests/test_q6_maxwell_kernel.py, and research/Q6_MAXWELL_KERNEL_K_Q6.md. The quotient/Schur audit is in audits/audit_q6_d5_schur_propagator.py and tests/test_q6_d5_schur_propagator.py.

The chain identity \(D_1D_0=0\), and hence \(K D_0=0\), is exact over integers for the canonical integer-weight path. Exact SymPy rank checks give \(\operatorname{rank}D_0=63\), \(\operatorname{rank}D_1=129\), hence \(\beta_1=0\). The coexact eigenvalue list \(\{4:15,6:40,8:45,10:24,12:5\}\) is recorded as **NUMERICALLY VERIFIED**, not as an exact characteristic-polynomial certificate. PR #827 also adds the exact rational block-Schur equality, saturated fibre basis, and squared coordinate-Jacobian/fibre-prefactor audit. These are finite quotient results, not a continuum coupling.

**Critical distinction:** the three harmonic modes in §3 belong to the M3 orbit complex, not this cubical Q6 complex. The two complexes must not be identified. The needed bridge is an explicit chain/cochain map, with commutative boundary/coboundary diagrams and induced maps on cohomology.

## 5. Factor 12: two statements, not yet one explanation

There are two exact statements that currently carry a factor 12:
1. In the Gaussian fibre minimization problem, every minimizer lies in the eigenvalue-12 eigenspace of the relevant operator; this follows from the complete linear-algebraic minimization argument.
2. In the finite Q6 Maxwell quotient, the plaquette action obeys (S_K=S_{edge}/12), as audited in #813 and strengthened by the explicit block-Schur and Jacobian calculations in #827.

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
- Finite Q6 Maxwell kernel implementation: [#813](https://github.com/fabianleonaressi95/theorem/pull/813); exact quotient refinements: [#827](https://github.com/fabianleonaressi95/theorem/pull/827).

This note is an index and synthesis. It does not replace the source derivations, tests, machine-readable certificates or the open issue acceptance criteria.

### Aquarius AC circuit extension

The resistor/Kirchhoff layer is extended by [AQUARIUS_Q6_AC_IMPEDANCE_MUTUAL_INDUCTANCE_2026-12-04.md](AQUARIUS_Q6_AC_IMPEDANCE_MUTUAL_INDUCTANCE_2026-12-04.md): a phasor-domain reciprocal RL operator, selected Q6 face-boundary loop coordinates, prescribed Faraday flux forcing, mutual inductance, and numerical checks of KCL/KVL and average Joule power. This is a finite circuit model; physical flux calibration, windings, capacitance and a Kathara-derived inductance remain open.


### Rotating-field flux geometry

The Aquarius field-to-flux interface is specified in [AQUARIUS_ROTATING_FIELD_FLUX_MAP_2026-12-04.md](AQUARIUS_ROTATING_FIELD_FLUX_MAP_2026-12-04.md): balanced three-phase field phasor, oriented polygon area vectors, turn-count-weighted flux linkage and Faraday emf. The physical polygon is an explicit input; no Q6 embedding or coil assignment is assumed.
