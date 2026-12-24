# PSU–Anti-Twin: Einstein–Cartan–Maxwell–scalar action, torsion and throat matching

**Date:** 9 December 2026  
**Branch:** \`research/psu-ec-maxwell-scalar-throat-2026-12-09\`  
**Status:** source-grounded variational research dossier. The one-sheet Einstein–Cartan–Maxwell–conformal-scalar equations quoted below are published results. The PSU/Anti-Twin doubling, matching conditions and physical interpretation are proposed extensions; they are not established solutions.

## 1. Purpose and relation to existing work

This dossier develops the continuum variational branch of the PSU programme. It is deliberately distinct from:

- P3, which studies a two-coframe/two-connection bimetric Einstein–Cartan action and its still-open torsional constraint analysis;
- the discrete Cartan proposal, which separates edge coframes, Lorentz links, curvature holonomy and integrated torsion;
- T235, which constructs an exact finite cellular collar for a toroidal interface but does not provide a Lorentzian metric or Cartan solution.

The intended division is:

\[
\text{Q6 finite carrier}
\quad\neq\quad
\text{continuum spacetime}.
\]

Q6 may encode a finite configuration or internal sector. The continuum PSU model must independently specify its manifold, coframes, connections, matter, action, boundary data, causal structure and limiting procedure.

The working radial labels are retained as hypotheses:

\[
l<0:\mathrm{PSU},\qquad l=0:\Sigma,\qquad
l>0:\mathrm{Anti\text{-}Twin}.
\]

The ansatz \(g_\pm=g_c\pm g_r\) is not itself a solution. Each \(g_\pm\) must be checked for non-degeneracy, Lorentzian signature and compatibility with the chosen matter coupling.

## 2. Conventions and independent fields

Let \(M\) be an oriented four-dimensional manifold, with signature
\(\eta_{ab}=\operatorname{diag}(-,+,+,+)\) and
\(\epsilon_{0123}=+1\). On each region \(M_s\), \(s\in\{-,+\}\), take an invertible coframe \(e_s^a\) and an independent metric-compatible Lorentz connection \(\omega_s^{ab}=-\omega_s^{ba}\).

Define
\[
g_s=\eta_{ab}e_s^a\otimes e_s^b,
\]
\[
T_s^a=de_s^a+\omega_s^a{}_b\wedge e_s^b,
\qquad
R_s^{ab}=d\omega_s^{ab}+
\omega_s^a{}_c\wedge\omega_s^{cb}.
\]
The contorsion decomposition is
\[
\omega_s^{ab}=\mathring\omega_s^{ab}(e_s)+K_s^{ab},
\]
and
\[
R_s^{ab}=\mathring R_s^{ab}
+\mathring D_sK_s^{ab}
+K_s^a{}_c\wedge K_s^{cb}.
\]

The independent variables are \(e_s,\omega_s,A_s,\phi_s\), together with any explicitly specified spin-carrying matter fields. A common electromagnetic field across the interface is a possible restriction, not an automatic identification.

## 3. Published one-sheet reference action

The primary reference is:

L. Avilés, O. Valdivia, R. Véliz and C. Vera, “Torsional black holes and wormholes in Einstein–Cartan–Maxwell gravity with a conformal scalar field”, *Phys. Rev. D* **114**, 084066 (2026), DOI [10.1103/wrb3-l9tq](https://doi.org/10.1103/wrb3-l9tq), arXiv:[2605.26360](https://arxiv.org/abs/2605.26360).

The Einstein–Cartan sector is
\[
I_{\mathrm{EC}}=
\frac{1}{4\kappa}\int_M
\epsilon_{abcd}
\left(R^{ab}-\frac{\Lambda}{6}e^a\wedge e^b\right)
\wedge e^c\wedge e^d,
\qquad \kappa=8\pi G.
\]

The Maxwell sector is
\[
I_A=-\frac{1}{8\pi}\int_M F\wedge *F,
\qquad F=dA.
\]
The Hodge star is defined by the coframe metric. Because \(F=dA\) is an exterior derivative, this Maxwell action has no direct dependence on the independent Lorentz connection. Torsion can affect it indirectly through the metric and Hodge star, but it is incorrect to claim a direct minimal Maxwell–torsion coupling in this model.

For the conformal scalar, the paper defines
\[
Z^a=\iota^a d\phi
\]
and uses the matter action
\[
\begin{aligned}
I_\phi=-\frac{1}{24}\int_M\epsilon_{abcd}\Big[
&\phi^2R^{ab}\\
&+\{\lambda(1-\lambda/2)Z^2+V(\phi)\}
e^a\wedge e^b\\
&+4\lambda\phi Z^aT^b
\Big]\wedge e^c\wedge e^d .
\end{aligned}
\]
Here \(\lambda\) is the dimensionless deformation parameter specifying the generalized Weyl transformation in the first-order affine sector. The potential is restricted by the conformal construction (zero or the conformal quartic form, with normalization fixed by the paper's convention).

The complete reference action is
\[
I[e,\omega,A,\phi]=I_{\mathrm{EC}}+I_A+I_\phi.
\]

This is a published one-sheet model. It is not yet a two-sheet PSU action.

## 4. Connection equation and exact torsion solution

Variation with respect to the Lorentz connection gives an algebraic equation. In the notation of Avilés et al., the spin-density three-form is
\[
*\sigma_{ab}=
\frac{1-\lambda}{6-\kappa\phi^2}
\epsilon_{abcd}\,\phi\,d\phi\wedge e^c\wedge e^d.
\]

Solving the connection equation yields
\[
\boxed{
T^a=
\frac{\kappa(1-\lambda)\phi}
{6-\kappa\phi^2}\,d\phi\wedge e^a
}.
\tag{4.1}
\]

This is an exact algebraic result of the cited model, on a branch where the denominator is nonzero and the coframe is invertible. It is a purely vector-trace torsion: the axial and traceless tensor irreducible components vanish in this solution.

Consequences:

1. At \(\lambda=1\), this branch is torsion-free.
2. For \(\lambda\ne1\), a nonconstant scalar can source torsion.
3. The locus \(6-\kappa\phi^2=0\) is a singular/degenerate locus of the algebraic elimination and must be treated separately; equation (4.1) cannot be continued through it by assumption.
4. This result does not provide arbitrary axial or tensor torsion, nor does it establish a Planck-scale PSU core.

For the two-sheet proposal, equation (4.1) can be used separately on each side only if each side is assigned the same scalar action and branch assumptions. In general,
\[
T_s^a=
\frac{\kappa_s(1-\lambda_s)\phi_s}
{6-\kappa_s\phi_s^2}\,d\phi_s\wedge e_s^a
\]
is a *candidate sidewise relation*, not a theorem for a coupled two-sheet action. Cross-sheet interactions or interface terms can modify the connection equation.

## 5. Field equations and Maxwell flux

The independent variations of the reference action are:

\[
\frac{\delta I}{\delta e^a}=0,\qquad
\frac{\delta I}{\delta\omega^{ab}}=0,\qquad
\frac{\delta I}{\delta\phi}=0,\qquad
\frac{\delta I}{\delta A}=0.
\]

The coframe equation is the gravitational equation sourced by the scalar and electromagnetic stress-energy three-forms. The connection equation is the algebraic torsion equation above. The scalar equation follows from varying the complete conformal scalar action, including its curvature and torsion couplings; it must not be replaced by a minimally coupled Klein–Gordon equation.

The Maxwell equation in a source-free region is
\[
dF=0,\qquad d*F=0.
\]
With electric current \(j\), the second equation becomes \(d*F=4\pi *j\) in the normalization used here. For a closed two-surface \(S_l\), define
\[
Q(l)=\frac{1}{4\pi}\int_{S_l}*F.
\]
If a three-chain \(\mathcal V\) connects \(S_{l_1}\) and \(S_{l_2}\) and contains no electric current, Stokes' theorem gives equality of the fluxes when the two surfaces are oriented as homologous surfaces. If each end is instead assigned its own outward normal, the corresponding outward charges have opposite signs. This sign reversal is an orientation statement, not evidence that the physical charge has changed sign during transport.

No sheet-exchange charge operator is derived by Maxwell's equations alone. Any proposed map
\[
\mathcal Q_+=\mathcal P\,\mathcal Q_-
\]
requires a specified action on the gauge field, matter representations and orientations, and must be derived from a symmetry or matching law.

## 6. Two-sheet action: a controlled candidate

Let \(M=M_-\cup_\Sigma M_+\), with common interface \(\Sigma\). A minimal sidewise candidate is
\[
S_{\mathrm{bulk}}=
\sum_{s=\pm}
\left(I_{\mathrm{EC},s}+I_{A,s}+I_{\phi,s}\right)
+S_{\mathrm{spin}}.
\tag{6.1}
\]
Each side has its own \((e_s,\omega_s,\phi_s)\). The gauge fields may be independent or identified by a matching condition; that choice must be declared.

The term \(S_{\mathrm{spin}}\) is included only if a concrete spin-fluid or spinor matter model is selected. For a Weyssenhoff fluid, the spin current and its constitutive constraints must be specified. One cannot add an unspecified “spin density” as a free source and then claim a derived solution.

A possible interface contribution is
\[
S_\Sigma=\int_\Sigma \mathcal L_\Sigma
(h,\iota^*\omega_+,\iota^*\omega_-,\phi_+,\phi_-,A_+,A_-,\chi),
\]
where \(h\) denotes the induced geometric data, \(\iota:\Sigma\hookrightarrow M\) is the inclusion and \(\chi\) denotes any actual interface degrees of freedom. This is a placeholder for a variationally specified interface theory, not a chosen surface tension.

The full candidate is
\[
S_{\mathrm{2s}}=S_{\mathrm{bulk}}+S_\Sigma+S_{\mathrm{boundary}}.
\]
The boundary term is essential: the first-order curvature action produces connection boundary variations. A well-posed variational principle requires either fixed boundary data or the appropriate boundary term for the chosen ensemble. Its form must be fixed before deriving junction equations.

### 6.1 What is and is not inherited

The one-sheet torsion formula (4.1) is inherited only in the decoupled-side limit, with no cross-sheet dependence in the connection variation. The two-sheet interaction and interface action can add terms to
\[
\delta_{\omega_s}S_{\mathrm{2s}}=0.
\]
Therefore the full torsion equations must be re-derived after \(S_\Sigma\) and any inter-sheet potential have been specified.

Likewise, the one-sheet static wormhole solutions in the reference paper do not automatically solve (6.1). They are candidate ansätze to test, not solutions of the doubled model.

## 7. Junction conditions at the candidate throat

The interface is \(\Sigma=\{l=0\}\). The matching conditions must follow from the distributional field equations and the boundary variation of \(S_{\mathrm{2s}}\). They must not be guessed from the torsion-free Israel formula.

The required sequence is:

1. Specify whether the induced metric/coframe is identified across \(\Sigma\), or whether the two sides have distinct induced geometries.
2. Specify the boundary data held fixed in the first-order variational principle.
3. Include the boundary terms appropriate to the chosen independent connection and coframe variables.
4. Vary \(e_s,\omega_s,\phi_s,A_s\) independently on both sides.
5. Read off the interface Euler–Lagrange equations and any jump conditions.
6. If there is no surface source, impose vanishing interface stress, spin, scalar and electric surface currents as equations, not as verbal assumptions.

For Maxwell fields, the distributional equations imply the usual gauge-invariant jump conditions: the pullback of \(F\) has no magnetic-current jump, while the jump of the normal electric flux is sourced by the surface electric current. In the absence of a surface current, the oriented normal electric flux is continuous. The exact signs depend on the declared normal orientation.

For the gravitational and torsional sectors, the corresponding canonical momenta are obtained from the boundary variation of the chosen first-order action. Continuity of an induced metric alone is not sufficient to determine the connection or spin-current matching.

**No junction theorem is claimed here.** The interface action and boundary ensemble remain to be fixed.

## 8. Geometry and regularity gates

For a candidate static, spherically symmetric throat, one may test a metric of the form
\[
ds^2=-N(l)^2dt^2+dl^2+r(l)^2d\Omega_2^2,
\]
but this is a test ansatz, not the canonical PSU metric. A regular traversable throat would at minimum require:

- \(N(l)>0\) and finite in the traversed region;
- \(r(l)>0\), with a nonzero minimum at \(l=0\);
- the appropriate flare-out condition, e.g. \(r'(0)=0\), \(r''(0)>0\) for this proper-radial gauge;
- non-degenerate Lorentzian coframes on both sides;
- finite curvature and torsion invariants in regular frames;
- a well-defined causal path for the matter fields actually coupled to the geometry.

A regular scalar field is not sufficient to establish a regular spacetime. The reference paper explicitly distinguishes scalar regularity from finiteness of curvature and torsional invariants. Each branch must be checked separately.

The conditions above are necessary diagnostics for this ansatz, not sufficient conditions for a globally complete or stable wormhole.

## 9. Dynamic transition reference: what Han–Rovelli–Soltani contributes

M. Han, C. Rovelli and F. Soltani, “Geometry of the black-to-white hole transition within a single asymptotic region”, *Phys. Rev. D* **107**, 064011 (2023), DOI [10.1103/PhysRevD.107.064011](https://doi.org/10.1103/PhysRevD.107.064011), gives an explicit Lorentzian metric for a black-to-white-hole transition in a loop-quantum-cosmology-corrected Oppenheimer–Snyder setting.

Its role here is limited: it is a comparison model for a dynamical, nonsingular transition geometry. It is not an Einstein–Cartan solution, does not supply the PSU/Anti-Twin interface action, and does not prove that the two sheets are a black-hole/white-hole pair.

The static torsional wormholes of Avilés et al. and the dynamical transition of Han–Rovelli–Soltani are complementary references, not pieces that can simply be added together.

## 10. Spin-fluid comparison

M. R. Mehdizadeh and A. H. Ziaie, “Einstein-Cartan wormhole solutions”, *Phys. Rev. D* **95**, 064049 (2017), DOI [10.1103/PhysRevD.95.064049](https://doi.org/10.1103/PhysRevD.95.064049), constructs exact wormhole solutions with a Weyssenhoff fluid and anisotropic matter under specified equations of state.

Their charged extension, “Charged wormhole solutions in Einstein-Cartan gravity”, *Phys. Rev. D* **99**, 064033 (2019), DOI [10.1103/PhysRevD.99.064033](https://doi.org/10.1103/PhysRevD.99.064033), is relevant for comparing spin and electromagnetic stress-energy.

These works do not establish that the PSU core is a Weyssenhoff fluid. Their constitutive assumptions must be reproduced before any solution is imported.

## 11. Nonlocal extension: deliberately postponed

A nonlocal correction may be considered only after the local first-order model is internally consistent. A schematic metric-affine curvature sector could involve
\[
S_{\mathrm{NL}}\sim\int d^4x\sqrt{-g}\,
\left[
R\,\mathcal F_1(\Box)R+
R_{\mu\nu}\mathcal F_2(\Box)R^{\mu\nu}+
R_{\mu\nu\rho\sigma}\mathcal F_3(\Box)R^{\mu\nu\rho\sigma}
\right].
\]
This expression is only a list of possible operator structures. It is not yet a defined PSU action. A valid extension must specify the connection used in each curvature tensor and in \(\Box\), the form factors \(\mathcal F_i\), boundary conditions, propagator, pole structure, degrees of freedom and perturbative stability. No form factor or coefficient is fitted here.

In particular, one must not append an \(f(T)\) model to Einstein–Cartan as though it were automatically the same theory. Teleparallel \(f(T)\) and Riemann–Cartan Einstein–Cartan are distinct formulations unless an explicit equivalence or controlled map is established.

## 12. Conditional propositions and open obligations

### Proposition A — source-free Maxwell flux conservation

Let \(\mathcal V\) be a smooth oriented three-chain whose boundary is \(S_2-S_1\), and suppose \(d*F=0\) on \(\mathcal V\). Then
\[
\int_{S_2}*F=\int_{S_1}*F.
\]
**Status:** PROVED, by Stokes' theorem under the stated hypotheses. This is a standard Maxwell result, not a PSU-specific discovery.

### Proposition B — sidewise torsion relation in the decoupled limit

If each side has exactly the one-sheet action of Section 3, with no interface or cross-sheet contribution to the connection variation in the interior, then equation (4.1) holds separately on each side wherever its algebraic denominator is nonzero.
**Status:** CONDITIONAL, directly inherited from the published one-sheet field equation. It is not established for a coupled two-sheet action.

### Open problem C — two-sheet throat solution

Find \(e_\pm,\omega_\pm,\phi_\pm,A_\pm\), a specified \(S_\Sigma\) and boundary terms such that all bulk equations and interface equations hold, with regular Lorentzian geometry and a nontrivial, controlled throat.
**Status:** OPEN.

### Open problem D — charge exchange law

Derive the PSU/Anti-Twin action on \(A,F,j\) and the associated charge map from a symmetry or interface dynamics. Distinguish the sign due to outward-normal orientation from a physical charge-conjugation operation.
**Status:** OPEN.

### Open problem E — perturbative and nonlinear stability

Linearize the complete coupled bulk-plus-interface equations around an actual background; identify all constraints and propagating modes; test kinetic signs, hyperbolicity, ghost/tachyon instabilities and nonlinear evolution.
**Status:** OPEN.

### Open problem F — Planck-scale completion

Specify the quantum-gravity regime, the meaning of the Planck-scale radius, the domain of validity of the classical action, and the controlled matching to a quantum description.
**Status:** OPEN.

## 13. Status ledger

| Item | Classification | Meaning |
|---|---|---|
| Cartan definitions and Bianchi identities | PROVED (standard) | Geometric identities |
| Avilés et al. one-sheet action | EXACT_REFERENCE | Published action |
| Scalar-sourced torsion equation (4.1) | EXACT_REFERENCE | Published algebraic solution |
| Source-free Maxwell flux conservation | PROVED | Stokes theorem |
| Einstein–Cartan spin-fluid wormhole examples | EXACT_REFERENCE / model-dependent | Published solutions under stated matter assumptions |
| Han–Rovelli–Soltani transition metric | EXACT_REFERENCE / model-dependent | Published dynamical comparison |
| Two-sheet PSU action (6.1) | CONDITIONAL | Candidate extension |
| PSU–Anti-Twin interface and junction law | OPEN | Must be varied and solved |
| Physical charge-exchange operator | OPEN | Not implied by orientation |
| Stable Planck-scale PSU object | OPEN | No existence claim |

## 14. Repository crosswalk and next gates

Existing related artifacts:

- \`research/P3_TWO_SHEET_EINSTEIN_CARTAN_PSU_ANTITWIN_2026-12-03.md\` — two-coframe bimetric Einstein–Cartan candidate and constraint obligations.
- \`research/DISCRETE_CARTAN_Q6_PSU_ANTITWIN_CONSTRUCTION_PROPOSAL_2026-11-27.md\` — discrete coframe/connection separation.
- \`research/PSU_MASTER_REGISTER_2026-12-07.md\` — canonical vocabulary and status policy.
- T235 / PR #1220 — finite cellular throat collar; explicitly not a Lorentzian Cartan solution.
- PR #1216 — two-sheet operator/topological-interface bridge; does not establish a physical condensable interface.

Next executable research gates:

1. **A1 — reproduce the one-sheet variation:** independently derive the \(\omega\), \(e\), \(\phi\) and \(A\) equations from the published action, preserving the paper's normalization.
2. **A2 — sidewise reduction:** verify equation (4.1) on both sides in the decoupled limit and test the \(\lambda\to1\) and constant-\(\phi\) limits.
3. **A3 — interface variational principle:** choose boundary data and derive the correct first-order boundary term and junction equations.
4. **A4 — Maxwell matching:** implement the distributional jump conditions with explicit normal orientations and surface current.
5. **A5 — background search:** only after A1–A4, solve a declared static or dynamic ansatz and evaluate curvature/torsion invariants.
6. **A6 — stability:** perform the constrained perturbation analysis around a solution, not around an assumed metric.
7. **A7 — Q6 bridge:** identify a proven continuum/discrete map before interpreting Q6 data as spacetime dynamics.

No generated theorem-register card is claimed by this document. It is a research dossier with explicit exact references, conditional propositions and open physical obligations.


## Appendix A — explicit one-sheet first variations (A1)

This appendix records the independent first variations of the reference action (3.1)–(3.3), with the normalization and conventions of Avilés et al., Eqs. (2.18)–(2.23). It is a transcription-and-derivation audit of the published equations, not a claim that the doubled PSU system has been solved.

### A.1 Elementary variation identities

For independent \(e^a,\omega^{ab},A,\phi\),
\[
\delta R^{ab}=D(\delta\omega^{ab}),\qquad
\delta T^a=D(\delta e^a)+\delta\omega^a{}_b\wedge e^b,
\]
\[
\delta F=d(\delta A),\qquad
\delta Z^a=\delta(\iota^a d\phi).
\]
The last variation includes the coframe dependence of the inverse-frame contraction \(\iota^a\); it is not legitimate to vary \(Z^a\) as though it were an independent scalar one-form when varying the coframe.

For any Lorentz-covariant form \(X\), integration by parts uses
\[
D(\delta\omega^{ab}\wedge X_{ab})
=D(\delta\omega^{ab})\wedge X_{ab}
-\delta\omega^{ab}\wedge DX_{ab}.
\]
Thus the curvature terms generate a boundary contribution as well as a bulk connection equation. The boundary data or boundary action must be fixed before treating the variational principle on a manifold with boundary.

### A.2 Connection variation

The Einstein–Cartan curvature term contributes, after integration by parts, the bulk term proportional to
\[
\epsilon_{abcd}\,\delta\omega^{ab}\wedge T^c\wedge e^d.
\]
The scalar curvature coupling \(\phi^2R^{ab}\), together with the explicit \(\phi Z^aT^b\) term, contributes to the same connection variation. Collecting these terms defines the scalar spin-density three-form \(*\sigma_{ab}\). With the paper's normalization,
\[
\delta_\omega I_{\rm bulk}
\ \Longrightarrow\
\epsilon_{abcd}T^c\wedge e^d-\kappa *\sigma_{ab}=0,
\tag{A.1}
\]
where
\[
*\sigma_{ab}=
\frac{1-\lambda}{6-\kappa\phi^2}
\epsilon_{abcd}\,\phi\,d\phi\wedge e^c\wedge e^d.
\tag{A.2}
\]
Solving the algebraic Cartan equation (A.1) gives
\[
T^a=
\frac{\kappa(1-\lambda)\phi}{6-\kappa\phi^2}
\,d\phi\wedge e^a.
\tag{A.3}
\]
The denominator restriction \(6-\kappa\phi^2\ne0\) is part of this algebraic branch. Equation (A.3) has only the vector-trace irreducible torsion component. This conclusion follows from the form \(d\phi\wedge e^a\), not from an assumption that all possible torsion tensors have this form.

### A.3 Coframe variation

Define the scalar and electromagnetic stress-energy three-forms by
\[
\begin{aligned}
*\tau^{(\phi)}_d={}&
\frac13\epsilon_{abcd}
\left(\frac{\phi^2}{4}R^{ab}+\lambda\phi Z^aT^b\right)
\wedge e^c\\
&+\frac16\epsilon_{abcd}
\left(\frac{\lambda(\lambda-2)}{2}Z^2+V(\phi)\right)
e^a\wedge e^b\wedge e^c\\
&-\frac{\lambda}{6}\epsilon_{abcd}
\left[\phi DZ^a+(3\lambda-5)Z^a d\phi
+\phi Z^n\iota_n(T^a)\right]
\wedge e^b\wedge e^c ,
\end{aligned}
\tag{A.4}
\]
and
\[
*\tau^{(\mathrm{em})}_d=
\frac{1}{8\pi}
\left[
F\wedge *(e_d\wedge F)
-(\iota_dF)\wedge *F
\right].
\tag{A.5}
\]
The independent coframe equation is
\[
\frac12\epsilon_{abcd}R^{ab}\wedge e^c
-\frac{\Lambda}{3!}\epsilon_{abcd}
e^a\wedge e^b\wedge e^c
-\kappa\left(*\tau^{(\phi)}_d+
*\tau^{(\mathrm{em})}_d\right)=0.
\tag{A.6}
\]
All curvature and torsion quantities in (A.4)–(A.6) are those of the independent Riemann–Cartan connection. Substituting (A.3) into (A.6) is a subsequent on-shell reduction; it must not be silently performed during the independent coframe variation.

### A.4 Scalar variation

Varying \(\phi\) in the complete scalar action, integrating derivatives of \(\delta\phi\) by parts, and retaining the torsion terms gives
\[
\begin{aligned}
0={}&\epsilon_{abcd}\Big[
\lambda(2-\lambda)DZ^a\wedge e^b
-\frac12\phi R^{ab}
-\lambda(3\lambda-5)Z^a\wedge T^b
+\lambda d\phi\wedge\iota^a(T^b)
\Big]\wedge e^c\wedge e^d\\
&+\epsilon_{abcd}\Big[
\lambda\phi D(\iota^aT^b)\wedge e^c
-2\lambda\phi\,\iota^a(T^b)\wedge T^c
-\frac14\frac{dV(\phi)}{d\phi}
e^a\wedge e^b\wedge e^c
\Big]\wedge e^d .
\end{aligned}
\tag{A.7}
\]
This is not the minimally coupled Klein–Gordon equation. It contains curvature, torsion, and derivatives of the frame-contracted scalar gradient. The potential term is fixed by the conformal model; if \(V=0\), its derivative term vanishes.

### A.5 Maxwell variation

Since \(F=dA\),
\[
\delta_A I_A=-\frac{1}{4\pi}\int_M d(\delta A)\wedge *F.
\]
After integration by parts,
\[
\delta_A I_A=
-\frac{1}{4\pi}\int_{\partial M}\delta A\wedge *F
+\frac{1}{4\pi}\int_M\delta A\wedge d*F,
\]
up to the declared orientation convention. Hence the source-free bulk equation is
\[
d*F=0,\qquad dF=0.
\tag{A.8}
\]
The second equation is the Bianchi identity \(d^2A=0\). Neither variation contains \(\delta\omega\): the Maxwell sector is directly independent of the Lorentz connection in this model. Its metric dependence enters through the Hodge star and therefore through the coframe equation.

### A.6 What has actually been checked

| Variation | Result | Status |
|---|---|---|
| \(\delta\omega^{ab}\) | Cartan equation (A.1), scalar spin current (A.2), torsion branch (A.3) | EXACT_REFERENCE; algebraic branch condition explicit |
| \(\delta e^a\) | Coframe equation (A.6) with (A.4)–(A.5) | EXACT_REFERENCE |
| \(\delta\phi\) | Full conformal scalar equation (A.7) | EXACT_REFERENCE |
| \(\delta A\) | Maxwell equation (A.8) and boundary flux term | PROVED by direct variation |
| Boundary variation of the two-sheet action | Requires a declared boundary ensemble and interface action | OPEN |

The equations (A.1)–(A.8) reproduce the published one-sheet field equations and expose the elementary variational identities behind them. No computer algebra, independent symbolic proof certificate, or CI test has been run in this step. In particular, this appendix does **not** yet derive the PSU/Anti-Twin junction equations: those require varying the specified two-sheet action, including its boundary and interface terms.

### A.7 Source

L. Avilés, O. Valdivia, R. Véliz and C. Vera, arXiv:2605.26360v1, Sec. II, especially Eqs. (2.18)–(2.23), pp. 7–8: [https://arxiv.org/pdf/2605.26360](https://arxiv.org/pdf/2605.26360).


## Appendix B — exact sidewise reduction checks (A2)

Assume, and only for this appendix, that the two bulk regions are decoupled in their interiors and each carries precisely the one-sheet action of Section 3. Let
\[
C_s(\phi_s,\lambda_s)=
\frac{\kappa_s(1-\lambda_s)\phi_s}
{6-\kappa_s\phi_s^2}.
\]
On the regular algebraic branch \(6-\kappa_s\phi_s^2\ne0\), the connection equation on each side reduces to
\[
T_s^a=C_s\,d\phi_s\wedge e_s^a,
\qquad s\in\{-,+\}.
\tag{B.1}
\]

The following are exact substitutions into (B.1), not numerical fits:

| Test | Substitution | Consequence | Status |
|---|---|---|---|
| Canonical Weyl limit | \(\lambda_s=1\) | \(C_s=0\), hence \(T_s^a=0\) | PROVED, on regular branch |
| Constant scalar | \(d\phi_s=0\) | \(T_s^a=0\) | PROVED, on regular branch |
| Vanishing scalar | \(\phi_s=0\) | \(C_s=0\), hence \(T_s^a=0\) | PROVED |
| Deformed, varying scalar | \(\lambda_s\ne1\), \(\phi_s\ne0\), \(d\phi_s\ne0\) | Torsion is generically nonzero if the denominator is finite | CONDITIONAL |
| Algebraic denominator locus | \(6-\kappa_s\phi_s^2=0\) | Formula (B.1) is undefined; the unreduced connection equation must be analysed | OPEN branch |

For a decoupled pair, these substitutions apply independently to \(s=-\) and \(s=+\). They do not imply \(\lambda_-=\lambda_+\), \(\phi_-=\phi_+\), equality of torsion traces, or any interface continuity law. Such relations require additional interface equations.

### B.1 What this does not establish

The sidewise formula does not survive automatically after adding a coupling \(S_{\mathrm{int}}[e_-,\omega_-,\phi_-;e_+,\omega_+,\phi_+]\) or a nontrivial interface functional. In that case,
\[
\frac{\delta(S_-+S_++S_{\mathrm{int}})}
{\delta\omega_s^{ab}}=0
\]
contains the additional term \(\delta S_{\mathrm{int}}/\delta\omega_s^{ab}\), and (B.1) must be re-derived. In particular, a nonzero inter-sheet spin current can source torsion even when the isolated scalar-gradient contribution vanishes.

**A2 outcome:** the decoupled-side limits are checked exactly. The coupled two-sheet torsion equation remains OPEN.
