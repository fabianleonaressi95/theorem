# Major laws of the Q6–RGS–PSU programme
## Professor-facing presentation brief and slide-ready source

**Date:** 2026-12-10  
**Purpose:** present the programme through its central mathematical laws, followed by a clearly separated second part of complementary structures. This is not a catalogue of every theorem card.  
**Evidence convention:** **PROVED** = theorem/identity under stated hypotheses; **EXACT CERTIFICATE** = finite exact computation; **NUMERIC** = reproducible numerical audit; **CONDITIONAL** = valid only under declared model assumptions; **OPEN** = missing derivation, calibration, or limit theorem.

---

# Part I — The principal laws

## Slide 1 — The programme in one sentence

A common mathematical architecture links discrete geometry, transport, dynamics and geometric response:

- **Q6** supplies a finite 6-dimensional hypercube carrier and its cochain structure.
- **Gradient–barycentre and Hodge operators** encode geometric response and conservation.
- **Liouville/Mori–Zwanzig and Green–Kubo** connect microscopic dynamics to effective transport.
- **Cartan/FEEC** provide geometric and variational language for curvature, torsion and discretization defects.

The links are not all at the same evidential level. Classical identities remain classical; Q6-specific finite certificates are exact where stated; material and spacetime interpretations require additional physical input.

## Slide 2 — Hypercube law: spectrum and combinatorial sectors

Set
\[
Q_6=(\mathbb Z_2)^6,\qquad |V|=64,\quad |E|=192,\quad |F_2|=240.
\]
For the unweighted graph Laplacian,
\[
\boxed{\lambda_k=2k,\qquad m_k=\binom 6k,\quad k=0,\ldots,6.}
\]
Thus the spectrum is
\[
0^1,\;2^6,\;4^{15},\;6^{20},\;8^{15},\;10^6,\;12^1.
\]
The product-Walsh decomposition also preserves the programme's two-trigram split:
\[
\boxed{64=1+7+7+49.}
\]
The 49-dimensional mixed sector must not be discarded or silently identified with a physical field.

**Evidence:** **EXACT** finite graph spectrum and product decomposition.  
**Boundary:** this is not a material phonon dispersion. That requires an embedding, masses, a calibrated Hessian and (for dispersion) a wavevector family.  
**Repository:** T131; T173; `docs/UNIFIED_LAWS_REGISTER.md`.

## Slide 3 — Hypercube gauge/plaquette law: curvature lives on squares

For an oriented edge connection, define the plaquette holonomy on each square face (p) by the ordered product
\[
U_p=\prod_{e\in\partial p}U_e^{\epsilon(e,p)}.
\]
A Wilson-type action is
\[
\mathcal F_{Q_6}=\sum_{p\in F_2}\left(1-\frac{1}{d}\operatorname{ReTr}U_p\right),
\qquad |F_2|=240.
\]
The cubical boundary identity
\[
\partial_2\partial_3=0
\]
imposes the corresponding discrete Bianchi/closure constraint on face data (with the precise nonabelian formulation expressed through transported holonomies).

This is the discrete counterpart of the principle that curvature is measured around 2-cells, while its consistency is constrained by 3-cell boundaries.

**Evidence:** exact finite incidence identities; gauge-invariance checks and Wilson-sector results are recorded in T174–T175.  
**Boundary:** no area law, mass gap, continuum Yang–Mills limit, or material interpretation follows from this finite action alone.  
**Repository:** T174, T175; Q6 cubical Hodge records.

## Slide 4 — Green–Kubo law: transport from equilibrium correlations

For extensive stress observables \(\Pi_{ij}\), classical equilibrium linear response gives
\[
\boxed{
\eta_{ij,kl}=\frac{1}{k_BT V}
\int_0^\infty
\langle\delta\Pi_{ij}(t)\,\delta\Pi_{kl}(0)\rangle_{eq}\,dt
}
\]
when the correlation integral and required limits exist. More generally,
\[
L_{ab}=\frac{1}{k_BT}\int_0^\infty
\langle J_a(t)J_b(0)\rangle_{eq}\,dt.
\]
For coupled phonon/phason/interaction channels, the total stress is the sum of the channel stresses, so its correlation contains all ordered cross-correlations. They cannot be omitted by assuming independence.

**Evidence:** **PROVED** as a linear-response formula under equilibrium and convergence hypotheses; T132 supplies an exact finite-dimensional reversible OU/Wick benchmark.  
**Boundary:** the OU benchmark is not a measured material viscosity. A harmonic spectrum alone does not provide relaxation or a finite dissipative coefficient.  
**Repository:** T131, T132; `tests/test_t131_phonon_phason_kubo.py`, `tests/test_t132_coupled_ou_green_kubo.py`.

## Slide 5 — Liouville–Koopman–Mori–Zwanzig: from microscopic to effective dynamics

For Hamiltonian dynamics with Hamiltonian (H), the Liouville generator acting on observables is
\[
\mathcal L f=\{f,H\},\qquad f(t)=e^{t\mathcal L}f(0).
\]
The density evolves by the adjoint Liouville equation
\[
\partial_t\rho+\{\rho,H\}=0.
\]
Let (P) be a specified projection on resolved observables and (Q=I-P). The Mori–Zwanzig identity splits the exact evolution into:
1. a resolved/projected contribution;
2. a memory integral involving the orthogonal dynamics (e^{tQ\mathcal L});
3. an orthogonal-dynamics (often called fluctuating-force) term.

The memory kernel is not an optional correction: it is what generally remains after eliminating unresolved degrees of freedom.

**Evidence:** classical operator identity under a specified projection, domain and evolution; Q6 use is a separate model construction.  
**Boundary:** a finite-state Markov generator on Q6 is not automatically a Hamiltonian Liouville operator. The Q6 projection, inner product, resolved variables and memory kernel must be explicitly defined before claiming a Q6-specific theorem.  
**Repository:** T161 integration map; Liouville/Mori–Zwanzig dossier to be linked in the register.

## Slide 6 — Gradient–barycentre law: covariance controls centre displacement

For landmarks (v_i\in\mathbb R^d), positive weights (a_i), and a scalar potential (phi_i), define the exponential tilt
\[
p_i(\tau)=\frac{a_i e^{\tau\phi_i}}{\sum_j a_j e^{\tau\phi_j}},
\qquad c(\tau)=\sum_i p_i(\tau)v_i.
\]
Then the exact response identity is
\[
\boxed{
\frac{dc}{d\tau}
=\operatorname{Cov}_{p(\tau)}(v,\phi).
}
\]
For an affine potential \(\phi_i=g\cdot v_i\),
\[
\boxed{\frac{dc}{d\tau}=\Sigma(\tau)g,\qquad
\Sigma=\sum_i p_i(v_i-c)(v_i-c)^T\succeq0.}
\]
Equivalently, for the log-partition function
\[
\Psi(\theta)=\log\sum_i a_i e^{\theta\cdot v_i},
\qquad \nabla\Psi=c,\quad \nabla^2\Psi=\Sigma.
\]
The gradient does not simply translate the barycentre: its effect is filtered by the current covariance geometry of the landmark cloud.

**Evidence:** **PROVED** finite-dimensional identity under positive weights and differentiability; T171 audit/tests are regression checks.  
**Boundary:** physical-time dynamics, Green–Kubo constitutive response and continuum interpretation are separate open steps.  
**Repository:** T171, T170, T130.

## Slide 7 — Hodge–Stokes–Kirchhoff–Maxwell: conservation from boundary-of-boundary

For a finite chain complex,
\[
C_2\xrightarrow{\partial_2}C_1\xrightarrow{\partial_1}C_0,
\qquad \boxed{\partial_1\partial_2=0}.
\]
In cochain form, with coboundary (d),
\[
d^2=0.
\]
This is the algebraic core shared by:
- Kirchhoff-type node conservation (incidence/divergence);
- Stokes' theorem (boundary pairing);
- discrete Maxwell constraints (boundary of a boundary vanishes);
- Hodge decomposition into exact, coexact and harmonic components, once inner products are specified.

On Q6, the relevant finite incidence matrices and ranks are audited; the chain identity is exact by construction.

**Evidence:** **EXACT** finite-complex identity and finite rank certificates.  
**Boundary:** the identity alone is not a continuum convergence theorem and does not determine constitutive laws or physical fields.  
**Repository:** Q6 cubical Hodge records; T175; T161.

## Slide 8 — FEEC energy-defect law: the price of noncommuting transfer

Let (I_0,I_1) transfer discrete 0- and 1-cochains between coarse and fine complexes, and let (\delta_c,\delta_f) be the corresponding codifferentials. Define the commutation defect
\[
R=\delta_f I_1-I_0\delta_c.
\]
Under the stated cochain-commutation and mass-isometry hypotheses, the energy excess has the Gram form
\[
\boxed{
I_1^T A_{1,f}I_1-A_{1,c}=R^T M_{0,f}R\succeq0.
}
\]
Thus the defect is positive semidefinite: exact commutation makes it vanish; failure to commute contributes a nonnegative quadratic excess.

**Evidence:** **PROVED** under the theorem's explicit transfer and mass hypotheses; numerical spectral audits are separately classified.  
**Boundary:** do not infer a universal refinement/convergence law from finite tested levels; the sector fractions and higher-level behaviour remain open.  
**Repository:** T177 and its audit/tests.

## Slide 9 — Cartan law: torsion and curvature are distinct geometric fields

For a coframe (e^a) and an independent connection \(\omega^a{}_b\),
\[
\boxed{T^a=de^a+\omega^a{}_b\wedge e^b,}
\qquad
\boxed{R^a{}_b=d\omega^a{}_b+
\omega^a{}_c\wedge\omega^c{}_b.}
\]
Torsion measures the failure of the coframe to be covariantly closed; curvature measures connection holonomy/variation. They are not interchangeable observables. The connection is independent unless a torsion-free/Levi-Civita constraint is imposed separately.

**Evidence:** standard Cartan structure equations; discrete Q6–PSU constructions are proposals/audited finite observables.  
**Boundary:** no continuum Einstein–Cartan field equation or Lorentzian PSU throat has yet been established by the finite combinatorics.  
**Repository:** `research/DISCRETE_CARTAN_Q6_PSU_ANTITWIN_CONSTRUCTION_PROPOSAL_2026-11-27.md`; T176.

---

# Part II — Complementary laws and structures

These are important extensions, but they should not be presented as if they all had the same status as the principal laws.

## Slide 10 — Conservative dynamics on graphs: flux form and invariant mass

For an undirected weighted graph with symmetric edge mobility (K_{ij}=K_{ji}\ge0), define
\[
\dot h_i=\sum_jK_{ij}(\mu_j-\mu_i),
\qquad \mu_i=V_i+\epsilon h_i.
\]
Pairwise antisymmetry of edge fluxes gives
\[
\boxed{\frac{d}{dt}\sum_i h_i=0.}
\]
At a steady state on a connected graph with positive edge weights, the weighted graph Laplacian has constants as its kernel, so (mu_i) is constant and
\[
h_i^*=(c-V_i)/\epsilon.
\]
For this linear chemical potential, the equilibrium profile is independent of the positive mobility weights; mobility changes the relaxation timescale, not the steady profile.

**Evidence:** mass conservation is exact; mobility-independent steady state is analytically proved under connectedness/positivity and checked numerically in T194.  
**Boundary:** positivity is not automatic for arbitrary (V); a physical thin-film model needs a positivity mechanism/regularization. Shell-averaged inputs do not establish intra-shell angular structure.  
**Repository:** T194; `scripts/audit_q6_thin_film.py`.

## Slide 11 — Lefschetz law: hard Lefschetz on the six-torus

For (T^6=(S^1)^6),
\[
H^*(T^6;\mathbb R)\cong\Lambda^*\mathbb R^6,
\qquad b_k=\binom6k=(1,6,15,20,15,6,1).
\]
Choose the symplectic class
\[
\omega=a_1a_2+a_3a_4+a_5a_6.
\]
The classical hard Lefschetz maps
\[
L^{3-k}:H^k(T^6)\longrightarrow H^{6-k}(T^6)
\]
are isomorphisms for (k=0,1,2,3).

**Evidence:** the cubical quotient and ranks are exactly audited in T212; the Lefschetz theorem is classical.  
**Boundary:** this is the cohomology ring of (T^6), not the face ring of a triangulated Q6 manifold. It does not by itself prove Adiprasito's Theorem 9.2 for a Q6 triangulation. That requires the relevant face ring, Artinian/socle reduction and hypotheses.

## Slide 12 — Chow/AHK and Kodaira–Spencer: two different algebras, a carefully delimited bridge

For the braid fan/permutohedral AHK Chow ring, the degree-five (S_6)-invariant functional has an exact 126-coordinate orbit-sum vector. The basis spans 19,502 degree-five monomials, and the independent top-intersection check is
\[
\boxed{\deg(D_{\Pi_6}^5)=5!\,6^4=155520.}
\]
This is an **EXACT CERTIFICATE** obtained by integer recursion and regression tests.

Separately, the permutohedral toric hypersurface/Kodaira–Spencer analysis establishes its own exact dimensions and restriction results. Giesler's Jacobian/interior module describes the variable mixed-Hodge side; the AHK ambient Chow ring is not that module. The documented bridge proves a specific ambient restriction theorem, not an unrestricted identification of the two rings.

**Evidence:** exact AHK degree vector and exact ambient restriction theorem; the Bergman-spherical Gram/Riesz coefficient problem remains **OPEN**.  
**Boundary:** do not claim that the 126-vector solves the Riesz problem or that AHK equals the Giesler interior Jacobian module.  
**Repository:** `theorems/Q6_AHK_DEGREE5_EXACT_CHOW_VECTOR.md`; `research/Q6_ADIPRASITO_GIESLER_KODAIRA_CHOW_BRIDGE_2026-12-09.md`; `theorems/Q6_AHK_GIESLER_AMBIENT_COHOMOLOGY_BRIDGE.md`.

## Slide 13 — Orientation double cover and two-sheet map

For the explicit nonorientable Johnson surface in T228, its orientation bundle gives a connected two-sheeted cover
\[
p:\widetilde\Sigma\to\Sigma,
\qquad (f,s)\mapsto(f,-s)
\]
with
\[
(f_0,f_1,f_2)=(40,180,120),\quad
\chi(\widetilde\Sigma)=-20,quad g=11,
\]
and integral homology
\[
H_0=\mathbb Z,\quad H_1=\mathbb Z^{22},\quad H_2=\mathbb Z.
\]
T230 constructs an explicit integral relative chain map from this cover to the Q6 two-sheet target and proves that the orientation class has nonzero image in the stated relative homology group.

**Evidence:** **EXACT CERTIFICATE** (orientation cocycle, connected cover, Smith normal form, integral chain map).  
**Boundary:** the two sheets here are orientation germs. Their identification with physical PSU/Anti-Twin sheets, a metric throat or a Lorentzian solution is not proved.  
**Repository:** T229, T230; their audit scripts/tests.

## Slide 14 — PSU/Anti-Twin: two-sheet algebra and the open geometric programme

Let
\[
\mathcal H_{AT}=\mathcal H_0\otimes\mathbb C^2,
\qquad J_{AT}=I\otimes\tau_1,
\qquad Q=q_0I\otimes\tau_3.
\]
Then
\[
J_{AT}^2=I,\qquad J_{AT}QJ_{AT}^{-1}=-Q.
\]
For sheet fields,
\[
g^c=\tfrac12(g^++g^-),\quad
g^r=\tfrac12(g^+-g^-),\quad
g^\pm=g^c\pm g^r.
\]
The even component is invariant under sheet exchange and the odd component changes sign. A signed interface coordinate \(\ell\) assigns the programme's sectors \(\ell<0\) (PSU), \(\ell>0\) (Anti-Twin), \(\ell=0\) (candidate interface).

**Evidence:** exact algebraic identities by definition; a two-sheet geometric specification and finite chain-map results exist.  
**Boundary — OPEN:** Lorentzian nondegeneracy/signature, independent coframe/connection dynamics, interface junction conditions, action and field equations, traversability, and a continuum limit. The orientation-cover involution, Q6 antipode and PSU/Anti-Twin sheet exchange are distinct maps unless an explicit intertwiner is proved.

---

# Synthesis — what the professor should take away

1. **The central exact mathematical mechanism:** finite geometry plus incidence/Hodge structure gives controlled spectra, conservation identities and positive Gram defects.
2. **The central dynamical mechanism:** equilibrium correlations (Green–Kubo) and projection (Mori–Zwanzig) explain how unresolved microscopic degrees of freedom generate effective transport and memory.
3. **The central geometric-response mechanism:** covariance converts a potential gradient into barycentre motion; Cartan separates torsion from curvature.
4. **The complementary structures:** graph-gradient flows, Lefschetz, AHK Chow/Kodaira–Spencer and orientation covers add independent algebraic/geometric layers.
5. **The research frontier:** connect these exact finite structures to calibrated material dynamics and, separately, to a well-posed Lorentzian PSU/Anti-Twin continuum model. Those bridges are not assumed.

## Suggested oral narrative (10–12 minutes)

- Start with Q6 as a finite carrier, not as spacetime.
- Explain the hypercube spectrum and the retained (1+7+7+49) sectors.
- Move from square holonomy and (d^2=0) to Hodge/Maxwell conservation.
- Show the gradient–barycentre covariance identity as the programme's clearest response law.
- Explain Green–Kubo and Mori–Zwanzig as the bridge from microscopic dynamics to transport and memory.
- Finish the principal part with FEEC and Cartan.
- Use Part II to show that conservative graph flow, Lefschetz, Chow/Kodaira–Spencer and orientation double covers are complementary, not interchangeable.
- Present PSU/Anti-Twin last as a mathematically specified two-sheet hypothesis whose spacetime dynamics remains open.

## Canonical source index

- Hypercube, phonon/phason and Green–Kubo: T131, T132, T173.
- Gradient/barycentre: T130, T170, T171.
- Hodge/gauge: T174, T175; Q6 cubical Hodge records.
- FEEC: T177.
- Cartan/two-sheet specification: T176 and the discrete Cartan proposal.
- Conservative graph dynamics: T194.
- Lefschetz: T212.
- Chow/Kodaira–Spencer: exact AHK degree-five theorem and the 2026-12-09 bridge dossier.
- Orientation cover and target map: T229, T230.
- PSU/Anti-Twin: two-sheet geometry specification; status remains conditional/open.
