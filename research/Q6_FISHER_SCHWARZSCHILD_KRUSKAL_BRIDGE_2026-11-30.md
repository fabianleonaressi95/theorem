
# Q6–RGS Fisher information geometry to Schwarzschild–Kruskal

**Date:** 2026-11-30  
**Epistemic status:** CANDIDATE / research specification. No emergent-gravity theorem, Schwarzschild derivation, traversable wormhole, or continuum limit is claimed.

## 1. Purpose and repository crosswalk

This dossier specifies a falsifiable route connecting (i) probability families on Q6, (ii) Fisher information geometry, (iii) an independently constructed Lorentzian coframe and lapse, (iv) the Schwarzschild exterior as a matched-limit target, (v) the Kruskal–Szekeres extension as a horizon-regularity test, and (vi) PSU–Anti-Twin as an optional two-sheet statistical sector.

Relevant repository results:
- **T148:** PSU–Anti-Twin chiral/two-sheet structure. Its involution is not, by itself, a spacetime bridge.
- **T154:** RGS spatial coframe and constraint splitting.
- **T157:** covariant Whitney curvature framework.
- **T161:** golden 6D frame, projected cube/triacontahedral spatial geometry, conditional Lorentzian spin lift.
- **T162:** local gradient and conditional Lorentzian tangent lift.
- **T163:** explicit 6D-to-Lorentzian-4D Q6 cut-and-project construction. It is a branched Lorentzian 4-complex, not a 4-manifold; continuum spacetime remains OPEN.
- **T169:** finite SL(2,C) Cartan link assignment on the T163 carrier; use only after checking its exact assumptions and status.

The bridge must not bypass T163's branching obstruction or promote its finite Lorentzian chart to a smooth spacetime.

## 1.1 Existing Lorentzian and cut-and-project construction — reuse, do not restart

**Important correction of scope:** the Lorentzian signature, temporal coordinate, projected 4D carrier, coframe, and finite spin connection are not new tasks to be introduced from scratch. They already exist at finite level in T161–T169. The Fisher programme must be coupled to that established construction and must not reopen it as though the project had only a positive-definite parameter space.

The concrete cut-and-project map is T163. Starting from the golden orthogonal 3+3 frame (P_\parallel,P_\perp), it selects the internal direction
[
\widehat c=(1,1,2)/\sqrt6
]
and defines
[
\Pi_4=
\begin{pmatrix}
\widehat c^{T}P_\perp\\
P_\parallel
\end{pmatrix},\qquad
X_4(q)=\Pi_4(q-\tfrac12\mathbf1),\qquad
\eta=\operatorname{diag}(1,-1,-1,-1).
]
The first projected coordinate is explicitly declared temporal; the remaining three are the T161 physical coordinates. This is already an explicit Lorentzian 4D cut-and-project chart and signature choice. The selected internal time direction is a reproducible nondegeneracy choice, not yet a unique time direction derived from Q6 dynamics or field equations.

T163 also supplies the finite combinatorial carrier: 60 coordinate 4-cells, 160 coordinate 3-faces, 1,440 Freudenthal 4-simplices, with every coordinate 3-face incident to three 4-cells. Therefore the carrier is explicitly **branched**, not a 4-manifold. T166 identifies the vertex-link obstruction; T164/T167 investigate resolution/manifold-carrier alternatives. The Fisher bridge must carry this obstruction forward rather than silently treating the raw complex as a smooth spacetime.

T161C already gives a conditional PSU–Anti-Twin timelike/spacelike decomposition, assuming the two sheet fields are future-directed unit timelike vectors in a common Minkowski space. T165 supplies the (SL(2,\mathbb C)\simeq\operatorname{Spin}^+(1,3)) representation and boost construction. T169 goes further: it defines the finite edge coframe increments
[
\theta_e=X_4(h)-X_4(g)
]
and explicit inverse-edge-consistent (SL(2,\mathbb C)) links on all 192 Q6 edges, with face curvature/torsion, gauge covariance, and cubical Bianchi identities numerically audited. Thus a finite Lorentzian coframe/connection layer is already present.

**What remains distinct from those established finite constructions:** (a) a physically selected/dynamical time direction and a lapse/shift field equation, if the chosen spacetime formulation requires one; (b) resolution of the branched carrier into a suitable global manifold or a rigorously defined branched-spacetime theory; (c) a variational action and continuum limit. The current Fisher task is not “make Q6 Lorentzian.” It is “define and test how Fisher/statistical information couples to the already constructed Lorentzian Q6 geometry.”

The appropriate first interface is a map from statistical parameters to the existing projected coordinates or coframe data, followed by a pullback/comparison of Fisher tensors with Lorentzian geometric observables. Since classical/quantum Fisher metrics are positive semidefinite, they are not to be identified directly with the ((1,3))-signature spacetime metric. They may instead define a positive information metric on parameter/state space, a spatial/rest-frame metric, or scalar/tensor fields coupled to the existing coframe. Any stronger signature-changing construction needs its own explicit theorem and dynamics.


## 2. Fisher geometry on a finite Q6 statistical family

Let V(Q6)={0,1}^6, with 64 vertices. For parameters theta=(theta^1,...,theta^d), define a normalized family p_v(theta)>0 with sum_v p_v=1. The classical Fisher information metric is

[
g^F_{ij}(\theta)=\sum_{v\in Q_6}p_v(\theta)\,
\partial_i\log p_v(\theta)\,
\partial_j\log p_v(\theta).
]

It is positive semidefinite and positive definite only on identifiable parameter directions. Null directions must be reported, not silently regularized away.

### 2.1 Gibbs family

A concrete benchmark is

[
p_v(\theta)=\frac{\exp[-\beta E_v(\theta)]}{Z(\theta)},\qquad
Z(\theta)=\sum_{w\in Q_6}\exp[-\beta E_w(\theta)].
]

For this classical commuting family, at fixed beta,

[
g^F_{ij}=\beta^2\operatorname{Cov}_{p}
(\partial_i E,\partial_j E).
]

This identity assumes differentiability, full support, fixed beta, and the stated Gibbs parametrization. If beta is also a parameter, include its score and cross terms. For noncommuting quantum operators, ordinary covariance is not generally the quantum Fisher metric: specify the selected metric (for example Bures/SLD or Bogoliubov–Kubo–Mori) and its convention.

Candidate parameter blocks, declared explicitly:
- spatial/cut-and-project coordinates or calibrated shape parameters;
- Q6 directional anisotropies;
- interaction and correlation parameters;
- PSU–Anti-Twin coupling;
- external field or connection parameters.

### 2.2 Two-sheet statistical family

For a sheet label s in {+1,-1}, write

[
p(v,s\mid\theta)=p(s\mid\theta)p(v\mid s,\theta).
]

The classical Fisher chain decomposition is

[
g^F_{ij}=g^{F,\mathrm{sheet}}_{ij}
+\sum_{s=\pm1}p(s\mid\theta)
g^{F,\mathrm{conditional},s}_{ij}.
]

This is a statistical decomposition, not evidence that the two sheets are separate spacetime regions. If the T148 involution S is used, state its action on configurations and probabilities, verify S^2=I, and distinguish P_±=(I±S)/2 from a probabilistic mixture. Coherent quantum superpositions across sheets require a density-matrix treatment.

## 3. From positive Fisher geometry to a spatial metric

Fisher geometry is Riemannian (positive semidefinite); it cannot alone supply Lorentzian signature. Select an identifiable three-dimensional parameter submanifold and a calibrated map x=x(theta) in R^3. If locally invertible, define

[
h_{ij}(x)=L_F^2 g^F_{ab}(\theta(x))
\frac{\partial\theta^a}{\partial x^i}
\frac{\partial\theta^b}{\partial x^j}.
]

L_F is an independently calibrated length scale. Its value and units must come from the physical model or a stated calibration protocol, not from fitting the Schwarzschild target.

Required conditions:
1. selected Fisher block has rank three;
2. parameter-to-space map is locally one-to-one;
3. pullback is positive definite;
4. metric is stable under admissible reparametrizations;
5. length calibration is independent of the target metric.

T161/T163 projected coordinates may provide candidate charts, but they do not automatically identify statistical parameters with physical positions. That map is an explicit input to audit.

## 4. Lorentzian completion: lapse and coframe are additional data

A static Lorentzian ansatz, when a static chart is justified, is

[
ds^2=-N_F(x)^2c^2dt^2+h_{ij}(x)dx^i dx^j.
]

The time coordinate, Lorentzian signature, projected 4D chart, and finite coframe/connection are already supplied at finite level by T163/T169 (with the conditional PSU–Anti-Twin tetrad relation in T161C). Do not reconstruct these from Fisher data. In this Fisher bridge, (N_F) is not a missing prerequisite for declaring Q6 Lorentzian; it is a possible additional lapse field only if the selected dynamical formulation requires one, and its equation/physical interpretation remains to be specified. Lorentzian signature cannot be obtained by changing a sign in the Fisher matrix.

Use

[
g_{\mu\nu}=\eta_{ab}e^a{}_{\mu}e^b{}_{\nu},
\qquad \eta=\operatorname{diag}(-1,+1,+1,+1)
]

for the (-+++) convention in this dossier. If reusing T161/T163 formulas written with (+---), convert consistently and record the conversion. Keep the Cartan connection independent:

[
T^a=de^a+\omega^a{}_b\wedge e^b,\qquad
R^a{}_b=d\omega^a{}_b+\omega^a{}_c\wedge\omega^c{}_b.
]

No torsion-free or teleparallel restriction is assumed. Any such restriction is a separate model branch.

A candidate lapse may depend on a scalar potential or field equation of the discrete model. It must be computed without inserting the Schwarzschild lapse by hand. Setting N_F^2=1-r_s/r as a definition would reproduce a target metric, not derive it from Fisher geometry.

## 5. Schwarzschild exterior as a matched-limit target

In the (-+++) convention,

[
ds^2=-f(r)c^2dt^2+f(r)^{-1}dr^2+r^2d\Omega^2,
\qquad f(r)=1-\frac{r_s}{r},\quad r>r_s,
]

where r_s=2GM/c^2.

A successful limit must establish, under a declared radial coordinate map,

[
N_F^2(r)\to f(r),\qquad
h_{rr}(r)\to f(r)^{-1},\qquad
h_{\Omega\Omega}(r)\to r^2d\Omega^2.
]

The angular sector must have the correct areal radius. The mass M (or r_s) must be extracted from model parameters or conserved charges independently of fitting all metric components.

The first comparison is an exterior, static, spherically symmetric limit. Q6 is finite and anisotropic; spherical symmetry must be demonstrated as an emergent/refined limit or stated as an averaging assumption. It is not a property of the 64-vertex cube.

### 5.1 Invariant checks

For Schwarzschild,

[
R=0,\quad R_{\mu\nu}R^{\mu\nu}=0,\quad
R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}
=\frac{48G^2M^2}{c^4r^6}=\frac{12r_s^2}{r^6}.
]

The Kretschmann scalar is finite at r=r_s and diverges at r=0. A coordinate blow-up at r_s is not by itself a curvature singularity. Compute invariants from the candidate model's own metric/connection.

## 6. Kruskal–Szekeres extension and horizon test

Define

[
r_*=r+r_s\log\left|\frac r{r_s}-1\right|,
\quad u=ct-r_*,\quad v=ct+r_*.
]

In the right exterior, choose

[
U=-\exp[-u/(2r_s)],\qquad V=\exp[v/(2r_s)].
]

Then

[
UV=\left(1-\frac r{r_s}\right)e^{r/r_s},
]

and

[
ds^2=-\frac{4r_s^3}{r}e^{-r/r_s}\,dU\,dV+r^2d\Omega^2.
]

Other sign choices label other Kruskal quadrants; keep conventions consistent.

The horizon gate is not “the Fisher matrix remains finite in Schwarzschild coordinates.” It is:
1. construct the candidate Lorentzian metric in an exterior chart;
2. identify its candidate horizon from lapse/causal structure;
3. construct a coordinate extension analogous to (U,V);
4. verify nondegeneracy and sufficient differentiability across the horizon;
5. evaluate curvature and torsion invariants on and across it;
6. distinguish coordinate singularities from genuine degeneracies or curvature singularities.

A regular Kruskal-like extension is a global geometric test. It is not supplied by a finite Fisher matrix or by the existence of two internal sheets.

## 7. PSU–Anti-Twin interpretation: controlled hypotheses only

Three interpretations must remain distinct:
- **internal two-state degree of freedom:** a fibre label or internal symmetry;
- **two coordinate patches/sectors:** a chart or solution-space decomposition;
- **two asymptotic spacetime regions:** a global causal/geometric statement requiring an extended Lorentzian solution.

No implication from the first to the third is automatic. The maximally extended Schwarzschild solution contains an Einstein–Rosen bridge, but it is non-traversable. A traversable PSU–Anti-Twin throat requires a different solution and a separate stress-energy/energy-condition analysis. It must not be claimed as the Schwarzschild–Kruskal limit.

If a coupling lambda_AT is introduced, define the decoupling limit lambda_AT -> 0. Test whether metric, connection, and observables converge to the declared single-sheet exterior Schwarzschild solution. This does not prove a second asymptotic region or traversability at nonzero coupling.

## 8. Fisher–Green–Kubo interface

Fisher information and Green–Kubo response are related through fluctuations but are not the same object. For the classical Gibbs family, Fisher is an equal-time covariance of generalized forces:

[
g^F_{ij}=\beta^2\langle\delta(\partial_iE)
\delta(\partial_jE)\rangle.
]

A Green–Kubo transport or friction tensor instead involves real-time correlations, with convention-dependent prefactor, for example

[
\zeta_{ij}\propto\beta\int_0^\infty
\langle\delta X_i(0)\delta X_j(t)\rangle\,dt.
]

The observables X_i, dynamics, ensemble, convergence assumptions, and prefactor must be derived for the selected response problem. The integral may fail to converge.

For noncommuting quantum observables, distinguish the selected quantum Fisher metric, the BKM/static imaginary-time covariance, and real-time Kubo response/dissipation. A research question is whether a normalized dynamical friction tensor induces a metric on the same parameter manifold and how it compares with static Fisher. Equality is not assumed. T131/T132 are methodological precedents only after matching observables and assumptions.

## 9. Falsifiable audit ladder

| ID | Test | Acceptance evidence |
|---|---|---|
| FSK-01 | Probability normalization | sum_v p_v=1, positivity, reproducible derivatives |
| FSK-02 | Fisher symmetry/PSD | symmetric matrix; eigenvalues nonnegative within tolerance |
| FSK-03 | Identifiability | rank and null directions reported |
| FSK-04 | Reparametrization covariance | pullback agrees under smooth coordinate changes |
| FSK-05 | Spatial calibration | rank-three chart, units and L_F independently declared |
| FSK-06 | Lorentzian completion | nondegenerate coframe, correct signature, independent lapse |
| FSK-07 | Static spherical limit | spherical symmetry and areal radius demonstrated |
| FSK-08 | Schwarzschild matching | all metric components converge with one common r_s |
| FSK-09 | Curvature invariants | Ricci and Kretschmann targets reproduced |
| FSK-10 | Kruskal extension | regular horizon-crossing chart and finite invariants |
| FSK-11 | Two-sheet factorization | classical chain rule or quantum block treatment verified |
| FSK-12 | Decoupling | lambda_AT -> 0 recovers declared single-sheet solution |
| FSK-13 | Green–Kubo comparison | conventions and finite-window controls declared |
| FSK-14 | Continuum/refinement | convergence under specified refinement; T163 branching resolved |

### Stop conditions

Reject or narrow the claim if Fisher rank is insufficient; the spatial map or length scale is fitted to force Schwarzschild; the lapse is inserted rather than derived; the coframe is degenerate or has wrong signature; T163 branching is ignored; horizon regularity is judged without invariants; the Kruskal-like extension is not differentiable/nondegenerate; a sheet label is presented as a second universe without a global solution; a traversable throat is inferred from the non-traversable Einstein–Rosen bridge; or Fisher and Green–Kubo tensors are equated without derivation.

## 10. Minimal implementation sequence

1. Implement a normalized Gibbs family on the 64 Q6 vertices with a small explicit parameter vector.
2. Compute analytic/automatic derivatives, the Fisher matrix, eigenvalues, rank, and finite-difference cross-checks.
3. Add a declared binary sheet variable and verify the classical Fisher chain decomposition.
4. Select a rank-three parameter chart and independently calibrated length scale; report conditioning.
5. Supply independently defined lapse/coframe field equations and verify signature/nondegeneracy.
6. Only after a refinement/averaging prescription exists, compare the exterior metric and invariants.
7. Construct and test a horizon-crossing Kruskal-like chart.
8. Add real-time correlations and compare Green–Kubo response with static Fisher.

The first executable milestone should stop after steps 1–3. Later geometric stages depend on additional model equations and resolution of the T163 branched-complex obstruction.

## 11. Status ledger

| Claim | Status |
|---|---|
| Classical Fisher definition and Gibbs covariance identity under stated assumptions | STANDARD / exact identity |
| Fisher chain decomposition for a classical joint sheet distribution | STANDARD / exact identity |
| Q6 Gibbs-family Fisher matrix | CANDIDATE implementation target |
| Fisher pullback as calibrated spatial metric | CONDITIONAL |
| Lorentzian lapse/coframe from Q6 statistical data | OPEN |
| Schwarzschild exterior limit | OPEN |
| Kruskal-regular extension | OPEN |
| PSU–Anti-Twin as two asymptotic regions | OPEN |
| Traversable throat | NOT ESTABLISHED; not implied by Schwarzschild–Kruskal |
| Fisher–Green–Kubo equality or universal relation | OPEN |
| Continuum spacetime from T163 branched carrier | OPEN |

## 12. References for manuscript verification

- S. Amari and H. Nagaoka, *Methods of Information Geometry*, AMS/Oxford, 2000.
- C. R. Rao, “Information and the accuracy attainable in the estimation of statistical parameters,” *Bulletin of the Calcutta Mathematical Society* 37 (1945), 81–91.
- S. L. Braunstein and C. M. Caves, “Statistical distance and the geometry of quantum states,” *Physical Review Letters* 72 (1994), 3439–3443, DOI: 10.1103/PhysRevLett.72.3439.
- D. Petz, “Monotone metrics on matrix spaces,” *Linear Algebra and its Applications* 244 (1996), 81–96.
- M. S. Morris and K. S. Thorne, “Wormholes in spacetime and their use for interstellar travel,” *American Journal of Physics* 56 (1988), 395–412, DOI: 10.1119/1.15620.
- M. Visser, *Lorentzian Wormholes: From Einstein to Hawking*, AIP Press, 1995.

Bibliographic metadata and page-level claims must be checked before manuscript submission. No reference is presented as evidence that Q6 already yields gravity.


## 13. Executable finite Fisher–Cartan bridge — completed first milestone

The first executable milestone is now implemented in:
- `audits/q6_fisher_cartan_bridge.py`;
- `tests/test_q6_fisher_cartan_bridge.py`;
- `research/Q6_FISHER_CARTAN_EXECUTABLE_BRIDGE_2026-11-30.md`;
- machine-readable result: `results/json/q6_fisher_cartan_bridge_2026-11-30.json`.

It reuses the actual T163 projected coordinates and T169 Lorentzian links/coframes. It does not construct a second time coordinate or tetrad. On the four-dimensional natural-parameter family (p_v(\theta)\propto e^{\theta\cdot X_v}), it computes the positive Fisher covariance matrix and its response to two face observables: the Lorentz-conjugacy-invariant holonomy trace defect and the Lorentz-invariant signed torsion square.

For (\theta=(0.20,-0.13,0.17,0.09)), the Fisher matrix has rank four, with eigenvalues
[
(0.24668317995188052,\;0.2491896422397294,\;
0.2495674138757044,\;0.24984338009596735).
]
At (\theta=0), (g^F=\frac14 I_4) to residual (2.27\times10^{-16}). The analytic Fisher–Cartan response agrees with central finite differences to maximum absolute residual (4.804\times10^{-10}). Local Lorentz-gauge invariance is tested for both face diagnostics.

The focused Q6 Cartan workflow passed, including all four new tests and the audit command: [GitHub Actions run 46470136585](https://github.com/fabianleonaressi95/theorem/actions/runs/46470136585).

**Interpretation boundary:** this closes a finite Fisher–Cartan response benchmark only. It does not derive the Schwarzschild exterior, a mass/lapse/radial areal coordinate, or Kruskal regularity. Those remain open and require a physically calibrated radial/causal field equation and a resolution/refinement of the T163/T166 global carrier obstruction.
