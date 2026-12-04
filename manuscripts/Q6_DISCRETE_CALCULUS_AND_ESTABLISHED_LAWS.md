# A finite discrete calculus on the six-cube: topology, FEEC transport, gauge geometry, and Wilson fibre marginals

**Working research article — version 0.7, 4 December 2026**  
**Repository:** fabianleonaressi95/theorem  
**Status:** preliminary architectural draft only. It is not the complete theorem paper and is not publication-ready. The complete proof-coverage requirements for both repositories and all 27 canonical chapters are specified in [Q6_FULL_THEOREM_PROOF_COVERAGE_PLAN.md](Q6_FULL_THEOREM_PROOF_COVERAGE_PLAN.md). Every logically necessary theorem must appear with its hypotheses and proof in the main text or proof appendices; source links alone are insufficient.

## Abstract

We assemble a mathematically controlled core of the RGS–PRISM–Q6 programme around the six-dimensional Boolean cube Q6. The article connects its finite combinatorial topology to discrete differential calculus, metric-dependent Hodge operators, cubical finite-element exterior calculus (FEEC), link-based gauge transport, discrete Cartan variables, Vesica/barycentric geometry, quaternionic and antipodal representations, and a five-dimensional Wilson fibre quotient with its exact Fourier–Haar and gauge-quotient structure. The purpose is not to identify these constructions with continuum physics by analogy, but to state the exact maps, identities, hypotheses, and evidence that currently connect them.

The 1-skeleton of Q6 has 64 vertices and 192 edges; its 2-skeleton has 240 square faces. The graph cycle rank is 129, whereas filling the square faces changes the first homology: the truncated 2-complex has b1=0 and b2=111. On this finite complex, boundary-of-boundary identities, selected symmetry and gauge-covariance statements, and several algebraic Wilson marginal identities are exact. Cubical FEEC prolongations preserve the discrete de Rham sequence under the stated interpolation maps. Metric mass-isometry and generalized spectral computations provide finite-level numerical evidence, but do not establish uniform stability or a continuum limit. A link-based Cartan construction keeps coframe and connection independent and defines curvature from face holonomy and torsion from transported coframe closure; the complete variational and refinement programme remains only partially established. The Q6-D5 Wilson construction has an exact integer fibre and Fourier/annihilator-torus representations, while its high-dimensional numerical evaluation remains uncertified.

Appendices A–H now contain self-contained proof tranches for Q6 topology/Hodge theory, quaternionic and Clifford prerequisites, Vesica and barycentric laws, Liouville preservation, Maxwell fourth-moment obstruction, finite cubical supersymmetry, dyadic subdivision, discrete gauge variations, and curved Whitney curvature defects. A controlled Einstein–Cartan contact-term variation and finite Cartan covariance identity are also included. We give an epistemic ledger that separates proofs, exact finite certificates, numerical audits, conditional results, candidate models, and open continuum questions. This remains a partial proof-bearing synthesis, not the complete dependency-closed article. In particular, no result in this article establishes a Lorentzian 3+1-dimensional limit, a photon interpretation of computed modes, a complete Yang–Mills measure, a quantum-gravity model, or a physical PSU–Anti-Twin identification.

**Keywords:** hypercube; cellular cochains; discrete Hodge theory; FEEC; Whitney forms; gauge covariance; Cartan geometry; Wilson action; integer lattices; Fourier–Haar marginal.

---

## 1. Scope and logical architecture

The programme contains several families of results. They become a coherent mathematical object only when their interfaces are specified. The core dependency chain studied here is

\[
Q_6\text{ incidence data}
\longrightarrow
\text{cochains and coboundaries}
\longrightarrow
\text{inner products and Hodge operators}
\longrightarrow
\text{refinement maps}
\longrightarrow
\text{gauge/Cartan transport and finite actions}.
\]

A second, related branch begins with an integer cycle lattice and constructs a finite Wilson fibre quotient. These branches share the same finite combinatorial substrate, but they are not automatically the same physical theory.

The article has four boundaries.

1. **Finite exact mathematics.** Integer incidence identities, ranks, finite group actions, and algebraic probability/Fourier identities are stated as exact only where the underlying matrices and hypotheses support that status.
2. **Numerical finite-level evidence.** Floating-point mass assembly, generalized eigenvalue calculations, solver diagnostics, and finite Monte Carlo estimates are labelled numerical.
3. **Conditional constructions.** A variational identity for a specified action, or a gauge-covariance statement for a specified operator, is not promoted beyond its actual definitions.
4. **Open physical interpretation.** Continuum limits, Lorentzian reconstruction, particle interpretation, PSU–Anti-Twin dynamics, and induced gravity require independent derivations.

The repository contains a broader 27-chapter monograph, a live theorem directory with 311 Markdown records, of which the generated master register currently indexes 284 (27 records are missing from that register), and a companion quaternion/QLG repository with a 14-entry stable catalogue and a 51-record formal suite. This draft covers only a subset of that dependency network. The complete manuscript must reconcile every primary theorem card, every companion entry and every formal-suite record, assigning each a justified disposition and reproducing the proofs of all results in the dependency closure. The generated register's machine-assisted labels are not author-certified and must be checked at card level before external citation.

## 2. The canonical finite complex

### 2.1 The six-cube graph

Define
\[
Q_6=\operatorname{Cay}\!\left(\mathbb Z_2^6,\{e_1,\ldots,e_6\}\right).
\]
Its vertices are the 6-bit strings x in {0,1}^6, and two vertices are adjacent when they differ in exactly one coordinate. Thus
\[
|V|=2^6=64,\qquad |E|=\frac{6\cdot64}{2}=192,
\]
and every vertex has degree six.

The graph is bipartite under the parity map
\[
\epsilon(x)=\sum_{j=1}^6x_j\pmod 2,
\]
with 32 vertices in each part. Its adjacency eigenvalues are 6-2m, and its combinatorial Laplacian eigenvalues are
\[
\lambda_m=2m,\qquad \operatorname{mult}(\lambda_m)=\binom 6m,
\quad m=0,\ldots,6.
\]
These are exact hypercube identities. They are statements about the graph Laplacian, not an identification with a continuum Dirac, Maxwell, or Yang–Mills operator.

Since the graph is connected, its cycle rank is
\[
|E|-|V|+1=192-64+1=129.
\]
This is the dimension of the graph cycle space over a field. It is not the first Betti number after square faces are attached.

### 2.2 The square-filled 2-skeleton

Attach one square 2-cell for every pair of coordinate directions and every choice of the remaining four bits. The number of faces is
\[
|F_2|=\binom62\,2^{4}=240.
\]
For consistently oriented cells, let
\[
B_1\in\mathbb Z^{64\times192},\qquad
B_2\in\mathbb Z^{192\times240}
\]
be the vertex-edge and edge-face boundary matrices. The chain identity is
\[
B_1B_2=0.
\]

For the specified 2-skeleton, the rank of B1 is 63 and the rank of B2 is 129. Consequently
\[
b_1=192-63-129=0,\qquad
b_2=240-129=111.
\]
The nonzero b2 is a feature of the **truncated** 2-complex: the 3-cells of the full six-cube have not been attached. The full cube is contractible. This distinction is essential whenever graph cycles, cellular homology, or harmonic cochains are compared.

### 2.3 The cellular Anti-Twin involution

Bitwise complementation
\[
c(x)=x\oplus(1,1,1,1,1,1)
\]
defines an involution on vertices and induces signed maps on oriented edges and square faces. With the repository's orientation convention, the induced maps Jk satisfy
\[
J_0B_1=B_1J_1,\qquad J_1B_2=B_2J_2,\qquad J_k^2=I.
\]
These are finite chain-map identities. They establish a cellular involution for this complex. They do not establish that the involution represents antimatter, a second physical sheet, a time-reversal operation, or a Lorentzian symmetry.

**Reproducibility:** theorem record T068 and its model/tests; see the theorem register and linked source paths in the repository.

## 3. Cochains, inner products, and discrete Hodge operators

Let C^k(K;R) be the real k-cochains of the finite cell complex. The coboundaries are the transposes of the boundary matrices, with the selected orientation convention:
\[
d_0=B_1^{T},\qquad d_1=B_2^{T},\qquad d_1d_0=0.
\]
The identity d1 d0=0 is exact because it is the cochain form of boundary-of-boundary.

Choose symmetric positive-definite mass matrices Mk on each cochain space. The adjoint of d(k-1) is
\[
\delta_k=M_{k-1}^{-1}d_{k-1}^{T}M_k.
\]
The degree-k Hodge Laplacian is
\[
\Delta_k=d_{k-1}\delta_k+\delta_{k+1}d_k,
\]
with terms omitted at the ends of the complex. In degree one, a common stiffness representation is
\[
A_1=d_1^TM_2d_1+\delta_1^TM_0\delta_1,
\]
or, equivalently under the declared mass convention, its symmetric generalized-eigenproblem form
\[
A_1u=\lambda M_1u.
\]

The mass matrices are part of the mathematical model. Replacing them by identity matrices changes the adjoints and generally changes the Hodge spectrum. One must therefore state whether a reported operator is combinatorial, mass-weighted, gauge-covariant, or induced by a particular geometric reconstruction.

For the truncated Q6 2-skeleton, the 111-dimensional second cohomology is a consequence of the omitted 3-cells. It must not be interpreted as 111 independent physical fluxes without an additional model.

## 4. Cubical FEEC prolongation

### 4.1 Interpolation maps and exact commuting identities

Subdivide every original square into an n-by-n square grid, identifying shared fine vertices and edges globally. The coarse complex remains the Q6 2-skeleton. The lowest-order tensor-product cubical FEEC interpolation maps are:

- I0: bilinear Q1 nodal interpolation;
- I1: integrated lowest-order tensor-product Nédélec interpolation of edge 1-forms;
- I2: constant face-flux interpolation, distributing each parent-face integral equally over its n² fine squares.

The implementation stores integer-scaled maps Pk=n²Ik when this common scaling is convenient. With the unscaled maps, the commuting identities are
\[
d_{0,f}I_0=I_1d_{0,c},\qquad
d_{1,f}I_1=I_2d_{1,c}.
\]
The integer-scaled implementation tests the corresponding exact identities after cancelling the common scale. These are exact sparse integer equalities for the tested refinement factors in the commuting-prolongation audit.

The first identity means that exact/gauge cochains are prolonged consistently:
\[
A_c\mapsto A_f=I_1A_c,\qquad
A_c\mapsto A_c+d_{0,c}\lambda_c
\]
induces
\[
A_f\mapsto A_f+d_{0,f}(I_0\lambda_c).
\]
The second identity says that the discrete curvature/face-flux map commutes with the prolongation.

### 4.2 Metric isometry on the coarse image

For the specified square-stratum metric, assembled mass matrices Mk,c and Mk,f are tested against
\[
I_k^TM_{k,f}I_k=M_{k,c},\qquad k=0,1,2.
\]
The audit constructs local Gram matrices for Q1 vertices, tensor-product Nédélec edges, and constant face fluxes, then assembles them using globally shared trace degrees of freedom.

This is a finite-level mass-isometry statement for the image of the coarse space under the selected prolongation. The published implementation checks it in floating point with a stated tolerance. It is not an exact-rational proof, does not bound arbitrary fine-scale modes, and does not by itself imply discrete compactness or spectral convergence.

### 4.3 What the spectral refinements show

The repository's generalized Hodge audits compute low eigenvalues of
\[
A_{1,n}u=\lambda M_{1,n}u
\]
on several refinement levels. The reported low coexact cluster changes with refinement; a block eigensolver identifies at least five orthonormal modes in the lowest positive coexact cluster for n=1,2,4,8. The computed residuals and co-closedness residuals satisfy the tolerances specified in the corresponding tests.

These data are numerical observations for a particular stratified square-stratum metric. They do not identify the modes as photons, establish the full multiplicity of the spectrum, or prove convergence to a continuum operator. In particular, the Q6 2-skeleton is singular and non-manifold: each original edge belongs to five square faces. Smooth-manifold FEEC theorems cannot be invoked without a separate stratified-domain and transmission analysis.

### 4.4 Codifferential transport: the correct question

The cochain maps can commute with d while failing to commute pointwise with the metric adjoint delta. Define
\[
R=\delta_fI_1-I_0\delta_c.
\]
A nonzero R is therefore not a contradiction of the FEEC commuting diagram: d is topological, whereas delta depends on the mass matrices.

For the earlier clean refinement audit, the measured identities include
\[
I_0^TM_{0,f}R\approx0
\]
and
\[
I_1^TA_{1,f}I_1-A_{1,c}\approx R^TM_{0,f}R,
\]
under the audited commuting and mass-isometry assumptions. The right-hand side is positive semidefinite. The numerical residuals are at assembly precision for the reported instance.

A separate comparison report dated 4 December 2026 proposes a more general algebraic treatment when the prolongation is perturbed and the isometry/commutation hypotheses fail. It also reports a mass-induced operator norm, a rank-62 defect, and exact annihilation of the co-closed subspace. Those additional claims are **not included here as established article results** until their source branch, regression tests, and reproducible report are integrated and independently reviewed. The relevant working source is research/Q6_WHITNEY_HODGE_TRANSPORT_AUDIT_2026-12-04.md; the new comparison should be added only with its precise hypotheses and test provenance.

### 4.5 The continuum limit remains open

A finite commuting diagram and a finite mass-isometry do not imply convergence. A continuum theorem would require, at minimum:

1. a common Hilbert-space identification across refinement levels;
2. uniform stability and control of fine-scale complements;
3. a discrete compactness or equivalent compactness result;
4. liminf and recovery-sequence estimates for the relevant quadratic forms;
5. control of singular-edge domains and transmission conditions;
6. spectral-cluster tracking under refinement.

Mosco convergence, norm-resolvent convergence, or convergence of correlation functions are different claims and require different hypotheses. The existing curved-refinement dossier records these proof obligations; none is silently assumed in this article.

## 5. Gauge transport and discrete Cartan geometry

### 5.1 Link variables

For a group G, an oriented edge u to v carries a link Uuv in G, with Uvu=Uuv^{-1}. A vertex gauge transformation acts as
\[
U_{uv}\mapsto g_uU_{uv}g_v^{-1}.
\]
For a path, transport is the ordered product of links. For an oriented square f=(v0,v1,v2,v3), the based holonomy is
\[
H_f=U_{v_0v_1}U_{v_1v_2}U_{v_2v_3}U_{v_3v_0}.
\]
It transforms by conjugation at its base vertex:
\[
H_f\mapsto g_{v_0}H_fg_{v_0}^{-1}.
\]
This is the finite lattice-gauge covariance statement. It does not by itself define an action, a path-integral measure, or a continuum gauge theory.

### 5.2 Independent coframe and connection

The link-based Cartan programme uses independent edge variables
\[
U_{uv}\in\mathrm{Spin}(1,3)\simeq SL(2,\mathbb C),
\qquad E_{uv}\in\mathbb R^{1,3}.
\]
The coframe is not constructed from the connection. This independence is necessary if torsion is to be varied rather than set to zero by a Levi-Civita assumption.

Under a vertex transformation,
\[
U_{uv}\mapsto g_uU_{uv}g_v^{-1},\qquad
E_{uv}\mapsto\operatorname{Ad}_{g_u}E_{uv}.
\]
For the reversed edge, the convention is
\[
E_{vu}=-\operatorname{Ad}_{U_{vu}}E_{uv}.
\]

For a face based at v0, curvature is represented (when a controlled logarithm branch is available) by
\[
\mathcal F_f=\frac{1}{A_f}\log H_f.
\]
The logarithm branch and face area must be tracked. The linear expression (Hf-I)/Af is only a small-curvature approximation.

A transported coframe-closure defect defines a discrete torsion diagnostic:
\[
\begin{aligned}
\mathcal T_f={}&E_{v_0v_1}
+\operatorname{Ad}_{U_{v_0v_1}}E_{v_1v_2}\\
&+\operatorname{Ad}_{U_{v_0v_1}U_{v_1v_2}}E_{v_2v_3}\\
&+\operatorname{Ad}_{U_{v_0v_1}U_{v_1v_2}U_{v_2v_3}}E_{v_3v_0}.
\end{aligned}
\]
It transforms covariantly at the base vertex. It is a kinematic closure defect, not automatically the connection Euler–Lagrange equation.

### 5.3 Variational status

The repository implements a first link-based finite Palatini-type functional assembled from independent coframes and face holonomies. Analytic directional derivatives are propagated through the implemented finite matrix-log polynomial and compared with directional finite differences; gauge-covariance and a vertex Noether contraction are tested on specified representative cells.

The derivative is exact for the implemented finite polynomial. It is not yet a proof of equality with an untruncated principal matrix logarithm on all configurations. The exhaustive gradient-array audit, exact branch/error control, equivalence of the connection equation with a transported-torsion equation, and refinement recovery remain open. The continuum Cartan equations are targets for comparison, not results inferred from a nonzero finite action variation.

## 6. The Q6-D5 integer fibre and Wilson marginal

### 6.1 Integer quotient

The Q6-D5 construction selects a rational five-dimensional sector from the 129-dimensional cycle space. The integer kernel is saturated and has rank 124. Its Smith normal form has 124 unit invariant factors in the audited construction, so the corresponding quotient has no finite torsion subgroup.

The resulting edge-flux fibre lattice Lambda contained in Z^192 has rank 124. The annihilator subgroup in the edge torus is connected and has dimension 68, giving a torus T^68 for the specified integer data.

These are lattice statements tied to the exact input matrices and Smith certificates. They should not be transferred to a different graph or a different D5 projection without recomputing the integer kernel.

### 6.2 Bessel fibre sum

For beta>0, define the normalized Bessel weight on an integer edge-flux vector n by
\[
w_\beta(n)=\prod_{e=1}^{192}\frac{I_{|n_e|}(\beta)}{I_0(\beta)}.
\]
For a representative x in Z^192 of a quotient class, the full fibre marginal is
\[
W_\beta([x])=\sum_{\ell\in\Lambda}
\prod_{e=1}^{192}\frac{I_{|x_e+\ell_e|}(\beta)}{I_0(\beta)}.
\]
The quotient weight is the sum over the complete integer fibre. A single representative's Bessel product is not the fibre marginal. The repository provides factorial majorants for controlling tails; a finite truncation must be accompanied by its corresponding bound.

### 6.3 Exact Fourier–Haar representation

For the specified annihilator torus H isomorphic to T^68, the Fourier identity takes the form
\[
W_\beta([c])=
\int_H
\prod_{e=1}^{192}
\frac{e^{\beta\cos x_e}}{I_0(\beta)}
\,e^{-i(cC)\cdot x}\,d\mu_H(x),
\]
with the integer maps and Haar normalization fixed by the repository's Smith parameterization. This is an exact identity, not a numerical approximation.

A second exact representation uses independent Skellam variables. If
\[
X_e=N_e^+-N_e^-,
\qquad N_e^\pm\sim\operatorname{Poisson}(\beta/2),
\]
then
\[
\Pr(X_e=n)=e^{-\beta}I_{|n|}(\beta),
\]
and therefore
\[
W_\beta(x)=
\left(\frac{e^\beta}{I_0(\beta)}\right)^{192}
\Pr\{X-x\in\Lambda\}.
\]
This is an exact probabilistic reformulation of the same fibre sum. It does not make the high-dimensional lattice-membership probability easy to estimate.

### 6.4 Thermodynamic integration is not yet a certified evaluation

For the torus integral with
\[
S(\theta)=\sum_{e=1}^{192}\cos((T\theta)_e)-192,
\]
the thermodynamic-integration identity
\[
\log I(\beta)=\int_0^\beta
\mathbb E_t[S(\theta)]\,dt
\]
is exact for the specified family of normalized partition integrals. The adjacent-replica Metropolis swap ratio is also exact for its target distributions.

However, finite HMC/replica-exchange runs, effective sample sizes, round trips, and trapezoidal integration are empirical diagnostics. A successful CI run proves that the code executed and passed its tests; it does not certify mixing, MCMC error, quadrature error, or the complete rank-124 Wilson fibre sum. The exact vacuum lower bound is a necessary rejection gate, not a convergence certificate.

## 7. A compact law and evidence ledger

The following table is deliberately conservative. The theorem register and the source cards remain authoritative for full hypotheses and proof details.

| Mathematical statement | Current evidence class | Limitation |
|---|---|---|
| Q6 vertex/edge counts, bipartition, graph spectrum, cycle rank | Exact combinatorics | Graph cycle rank is not the Betti number of the square-filled complex |
| B1 B2=0, ranks and Betti numbers of the Q6 2-skeleton | Exact finite algebra | Refers to the truncated 2-complex |
| Cellular complement/Anti-Twin chain-map identities | Exact finite matrix identities | No physical antimatter or second-sheet interpretation follows |
| Selected SU(3) singlet and link-operator gauge covariance | Exact algebra under declared transformations | Not a complete QCD action or path integral |
| FEEC commuting prolongation | Exact sparse integer identities for specified refinements | No uniform stability or continuum convergence |
| FEEC mass isometry | Numerical matrix audit | Finite levels and specified metric only |
| Generalized Hodge eigenvalues and coexact clusters | Numerical spectral audit | No spectral convergence or particle identification |
| Whitney codifferential transport and energy identities in the clean case | Finite algebraic identities with floating-point assembly checks | The more general perturbed-defect report awaits integration and review |
| Link holonomy covariance and transported torsion covariance | Exact transformation laws for defined variables | Torsion closure is not automatically an Euler–Lagrange equation |
| Finite Palatini-type analytic derivatives | Exact derivative of implemented finite polynomial, with tests | Not the full principal-log action or continuum Cartan system |
| Saturated rank-124 Q6-D5 kernel and connected T^68 annihilator | Exact integer/SNF certificate for specified matrices | Does not evaluate the fibre sum |
| Bessel/Fourier–Haar and Skellam identities | Exact mathematical identities | Numerical value of the full Q6 marginal remains open |
| HMC/replica-exchange TI estimate | Empirical computation | No certified mixing, Monte Carlo error, or TI quadrature bound |
| Lorentzian 3+1 limit, PSU–Anti-Twin dynamics, induced gravity | Open/conjectural bridge | Requires independent action, convergence, and physical validation |

## 8. What would constitute a continuum theorem?

The finite constructions above suggest a programme, not a shortcut. A continuum theorem must specify a sequence of complexes Kh, geometric reconstructions, Hilbert spaces, operators, and embeddings. It must then prove a convergence statement suited to the target:

- **Operator convergence:** strong/resolvent or norm-resolvent convergence with identified domains.
- **Variational convergence:** Mosco convergence of closed quadratic forms, including liminf and recovery sequence.
- **Spectral convergence:** compactness, spectral-cluster separation, and convergence of eigenspaces, not merely a few decreasing eigenvalues.
- **Gauge theory:** convergence of actions/measures and gauge-invariant observables, with the gauge constraints controlled.
- **Cartan gravity:** independent coframe/connection variations, discrete Bianchi identities, branch control, and recovery of both continuum Cartan equations.
- **Lorentzian reconstruction:** a specified cut-and-project map, signature mechanism, spin structure, causal structure, and a controlled limit.

For the Q6 square 2-skeleton, singular edge incidence is a central analytic issue. It cannot be bypassed by applying a theorem whose domain is a smooth manifold or a uniformly shape-regular simplicial family without checking the hypotheses.

## 9. Physical interpretations: explicit non-claims

The programme explores connections to PSU/Anti-Twin two-sheet constructions, quaternionic and spinorial sectors, Lorentzian Cartan geometry, Sakharov induced gravity, supertraces and supersymmetry. These are research directions. The finite results in this article do not establish:

1. that the two cellular sheets are physical spacetime sheets;
2. that a Q6 eigenspace is a photon, fermion, or particle multiplet;
3. that a finite SL(2,C) link model has a Lorentzian continuum limit;
4. that a proposed supertrace cancels the required heat-kernel coefficients;
5. that an induced Einstein–Hilbert term has the correct sign, normalization, or phenomenology;
6. that a Wilson fibre marginal equals a Gaussian Schur approximation at finite coupling;
7. that a numerical HMC/TI estimate is a certified partition function.

Each such claim requires its own derivation and evidence. In particular, Sakharov induction requires a specified fluctuation operator, field content, regulator, heat-kernel expansion, and controlled treatment of the supertrace. Supersymmetry requires an actual graded algebra and transformations whose action closes under stated conditions; a boson/fermion count alone is insufficient.

## 10. Reproducibility map

The following repository files are the primary entry points for the results summarized here. Paths are relative to the repository root.

| Topic | Primary source / audit | Regression or theorem source |
|---|---|---|
| Q6 topology and law catalogue | foundations/ESTABLISHED_AND_RGS_LAW_CATALOGUE.md | theorems/, scripts/verify_q6_laws.py |
| Q6 FEEC commuting maps | research/Q6_FEEC_COMMUTING_PROLONGATION.md; scripts/audit_q6_feec_commuting_prolongation.py | tests/test_q6_feec_commuting_prolongation.py |
| FEEC mass isometry | scripts/audit_q6_feec_mass_isometry.py | tests/test_q6_feec_mass_isometry.py |
| FEEC spectral refinement | research/Q6_WHITNEY_FEEC_SPECTRAL_REFINEMENT_2026-12-04.md; scripts/audit_q6_feec_spectral_refinement.py | tests/test_q6_feec_spectral_refinement.py |
| Whitney Hodge transport | research/Q6_WHITNEY_HODGE_TRANSPORT_AUDIT_2026-12-04.md; scripts/audit_q6_whitney_hodge_transport.py | tests/test_q6_whitney_hodge_transport.py |
| Link-based Cartan/FEEC | docs/RGS_Q6_LINK_CARTAN_FEEC_PROGRAM.md; audits/rgs_q6_cartan_analytic_variation.py | tests/test_rgs_q6_cartan_analytic_variation.py and linked Cartan tests |
| Q6-D5 integer quotient and Wilson marginal | docs/Q6_D5_INTEGER_FIBER_QUOTIENT.md; docs/Q6_D5_WILSON_FIVE_TORUS_MARGINAL.md | T005–T009; tests/test_q6_d5_wilson_fiber_torus.py |
| Skellam identity | research/Q6_D5_DISCRETE_FIBER_POISSON_DUAL_2026-12-04.md | tests/test_q6_d5_skellam_identity.py |
| HMC/replica exchange and TI | research/Q6_D5_REPLICA_EXCHANGE_TI_FOLLOWUP_2026-12-04.md | tests/test_q6_d5_replica_exchange.py; workflow artifacts |
| Broader programme and epistemic map | monographs/RGS_PSU_PRISM_Q6_QLG_MONOGRAPH_27_CHAPTERS.md | docs/THEOREM_MASTER_REGISTER.md (heuristic labels; inspect each theorem card) |

The code and tests are part of the reproducibility record, not substitutes for proofs. When a result is numerical, the exact data file, solver, tolerance, seed, refinement level, and artifact should be cited in the final submission.

## 11. Conclusion

The strongest current unification is mathematical and finite: Q6 supplies a common oriented cellular complex; its cochains support exact incidence identities; FEEC maps connect specified refinements; mass matrices define metric adjoints and Hodge operators; link variables define gauge-covariant transport; independent coframes and links support a discrete Cartan kinematics; and an integer cycle quotient supports exact Bessel, Fourier–Haar, and Skellam representations.

The critical distinction is between **commuting topology** and **metric-dependent adjoints**. The former can be exact under refinement while the latter develop a nonzero transport defect. The same distinction appears more broadly throughout the programme: exact finite algebra is a firm foundation, but it does not automatically supply analytic stability, a continuum limit, or physical interpretation.

The next publication step is therefore not to enlarge the physical claims. It is to complete the source-to-claim audit, integrate the pending general Whitney-defect derivation with independently reproducible tests, and prove the required stability and convergence results. The resulting article can then be expanded from a finite discrete-calculus paper into a defensible bridge toward the proposed RGS–PSU–PRISM–Q6 physical programme.

---

## References and provenance

1. Arnold, D. N., Falk, R. S., and Winther, R. (2006). *Finite element exterior calculus, homological techniques, and applications*. Acta Numerica 15, 1–155.
2. Arnold, D. N., Falk, R. S., and Winther, R. (2010). *Finite element exterior calculus: from Hodge theory to numerical stability*. Bulletin of the American Mathematical Society 47, 281–354.
3. Wilson, K. G. (1974). *Confinement of quarks*. Physical Review D 10, 2445–2459.
4. Regge, T. (1961). *General relativity without coordinates*. Il Nuovo Cimento 19, 558–571.
5. Theorem and audit records cited in Section 10, repository fabianleonaressi95/theorem, working snapshot 4 December 2026.

**Editorial note:** bibliographic metadata, theorem-card status, and every numerical table must be rechecked against the exact repository commit and archived workflow artifacts before journal submission.


# Appendix A — Exact proofs for the canonical Q6 complex

The proofs in this appendix concern the canonical Boolean cube and its square-filled 2-skeleton. They do not depend on the RGS embedding or on a choice of geometric mass matrices.

## A.1. The graph counts, bipartition and Walsh spectrum

**Theorem A.1 (six-cube graph).** Let \(Q_6\) have vertex set \(\{0,1\}^6\), with an edge between two vertices when they differ in exactly one coordinate. Then \(Q_6\) has 64 vertices, 192 edges, degree six at every vertex, and a bipartition into two classes of 32 vertices. The combinatorial Laplacian has eigenvalues \(2j\) with multiplicity \(\binom 6j\), for \(j=0,\ldots,6\).

**Proof.** There are \(2^6=64\) binary words. From each vertex there is exactly one neighbour obtained by flipping each of the six coordinates, so the degree is six. Counting incidences gives \(2|E|=6|V|\), hence \(|E|=192\). Define \(\epsilon(x)=\sum_{r=1}^6x_r\pmod 2\). Flipping one coordinate changes \(\epsilon\), so every edge joins opposite parity classes. The map \(x\mapsto x\oplus e_1\) is a bijection between the two classes, hence each has 32 vertices.

For every subset \(S\subseteq\{1,\ldots,6\}\), define the Walsh character
\[
\chi_S(x)=(-1)^{\sum_{r\in S}x_r}.
\]
If \(A\) is the adjacency matrix, then
\[
(A\chi_S)(x)=\sum_{r=1}^6\chi_S(x\oplus e_r)
=(6-2|S|)\chi_S(x),
\]
because flipping coordinate \(r\) changes the sign exactly when \(r\in S\). The 64 characters form an orthogonal basis of functions on \(\{0,1\}^6\). Thus the spectrum of \(L=6I-A\) is \(2|S|\), with \(\binom 6j\) subsets of size \(j\). \(\square\)

**Corollary A.2 (heat trace and spectral zeta).** For the combinatorial vertex Laplacian,
\[
K(t)=\operatorname{Tr}(e^{-tL})=(1+e^{-2t})^6,
\]
and, omitting the zero eigenvalue,
\[
\zeta_L(s)=\sum_{j=1}^6\binom6j(2j)^{-s}.
\]

**Proof.** Sum \(e^{-t\lambda}\) over the eigenvalues with their multiplicities and apply the binomial theorem. The zeta expression is the corresponding finite sum over positive eigenvalues. \(\square\)

## A.2. The square-filled complex, cycle rank and Betti numbers

Let \(K^{(2)}_6\) be the cubical 2-skeleton: its cells are the vertices, edges and elementary coordinate squares of \(Q_6\), with no 3-cells attached.

**Theorem A.3 (cell counts and boundary-of-boundary).** The complex \(K^{(2)}_6\) has
\[
(N_0,N_1,N_2)=(64,192,240).
\]
For its integer cellular boundary maps
\[
B_1:C_1(K^{(2)}_6;\mathbb Z)\to C_0(K^{(2)}_6;\mathbb Z),\qquad
B_2:C_2(K^{(2)}_6;\mathbb Z)\to C_1(K^{(2)}_6;\mathbb Z),
\]
one has \(B_1B_2=0\).

**Proof.** A square is specified by choosing two varying coordinates (15 choices) and fixing the other four coordinates (16 choices), so \(N_2=\binom62 2^4=240\). The vertex and edge counts follow from Theorem A.1. Each oriented square has boundary equal to the alternating sum of its four oriented edges. Applying \(B_1\) gives the alternating sum of its four vertices, in which every vertex occurs once with each sign. Hence the boundary vanishes. This holds column by column, proving \(B_1B_2=0\) over the integers. \(\square\)

**Theorem A.4 (square boundaries span the graph cycle space).** Over \(\mathbb Z\), the subgroup generated by the boundaries of the elementary squares of \(Q_n\) is the full integral cycle lattice of its 1-skeleton. In particular, for \(n=6\),
\[
\operatorname{rank}B_1=63,\qquad
\operatorname{rank}B_2=129,
\]
and
\[
(\beta_0,\beta_1,\beta_2)(K^{(2)}_6)=(1,0,111).
\]

**Proof.** The graph \(Q_n\) is connected, so the image of \(B_1\) is the rank-\((2^n-1)\) subgroup of vertex 0-chains with total coefficient zero. Thus \(\operatorname{rank}B_1=2^n-1\), and the graph cycle lattice \(\ker B_1\) has rank
\[
n2^{n-1}-(2^n-1)=1+(n-2)2^{n-1}.
\]

It remains to show that every integral cycle is generated by square boundaries. We prove this by induction on \(n\). The assertion is immediate for \(n=1\), whose graph is a tree. Split \(Q_n\) into the two copies \(Q_{n-1}^{(0)}\) and \(Q_{n-1}^{(1)}\), according to the last coordinate, with one vertical edge joining each corresponding pair of vertices. Given an integral 1-cycle, use the boundary of each elementary square spanning a horizontal edge in the upper layer and its corresponding lower edge to replace that upper horizontal edge by the lower horizontal edge, adding only an integer combination of square boundaries. After all upper horizontal edges have been pushed into the lower layer, the resulting cycle has no horizontal edge in the upper layer. The cycle condition at each upper vertex then forces the coefficient of its unique vertical edge to vanish. The resulting cycle is supported entirely in the lower copy of \(Q_{n-1}\), and by induction is an integer sum of square boundaries there. Reversing the replacements proves the claim for \(Q_n\).

For \(n=6\), the graph cycle rank is \(192-64+1=129\). Since the square boundaries generate the cycle lattice, \(\operatorname{im}B_2=\ker B_1\), so \(\operatorname{rank}B_2=129\). The complex is connected, hence \(\beta_0=1\); the equality \(\operatorname{im}B_2=\ker B_1\) gives \(\beta_1=0\). There are no 3-cells in \(K^{(2)}_6\), so
\[
\beta_2=\dim C_2-\operatorname{rank}B_2=240-129=111.
\]
The graph cycle rank 129 is therefore not \(\beta_1\) of the square-filled 2-skeleton. \(\square\)

**Remark A.5 (full cube versus truncated skeleton).** The full six-cube is contractible. Its 3-cells and higher cells kill the second homology of the truncated 2-skeleton. The value \(\beta_2=111\) belongs only to the 2-skeleton with the 240 square faces attached and no 3-cells.

## A.3. Finite-dimensional weighted Hodge decomposition

**Theorem A.6 (weighted Hodge decomposition).** Let
\[
C^{k-1}\xrightarrow{d_{k-1}}C^k\xrightarrow{d_k}C^{k+1}
\]
be a finite-dimensional cochain complex, \(d_kd_{k-1}=0\), equipped with positive-definite inner products \(M_j\). Let
\[
\delta_k=M_{k-1}^{-1}d_{k-1}^{T}M_k,\qquad
\Delta_k=d_{k-1}\delta_k+\delta_{k+1}d_k.
\]
Then
\[
C^k=\operatorname{im}d_{k-1}\;\oplus_{M_k}\;
\ker\Delta_k\;\oplus_{M_k}\;\operatorname{im}\delta_{k+1},
\]
and the map \(\ker\Delta_k\to H^k=\ker d_k/\operatorname{im}d_{k-1}\) is an isomorphism.

**Proof.** By definition of the adjoint,
\[
\langle \Delta_k u,u\rangle_{M_k}
=\|\delta_k u\|_{M_{k-1}}^2+\|d_ku\|_{M_{k+1}}^2.
\]
Thus \(\Delta_k u=0\) if and only if \(d_ku=0\) and \(\delta_ku=0\). In a finite-dimensional inner-product space,
\[
C^k=\operatorname{im}d_{k-1}\oplus_{M_k}\ker\delta_k.
\]
Inside \(\ker\delta_k\), orthogonally decompose with respect to \(\operatorname{im}\delta_{k+1}\) and its orthogonal complement. Since \((\operatorname{im}\delta_{k+1})^{\perp_{M_k}}=\ker d_k\), the complement is exactly \(\ker d_k\cap\ker\delta_k=\ker\Delta_k\). This yields the displayed orthogonal decomposition. Every cohomology class has a unique representative orthogonal to \(\operatorname{im}d_{k-1}\), and that representative is both closed and coclosed, proving the isomorphism. \(\square\)

For \(K^{(2)}_6\), Theorem A.4 therefore gives harmonic dimensions \((1,0,111)\) for any chosen positive-definite cochain inner products. This topological dimension statement does not determine the nonzero Hodge eigenvalues; those depend on the masses \(M_k\).

## A.4. Cellular complement / Anti-Twin chain map

Write an oriented k-cell as \([x;I]\), where \(I\) is the ordered set of varying coordinate directions and the coordinates of x in I are zero; the remaining coordinates are fixed. Let \(c_I(x)\) complement only the fixed coordinates and leave the varying coordinates equal to zero. Define
\[
J_k[x;I]=(-1)^k[c_I(x);I].
\]

**Theorem A.7 (complement chain involution).** With the standard cubical orientation convention,
\[
B_kJ_k=J_{k-1}B_k,\qquad J_k^2=I.
\]

**Proof.** The coordinate-complement map is a cellular homeomorphism of the cube. On the tangent k-plane of each k-cell its derivative is \(-I_k\), so its orientation sign is \(\det(-I_k)=(-1)^k\), exactly the factor in the definition of \(J_k\). The cellular boundary is natural under cellular homeomorphisms: the image of the oriented boundary of a cell is the oriented boundary of its image. Hence \(\partial J_k=J_{k-1}\partial\), or \(B_kJ_k=J_{k-1}B_k\). Complementing the fixed coordinates twice returns the original cell, and the orientation factor squares to one, so \(J_k^2=I\). \(\square\)

The theorem is a finite cellular symmetry statement. It does not identify the involution with charge conjugation, antimatter, time reversal or a second physical spacetime sheet.

# Appendix B — Quaternionic and representation-theoretic prerequisites

## B.1. Unit quaternions and the double cover of SO(3)

**Theorem B.1 (unit quaternions).** The unit quaternions form a group isomorphic to \(SU(2)\).

**Proof.** Write a quaternion as \(q=a+bi+cj+dk\), with \(i^2=j^2=k^2=ijk=-1\), and conjugate \(\bar q=a-bi-cj-dk\). Direct multiplication gives \(q\bar q=\bar q q=a^2+b^2+c^2+d^2\). The norm is multiplicative:
\[
N(pq)=(pq)\overline{(pq)}=pq\bar q\bar p=N(q)p\bar p=N(p)N(q).
\]
Thus the unit quaternions form a group. The standard matrix representation
\[
a+bi+cj+dk\longmapsto
\begin{pmatrix}
a+bi & c+di\\
-c+di & a-bi
\end{pmatrix}
\]
is multiplicative, injective, and has determinant \(a^2+b^2+c^2+d^2\). Its image on \(N(q)=1\) is exactly the unitary \(2\times2\) matrices of determinant one, namely \(SU(2)\). \(\square\)

**Theorem B.2 (spin double cover).** The map
\[
\rho:SU(2)\to SO(3),\qquad \rho(q)v=qvq^{-1},
\]
where imaginary quaternions are identified with \(\mathbb R^3\), is a surjective homomorphism with kernel \(\{1,-1\}\). Hence \(SU(2)/\{\pm1\}\cong SO(3)\).

**Proof.** Conjugation preserves the imaginary subspace and the quaternion norm, so \(\rho(q)\) is orthogonal. It preserves orientation by continuity from the identity, hence lies in \(SO(3)\). Conjugation composition gives \(\rho(pq)=\rho(p)\rho(q)\). If \(\rho(q)\) is the identity, q commutes with every imaginary quaternion; the centre of the quaternion algebra consists of real scalars, and the only real unit quaternions are ±1. Thus the kernel is exactly \(\{\pm1\}\). Every rotation in \(SO(3)\) has an axis u and angle \(\theta\); the unit quaternion \(q=\cos(\theta/2)+u\sin(\theta/2)\) induces that rotation. Therefore \(\rho\) is onto. The first isomorphism theorem gives the quotient. \(\square\)

**Corollary B.3 (binary icosahedral group).** If \(I\subset SO(3)\) is the rotational icosahedral group of order 60, then its full inverse image \(2I=\rho^{-1}(I)\) has order 120 and fits into
\[
1\longrightarrow\{\pm1\}\longrightarrow 2I\longrightarrow I\longrightarrow1.
\]

**Proof.** The restriction of the surjective double cover to the finite subgroup I has exactly two preimages for each element, because every fibre of \(\rho\) is a coset of its two-element kernel. Hence \(|2I|=2|I|=120\), with the displayed exact sequence. \(\square\)

## B.2. Schur's lemma in the form used for the intertwiners

**Theorem B.4 (Schur).** Let V and W be finite-dimensional irreducible complex representations of a group G. A nonzero G-intertwiner \(T:V\to W\) is an isomorphism. If V=W, every G-endomorphism is a scalar multiple of the identity.

**Proof.** The kernel and image of an intertwiner are invariant subspaces. Irreducibility implies that a nonzero T has zero kernel and full image, hence is an isomorphism. For an endomorphism T of V, the characteristic polynomial has a complex root \(\lambda\). Then \(T-\lambda I\) has nontrivial kernel. This kernel is invariant; irreducibility forces it to be all of V, so \(T=\lambda I\). \(\square\)

The irreducibility hypotheses must be proved for each representation used in the Q6, 2I, D6 or spinorial applications. Schur's lemma cannot be applied merely because two matrices have matching dimensions or similar spectra.

## B.3. Curved Clifford relation from a coframe

**Theorem B.5 (coframe-induced Clifford relation).** Let \(\eta^{AB}\) be a fixed nondegenerate internal metric and let constant matrices \(\gamma^A\) satisfy
\[
\{\gamma^A,\gamma^B\}=2\eta^{AB}I.
\]
For an invertible coframe \(e_A{}^\mu\), define \(\Gamma^\mu=e_A{}^\mu\gamma^A\) and \(g^{\mu\nu}=e_A{}^\mu e_B{}^\nu\eta^{AB}\). Then
\[
\{\Gamma^\mu,\Gamma^\nu\}=2g^{\mu\nu}I.
\]

**Proof.** By bilinearity of the anticommutator and the fact that the coframe coefficients are scalars,
\[
\{\Gamma^\mu,\Gamma^\nu\}
=e_A{}^\mu e_B{}^\nu\{\gamma^A,\gamma^B\}
=2e_A{}^\mu e_B{}^\nu\eta^{AB}I
=2g^{\mu\nu}I.
\]
Invertibility of the coframe ensures that \(g\) is nondegenerate with the signature of \(\eta\). \(\square\)

This is a pointwise algebraic theorem. It does not construct a spin connection, a spin structure, a self-adjoint Dirac operator, or a continuum limit.




# Appendix C — Vesica geometry, barycentric moments, gradients and Liouville measure

## C.1. Equal-circle Vesica and the exact \(\sqrt3\) chord (T137)

Let two circles have radius \(R>0\) and centres \(O_1=(-R/2,0)\), \(O_2=(R/2,0)\). Their common chord is perpendicular to the centre line and bisects it. If \(P\) is either intersection, the right triangle with hypotenuse \(R\) and horizontal leg \(R/2\) gives
\[
\frac{|PQ|}{2}=\sqrt{R^2-(R/2)^2}=\frac{\sqrt3}{2}R,
\qquad |PQ|=\sqrt3R.
\]
Each boundary arc subtends angle \(2\pi/3\), hence the perimeter is \(4\pi R/3\). Each circular segment is a sector minus an equilateral triangle:
\[
A_{\rm seg}=\frac12R^2\frac{2\pi}{3}-\frac{\sqrt3}{4}R^2.
\]
Adding the two segments yields
\[
|\mathcal V|=R^2\left(\frac{2\pi}{3}-\frac{\sqrt3}{2}\right),
\quad
\frac{|\mathcal V|}{|PQ|^2}=\frac{2\pi}{9}-\frac{\sqrt3}{6},
\quad
\frac{P(\mathcal V)}{|PQ|}=\frac{4\pi}{3\sqrt3}.
\]
For a regular hexagon of side \(R\), the short diagonal subtending \(120^\circ\) is \(2R\sin60^\circ=\sqrt3R\), proving the shared chord length. This proves a metric correspondence only; it does not identify the Vesica domain with the hexagon or prove a Dirichlet-to-Neumann spectral identity.

## C.2. Two-circle positive-gradient / negative-barycentre duality (T098)

Let \(C_1,C_2\in\mathbb R^2\), \(r=|C_2-C_1|>0\), \(u=(C_2-C_1)/r\), and let \(u^\perp\) be the positive quarter-turn. Put
\[
M=\frac{C_1+C_2}{2},\qquad
P_\pm=M\pm\frac{\sqrt3r}{2}u^\perp.
\]
Then
\[
|P_\pm-C_1|^2=|P_\pm-C_2|^2
=\frac{r^2}{4}+\frac{3r^2}{4}=r^2.
\]
Thus the two equal-radius circles intersect at \(P_\pm\), and \(\Delta_\pm=\operatorname{conv}(C_1,C_2,P_\pm)\) are equilateral with opposite orientations and area \(\sqrt3r^2/4\).

The reflection across the line of centres is
\[
\mathcal R(x)=M+Q(x-M),\qquad Q=2uu^T-I.
\]
Since \(Qu=u\), \(Qu^\perp=-u^\perp\), it exchanges \(P_+\) and \(P_-\). The triangle centroid formula gives
\[
B_\pm=\frac{C_1+C_2+P_\pm}{3}
=M\pm\frac{r}{2\sqrt3}u^\perp,
\]
so \(B_+-B_-=ru^\perp/\sqrt3\) and \((B_++B_-)/2=M\).

For \(f\in C^1(\overline{\Delta_+})\), define the cell-average gradient
\[
\mathcal G_+[f]=|\Delta_+|^{-1}\int_{\Delta_+}\nabla f\,dA.
\]
The planar divergence theorem, applied to each component, yields
\[
\mathcal G_+[f]=|\Delta_+|^{-1}\int_{\partial\Delta_+}f n_+\,ds.
\]
For \(f_-=f\circ\mathcal R^{-1}\), the chain rule gives
\(\nabla f_-(x)=Q\nabla f(\mathcal R^{-1}x)\); changing variables by the isometry \(\mathcal R\) therefore gives \(\mathcal G_-[f_-]=Q\mathcal G_+[f]\). The sign of the oriented area is not inserted into the positive area average. This proves the geometric duality. It does not identify the gradient with a physical gauge or fluid field without a separate constitutive map.

## C.3. Dirichlet barycentres, covariance and quadrature remainder (T068–T070)

Let a nondegenerate planar triangle have vertices \(v_0,v_1,v_2\), area \(A_F\), diameter \(h_F\), and barycentric coordinates \(\lambda_i\). For positive parameters \(a_i\), set \(S=\sum_i a_i\) and normalize the density \(\prod_i\lambda_i^{a_i-1}\) on the triangle. The Dirichlet moment formula is
\[
\mathbb E\prod_i\lambda_i^{m_i}
=\frac{\Gamma(S)}{\Gamma(S+\sum_i m_i)}
\prod_i\frac{\Gamma(a_i+m_i)}{\Gamma(a_i)}.
\]
Taking first and second moments gives
\[
\mathbb E\lambda_i=\frac{a_i}{S},\qquad
C_{ij}=\operatorname{Cov}(\lambda_i,\lambda_j)
=\frac{a_i(S\delta_{ij}-a_j)}{S^2(S+1)}.
\]
Writing \(V\) for the matrix with vertex rows, the physical barycentre and covariance are
\[
c_{F,a}=V^T\frac aS,\qquad
\Sigma_{F,a}=V^TCV.
\]
Positive semidefiniteness follows because \(C\) is a covariance matrix; rank is at most two because the triangle lies in an affine plane. For \(a=(1,1,1)\), this reduces to the uniform centroid and
\[
\Sigma_F=\frac1{12}\sum_{i=0}^2(v_i-c_F)(v_i-c_F)^T.
\]

For \(g\in C^3(U)\) on a neighbourhood of the triangle, Taylor's theorem at \(c_{F,a}\) gives
\[
g(x)=g(c)+Dg(c)[x-c]+\frac12D^2g(c)[x-c,x-c]+r_3(x),
\quad |r_3(x)|\le\frac{h_F^3}{6}\sup_F\|D^3g\|_{op}.
\]
The linear term integrates to zero by the definition of the barycentre; the quadratic term integrates to \(D^2g(c):\Sigma_{F,a}/2\). Hence
\[
\int_Fg\,d\mu_{F,a}
=g(c_{F,a})+\frac12D^2g(c_{F,a}):\Sigma_{F,a}+R_{F,a},
\quad |R_{F,a}|\le\frac{h_F^3}{6}\sup_F\|D^3g\|_{op}.
\]
Quadratic polynomials are integrated exactly. This is a local cell theorem; it does not prove a global mesh limit or a Bernoulli expansion.

The shared barycentric tensor may be applied separately to a right/gauge scalar density and a left/fluid scalar density. Their Hessians and covariant derivatives remain distinct; the common covariance is geometry, not an identification of the sectors. In particular, a gauge gradient is a section of \(T^*F\otimes E_R\), whereas a fluid Bernoulli gradient is an ordinary tangent covector. Any contraction with a tangent anisotropy must respect both the internal gauge action and the tangent-frame action.

## C.4. Discrete Q6 gradient and resistance identities (T130)

For projected vertex positions \(x_v\in\mathbb R^2\), scalar samples \(f_v\), and positive edge weights, define at a vertex
\[
G_v=\sum_{w\sim v}\omega_{vw}(x_w-x_v)(x_w-x_v)^T,
\quad
b_v=\sum_{w\sim v}\omega_{vw}(x_w-x_v)(f_w-f_v).
\]
If \(G_v\) is positive definite, the least-squares gradient is \(G_v^{-1}b_v\). For affine \(f(x)=a^Tx+c\), each difference satisfies \(f_w-f_v=a^T(x_w-x_v)\), so \(b_v=G_va\) and the reconstructed gradient equals \(a\) exactly.

For quadrature points with weights \(w_i>0\), the weighted barycentre is \(x_c=\sum_iw_ix_i/\sum_iw_i\). The moment about \(c\) obeys
\[
M_c=\sum_iw_i(x_i-x_c)\times t_i
=M_o-(x_c-o)\times F_h,
\]
by expanding \(x_i-x_c=(x_i-o)-(x_c-o)\) and using \(F_h=\sum_iw_it_i\).

If local velocities are \(J_i\dot q\) and each drag tensor \(D_i\) is symmetric positive definite, then
\[
R_h=\sum_iw_iJ_i^TD_iJ_i=R_h^T,\qquad
\dot q^TR_h\dot q
=\sum_iw_i(J_i\dot q)^TD_i(J_i\dot q)\ge0.
\]
If the body block \(R_{bb}\) is positive definite, completing the square (equivalently, minimizing the quadratic dissipation over body velocity) gives the Schur complement \(R_{ss}-R_{sb}R_{bb}^{-1}R_{bs}\), which is positive semidefinite. These are identities for the declared local-drag model, not a proof of nonlocal Stokes resistance or hydrodynamic calibration.

## C.5. Liouville preservation and the distinct origins of one-half (T001, T010–T011)

On a symplectic manifold \((M,\omega)\), let \(X_H\) satisfy \(\iota_{X_H}\omega=-dH\). Since \(d\omega=0\), Cartan's formula yields
\[
\mathcal L_{X_H}\omega
=d(\iota_{X_H}\omega)+\iota_{X_H}d\omega
=-d^2H=0.
\]
For its local flow \(\Phi_t\), \(d(\Phi_t^*\omega)/dt=\Phi_t^*(\mathcal L_{X_H}\omega)=0\), hence \(\Phi_t^*\omega=\omega\) and
\[
\boxed{\Phi_t^*(\omega^n/n!)=\omega^n/n!.}
\]
The same proof applies to para-Kähler data only after the neutral metric, integrable para-complex structure, compatible closed nondegenerate two-form, and Hamiltonian vector field have been established. A bare involution \(J^2=I\) is insufficient.

The numerical coefficient \(1/2\) has several independent sources: (i) \(P_\pm=(I\pm J)/2\) for an involution; (ii) the antisymmetric tensor convention \(F=F_{\mu\nu}dx^\mu\wedge dx^\nu/2\); (iii) the quadratic Hamiltonian normalization; and (iv) the oscillator zero-point term. The Liouville volume instead uses \(1/n!\), equal to \(1/120\) for five canonical pairs. These constants must not be conflated. The five-pair Liouville law conserves \(d^5q\,d^5p\); the D5 Bergman density \(N(z)^{-5}\) follows from a separate metric determinant and requires an explicit Jacobian before the measures can be identified. T010 and T011 are duplicate formulations of the same conditional theorem, not independent evidence.

The separate polynomial \(f(x)=\tfrac12+\tfrac{x}{120}+\tfrac{x^2}{240}\) is retained as a distinct proposed coefficient law in the programme's working notes. It is not a corollary of Liouville's theorem, of the factor \(1/5!\), or of the projector identity. Its variable \(x\), domain, normalization and derivation must be tied to the exact source record before it can enter the proved dependency chain; no physical interpretation is assigned here.

# Appendix D — Maxwell fourth-moment obstruction and finite supersymmetric/Sakharov boundary

## D.1. No direct fourth-moment \(RFF\) term (S007)

Let \(R_{ijkl}\) be fully symmetric and \(F_{ij}=-F_{ji}\). Put \(S=R_{ijkl}F_{ij}F_{kl}\). Interchanging dummy indices \(i,j\) and using symmetry of \(R\) gives
\[
S=R_{jikl}F_{ji}F_{kl}=-R_{ijkl}F_{ij}F_{kl}=-S.
\]
Thus \(S=0\). This is an exact algebraic no-go, not a numerical cancellation. The fully symmetric fourth-moment residual cannot directly serve as a nonzero Riemann-type constitutive tensor in this contraction.

A valid intermediate candidate uses an independently specified symmetric trace-free tensor \(Q\), with \(A(Q)_{ij}=R_{ijkl}Q_{kl}\). Pair-trace-freeness of \(R\) implies \(A(Q)_{ii}=0\), and symmetry gives \(A(Q)_{ij}=A(Q)_{ji}\). Thus \(A(Q)\in\operatorname{Sym}_0(3)\). A constitutive ansatz \(Z_E=z_EI+g_EA(Q)\), \(Z_B=z_BI+g_BA(Q)\) is positive definite if \(|g_E|\|A(Q)\|_2<z_E\) and \(|g_B|\|A(Q)\|_2<z_B\). This is a candidate response model, not a derived Q6/Wilson prediction.

The full \(A_5\) and \(O_h\) groups cannot be identified: a nontrivial homomorphism from simple \(A_5\) to \(O_h\) would be injective, but \(60\) does not divide \(48\). After restriction to a common \(A_4\), the stated five-dimensional representations decompose as \(1'\oplus1''\oplus3\) on both sides. This establishes existence of an intertwiner only after the subgroup embeddings and representation actions are fixed; it does not make the intertwiner canonical or connection-preserving.

## D.2. Cubical supersymmetry and the exact finite supertrace (T102)

For the full six-cube, the number of \(k\)-cells is \(N_k=\binom6k2^{6-k}\), namely \((64,192,240,160,60,12,1)\). With the standard cubical boundary matrices \(B_k\), \(B_{k-1}B_k=0\). On \(\mathcal H=\oplus_{k=0}^6C_k\), set \(d=\oplus_kB_k^T\), \(Q=d+d^\dagger\), and \(H=Q^2\). Then \(Q^2=H\), \([H,Q]=0\), and \(\{(-1)^F,Q\}=0\), where \((-1)^F|_{C_k}=(-1)^k\).

The nonzero spectrum of \(H\) is paired between even and odd degree: if \(H\psi=\lambda\psi\), \(\lambda>0\), then \(Q\psi/\sqrt\lambda\) is a nonzero eigenvector of the same \(H\)-eigenvalue and opposite parity. Therefore all positive-eigenvalue contributions cancel in
\[
\operatorname{Str}(e^{-tH})=\sum_{k=0}^6(-1)^k\operatorname{Tr}_{C_k}(e^{-t\Delta_k}).
\]
The remaining zero modes are harmonic cochains, whose alternating dimension is the Euler characteristic. Since the cube is contractible, its Betti numbers are \((1,0,0,0,0,0,0)\), and
\[
\boxed{\operatorname{Str}(e^{-tH})=\chi([0,1]^6)=1.}
\]
At degree zero, the Q6 graph Laplacian has eigenvalues \(2m\) with multiplicities \(\binom6m\), so its ordinary heat trace is \(K_0(t)=(1+e^{-2t})^6\). This is not the graded supertrace.

## D.3. Sakharov boundary: what the finite proof does not give

For a continuum Laplace-type operator on a specified smooth four-dimensional background, a short-proper-time heat-kernel expansion has local coefficients; the coefficient involving scalar curvature can contribute to an Einstein–Hilbert term after a regulator and field content are specified. The finite cube supertrace above supplies neither a four-dimensional metric operator nor its continuum heat-kernel coefficients. In particular, it does not determine \(a_2\), a Newton constant, a cosmological constant, torsion couplings, or a physical supersymmetric multiplet.

The three objects must remain distinct: the Q6 graph/covariant operator and its heat trace; the 188-dimensional RGS geometric operator \(K_0\), which has negative eigenvalues and does not commute with the proposed 64/124 grading; and the algebraic candidate \(H=Q^2\) with its separately defined grading. Anti-Twin sheet exchange is not fermion parity. A physical induced-Cartan action requires the actual coframe and independent connection, field/ghost content, gauge fixing, throat/interface boundary conditions, regulator, and Seeley–DeWitt calculation. These are open workstreams, not consequences of the finite index.



## D.4. Finite Cartan link covariance: curvature and torsion remain distinct

Let an oriented edge \(v\to w\) carry a Lorentz link \(L_{vw}\) and a coframe vector \(E_{vw}\), with local frame changes \(h_v\) acting by
\[
L_{vw}'=h_vL_{vw}h_w^{-1},\qquad E_{vw}'=h_vE_{vw}.
\]
For an oriented triangular face \(f=(0,1,2)\), define
\[
H_f=L_{01}L_{12}L_{20},\qquad
\mathcal T_f=E_{01}+L_{01}E_{12}+L_{01}L_{12}E_{20}.
\]
Substitution of the edge transformation laws gives
\[
\begin{aligned}
H_f'&=(h_0L_{01}h_1^{-1})(h_1L_{12}h_2^{-1})(h_2L_{20}h_0^{-1})
=h_0H_fh_0^{-1},\\
\mathcal T_f'&=h_0E_{01}
+h_0L_{01}E_{12}
+h_0L_{01}L_{12}E_{20}
=h_0\mathcal T_f.
\end{aligned}
\]
Thus face holonomy is curvature data transforming by conjugation at the base vertex, while transported coframe closure is torsion data transforming as a vector at that vertex. They are not interchangeable. If \(L_{vw}=I\) and \(E_{vw}=x_w-x_v\), then \(\mathcal T_f=(x_1-x_0)+(x_2-x_1)+(x_0-x_2)=0\), the exact-coframe closure test. This finite covariance proof does not establish a continuum limit, a 3-cell Bianchi theorem for arbitrary base paths, or a variational field equation.

# Appendix E — A controlled Einstein–Cartan coframe variation

## E.1. Explicit fixed-state variation of the axial contact term

Use \(\eta_{ab}=\operatorname{diag}(-1,1,1,1)\), \(e=\det(e^a{}_\mu)>0\), \(g_{\mu\nu}=\eta_{ab}e^a{}_\mu e^b{}_\nu\), and hold the local orthonormal-frame components of the axial current \(J_5^a\) fixed during the explicit coframe variation. Let
\[
\mathcal L_{4f}=\alpha\,\eta_{ab}J_5^aJ_5^b,\qquad
S_{4f}=\int d^4x\,e\,\mathcal L_{4f}.
\]
For any invertible coframe, the determinant variation is
\[
\delta e=e\,\operatorname{tr}(e^{-1}\delta e)
=e\,e_a{}^\mu\delta e^a{}_\mu.
\]
Under the fixed-local-state prescription, \(\delta\mathcal L_{4f}=0\). Therefore
\[
\delta S_{4f}
=\int d^4x\,e\,\mathcal L_{4f}\,e_a{}^\mu\delta e^a{}_\mu.
\]
With the convention \(\delta S_m=\int d^4x\,e\,T^\mu{}_a\delta e^a{}_\mu\), this gives
\[
T^\mu{}_a\big|_{4f,\mathrm{explicit}}=e_a{}^\mu\mathcal L_{4f},
\qquad
T_{\mu\nu}^{(4f,\mathrm{explicit})}=g_{\mu\nu}\mathcal L_{4f}.
\]
This is the explicit fixed-state contribution only. If the spinor state, occupation numbers, current moments, or local-frame components respond to the coframe, their variations must be added. The result is not the complete on-shell Dirac stress tensor, a separately conserved fluid, or a cosmological equation of state.

The first-order Einstein–Cartan conventions used by the companion derivation keep \(e^a\) and \(\omega^{ab}\) independent:
\[
T^a=de^a+\omega^a{}_b\wedge e^b,\qquad
R^{ab}=d\omega^{ab}+\omega^a{}_c\wedge\omega^{cb}.
\]
The displayed contact-term variation does not replace the independent-connection variation, does not prove a Q6 discrete action principle, and does not close the PSU–Anti-Twin throat equations. Those remain separate proof obligations.


# Appendix F — Exact refinement, gauge covariance and curved Whitney defects

## F.1. Dyadic subdivision is a chain map (T055)

Let \(K\) be the cubical 2-skeleton of \([0,1]^6\), with 64 vertices, 192 edges and 240 square faces. Its midpoint subdivision \(K'\) has vertices in \(\{0,1,2\}^6\) with at most two midpoint coordinates, edges with at most one midpoint among the five fixed coordinates, and all four children of each parent square. Direct counting gives
\[
|K'_0|=\sum_{j=0}^2\binom6j2^{6-j}=496,\quad
|K'_1|=6\cdot2(2^5+5\cdot2^4)=1344,\quad
|K'_2|=\binom62\,2^4\,2^2=960.
\]
Define \(S_0\) by retaining each parent vertex, \(S_1\) by replacing each parent edge with its two oriented half-edges, and \(S_2\) by replacing each parent square with its four consistently oriented child squares. The boundary of the two half-edges is the terminal fine vertex minus the initial fine vertex, so \(B'_1S_1=S_0B_1\). In the boundary of the four child squares, each internal edge occurs twice with opposite orientations and cancels; the remaining eight half-edges are precisely the subdivision of the parent boundary. Hence \(B'_2S_2=S_1B_2\). These identities hold on each basis cell and therefore on all chains. They are exact integer chain-map identities for this midpoint subdivision; they do not identify this refinement with the separate Kathara/Krist-All construction.

## F.2. Exact gauge invariance and first variations of the Whitney gauge–fluid energy (T090)

Let \(B_1B_2=0\), let \(\theta\) be a nodal phase, \(a\) an edge connection, and \(q\) the charge. The covariant edge cochain is
\[
v=B_1^T\theta-qa,\qquad c=B_2^Ta-f_{\rm ext}.
\]
Under a nodal gauge parameter \(\chi\), set
\[
\theta'=\theta+q\chi,\qquad a'=a+B_1^T\chi.
\]
Then
\[
v'=B_1^T\theta+qB_1^T\chi-q(a+B_1^T\chi)=v,
\]
and
\[
c'=B_2^Ta+B_2^TB_1^T\chi-f_{\rm ext}=c,
\]
because \(B_2^TB_1^T=(B_1B_2)^T=0\). Thus any energy depending on \((\theta,a)\) only through \(v,c\), and gauge-invariant density terms, is exactly invariant.

For the quadratic phase/connection part
\[
E_{\theta,a}=\frac12v^TM_\rho v+
\frac1{2g^2}c^T A_f^{-1}c,
\]
where \(M_\rho\) is symmetric positive definite and \(A_f\) is the positive diagonal face-area matrix, variation gives
\[
\delta_\theta E=(B_1^T\delta\theta)^TM_\rho v
=\delta\theta^TB_1M_\rho v,
\]
and
\[
\delta_a E=(-q\delta a)^TM_\rho v+
\frac1{g^2}(B_2^T\delta a)^TA_f^{-1}c.
\]
Therefore
\[
\nabla_\theta E=B_1M_\rho v,\qquad
\nabla_a E=-qM_\rho v+\frac1{g^2}B_2A_f^{-1}c.
\]
These are exact finite-dimensional derivatives of the declared quadratic dependence. They do not prove a mesh limit, nonlinear fluid dynamics, or a calibrated seam constitutive law.

## F.3. Curvature is the covariant-complex defect (T157–T158)

On an oriented triangle \((i,j,k)\), let unitary edge transports satisfy \(U_{ji}=U_{ij}^{-1}\), and define
\[
(D_0^Au)_{ij}=u_j-U_{ij}u_i,\qquad
(D_1^Ac)_{ijk}=U_{ji}c_{ij}+U_{ki}c_{jk}+c_{ki}.
\]
Substituting the edge differences and cancelling the base-vertex terms gives
\[
(D_1^AD_0^Au)_{ijk}
=(U_{ji}-U_{ki}U_{jk})u_j
=(1-H_{ijk})U_{ji}u_j,
\quad H_{ijk}=U_{ij}U_{jk}U_{ki}.
\]
The final equality is the same ordered holonomy convention as the source definition. Thus \(D_1^AD_0^A\) vanishes in the flat-holonomy case \(H_{ijk}=1\), but is generally nonzero in a curved connection. A covariant derivative sequence with nonzero curvature is not a cochain complex; imposing \(D_1^AD_0^A=0\) would erase the curvature being modelled.

T158 supplies an interior pullback connection and path-transported Whitney masses. Its reported order-8/order-12 mass quadrature agreement is numerical, not an exact integration theorem. T159 refines the fixed parent normal map on factors \(m=1,2,3,4\); the lowest generalized Hodge-0 eigenvalue triplet changes from approximately \(2.28897\) to \(2.37156\). This is observed stabilization on four meshes, not a spectral-convergence proof.

T160 evaluates the local covariant Whitney commutator with the derivative of the interior path transports included. Its centred-difference estimate is stable across three step sizes, but remains a numerical diagnostic. T162 reports surface-RMS values
\[
0.375602027,\quad0.192179908,\quad0.128823249,\quad0.096858272
\]
for \(m=1,2,3,4\), respectively; the products \(mC_m\) are approximately constant and the observed orders are close to one. This supports an \(O(m^{-1})\) empirical scaling for the specified diagnostic and fixed parent normal map. It is not a uniform analytic bound, a commuting-projection theorem, Mosco convergence, or a curved-FEEC spectral limit. In particular, the defect must not be hidden by importing the flat FEEC commuting theorem.



## C.6. Six-state Vesica hexagon, antipodal projectors and mixing (T142)

Let \(\omega=e^{2\pi i/3}\) and \(\mathcal H=\{\pm1,\pm\omega,\pm\omega^2\}\). On \(\ell^2(\mathcal H)\), define \(J\delta_z=\delta_{-z}\). Then \(J^\dagger=J\), \(J^2=I\), and
\[
P_\pm=\frac{I\pm J}{2}
\]
are orthogonal projectors of rank three. For \(z_0=1,z_1=\omega,z_2=\omega^2\), the vectors \(e_k^\pm=(\delta_{z_k}\pm\delta_{-z_k})/\sqrt2\) form orthonormal bases of the two eigenspaces.

Let \(X\) and \(Y\) multiply by \(\operatorname{Re}z\) and \(\operatorname{Im}z\), respectively. They are Hermitian, \(X^2+Y^2=I\), and \(JXJ=-X\), \(JYJ=-Y\). Direct evaluation on the three representatives gives
\[
[P_-XP_+]_{-+}=\operatorname{diag}(1,-1/2,-1/2),\qquad
[P_-YP_+]_{-+}=\operatorname{diag}(0,\sqrt3/2,-\sqrt3/2).
\]
Thus the even-to-odd block ranks are exactly 3 and 2. This is a finite-dimensional geometric mixing operator; it does not by itself identify the two parity spaces with physical PSU and Anti-Twin sectors.

## C.7. Embedding the six-state Vesica into Q6 (T143)

Adopt the archive-documented RGS involution \(p(g)=g\oplus7\) on the 64 vertex labels. The three Vesica pairs are \((2,5),(3,4),(9,14)\). Define an isometry \(\iota:\mathbb C^6\to\mathbb C^{64}\) by
\[
\iota\delta_1=e_3,\quad \iota\delta_\omega=e_5,\quad
\iota\delta_{\omega^2}=e_9,\quad
\iota\delta_{-1}=e_4,\quad
\iota\delta_{-\omega}=e_2,\quad
\iota\delta_{-\omega^2}=e_{14}.
\]
The six images are distinct orthonormal coordinate vectors, so \(\iota^\dagger\iota=I_6\). The partner relations give \(J_{\rm RGS}\iota=\iota J_6\), where \(J_6\) exchanges each point with its antipode. For the six-state coordinate multipliers \(X,Y\), define \(\widetilde X_0=\iota X\iota^\dagger\), \(\widetilde Y_0=\iota Y\iota^\dagger\), and \(\Pi=\iota\iota^\dagger\). Then
\[
\widetilde X_0^2+\widetilde Y_0^2=\Pi,\qquad
J_{\rm RGS}\widetilde X_0J_{\rm RGS}=-\widetilde X_0,\qquad
J_{\rm RGS}\widetilde Y_0J_{\rm RGS}=-\widetilde Y_0.
\]
The right-hand side is the rank-six image projector, not \(I_{64}\). The orthogonal complement has dimension 58. These identities are exact conditional on the adopted involution \(p(g)=g\oplus7\); its extraction from the archived RGS coordinate matrices is documented but not independently replayed in this theorem. The 29-angle diagonal extension is a family within a diagonal ansatz, not a canonical extension or a classification of all extensions.

## C.8. Pair covariance and the two distinct antipodes (T069)

For a fixed-point-free involution \(a\) on 64 labels, choose one representative from each pair and write \(m_i=(X_i+X_{a(i)})/2\), \(d_i=(X_i-X_{a(i)})/2\). A uniformly chosen pair and an independent symmetric sign give \(X=m_i+\sigma d_i\). The law of total covariance yields
\[
\operatorname{Cov}(X)=\frac1{32}\sum_i d_id_i^T
+\frac1{32}\sum_i(m_i-\bar m)(m_i-\bar m)^T.
\]
For Walsh characters \(\chi_S(v)=(-1)^{v\cdot S}\), a bit flip \(a_r(v)=v\oplus r\) acts by
\[
\chi_S(a_r(v))=(-1)^{\operatorname{popcount}(r\mathbin{\&}S)}\chi_S(v).
\]
The canonical graph antipode is \(r=63\); the archived RGS coordinate inversion is \(r=7\). They are different maps and induce different Walsh parity sectors. A point-cloud covariance, a paired covariance and the within-triangle covariance of C.3 are distinct measures; no equality among them follows without an explicit pushforward map and normalization.



# Appendix G — Wilson fibre, annihilator torus, D5 volume and limiting criteria

## G.1. Positive Wilson fibre sum and Fourier–Haar identity (T005)

Let \(C\in\mathbb Z^{129\times192}\) be the integral cycle basis, \(K_{\mathbb Z}\) the saturated rank-124 kernel of the selected rational five-mode map, and \(L=K_{\mathbb Z}C\subset\mathbb Z^{192}\). For \(\beta>0\), set
\[
w_\beta(n)=\prod_{e=1}^{192}\frac{I_{|n_e|}(\beta)}{I_0(\beta)},\qquad
W_\beta([c])=\sum_{k\in K_{\mathbb Z}}w_\beta((c+k)C).
\]
The Bessel generating function gives
\[
\frac{e^{\beta\cos x}}{I_0(\beta)}
=\sum_{m\in\mathbb Z}\frac{I_{|m|}(\beta)}{I_0(\beta)}e^{imx}.
\]
All coefficients are positive, and the sum of their absolute values is
\[
\sum_{m\in\mathbb Z}\frac{I_{|m|}(\beta)}{I_0(\beta)}
=\frac{e^\beta}{I_0(\beta)}<\infty.
\]
Taking the product over 192 edges yields an absolutely and uniformly convergent Fourier series on \(\mathbb T^{192}\),
\[
f_\beta(x)=\prod_e\frac{e^{\beta\cos x_e}}{I_0(\beta)}
=\sum_{n\in\mathbb Z^{192}}w_\beta(n)e^{in\cdot x}.
\]
Since a fibre is a subset of \(\mathbb Z^{192}\), its sum is bounded by the full coefficient sum \((e^\beta/I_0(\beta))^{192}\); hence it converges absolutely. It is strictly positive because it contains positive terms, including \(k=0\), and is independent of the representative by the translation \(k\mapsto k+k_0\).

Define the annihilator
\[
H_L=\{x\in\mathbb T^{192}:\ell\cdot x=0\pmod{2\pi}\ \text{for all }\ell\in L\}.
\]
Orthogonality of compact-group characters gives
\[
\int_{H_L}e^{i(n-cC)\cdot x}\,d\mu_{H_L}(x)
=\begin{cases}1,&n-cC\in L,\\0,&n-cC\notin L.\end{cases}
\]
Termwise integration of the absolutely convergent Fourier series therefore yields
\[
\boxed{
W_\beta([c])=\int_{H_L}f_\beta(x)e^{-i(cC)\cdot x}\,d\mu_{H_L}(x).
}
\]
This is the exact 68-dimensional annihilator-torus representation; it does not yet reduce the integral to five variables.

## G.2. The effective gauge quotient is a 5-torus (T006)

Let \(D_0\in\mathbb Z^{64\times192}\) be the vertex-edge incidence matrix. Since Q6 is connected, \(\operatorname{rank}D_0=63\), and its integral cycle lattice \(Z_1=\ker D_0\) has rank 129. Let \(G=\operatorname{im}D_0^T\subset\mathbb T^{192}\) be the vertex gauge subgroup. Since every \(\ell\in L\) is a cycle, \(G\subset H_L\).

For a closed subgroup \(H\subset\mathbb T^{192}\), write \(H^\perp\subset\mathbb Z^{192}\) for its character annihilator. By construction,
\[
H_L^\perp=L,\qquad G^\perp=Z_1.
\]
The character group of the compact quotient is consequently
\[
(H_L/G)^\wedge=G^\perp/H_L^\perp=Z_1/L.
\]
The cycle basis identifies \(Z_1/L\cong\mathbb Z^{129}/K_{\mathbb Z}\). The five-mode map \(P:\mathbb Z^{129}\to\mathbb Q^5\) has kernel \(K_{\mathbb Z}\), so the first isomorphism theorem gives
\[
\mathbb Z^{129}/K_{\mathbb Z}\cong P(\mathbb Z^{129}).
\]
This image is a finitely generated torsion-free abelian group of rank five, hence isomorphic to \(\mathbb Z^5\). By compact Pontryagin duality,
\[
\boxed{H_L/G\cong\mathbb T^5.}
\]
The unreduced annihilator has dimension 68 and the gauge subgroup dimension 63; their quotient has dimension five. The exact integer quotient has no finite torsion factor. The corresponding Wilson coefficient is a Fourier coefficient of the gauge-averaged function on this effective torus, not an integral of the unaveraged function treated as gauge invariant.

## G.3. Gauge-averaged Fourier series (T007)

Average \(f_\beta\) over \(G\):
\[
\bar f_\beta(x)=\int_G f_\beta(x+g)\,d\mu_G(g).
\]
Substituting its absolutely convergent Fourier series and using character orthogonality,
\[
\int_Ge^{in\cdot g}\,d\mu_G(g)
=\int_{\mathbb T^{64}}e^{i(D_0n)\cdot\theta}\,d\theta
=\mathbf1_{\{D_0n=0\}},
\]
shows that
\[
\bar f_\beta(x)=
\sum_{n\in Z_1}w_\beta(n)e^{in\cdot x}.
\]
The series remains absolutely and uniformly convergent because
\(\sum_{n\in Z_1}w_\beta(n)\leq\sum_{n\in\mathbb Z^{192}}w_\beta(n)<\infty\).
On \(H_L/G\), characters that differ by \(L\) coincide. Grouping them gives
\[
\bar f_\beta([x])=
\sum_{[n]\in Z_1/L}W_\beta([n])e^{in\cdot x}.
\]
The coefficient of each class is precisely the complete positive fibre sum. Thus the exact five-torus reduction is a Fourier-series statement after gauge averaging; it is not a five-variable integral of the raw product-cosine function.

## G.4. The D5 Bergman density is geometric, not a Liouville consequence (T002)

On
\[
D_5=\{z\in\mathbb C^5:N(z)>0,\ |z^Tz|<1\},\qquad
N=1-2z^\dagger z+|z^Tz|^2,
\]
let \(s=z^\dagger z\), \(t=z^Tz\). Direct differentiation gives
\[
N_i=-2\bar z_i+2z_i\bar t,\qquad
N_{i\bar j}=-2\delta_{ij}+4z_i\bar z_j.
\]
For \(g_{i\bar j}=-5\partial_i\partial_{\bar j}\log N\),
\[
g_{i\bar j}=-\frac5{N^2}(NN_{i\bar j}-N_iN_{\bar j}).
\]
Writing \(U=(z,\bar z)\), the rank-two determinant reduction (matrix determinant lemma) gives
\[
\det(NN_{i\bar j}-N_iN_{\bar j})=(-2N)^5.
\]
Indeed the reduced \(2\times2\) determinant is one after using \(N=1-2s+|t|^2\). Hence
\[
\boxed{\det(g_{i\bar j})=\frac{10^5}{N^5}.}
\]
With \(dV_g=2^5\det(g)\,d^{10}z\),
\[
dV_g=N^{-5}d\mu_0,\qquad d\mu_0=20^5d^{10}z.
\]
For \(z=(q+ip)/\sqrt2\), \(d^{10}z=2^{-5}d^5q\,d^5p\), so \(d\mu_0=10^5d\mu_L\) under this coordinate normalization. This proves the geometric density. It does not show that the Wilson measure pushes forward to it.

## G.5. Atomic finite marginal no-go and the weak-convergence criterion (T003, T008)

Let \(\mathcal F\) be a countable flux space with positive finite total weight \(Z\), and \(\Pi:\mathcal F\to D_5\) any deterministic map. The normalized push-forward is
\[
\mu_\Pi=\Pi_*\left(Z^{-1}\sum_{n\in\mathcal F}w(n)\delta_n\right)
=\sum_{y\in\Pi(\mathcal F)}a_y\delta_y.
\]
Its support is countable. A countable subset of \(\mathbb R^{10}\) has Lebesgue measure zero, so \(\mu_\Pi\) cannot equal a nonzero measure absolutely continuous with density \(N^{-5}\) on a region of positive volume. Summing all weights in a fibre changes \(a_y\), not the countability of the support. This excludes exact finite-scale equality, not weak convergence of a sequence of atomic measures.

For a compact \(K\subset D_5\), let \(\nu\) be the normalized Bergman target measure on \(K\), \(\mu_k\) the normalized candidate measures, and \(P_k\) a measurable partition of \(K\) with maximum cell diameter \(\delta_k\). Let \(p_{kj}\) and \(q_{kj}\) be the cell masses of \(\mu_k\) conditioned on \(K\) and of \(\nu\), respectively. Put
\[
E_k=\sum_j|p_{kj}-q_{kj}|,\qquad
\ell_k=\mu_k(D_5\setminus K).
\]
Replacing a 1-Lipschitz test function on each cell by its value at a representative changes each integral by at most \(\delta_k\); the discrete mass mismatch contributes at most \(\operatorname{diam}(K)E_k/2\), and the outside mass contributes at most \(2\ell_k\). Therefore
\[
d_{\rm BL}(\mu_k,\nu)
\leq 2\delta_k+\frac{\operatorname{diam}(K)}2E_k+2\ell_k.
\]
If all three quantities tend to zero, then \(\mu_k\Rightarrow\nu\). This is a sufficient criterion only. The Q6 Wilson construction still needs a refinement family, maps into \(D_5\), a derived normalized measure, a tail bound and verification that \(\delta_k,E_k,\ell_k\to0\).

## G.6. Conditional Gaussian fibre form (T009)

Let \(C\in\mathbb R^{m\times n}\), \(R\in\mathbb R^{r\times m}\), \(A=RC\), and assume \(\operatorname{rank}C=m\), \(\operatorname{rank}A=r\). Let
\[
P_\perp=I-A^T(AA^T)^{-1}A
\]
be the orthogonal projection onto \(\operatorname{row}(A)^\perp\). For \(x=cC\), minimizing \(\|x+tA\|^2\) over \(t\in\mathbb R^r\) gives \(xP_\perp x^T\). Thus the effective quadratic form on the quotient is \(Q_{\rm eff}=CP_\perp C^T\).

Since \(P_\perp=P_\perp^T=P_\perp^2\),
\[
\operatorname{rank}(CP_\perp C^T)=\operatorname{rank}(CP_\perp).
\]
The row space of \(A\) is contained in the row space of \(C\), and the kernel of \(P_\perp\) restricted to \(\operatorname{row}(C)\) is exactly \(\operatorname{row}(A)\). Rank–nullity therefore gives
\[
\boxed{\operatorname{rank}(CP_\perp C^T)=\operatorname{rank}C-\operatorname{rank}A=m-r.}
\]
For the Q6 ranks \(129\) and \(124\), this is five, provided those exact ranks are certified for the selected matrices. The Gaussian integral along the continuous fibre is an exact Gaussian identity, but replacing the integer theta sum by that integral requires uniform Bessel asymptotics and tail/Poisson-summation control. The resulting Gaussian is not automatically a D5 Bergman measure.

## G.7. Fixed-spatial-lattice temporal Wilson limit (T001)

Fix a finite graph with \(M\) edges, spatial spacing \(a_s>0\), coupling \(g^2>0\), and temporal spacing \(a_t\downarrow0\). Put \(\beta_t=a_s^4/(g^2a_t)\) and
\[
r_{a_t}(n)=\prod_{e=1}^M\frac{I_{|n_e|}(\beta_t)}{I_0(\beta_t)}.
\]
For each fixed integer \(k\), the fixed-order Bessel asymptotic is
\[
\frac{I_k(\beta)}{I_0(\beta)}
=1-\frac{k^2}{2\beta}+O(\beta^{-2}).
\]
Since \(M\) is finite,
\[
-\frac1{a_t}\log r_{a_t}(n)
\longrightarrow
\frac{g^2}{2a_s^4}\sum_en_e^2=:\mathcal E(n).
\]
Consequently \(r_{a_t}(n)^{\lfloor t/a_t\rfloor}\to e^{-t\mathcal E(n)}\) pointwise. Also \(0<I_k(\beta)\leq I_0(\beta)\), so these diagonal multipliers lie in \([0,1]\). For any \(\psi\in\ell^2(\mathbb Z^E)\), the squared norm of the difference is a counting-measure sum dominated by \(4|\psi(n)|^2\). Dominated convergence proves strong convergence to \(e^{-tH_E}\), with \(H_E\) the diagonal electric Hamiltonian. The same proof holds on any invariant Gauss-law subspace. This is a temporal limit at fixed spatial lattice, not a spatial continuum or interacting non-Abelian limit.



# Appendix H — IVM geometry, Lorentzian cut-and-project carrier, spin lift and manifold obstruction

## H.1. Golden cut-and-project window as a zonotope (T161)

Let \(P_\perp:\mathbb R^6\to\mathbb R^3\) be the internal projection of the orthogonal golden \(3+3\) frame, and let \(g_i=P_\perp e_i/2\). The image of the centred six-cube is exactly
\[
W=P_\perp([-\tfrac12,\tfrac12]^6)
=\left\{\sum_{i=1}^6t_ig_i:-1\leq t_i\leq1\right\}
=[-g_1,g_1]\oplus\cdots\oplus[-g_6,g_6].
\]
This is a three-dimensional zonotope. If every triple of generators is linearly independent, the standard general-position count for a 3D zonotope with six generators gives 32 vertices, 60 edges and 30 parallelogram facets. For the stated golden frame, general position is numerically audited; the exact Minkowski-sum identity does not depend on that numerical test. In the icosahedral golden configuration the facets are rhombi, giving the rhombic triacontahedron.

The 64 cube corners project to 64 points
\[
X_\perp(q)=\sum_{i=1}^6(2q_i-1)g_i,\qquad q\in\{0,1\}^6,
\]
with exact antipodal relation \(X_\perp(\mathbf1-q)=-X_\perp(q)\). These are projected cube-corner images, not 64 extreme vertices of the zonotope. The 32+32 parity bipartition of Q6 and the 32 antipodal pairs are different partitions.

The IVM/FCC vector equilibrium is a separate symmetry sector: its six independent directions form a cubic \(O_h\)-symmetric tight frame, while the golden zonotope has icosahedral \(I_h\) symmetry. The identity \(NN^T=2I_3\) for the IVM frame does not identify its generators with the golden \(g_i\). No adjacency-, metric-, or group-preserving Q6-to-64-tetrahedron identification is proved here.

## H.2. A finite Lorentzian four-coordinate projection (T163)

Let \(P_\parallel,P_\perp\) be the golden orthogonal \(3+3\) projections, with
\[
P_\parallel P_\parallel^T=I_3,\quad
P_\perp P_\perp^T=I_3,\quad
P_\parallel P_\perp^T=0.
\]
Choose the declared unit internal direction \(\widehat c=(1,1,2)/\sqrt6\) and define
\[
\Pi_4=
\begin{pmatrix}
\widehat c^TP_\perp\\
P_\parallel
\end{pmatrix}\in\mathbb R^{4\times6}.
\]
The first row has unit norm and is orthogonal to the three physical rows, so \(\Pi_4\Pi_4^T=I_4\). For \(q\in\{0,1\}^6\), set \(X_4(q)=\Pi_4(q-\tfrac12\mathbf1)\) and declare \(\eta=\operatorname{diag}(1,-1,-1,-1)\). This defines a finite affine Lorentzian coordinate carrier. The choice of \(\widehat c\) is a reproducible internal-axis choice, not a time direction selected by Q6 dynamics or field equations.

The six-cube has 60 coordinate 4-faces and 160 coordinate 3-faces. Every 3-face is contained in exactly three 4-faces: a 3-face fixes three coordinates, and freeing any one of them gives a distinct incident 4-face. Thus the raw 4-skeleton has three top-dimensional cells incident at each codimension-one 3-face. This is a branched 4-complex, not a 4-manifold. The 4-by-4 minors of the chosen projection are reported nonzero in the numerical audit; this establishes nondegeneracy of each individual projected 4-face at the checked precision, not global injectivity or absence of overlaps between distinct projected cells.

Each coordinate 4-cube can be triangulated into \(4!=24\) Freudenthal 4-simplices using a global order of its free axes, giving 1440 simplices. The common-axis order makes the combinatorial subdivision agree on shared coordinate faces. Nondegenerate projected simplex volumes and Lorentzian Gram determinants are numerical certificates for the selected frame, not a continuum theorem.

## H.3. Exact obstruction to treating the raw 4-skeleton as spacetime (T166, T170)

At any cube vertex, the link in the raw cubical 4-skeleton is the 3-skeleton of the 5-simplex:
\[
\operatorname{Lk}_K(v)=(\Delta^5)^{(3)},\qquad
(f_0,f_1,f_2,f_3)=(6,15,20,15).
\]
In the full 5-simplex, exactness gives \(\ker\partial_3=\operatorname{im}\partial_4\). The group \(C_4(\Delta^5)\) has rank six and \(\partial_5:C_5\to C_4\) has rank one, so \(\operatorname{rank}\operatorname{im}\partial_4=5\). Truncating at dimension three removes \(\partial_4\), hence
\[
H_3(\operatorname{Lk}_K(v);\mathbb Z)\cong\mathbb Z^5.
\]
A vertex link in a PL 4-manifold must be \(S^3\), or a 3-ball at a boundary vertex. The link above is neither. This is a local PL obstruction.

There is also a global integral-homology obstruction. The raw cubical 4-skeleton \(K=I^6_{(4)}\) has chain-group ranks
\[
(C_0,C_1,C_2,C_3,C_4)=(64,192,240,160,60).
\]
The full six-cube is contractible, so its cellular chain complex is exact in positive degrees. Successive rank-nullity gives
\[
\operatorname{rank}\partial_1=63,\quad
\operatorname{rank}\partial_2=129,\quad
\operatorname{rank}\partial_3=111,\quad
\operatorname{rank}\partial_4=49,\quad
\operatorname{rank}\partial_5=11.
\]
The truncated 4-skeleton has no 5-cells, so
\[
H_4(K;\mathbb Z)=\ker\partial_4\cong\mathbb Z^{60-49}
=\mathbb Z^{11},
\]
and its lower positive homology vanishes. A connected compact 4-manifold has top integral homology rank at most one (rank zero with boundary or when closed nonorientable, rank one when closed orientable). Therefore no connected compact 4-manifold can be homotopy equivalent to this raw 4-skeleton. Any successful manifold resolution must change its homotopy type and repair all vertex links; ordinary subdivision cannot remove the obstruction while preserving PL type.

## H.4. A distinct 4-manifold carrier for the Q6 square spine (T167–T168)

The Q6 square 2-skeleton \(X=Q_6^{(2)}\) has \(\pi_1(X)=0\), \(H_2(X;\mathbb Z)\cong\mathbb Z^{111}\), and Euler characteristic 112. Choose a spanning tree of the Q6 graph. Its 63 edges are tree edges; the remaining 129 edges give free generators for the graph's fundamental group. Each of the 240 coordinate squares determines a closed word in these generators by reading its four oriented edges and cancelling tree paths. Fixing a root, breadth-first traversal and lexicographic neighbour order makes these attaching words deterministic.

A compact smooth 4-dimensional handlebody can be built from one 0-handle, 129 1-handles and 240 2-handles attached along a disjoint framed link in the connected 3-manifold boundary of the 1-handlebody. The link components represent the 240 square attaching words. The resulting handle spine is homotopy equivalent to \(X\). The integer framings are additional choices: the combinatorial words determine free homotopy classes, not embeddings or canonical normal framings.

This is a manifold thickening of the square 2-skeleton only. It does not carry the 160 triple 3-faces or 60 four-cells of the raw 4-skeleton automatically. It is therefore a different carrier, not a resolution preserving the full 4-skeleton.

## H.5. Spin(6), Lorentzian Spin(1,3), and the chiral sheet lock (T147–T148, T165)

The six Pauli-tensor matrices
\[
\begin{aligned}
\Gamma_1&=\sigma_1\otimes I\otimes I,&
\Gamma_2&=\sigma_2\otimes I\otimes I,\\
\Gamma_3&=\sigma_3\otimes\sigma_1\otimes I,&
\Gamma_4&=\sigma_3\otimes\sigma_2\otimes I,\\
\Gamma_5&=\sigma_3\otimes\sigma_3\otimes\sigma_1,&
\Gamma_6&=\sigma_3\otimes\sigma_3\otimes\sigma_2
\end{aligned}
\]
satisfy \(\{\Gamma_I,\Gamma_J\}=2\delta_{IJ}I_8\). The chirality matrix \(\Gamma_*=i\Gamma_1\cdots\Gamma_6\) is Hermitian, squares to \(I_8\), and anticommutes with every \(\Gamma_I\); its two projectors have rank four. The plane-rotation lift
\[
S_{IJ}(\theta)=\exp(-\tfrac\theta2\Gamma_I\Gamma_J)
\]
implements the corresponding vector rotation by conjugation and satisfies \(S_{IJ}(2\pi)=-I_8\), \(S_{IJ}(4\pi)=I_8\). This is the finite \(\operatorname{Spin}(6)\) representation identity. The \(3+3\) restriction gives bi-spinor representations \((\mathbf2,\mathbf2)\) on each chiral module; it does not identify the internal \(SU(2)\) with time rotations.

For Lorentzian signature, represent \(x=(t,\mathbf x)\) by the Hermitian matrix \(X(x)=tI+\mathbf x\cdot\sigma\). Then
\[
\det X(x)=t^2-|\mathbf x|^2=x^T\eta x.
\]
For \(A\in SL(2,\mathbb C)\), \(X\mapsto AXA^\dagger\) preserves the determinant and induces \(\Lambda(A)^T\eta\Lambda(A)=\eta\). If the action fixes every Hermitian matrix, then (A) commutes with every Hermitian matrix, so (A) is scalar; (det A=1) gives the kernel \(\{\pm I\}\). The derivative identifies the six-real-dimensional Lie algebra \(\mathfrak{sl}_2(\mathbb C)\) with \(\mathfrak{so}(1,3)\). The image is therefore an open connected subgroup of the connected identity component \(SO^+(1,3)\), hence is all of it. Thus this action is the standard double cover. This is the Lorentzian spin representation; it does not supply a spin structure on a non-manifold branched carrier.

On the doubled sheet space, let \(J_{\rm AT}=I\otimes\tau_1\), \(Q=q_0\tau_3\), and \(\mathscr C_{RL}=\gamma^5\otimes\tau_3\). Then \(J_{\rm AT}^2=I\), \(J_{\rm AT}QJ_{\rm AT}^{-1}=-Q\), and
\[
P_{\rm lock}=\frac{I+\mathscr C_{RL}}2
\]
projects onto \((P_R\mathcal S\otimes\mathcal H_+)\oplus(P_L\mathcal S\otimes\mathcal H_-)\). This is an exact finite projector identity. Bare sheet exchange swaps locked and anti-locked subspaces; parity combined with sheet exchange preserves the locked subspace. The proposed continuous relative \(U(1)\), the physical interpretation as a right/left fluid, and mass generation remain conditional. The validated symmetry is the discrete \(Z_2\) exchange, not a proven local sheet gauge symmetry.

## H.6. The bare Q6 Clifford graph operator has no low-energy Dirac cone (T149)

For each coordinate direction \(i\), let \(T_i\) be the partial shift on \(\mathbb C^{64}\) and \(K_i=T_i-T_i^\dagger\). The 32 disjoint edges in direction \(i\) give \(K_i^\dagger=-K_i\), \(K_i^2=-I\), and the coordinate shifts commute. With the Hermitian \(\operatorname{Cl}(6)\) matrices above, set
\[
D_{Q6}=\frac12\sum_{i=1}^6K_i\otimes\Gamma_i.
\]
The Clifford anticommutator removes all mixed terms:
\[
D_{Q6}^2
=\frac14\sum_iK_i^2\otimes I
+\frac14\sum_{i<j}K_iK_j\otimes
(\Gamma_i\Gamma_j+\Gamma_j\Gamma_i)
=-\frac32I_{512}.
\]
Therefore \(iD_{Q6}\) has only eigenvalues \(\pm\sqrt{3/2}\), each with multiplicity 256; there are no zero modes and no low-energy Dirac cone in this identity-link operator. Restoring a lattice scale rescales the gap but does not create a massless branch. This is a diagnostic baseline, not a no-go theorem for every modified Q6 operator.

Nielsen–Ninomiya applies under hypotheses involving an infinite periodic lattice, locality, translation invariance and a continuous Brillouin torus. The finite graph Q6 is not a counterexample and does not evade the theorem. A proposed refinement sequence must identify which hypotheses hold or fail in its limit; a single finite graph cannot establish an undoubled chiral continuum fermion.

## H.7. Finite Lorentzian Cartan links on the branched carrier (T169)

Use the T163 affine coframe increment \(\theta_e=X_4(h)-X_4(g)\). For an edge in coordinate direction \(j\), let \(B_j\) be the pure \(SL(2,\mathbb C)\) boost fixed by the internal-time tilt of the projected coordinate axis, and \(U_{gh}\in SU(2)\) the spatial spin lift from the golden signed-vector realization. Define
\[
A_{gh}=B_jU_{gh}\in SL(2,\mathbb C),\qquad A_{hg}=A_{gh}^{-1}.
\]
This is an explicit finite connection ansatz, not the stationary point of an action. Its vector representation preserves \(\eta\) and the proper time orientation.

For an oriented square \(p\), let \(P_{ij},P_{ji}\) be the two ordered Lorentz transports along its two coordinate paths and set \(H_p=P_{ji}^{-1}P_{ij}\). Define the developed coframe closure defect
\[
T_p=\sum_{e=(u,w)\in\partial p}P_{v\to u}^{-1}\theta_e.
\]
Under local \(S_v\in SL(2,\mathbb C)\), with edge transformation \(A_{vw}\mapsto S_wA_{vw}S_v^{-1}\) and coframe transformation \(\theta_{vw}\mapsto\Lambda(S_v)\theta_{vw}\), the face observables transform as
\[
H_p\mapsto\Lambda(S_v)H_p\Lambda(S_v)^{-1},
\qquad T_p\mapsto\Lambda(S_v)T_p.
\]
Thus curvature holonomy and torsion closure are distinct gauge-covariant observables. The implementation reports nonzero curvature and torsion on the 240 squares and numerical Bianchi residuals on the 160 3-cubes. Those residuals verify the finite implementation at the displayed precision; they do not supply a variational Cartan equation, branch-matching rule, manifold spin structure, or continuum limit.



## H.1A. The 64 golden signed vectors and the cut-and-project mask (T146)

Let \(\phi=(1+\sqrt5)/2\) and define six unit icosahedral axes
\[
\begin{aligned}
n_1&=(0,1,\phi)/\sqrt{1+\phi^2},&
n_2&=(0,1,-\phi)/\sqrt{1+\phi^2},\\
n_3&=(1,\phi,0)/\sqrt{1+\phi^2},&
n_4&=(1,-\phi,0)/\sqrt{1+\phi^2},\\
n_5&=(\phi,0,1)/\sqrt{1+\phi^2},&
n_6&=(\phi,0,-1)/\sqrt{1+\phi^2}.
\end{aligned}
\]
For \(b\in\{0,1\}^6\), put
\[
F_\phi(b)=\sum_{i=1}^6(-1)^{b_i}n_i,\qquad
\widehat F_\phi(b)=F_\phi(b)/\|F_\phi(b)\|.
\]
Then \(F_\phi(\mathbf1-b)=-F_\phi(b)\), so the 64 labels form 32 exact antipodal pairs. Flipping bit \(i\) changes the unscaled vector by \(2n_i\), hence every Q6 edge has Euclidean chord length exactly two in this signed-vector realization. Distinctness of all 64 projected points and the four radial-shell multiplicities are finite numerical audit results, not consequences of the antipodal identity alone.

With the fixed low-bit-first convention and mask \(m=53\), the golden cut-and-project frame satisfies the exact column identity
\[
P_\parallel(b-\tfrac12\mathbf1)
=\frac1{2\sqrt2}F_\phi(b\oplus53).
\]
The same identity holds for the internal projection with the algebraic conjugate \(\phi_*=(1-\sqrt5)/2\) and the corresponding signed axes \(F_{\phi_*}\). The mask is part of the coordinate convention; changing bit order changes its numerical representation. This is a 64-point realization of the Q6 carrier, not an adjacency isomorphism with the 32-vertex rhombic triacontahedron or the 64-tetrahedron IVM.

## H.2A. Four-dimensional affine gradient and barycentric covariance (T162–T163)

For a declared projected shape map \(X_4:Q_6\to\mathbb R^{1,3}\), let \(d_{vw}=X_4(w)-X_4(v)\) on the six incident edges at \(v\). Using the positive auxiliary chart norm, define
\[
G_v^{(4)}=\sum_{w\sim v}\frac{d_{vw}d_{vw}^T}{d_{vw}^Td_{vw}},
\qquad
b_v^{(4)}=\sum_{w\sim v}
\frac{d_{vw}(f_w-f_v)}{d_{vw}^Td_{vw}}.
\]
If the six-star vectors span \(\mathbb R^4\), \(G_v^{(4)}\) is invertible. For an affine field \(f_v=a_\mu X_4^\mu(v)+c\), every difference is \(f_w-f_v=a^Td_{vw}\), so \(b_v^{(4)}=G_v^{(4)}a\) and the six-neighbour reconstruction is exactly \(a\).

On a nondegenerate projected 4-simplex, the affine \(P_1\) gradient is the unique vector satisfying the four independent edge-difference equations. It therefore also equals \(a\) for affine data. A 4-volume-weighted average of these cell gradients remains \(a\), proving exact affine-patch agreement between the six-neighbour and barycentric \(P_1\) operators under the stated rank/nondegeneracy hypotheses.

For the uniform measure on a 4-simplex with vertices \(X_0,\ldots,X_4\), the five barycentric coordinates have the Dirichlet\((1,1,1,1,1)\) law. Its covariance gives
\[
c_\sigma=\frac15\sum_{i=0}^4X_i,\qquad
\Sigma_\sigma=\frac1{30}\sum_{i=0}^4
(X_i-c_\sigma)(X_i-c_\sigma)^T.
\]
This is the four-dimensional counterpart of C.3. For non-affine fields the two discrete gradient operators need not agree; the reported parity-field discrepancy is a finite operator-mismatch diagnostic, not a convergence estimate. The two-dimensional Q6 gradient in C.4 and this four-dimensional Lorentzian-chart gradient are different declared operators.



# Appendix I — Pullback-rank bound, flat P1 Mosco limit and finite Green–Kubo integral

## I.1. Rank obstruction for a three-coordinate Q6 pullback (S14)

Let \(X:\{0,1\}^6\to\mathbb R^3\) be any map. At a vertex \(v\), collect its six oriented finite-difference columns into a matrix \(J_v\in\mathbb R^{3\times6}\). Its pullback Gram matrix is
\[
G_v=J_v^{T}J_v.
\]
For every \(z\in\mathbb R^6\),
\[
z^TG_vz=\|J_vz\|_{\mathbb R^3}^2\ge0,
\]
so \(G_v\) is positive semidefinite. Moreover
\[
\operatorname{rank}G_v=\operatorname{rank}J_v\le3,
\qquad \dim\ker G_v\ge3.
\]
The rank equality follows from \(\ker(J_v^TJ_v)=\ker J_v\). Thus the pullback is necessarily degenerate as a six-dimensional metric. This conclusion is independent of the particular coordinates \(X(v)\); it is a dimension bound, not a numerical observation. In particular, a recovered \(Q6\to\mathbb R^3\) seed cannot by itself define a nondegenerate six-dimensional Riemannian metric.

## I.2. Mosco convergence of the flat periodic P1 Dirichlet forms (S17)

Fix \(d\in\{2,3\}\), a flat torus \(\mathbb T_L^d\), and periodic Freudenthal triangulations \(K_h\) with \(h=L/N\), \(N\to\infty\). Let \(V_h\subset H^1(\mathbb T_L^d)\) be the continuous periodic piecewise-affine space. Regard every \(V_h\) as a subspace of the same Hilbert space \(L^2(\mathbb T_L^d)\), and define the extended quadratic forms
\[
\mathcal Q_h(u)=
\begin{cases}
\displaystyle\int_{\mathbb T_L^d}|\nabla u|^2\,dx,&u\in V_h,\\
+\infty,&u\notin V_h,
\end{cases}
\quad
\mathcal Q(u)=
\begin{cases}
\displaystyle\int_{\mathbb T_L^d}|\nabla u|^2\,dx,&u\in H^1(\mathbb T_L^d),\\
+\infty,&u\notin H^1(\mathbb T_L^d).
\end{cases}
\]
For nodal coordinates \(u_h\), the finite-element identities are exactly
\[
\mathcal Q_h(J_hu_h)=u_h^TK_hu_h,\qquad
\|J_hu_h\|_{L^2}^2=u_h^TM_hu_h,
\]
where \(K_h\) and \(M_h\) are the consistent stiffness and mass matrices and \(J_h\) is the P1 reconstruction.

**M1 — weak liminf.** Suppose \(u_h\rightharpoonup u\) in \(L^2\) and \(\liminf_h\mathcal Q_h(u_h)<\infty\). Pass to a subsequence realizing the liminf. Its members lie in \(V_h\), and weak \(L^2\) convergence bounds their \(L^2\) norms. The energy bound therefore gives
\[
\sup_h\bigl(\|u_h\|_{L^2}^2+\|\nabla u_h\|_{L^2}^2\bigr)<\infty.
\]
The sequence is bounded in \(H^1\), so a subsequence converges weakly in \(H^1\). Compactness of \(H^1(\mathbb T_L^d)\hookrightarrow L^2(\mathbb T_L^d)\) gives strong \(L^2\) convergence along a further subsequence. Its limit must be the prescribed weak \(L^2\) limit \(u\). Hence \(u\in H^1\), and weak lower semicontinuity yields
\[
\mathcal Q(u)=\|\nabla u\|_{L^2}^2
\le\liminf_{h\to0}\|\nabla u_h\|_{L^2}^2
=\liminf_{h\to0}\mathcal Q_h(u_h).
\]
If the liminf is infinite, the inequality is immediate.

**M2 — strong recovery.** For smooth periodic \(u\), let \(I_hu\) be its nodal P1 interpolant. Every Freudenthal simplex is a scaled copy of one of finitely many reference simplices; hence the family is uniformly shape-regular and quasi-uniform. The standard P1 interpolation estimate, with a constant uniform over these reference shapes, gives
\[
\|I_hu-u\|_{L^2}+\|\nabla I_hu-\nabla u\|_{L^2}\longrightarrow0.
\]
Thus \(I_hu\to u\) strongly in \(L^2\) and \(\mathcal Q_h(I_hu)\to\mathcal Q(u)\). For arbitrary \(u\in H^1\), choose smooth periodic \(u^{(m)}\to u\) in \(H^1\), apply the smooth construction at each \(m\), and choose a diagonal sequence \(m=m(h)\to\infty\) sufficiently slowly. It is a strong \(L^2\) recovery sequence with the required upper bound. For \(u\notin H^1\), the upper-bound condition is vacuous because \(\mathcal Q(u)=+\infty\); strong approximation is available from the density of smooth periodic functions in \(L^2\).

M1 and M2 prove Mosco convergence of this flat periodic P1 family to the torus Dirichlet form. The hypotheses are essential: periodicity, a common \(L^2\) embedding, exact Euclidean element geometry, and uniform shape regularity/quasi-uniformity. This is a flat reference theorem, not a curved RGS-Q6 theorem. Curved transfer still needs a specified refinement family, uniform bi-Lipschitz element maps, metric ellipticity and measure consistency, common-space embeddings, liminf and recovery estimates. No spinorial, SU(2), Wilson/overlap or Yang–Mills Mosco limit follows from this result.

## I.3. Finite-dimensional Green–Kubo integral for symmetric relaxation (S46)

Let \(A=A^T\succeq0\) act on a finite-dimensional real Hilbert space, let \(\Sigma=\Sigma^T\) be a finite matrix, and let \(b\) be a centered stress vector. Define the specified relaxation correlation for \(t\ge0\) by
\[
C(t)=b^Te^{-At}\Sigma b.
\]
Let \(P_\lambda\) be the orthogonal spectral projector of \(A\) for eigenvalue \(\lambda\), and set \(c_\lambda=b^TP_\lambda\Sigma b\). The spectral theorem gives the exact finite sum
\[
C(t)=\sum_{\lambda\in\sigma(A)}c_\lambda e^{-\lambda t}.
\]
Consequently the improper integral is finite if and only if the total zero-mode coefficient \(c_0=b^TP_0\Sigma b\) vanishes. When it vanishes,
\[
\int_0^\infty C(t)\,dt
=\sum_{\lambda>0}\frac{c_\lambda}{\lambda}
=b^TA^+\Sigma b,
\]
where \(A^+\) is the Moore–Penrose inverse. If \(c_0\ne0\), the zero-mode contribution is constant in time and the integral does not converge. This condition is basis-independent even when eigenvalues are repeated, because it is stated with spectral projectors rather than individual eigenvectors. Under only the algebraic assumptions above, the finite integral need not be nonnegative; positivity requires the additional stationary-covariance/detailed-balance structure relevant to the chosen process.

For positive \(T,V\), the normalized finite response is
\[
\eta_{\rm GK}=\frac{1}{k_BT\,V}\,b^TA^+\Sigma b
\]
when the zero-mode condition holds. In the single-mode case \(C(t)=G_0e^{-2\kappa t}\), \(\kappa>0\), direct integration gives
\[
\eta_{\rm GK}=\frac{G_0}{2\kappa k_BT\,V}.
\]

**Stationarity and physical interpretation are additional hypotheses.** The algebra above integrates the declared matrix correlation; symmetry and positive semidefiniteness of \(A,\Sigma\) alone do not prove that it is the stationary autocorrelation of an Ornstein–Uhlenbeck process. For \(dX=-AX\,dt+B\,dW_t\) with a stationary covariance \(\Sigma\), the Lyapunov relation \(A\Sigma+\Sigma A=BB^T\) and the treatment of zero modes must also be supplied. A physical viscosity interpretation further requires a calibrated stress, equilibrium measure, temperature, volume, time scale and a justified linear-response limit. The finite theorem does not derive PSU viscosity, a continuum FDT, or a physical mobility from Q6.

## I.4. Scope of the companion spectral and model results

The companion suite also records the scalar Laplacian spectrum on \(S^3/2I\) (S47), the two-sheet self-adjoint operator programme (S48), and the D6 intertwiner/splitting results (S49–S51). Appendix B.3 proves the order of the binary icosahedral preimage, and Appendix H.5 proves a finite sheet/chirality projector identity; neither is a substitute for the Molien multiplicity derivation, a self-adjoint domain proof, or the conditional D6 symmetry argument. Those results remain separately scoped until their complete hypotheses and derivations are transcribed.
