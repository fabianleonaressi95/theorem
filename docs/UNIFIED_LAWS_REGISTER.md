# Unified laws register — RGS–PSU–PRISM–Q6

**Created:** 2026-12-07  
**Purpose:** canonical navigation and formalization queue for the programme's mathematical laws.  
**Scope:** this register is an index and status ledger. It does not replace theorem cards, proofs, audit scripts, or source-specific records.

## 1. Evidence policy

Every item must be classified at the level actually supported by its source:

- **PROVED / EXACT:** derivation or exact certificate under stated hypotheses.
- **CONDITIONAL:** proof depends on explicit hypotheses or a restricted model.
- **NUMERICALLY VERIFIED:** reproducible finite computation; not an exact proof.
- **MODEL / BENCHMARK:** exact or numerical result inside a declared model; not automatically a material or physical law.
- **CONJECTURE / OPEN:** proposed correspondence, missing derivation, calibration, or limit theorem.

A topic link is not a proof dependency. Similar dimensions, spectra, constants, or terminology do not establish an identification. No physical interpretation is upgraded merely because its finite algebra is exact.

## 2. Canonical law families and current records

| Family | Canonical mathematical content | Existing repository anchor | Status boundary / next action |
|---|---|---|---|
| Q6 hypercube | (Q_6=(\mathbb Z_2)^6); 64 vertices, 192 edges, 240 square faces; graph spectrum (2k\) with multiplicity \(\binom 6k\) | [T131](../theorems/T131-q6-phonon-phason-green-kubo-transport.md); [Q6 cubical Hodge spectra](../research/Q6_CUBICAL_HODGE_SPECTRAL_PRODUCTS_2026-12-01.md) | Finite combinatorics and spectra are exact. Do not identify graph eigenvalues with material phonon dispersion without a calibrated Hessian and geometry. |
| Q6 Adiprasito 9.2 / S6 Artinian–métro package | Ambient \(\Delta_6\) is a combinatorial S6; \(\Gamma\) is the 304-vertex 2D face-centre republic; \(d=7,k=3\); \(h=(1,531,6081,16427,16427,6081,531,1)\); rational Vandermonde 7×538 l.s.o.p.; degree-two relation rank 3,745 and \(\dim A_2=6,081\); committed 6,081-monomial basis; Novik–Swartz gives Artinian Gorenstein socle degree 7; §9.3 gives abstract hereditary octavian métro existence since \(\dim\Gamma=2\le d/2-1=2.5\) | [S6 Artinian/Gorenstein theorem](../theorems/Q6_S6_ARTINIAN_GORENSTEIN_LSOP_THEOREM.md); [§9.3 métro existence](../theorems/Q6_S6_ADIPRASITO_METRO_EXISTENCE.md); [Adiprasito–AHK–Giesler–Kodaira bridge](../theorems/Q6_ADIPRASITO_GIESLER_KODAIRA_THEOREM_BRIDGE.md); [Novik–Swartz audit](../research/Q6_S6_NOVIK_SWARTZ_FACE_RING_APPLICABILITY_AUDIT_2026-12-10.md) | **PROVED / EXACT_CERTIFICATE** for the abstract métro existence, S6 structure, l.s.o.p., Gorenstein conclusion and degree-two dimension. Explicit finite \(U\), prefix chain maps, quotient bases outside degree two, multiplication/Lefschetz matrices, biased pairings and an AHK/Giesler comparison remain **OPEN**. Gorenstein does not imply Hard Lefschetz. |
| Q6 E8/U_tau spherical adapter and degree-zero Weitzenböck | Exact E8/H3 parabolic projection of the 64 Q6 sign-corners over \\(\\mathbb Q(\\tau)\\); 32 positive rays with a two-state fibre; rank-two orthogonal Levi-Civita transports on the Q6 1-skeleton; degree-zero block split | [PR #1447](https://github.com/fabianleonaressi95/theorem/pull/1447); `src/q6_e8_utau_projection.py`, `src/q6_e8_utau_weitzenbock.py`, `tests/test_q6_e8_utau_weitzenbock.py`, `research/vesica_spacetime_audit/58_q6_e8_utau_weitzenbock.md` | Projection/collision data **EXACT_CERTIFICATE** over \\(\\mathbb Q(\\tau)\\), subject to upstream E8/H3 intertwiner audit. For orthogonal rank-two transports on the 6-regular Q6 graph, the degree-zero identity \(L_F=B,\ F=0\) is **PROVED/CONDITIONAL** under the stated block-Forman convention. S² normalization, tangent frames and Levi-Civita transports are **NUMERIC**; CI test and audit passed (run #49887055301). Nontrivial square holonomy is a separate numerical quantity. Face-level degree-one Weitzenböck/Cartan curvature and physical interpretation remain **OPEN**. Do not identify this orthogonal adapter with the learned, non-isometric GazeBaseVR sheaf. |
| Q6 generalized spectral sectors | \(m_0(k)=[2(8-k)^2+7]/36\), \(l_0(k)=k(17-2k)/3\), \(\mu_k=l_0/m_0\); multiplicities \(\binom6k\); \(\mu_1=12/7\), \(\mu_2=24/13\), and normalized gradient norm squared 5 | [T173 — Q6 vertex-sector spectral theorem](../theorems/T173-q6-vertex-sector-spectral-theorem.md); `scripts/audit_q6_spectral_sectors.py`, `scripts/audit_q6_sector_exact_certification.py`, `tests/test_q6_spectral_sectors.py` | **PROVED/EXACT** at refinement \(n=1\): scalarity of \(M_0,L_0\) on each Hamming sector certified in rational arithmetic; edge-cluster parities and the \(\sqrt5\) mechanism verified numerically. The former 3+3 "two triplets" interpretation is superseded (dimensions 6 and 15); \(n>1\) extension and structural proof remain open. |
| Q6 anisotropic triplet transport | Archive-defined \(J_A,J_B\), nodal line-integral map \(\mathcal B_1\), exact cubical-to-fan Whitney cochain map \(E_\bullet\), simplicial pullback \(r^*\), and prefix survival criterion \(\ker(\rho_{1,r}r^*E_1\mathcal B_1Q_{\rm tangent}J)=0\) | [Q6 Track B anisotropic transport theorems](../theorems/Q6_TRACK_B_ANISOTROPIC_TRIPLETS_TRANSPORT_2026-12-10.md); [relative métro cochain transfer](../research/Q6_TRACK_B_RELATIVE_METRO_COCHAIN_TRANSFER_2026-12-10.md); [relative métro construction](../research/Q6_TRACK_B_RELATIVE_METRO_STAIRCASE_2026-12-10.md) | The line-integral representation, cochain-transfer identities, rank criterion, Gram positivity and anisotropy bound are **PROVED/EXACT** under stated conventions; the transfer matrices have executable zero-commutator checks. The FEEC energy-excess identity is **CONDITIONAL** on mass isometries and projected codifferential orthogonality. Archive-backed prefix ranks, Hodge blocks, anisotropy values, PL manifold/SDR and \(H^0,H^1\) gates remain **OPEN**. Do not reuse superseded FEEC numbers from the false direct \(Q_{\rm tangent}J\)-as-edge identification. |
| Q6 antipodal intertwining | Vertex antipode \(P_v\), signed edge antipode \(A_1=-P\), grading \((-1)^k\) transported by \(d_0\) | [T173](../theorems/T173-q6-vertex-sector-spectral-theorem.md) §4; [T174](../theorems/T174-q6-antipodal-equivariance-gauge-covariance.md); `scripts/audit_q6_antipodal_intertwining.py`, `scripts/q6_edge_antipode.py` | Intertwining \(d_0P_v=A_1d_0\) exact; \((-1)^k\) grading match on all six gradient clusters numerically verified. Vertex parity \(G_v=SZ^{\otimes6}\) is a spectral mirror \(V_k\to V_{6-k}\), not a pencil symmetry; no edge lift of \(G_v\) known (naive tail-parity lift fails \(M_1\)-isometry). Edge chirality operator and \(W\Gamma_{Q6}W^{-1}=C_{RL}\) transport remain **OPEN**. |
| Q6 discrete gauge / Wilson sectors | Central \(SU(2)\) gauge element \(g(x)=(-1)^{|x|}I\); link factor \(-1\) per edge, plaquette holonomy and Wilson action invariant; sector decomposition on gauge-invariant observables | [T174](../theorems/T174-q6-antipodal-equivariance-gauge-covariance.md) (P3–P4 certified); [T175](../theorems/T175-q6-wilson-action-antipodal-gauge-sectors.md) | Gauge covariance **NUMERICALLY VERIFIED** (256 Haar configs, exact invariance). Central \(\mathbb Z_2\) is a gauge redundancy: no superselection sector at this level — a non-central grading requires PSU/Anti-Twin or explicit boundary condition. T175 now certifies \(b_1=0\) exactly (ranks 63/129, \(\chi=112\)) and validates the independence-Metropolis SU(2) engine against \(\kappa=0\) and strong-coupling \(\langle W_p\rangle\sim\kappa/2\). Area law, mass gap, loop spectra and refinement family \(n\to\infty\) remain **OPEN**. |
| Q6 FEEC energy-excess spectral symbol | Codifferential commutation defect \(R_n=\delta_f I_1-I_0\delta_c\); excess Gramian \(G_n=R_n^T M_{0,f}R_n\); spectral symbol \(f_n(\lambda)=G_n|_{E_\lambda}\) on all 11 edge Hodge eigenspaces | [T177](../theorems/T177-q6-feec-energy-excess-sector-isotropy.md); `scripts/audit_q6_feec_energy_excess_spectra.py`, `scripts/audit_q6_signed_rep_relations.py`, `tests/test_q6_feec_energy_excess.py` | **NUMERICALLY VERIFIED** at \(n=2,3,4,5\): \(G_n\) scalar on all 11 eigenspaces, \([G_n,A_1]\sim10^{-12}\), signed covariance ~\(10^{-13}\); direct relator check gives residuals = I in the exhibited gauge — genuine monomial lift of \(\mathrm{Aut}(Q_6)\) on tested relations (exact certificate OPEN). The commutant is not established as a Bose–Mesner algebra. Raw \(b_\lambda(n)\) grows; sector fractions still drift at \(n=5\) (exact 93.5%, coexact 6.5%) — no convergence law. Closed form of \(f_n\), \(n\ge6\), and 3-cell extension remain **OPEN**. |
| Q6 FEEC energy-excess spectral symbol | Codifferential commutation defect \(R_n=\delta_f I_1-I_0\delta_c\); excess Gramian \(G_n=R_n^T M_{0,f}R_n\); spectral symbol \(f_n(\lambda)=G_n|_{E_\lambda}\) on all 11 edge Hodge eigenspaces | [T177](../theorems/T177-q6-feec-energy-excess-sector-isotropy.md); `scripts/audit_q6_feec_energy_excess_spectra.py`, `scripts/audit_q6_signed_rep_relations.py`, `tests/test_q6_feec_energy_excess.py` | **NUMERICALLY VERIFIED** at \(n=2,3,4,5\): \(G_n\) scalar on all 11 eigenspaces, \([G_n,H_1]\sim10^{-12}\), and covariance under the genuine signed monomial \(\mathrm{Aut}(Q_6)\) representation is ~\(10^{-13}\). The group presentation itself (51 Coxeter/commutation relators + 30 wreath identities) is certified by exact integer matrix products after a global flip-sign gauge. This does not make the covariance exact and does not establish a Bose–Mesner algebra. Sector fractions still drift at \(n=5\) (exact 93.51%, coexact 6.49%); no convergence law. Closed form of \(f_n\), \(n\ge6\), and 3-cell extension remain **OPEN**. |
| Covariance-mediated barycentric response | Exponential-tilt response \(dc/d\tau=\operatorname{Cov}_p(v,\phi)\); affine-potential specialization \(dc/d\tau=\Sigma g\); log-partition gradient/Hessian; moving-landmark derivative | [T171](../theorems/T171-covariance-mediated-barycentric-response-law.md); [T170](../theorems/T170-extended-jitterbug-homothetic-barycentric-gradient-law.md); `scripts/audit_t171_covariance_barycentric_response.py`, `tests/test_t171_covariance_barycentric_response.py` | **PROVED** for the finite-dimensional identities under \(a_i>0\) and the stated differentiability hypotheses. The NumPy audit is a regression check, not the proof. Evaluation on the 42-landmark Jitterbug branch is a separate numerical task; constitutive, physical-time, Green–Kubo and continuum interpretations remain **OPEN**. |
| Discrete gradients, barycentres, moments, resistance | Weighted least-squares Q6 gradient; weighted barycentre; moment-origin shift; positive local-drag resistance and Schur complement | [T130](../theorems/T130-q6-discrete-gradients-barycentres-resistance.md) | Finite algebraic identities are proved under stated rank/positivity hypotheses; numerical tests cover affine recovery and synthetic drag. Nonlocal Stokes/BEM calibration and continuum convergence remain open. |
| Moiré / hexagram circuit | Hexagram/Moiré finite circuit and its incidence/symmetry structure | T105 hexagram/Moiré circuit (canonical filename/path still to be resolved against the live theorem register) | Preserve its own hypotheses and audit. Connect to barycentric characteristic functions only through an explicit map; do not merge distinct constructions by analogy. |
| Green functions and OU response | Graph Green operator / pseudoinverse and integrated response for a declared OU process | [T131](../theorems/T131-q6-phonon-phason-green-kubo-transport.md), [T132](../theorems/T132-coupled-phonon-phason-ou-green-kubo.md) | Exact OU benchmark identities are model results. State treatment of null modes, covariance, generator convention, and observable. Verify any quoted numerical benchmark against its audit before reusing it. |
| Green–Kubo transport | Equilibrium current/stress correlation integrals; tensorial viscosity; finite-window estimator and convergence obligations | [T131](../theorems/T131-q6-phonon-phason-green-kubo-transport.md), [T132](../theorems/T132-coupled-phonon-phason-ou-green-kubo.md) | Kubo formula is conditional on equilibrium linear response and existence of limits. Harmonic spectrum alone does not establish finite viscosity. Physical Hessian, relaxation, stress observable, sampling, and thermodynamic-limit control remain open. |
| Phonon–phason coupling | Coupled generalized normal modes; separate propagating/relaxational/discrete-flip models; total stress includes cross-correlations | [T131](../theorems/T131-q6-phonon-phason-green-kubo-transport.md), [T132](../theorems/T132-coupled-phonon-phason-ou-green-kubo.md) | Exact finite normal-mode and Gaussian OU calculations are conditional/model-specific. Physical phason identification and kinetics are open. |
| Liouville / Koopman / Mori–Zwanzig | Hamiltonian Liouville generator, Koopman evolution of observables, adjoint evolution of densities, projected memory equation | [T161 integration map](T161_PROGRAMME_WIDE_INTEGRATION_MAP_2026-11-27.md); search and link the existing Liouville dossier and companion formalization | Classical operator identities are established under their hypotheses; the Q6 Markov generator is not automatically a Hamiltonian Liouville operator. Add a dedicated theorem card for the projection/memory identity and specify projection, inner product, residual force and kernel. |
| Onsager and Onsager–Casimir | Linear flux-force law; reciprocity with time-reversal parities and external-field reversal; nonnegative entropy production | [T131](../theorems/T131-q6-phonon-phason-green-kubo-transport.md), [T132](../theorems/T132-coupled-phonon-phason-ou-green-kubo.md) | Keep parity factors and magnetic-field reversal explicit. Do not state simple (L_{ij}=L_{ji}) outside the applicable microreversibility assumptions. Add a standalone theorem/lemma and tests for the convention used by the programme. |
| Hodge / Kirchhoff / cubical conservation | Boundary-of-boundary identity (D_1D_0=0), chain/cochain complexes, exact/coexact/harmonic splitting | Q6 cubical Hodge records and T161 | Exact finite-complex identities. Distinguish graph divergence-free constraints from a continuum field equation and distinguish chain-complex dimensions from physical degrees of freedom. |
| PSU–Anti-Twin two-sheet geometry | Sheet involution \\(J_{\\rm AT}=\\tau_1\\), odd charge (Q=q_0\\tau_3\\), even/odd fields (g^c\\pm g^r\\), signed interface \\(\\ell=0\\), independent coframes and connections | [PSU–Anti-Twin two-sheet specification](../research/PSU_ANTI_TWIN_TWO_SHEET_GEOMETRY_2026-12-07.md); [Cartan/Q6 proposal](../research/DISCRETE_CARTAN_Q6_PSU_ANTITWIN_CONSTRUCTION_PROPOSAL_2026-11-27.md); [T176 — Lie-groupoid and Euler–Cartan framework](../theorems/T176-q6-two-sheet-configuration-geometry.md) (Izosimov–Khesin template; obligations O1–O6); [literature chain](../research/psu_antitwin_literature_chain.md) | Two-sheet algebra is exact by definition. Lorentzian geometry, throat matching, sheet-sensitive gauge-invariant observables, action, field equations, and continuum limit remain OPEN. Do not identify sheet exchange with Q6 antipode or central gauge redundancy. |
| Cartan / Lie / curvature / torsion | Independent coframe and connection; (T^a=de^a+\omega^a{}_b\wedge e^b), (R^a{}_b=d\omega^a{}_b+\omega^a{}_c\wedge\omega^c{}_b) | [Discrete Cartan Q6–PSU proposal](../research/DISCRETE_CARTAN_Q6_PSU_ANTITWIN_CONSTRUCTION_PROPOSAL_2026-11-27.md); [T161](T161_PROGRAMME_WIDE_INTEGRATION_MAP_2026-11-27.md) | Finite proposal and identities are not a continuum Einstein–Cartan derivation. Preserve independent connection; Bianchi, gauge covariance, spin lift and refinement obligations must be audited separately. |
| PSU / Anti-Twin | Two-sheet variables (g^\pm=g^c\pm g^r\), transition/gap variable, independent sheet geometry and interaction | [PSU–Anti-Twin P3 audit](../research/P3_2_RELATIVE_LORENTZ_AND_ADM_BIMETRIC_CONSTRAINT_AUDIT_2026-12-03.md); [integrated dossier](../research/PSU_ANTITWIN_FDT_LQG_SAKHAROV_PARASTATISTICS_2026-12-03.md); [external PSU literature comparison](../research/psu_literature_comparison.md) | Model and conditional constraint results. External literature (Haramein 2013/2019/2023, Mathieu 2026 Lux Ferox) audited claim-by-claim: mass formulas and Observer's Cost bound are NOT theorems — engineered normalizations and order-of-magnitude estimates. Wormhole, Lorentzian continuum, stability and physical interpretation remain explicit open gates. |
| Golden / scale laws | Discrete scale maps, φ-related ratios, variational scale functionals | T161 H-GOLDEN/H-ARITH hubs; locate the exact source cards before assigning a single canonical formula | Keep each variational problem separate. Verify domain, admissible integer parameter, minimizer and normalization; do not promote a numerical match to a universal scale law. |
| Krist-All / PRISM | Shift operator, discrete Laplacian and dispersion; projected mode spaces | T161 H-DYNAMICS; source-specific PRISM/Krist-All records to be cross-linked | Exact only for the stated operator and boundary conditions. Projection rank, kernel, and physical normalization require their own certificates. |
| Symplectic 188D / 94 modes | Skew operator \(\Omega\), positive semidefinite \(-\Omega^2\), canonical mode planes, Schur-complement effective operator | Existing 188D/PRISM audit and theorem records to be located and cross-linked | Preserve reported numerical diagnostics as numerical. Prove rank, canonical decomposition and Schur hypotheses exactly where possible; mode correlations are not universal laws. |
| Gamma / zeta / spectral products | Gamma interpolation, finite spectral zeta and determinant/product identities | [Q6 cubical Hodge spectral products](../research/Q6_CUBICAL_HODGE_SPECTRAL_PRODUCTS_2026-12-01.md); T161 H-ARITH | Exact finite products are distinct from analytic continuation and physical interpretation. Link each identity to its domain and regularization convention. |
| Bekenstein / information | Boltzmann and Shannon entropy relation; area-bound statements under their physical hypotheses | T161 H-ARITH and information/thermodynamics records to be located | The entropy identity is standard statistical mechanics; holographic bounds and their application to PSU require independent assumptions and derivations. |
| Jitterbug / polyhedral geometry | Incidence, metric transitions, chirality and solid transformations | T154–T158 and T161 crosswalk | Keep exact incidence results distinct from metric rigidity, kinematic path, and physical claims. |
| Aquarius / AFC | Closed-flow spheroidal model, priority hierarchy, heat/resonance/geometry/state/information | Aquarius companion-repository records; link source artifacts and audits | Model-specific numerical outputs, not universal laws. Preserve parameter, dataset, QC and calibration provenance. |

## 3. Core equations to preserve with hypotheses

### 3.1 Barycentric cancellation and second moments

For positive weights (w_i), (W=\sum_iw_i), and (x_B=W^{-1}\sum_iw_ix_i), set (y_i=x_i-x_B). Then
\[
\sum_iw_iy_i=0,\qquad
\Sigma_B=W^{-1}\sum_iw_iy_iy_i^T.
\]
For (g\in C^3) on a neighborhood containing the points, Taylor expansion gives
\[
W^{-1}\sum_iw_ig(x_i)
=g(x_B)+\tfrac12D^2g(x_B):\Sigma_B+R_3,
\]
with a remainder controlled by third derivatives and the weighted third absolute moment. This is the general weighted finite-point statement; a continuum-region version requires its own measure and regularity hypotheses.

For the phase characteristic function
\[
C_B(\Delta k)=W^{-1}\sum_iw_i e^{-i\Delta k\cdot y_i},
\]
the linear term vanishes and
\[
C_B(\Delta k)=1-\tfrac12\Delta k^T\Sigma_B\Delta k
+O(|\Delta k|^3).
\]
Any formula for the real interference observable must retain its phase convention; the coefficient of the quadratic term depends on the prefactor phase.

### 3.2 Green–Kubo and linear response

For extensive stress \(\Pi_{ij}\) in volume (V), classical equilibrium linear response gives
\[
\eta_{ij,kl}=\frac{1}{Vk_BT}\int_0^\infty
\langle\delta\Pi_{ij}(t)\delta\Pi_{kl}(0)\rangle_{eq}\,dt,
\]
when the correlation integral and required limits exist. A stress-density convention changes the prefactor. Quantum response requires the appropriate Kubo-transformed correlation.

### 3.3 Liouville and projected dynamics

For Hamiltonian (H), define \(\mathcal L A=\{A,H\}\) (fix the sign convention once). Then observables evolve by \(A(t)=e^{t\mathcal L}A(0)\); densities evolve under the adjoint generator. A Mori–Zwanzig equation requires a specified projection (P), complementary projection (Q=I-P), and the corresponding orthogonal dynamics. The memory kernel and fluctuating force must be derived from those choices; they are not free universal functions.

### 3.4 Discrete conservation and Cartan geometry

The finite incidence identity \(D_{p+1}D_p=0\) is the algebraic basis of Kirchhoff-type conservation. For a coframe (e^a) and independent connection \(\omega^a{}_b\), define torsion and curvature by the Cartan structure equations. A discrete realization must state its cochain spaces, parallel transport, face holonomy, gauge action and refinement map.

## 4. Formalization work queue

The following tasks are required to turn this register into a complete, executable theorem programme:

1. ~~**Q6 spectral sector theorem:**~~ **DONE** — [T173](../theorems/T173-q6-vertex-sector-spectral-theorem.md) now carries the full seven-sector table, the rational certificate (`scripts/audit_q6_sector_exact_certification.py`), the antipodal parity/intertwining (`scripts/audit_q6_antipodal_intertwining.py`), and the corrected 6/15 multiplicities. Remaining sub-obligations are listed in T173 §7 (refinement \(n>1\), structural proof, edge mirror operator, cluster-parity exact certificate).
2. **Barycentre–Moiré theorem:** separate the weighted finite-point Taylor lemma, continuum-region moment expansion, phase characteristic-function expansion, and the particular hexagram/Moiré observable. Prove each under explicit regularity and weight assumptions.
3. **Green–Kubo/Onsager theorem family:** derive the tensor conventions, time-reversal parity, Casimir field reversal, positivity and finite-window estimator; cross-link T131/T132 rather than duplicate their content.
4. **Liouville–Koopman–Mori–Zwanzig:** add a dedicated record specifying the Hamiltonian phase space, generator sign, observable/density duality, projection (P), memory kernel and residual force; test finite-dimensional linear/quadratic examples.
5. **Q6 Green operator:** provide exact rational spectral decomposition and exact evaluation of any quoted benchmark; identify the nullspace and pseudoinverse convention.
6. **Cartan/Kirchhoff interface:** define discrete coframe, independent connection, edge transport, face curvature, torsion, Bianchi identity and boundary-of-boundary compatibility. Keep continuum convergence separate.
7. **Scale/Gamma/zeta/Krist-All/188D:** locate each source theorem and its audit; create a dedicated card only where no canonical record exists. Do not infer formulas from prose summaries.
8. **PSU/AFC/Jitterbug:** connect model records to the programme graph with typed edges and preserve all calibration/open-obligation labels.
9. **Lean formalization:** prioritize self-contained algebraic lemmas (incidence identities, rational sector formulas, Schur positivity, barycentric cancellation, finite spectral products). A Lean theorem must encode the exact hypotheses and definitions used by the Python certificate.
10. **Generated validation:** update the theorem master register and dependency graph from canonical records; add tests that fail on missing links, duplicate IDs, status inflation or stale audit references.

## 5. Acceptance criteria

This register is complete only when:
- every family has a canonical theorem/model/audit record or an explicit OPEN entry;
- every displayed equation has definitions, hypotheses and a source record;
- every exact claim has an exact proof or certificate path;
- every numerical claim has a deterministic audit and test path;
- every physical claim has an explicit model, calibration and validation gate;
- programme/topic links are typed separately from proof dependencies;
- the generated theorem register and graph pass their consistency checks.

## 6. Programme-level synthesis

The intended architecture is
\[
\text{geometry and moments}
\longrightarrow \text{discrete complexes/operators}
\longrightarrow \text{Liouville/Koopman evolution}
\longrightarrow \text{correlations and response}
\longrightarrow \text{transport and field equations}.
\]
This is an organizational and research architecture, not a theorem that every listed family follows from one master equation. Each arrow requires an explicit map, operator identity, or limiting theorem.


## RGS–Q6 anisotropic coefficient theorem family (2026-12-10)

| Canonical card | Independent statements | Status boundary |
|---|---|---|
| [RGS–Q6 anisotropic coefficient theorems](../theorems/RGS_Q6_ANISOTROPIC_COEFFICIENT_THEOREMS_2026-12-10.md) | (1) three-mode deviatoric invariant; (2) source-space splitting criterion; (3) metric leakage iff invariance; (4) exact induced \\(O_h^{16}\\) stabilizer classification for nodal and corrected edge triplet spaces; (5) generalized FEEC Hodge similarity | Algebraic lemmas **PROVED**. The six archive-defined nodal/edge subspaces have trivial stabilizer under (G\cong D_8\times C_2), certified exactly over the stored IEEE-754 dyadic values; archive provenance remains conditional. Previous FEEC spectra/couplings and n=1..4 leakage figures from the invalid direct edge identification are **SUPERSEDED / INVALID**. Corrected FEEC mass/Hodge coefficients and refinement persistence remain **OPEN**. |

## 7. Professor-facing synthesis deck source

The slide-ready, two-part presentation is maintained separately at [MAJOR_LAWS_AND_COMPLEMENTARY_LAWS.md](presentations/MAJOR_LAWS_AND_COMPLEMENTARY_LAWS.md). Part I covers the principal laws (Q6 hypercube spectrum and plaquette curvature, Green–Kubo, Liouville–Koopman–Mori–Zwanzig, gradient–barycentre covariance, Hodge–Stokes–Kirchhoff–Maxwell, FEEC energy defect, and Cartan torsion/curvature). Part II covers complementary laws and structures (conservative graph dynamics, hard Lefschetz, AHK Chow/Kodaira–Spencer, orientation double cover/two-sheet chain map, and PSU/Anti-Twin). The document preserves evidence labels and explicit non-claims; it is a presentation source, not a replacement for canonical theorem cards.
