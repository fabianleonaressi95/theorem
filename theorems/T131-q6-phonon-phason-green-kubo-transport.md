# T131 — Q6 phonon–phason normal modes and Green–Kubo transport

**Classification:** [P] finite-dimensional generalized-eigenproblem and Green–Kubo identities under stated hypotheses; [N] numerical implementation tests; [O] Q6 material calibration, phason kinetics, thermodynamic-limit transport and acoustic-geometric application.

**Dependencies:** T113, T113-A, T113-D, T113-G, T128, [T129 — Q6 cut-and-project shape map](T129-q6-cut-project-purcell-shape-map.md), T130. This record extends the existing Q6 phonon/internal-mode framework; it does not replace it or identify the RGS internal sector with physical phasons.

## 1. Scope and separation of physical inputs

The bare Q6 graph has 64 vertices, 192 edges, six coordinate-flip directions and Laplacian spectrum
\[
\operatorname{spec}(L_{Q6})=0^1,2^6,4^{15},6^{20},8^{15},10^6,12^1.
\]
This finite graph spectrum is not, by itself, a Bloch phonon dispersion. A physical vibrational model additionally requires:
- a declared embedding or material geometry;
- atomic/site masses and a positive mass matrix;
- a Hessian or force-constant matrix derived from a specified potential, electronic-structure calculation, or independently calibrated data;
- boundary conditions or a periodic/quasiperiodic family if a wavevector \(\mathbf q\) and dispersion are claimed.

For a finite Q6 motif, use a finite generalized normal-mode problem. For an extended material, use a wavevector-dependent family only after its translation/quasiperiodic construction is specified.

## 2. Finite generalized normal modes

Let \(K=K^T\in\mathbb R^{n\times n}\) be the Hessian of the declared potential at the reference configuration and \(M=M^T\succ0\) the mass matrix. The linearized equations are
\[
M\ddot u+Ku=0,
\qquad
K e_\alpha=\omega_\alpha^2 M e_\alpha.
\]
With a Cholesky factorization \(M=LL^T\), the symmetric standard problem is
\[
L^{-1}KL^{-T}z_\alpha=\omega_\alpha^2z_\alpha,
\qquad e_\alpha=L^{-T}z_\alpha.
\]
The eigenvectors can be normalized by \(e_\alpha^TMe_\beta=\delta_{\alpha\beta}\).

Negative eigenvalues of the mass-weighted Hessian are unstable directions, not real-frequency phonons. Zero eigenvalues may represent rigid translations or other exact symmetries and must be identified from the model, not silently discarded. The finite implementation reports \(\omega^2\) and stability flags; it does not turn negative eigenvalues into real frequencies.

For a periodic or quasiperiodic family the corresponding problem is
\[
K(\mathbf q)e_s(\mathbf q)
=\omega_s^2(\mathbf q)M(\mathbf q)e_s(\mathbf q).
\]
A group velocity \(\nabla_{\mathbf q}\omega_s\) is defined only where the wavevector family and a differentiable branch are defined. Degenerate branches require subspace/degenerate perturbation analysis.

## 3. Polarization labels are diagnostics, not assumed identities

For a mode represented by site displacement vectors \(e_{a}\in\mathbb C^d\) and a nonzero propagation direction \(\hat q\), define
\[
P_L=\frac{\sum_a|e_a\cdot\hat q|^2}{\sum_a\|e_a\|^2},
\qquad P_T=1-P_L.
\]
For layered systems, an out-of-plane projector is evaluated separately. These projections diagnose longitudinal/transverse/out-of-plane character. Acoustic/optical character is a different classification: it depends on relative motion of the basis atoms and the acoustic sum rule at \(\mathbf q=0\). Mixed modes remain mixed; no hard label is imposed by frequency ordering alone.

The labels LA/TA/LO/TO/ZA/ZO are therefore used only when the geometry, basis, and polarization justify them. A finite Q6 graph without a material basis does not automatically possess these six branch labels.

## 4. Phonon and phason sectors

A conservative coupled quadratic model may be written
\[
H_2=\frac12\dot q^T\mathsf M\dot q+
\frac12q^T
\begin{pmatrix}K_{pp}&K_{p\varphi}\\
K_{\varphi p}&K_{\varphi\varphi}\end{pmatrix}q,
\qquad q=(u,w).
\]
Here \(u\) denotes physical displacement variables and \(w\) an independently defined internal/phason variable. The blocks are model inputs until derived from the same microscopic energy or measured.

A phason flip is instead a transition between alternative quasiperiodic configurations. Its state space, allowed transitions, energy differences and rates must be specified. If modeled as an equilibrium continuous-time Markov chain with rates \(r_{ab}\), detailed balance requires
\[
\pi_a r_{ab}=\pi_b r_{ba},
\qquad
\pi_a\propto e^{-\beta E_a},
\]
for the declared equilibrium energies \(E_a\). This condition is not a claim that all real phason dynamics is Markovian. A propagating phason normal mode, a relaxational phason field and a discrete flip process are distinct models.

In particular, the RGS \(T_{2u}\) sector or any internal graph representation is not identified with a physical phason without a derived microscopic map and dynamical law. This preserves the data boundary recorded in T113-D and T113-G.

## 5. Green–Kubo law for the stress response

Let \(\Pi_{ij}\) be the **total extensive microscopic stress** in volume \(V\), with equilibrium fluctuation \(\delta\Pi_{ij}=\Pi_{ij}-\langle\Pi_{ij}\rangle_{eq}\). In classical equilibrium linear response, the viscosity tensor is
\[
\boxed{
\eta_{ij,kl}=\frac{1}{k_BT V}
\int_0^\infty
\left\langle
\delta\Pi_{ij}(t)\delta\Pi_{kl}(0)
\right\rangle_{eq}\,dt
}
\]
when the correlation integral exists and the thermodynamic/long-time limits are justified. For a stress density \(P_{ij}=\Pi_{ij}/V\), the equivalent prefactor is \(V/(k_BT)\).

The complete stress of a coupled model includes phonon, phason and mixed contributions, and its autocorrelation includes cross-correlations. These pieces are not assumed statistically independent. The scalar shear viscosity is a symmetry-reduced component only when the material symmetry and constitutive setting justify that reduction; the six Q6 directions are not averaged away by assumption.

For sampled trajectories, the finite-window estimator is
\[
\widehat C_{ij,kl}(m\Delta t)=
\frac{1}{N-m}\sum_{n=0}^{N-m-1}
\delta\Pi_{ij}(t_{n+m})\delta\Pi_{kl}(t_n),
\]
\[
\widehat\eta_{ij,kl}(t_{\max})=
\frac{\Delta t}{k_BT V}
\operatorname{Trapz}_{m=0}^{m_{\max}}
\widehat C_{ij,kl}(m\Delta t).
\]
This is a finite-window estimate, not a certified infinite-time integral. Report the window, sampling interval, uncertainty, stationarity checks, and convergence against increasing record length and integration cutoff. Do not infer convergence from a visually decaying plot alone.

A quantum calculation requires the appropriate quantum Kubo-transformed/imaginary-time correlation, not the classical trajectory formula copied unchanged.

## 6. Why a harmonic spectrum alone does not determine viscosity

The harmonic Hessian determines normal-mode frequencies and eigenvectors. It does not, by itself, provide a finite dissipative viscosity. In a finite purely harmonic system, the dynamics is non-decaying and correlations generally oscillate or fail to be integrable in the required sense. A transport coefficient requires a physically specified relaxation mechanism, such as anharmonic interactions, coupling to a validated bath, or an appropriate kinetic collision operator.

Thus the following are separate inputs and audits:
1. harmonic force constants and normal modes;
2. anharmonic force constants or a justified stochastic/open-system dynamics;
3. the microscopic stress observable consistent with that Hamiltonian;
4. equilibrium sampling and correlation convergence;
5. finite-size and thermodynamic-limit control.

A fitted damping constant inserted solely to make the Green–Kubo integral finite is not a derivation of material viscosity.

## 7. Thermodynamics and acoustic propagation

For a specified equilibrium free energy \(F(T,V)\),
\[
p=-\left(\frac{\partial F}{\partial V}\right)_T,
\qquad
c_s^2=\left(\frac{\partial p}{\partial\rho}\right)_s.
\]
A harmonic phonon contribution can be included in \(F\) only after the frequencies and their volume dependence are defined; anharmonic and configurational/phason contributions may also be essential. The equation of state is not determined by the Q6 graph spectrum alone.

For a barotropic, inviscid, irrotational fluid background, the acoustic perturbation equation can be represented by an effective Lorentzian acoustic metric. The sonic horizon condition is \(|\mathbf v|=c_s\). This is an effective propagation geometry, not a derivation of quantum gravity. In anisotropic or strongly dispersive media, different branches may have different characteristic surfaces; a single acoustic metric must not be assumed before testing the dispersion and hydrodynamic limit. See T113-B and the metric/phonon–phason limits in T113/T113-A.

## 8. Reproducible finite audit

Implementation: `audits/phonon_phason/normal_modes_kubo.py`.  
Tests: `tests/test_t131_phonon_phason_kubo.py`.

The implementation provides:
- a mass-weighted symmetric generalized eigensolver with stability flags;
- longitudinal/transverse polarization weights for supplied site displacement vectors and a supplied propagation direction;
- a finite-window Green–Kubo estimator for sampled extensive stress components.

It does **not** generate a material Hessian, a six-dimensional cut-and-project acceptance window, physical phason flip rates, an anharmonic Hamiltonian, a thermodynamic-limit viscosity, or an acoustic black-hole analogue.

## 9. Status and acceptance gates

- **[P] Mathematical identities:** generalized normal-mode reduction for symmetric \(K\) and positive-definite \(M\); polarization projectors; Green–Kubo expression under equilibrium linear-response and convergence hypotheses.
- **[N] Numerical tests:** synthetic finite matrices, mass normalization, instability flagging, polarization normalization, and a finite-window stress-correlation calculation.
- **[O] Physical construction:** calibrated Q6/material geometry, masses and Hessian; actual phonon branches; microscopic phason variables and rates; anharmonic stress dynamics; converged Green–Kubo tensor; equation of state; anisotropic acoustic characteristics.
- **Not claimed:** that the bare Q6 Laplacian is a phonon dispersion; that RGS internal modes are already physical phasons; that harmonic frequencies alone determine viscosity; that a sonic horizon demonstrates quantum gravity.

## References within the repository

- T113: gravitational response of phonon–phason modes; ordinary-fluid/solid control and open quasicrystal extension.
- T113-A: metric-coupled material-frame action and generalized eigenvalue sensitivity.
- T113-B: acoustic gravitational-mass control.
- T113-D: Q6/RGS phonon–internal-mode model and exact graph/symmetry obstructions.
- T113-G: cut-and-project symmetry, anisotropy and missing canonical Q6 acceptance-window data.
- T112: golden geometry and KTHNY defect controls.

## 10. Exact stress-sector decomposition, cross-correlations and Onsager–Casimir symmetry
## 10. Exact stress-sector decomposition, hyperstress and Onsager–Casimir symmetry

The labels used here are:
- \(\mathrm{ph}\): phonon-sector contribution;
- \(\mathrm{pha}\): phason-sector contribution;
- \(\mathrm{int}\): phonon–phason interaction contribution.

They are labels for a declared Hamiltonian decomposition, not an assertion that the sectors are statistically independent. If
\[
H(\varepsilon)=H_{\mathrm{ph}}(\varepsilon)+H_{\mathrm{pha}}(\varepsilon)+H_{\mathrm{int}}(\varepsilon),
\]
and all terms are differentiated with respect to the same imposed strain, then
\[
\Pi_{ij}^{a}=-\frac{\partial H_a}{\partial\varepsilon_{ij}},
\qquad
\Pi_{ij}=\sum_{a\in\{\mathrm{ph},\mathrm{pha},\mathrm{int}\}}\Pi^a_{ij}.
\]
Consequently the centered stress correlation is exactly bilinear:
They label a declared Hamiltonian decomposition; they do not imply statistical independence. Let
\[
H(\varepsilon,w)=H_{\mathrm{ph}}(\varepsilon,w)+H_{\mathrm{pha}}(\varepsilon,w)+H_{\mathrm{int}}(\varepsilon,w),
\]
where the same imposed phonon strain \(\varepsilon_{ij}=\varepsilon_{ji}\) and, when present, the same phason field \(w_{ij}\) are used in every term. The sector contributions conjugate to phonon strain are defined variationally by
\[
\Pi^a_{ij}(x)=-\frac{\delta H_a}{\delta\varepsilon_{ij}(x)},\qquad
\Pi_{ij}(x)=\sum_a\Pi^a_{ij}(x).
\]
For a nonlocal or gradient-dependent Hamiltonian, the functional derivative is the Euler–Lagrange derivative, not merely the partial derivative of the density. For example, if
\[
H_a=\int h_a(\varepsilon,\partial\varepsilon,\ldots)\,dV,
\]
then, subject to the declared boundary conditions,
\[
\frac{\delta H_a}{\delta\varepsilon_{ij}}
=\frac{\partial h_a}{\partial\varepsilon_{ij}}
-\partial_k\frac{\partial h_a}{\partial(\partial_k\varepsilon_{ij})}
+\cdots.
\]
The coefficients conjugate to \(\partial_k\varepsilon_{ij}\) form a hyperstress (higher-gradient stress) and also generate boundary terms. Its presence does **not** by itself make the stress conjugate to symmetric \(\varepsilon\) nonsymmetric: symmetry follows from the symmetric strain variation, unless the adopted mechanical theory has additional independent rotational degrees of freedom, couple stresses, or a micropolar stress. The microscopic momentum flux used in Green–Kubo must be derived consistently from the full Hamiltonian, its gradient terms and the boundary conditions; one must not append a hyperstress correction to the Green–Kubo observable without deriving the corresponding momentum balance/current.

The split into \(H_{\mathrm{ph}},H_{\mathrm{pha}},H_{\mathrm{int}}\) is a declared model convention. If an interaction term is reassigned between pieces, all pieces must still sum to the same total Hamiltonian and be differentiated consistently. Individual sector stresses and their correlations can then depend on that bookkeeping convention; the total stress and the total response do not. The total centered stress correlation is exactly bilinear:
\[
C_{ij,kl}(t)=\sum_{a,b}C^{ab}_{ij,kl}(t),\qquad
C^{ab}_{ij,kl}(t)=
\left\langle\delta\Pi^a_{ij}(t)\delta\Pi^b_{kl}(0)\right\rangle_{\rm eq}.
\]
There are nine ordered sector pairs: three diagonal autocorrelations and six ordered cross-correlations. In particular, \(C^{\mathrm{int},\mathrm{int}}\) is the interaction-stress autocorrelation; it is not itself a cross term. The total stress is invariant under a reassignment convention for interaction energy only when the sum of all differentiated Hamiltonian pieces is kept fixed. Individual sector stresses can depend on the chosen partition of \(H_{\rm int}\); the total stress and total Green–Kubo response are the physical quantities.

For symmetric stress tensors, choose a declared Voigt ordering, for example \((xx,yy,zz,yz,xz,xy)\), and let \(I,J=1,\ldots,6\) denote its components. The full data array with three sectors has 18 channels \((a,I)\). Its correlation matrix is therefore \(18\times18\), with blocks \(C^{ab}_{IJ}(t)\). Equivalently, for each pair \((I,J)\), the sector-resolved block is \(3\times3\), and the complete viscosity is a rank-four tensor represented by a \(6\times6\) Voigt matrix after summing all sector blocks. A \(3\times3\) matrix alone records sector labels, not all stress components.

Cross-correlations vanish if the centered sector observables are statistically independent under the equilibrium measure (in particular, if the equilibrium measure factorizes into independent sector measures and each observable depends only on its own sector). A nonzero interaction Hamiltonian generally invalidates that factorization, but does not logically force every cross-correlation to be nonzero: additional symmetries can still make selected entries vanish. Such zeros must be derived from the actual equilibrium measure and transformation rules, not presumed.

Time-reversal parity must be handled through Onsager–Casimir, not by the blanket assertion that opposite parities make an individual correlation odd in time. If observables \(A_a\) and \(B_b\) have time-reversal parities \(\epsilon_a,\epsilon_b\in\{+1,-1\}\), and the equilibrium dynamics is time-reversal invariant apart from external time-reversal-odd fields \(\mathcal B\), then
\[
C_{ab}(t;\mathcal B)=
\epsilon_a\epsilon_b C_{ba}(t;-\mathcal B)
\]
(with tensor indices transposed as appropriate). Opposite parities relate the two ordered cross-correlations with a minus sign; they do not, by themselves, imply that either one separately is an odd function of time. For ordinary mechanical stress derived from a time-reversal-invariant Hamiltonian, the stress is normally even under time reversal. Magnetic fields, rotation, or other time-reversal-breaking backgrounds require the corresponding Casimir reversal.

The dissipative viscosity is the symmetric Onsager part in the paired stress/strain-rate indices:
\[
\eta^{\rm diss}_{IJ}(\mathcal B)=
\frac12\left[\eta_{IJ}(\mathcal B)+\eta_{JI}(\mathcal B)\right].
\]
The antisymmetric part does not contribute to the quadratic entropy-production form for the paired generalized fluxes, but can encode nondissipative Hall/gyroscopic response when the relevant symmetries permit it. In a time-reversal-invariant equilibrium with no time-reversal-odd external field and even stress observables, Onsager reciprocity gives the corresponding symmetric response. Do not impose this symmetry in a field without applying the Casimir reversal.

For numerical analysis, first test exact symmetry-forced zeros and reciprocal relations, then integrate the total correlation or its consistently assembled sector blocks. The correlation itself should decay (or have a controlled hydrodynamic long-time tail); it is the **running time integral** that should approach a stable plateau. A nonzero correlation plateau is not a convergence criterion and usually obstructs an ordinary finite Green–Kubo integral.
There are nine ordered sector pairs: three diagonal autocorrelations and six ordered cross-correlations. In particular, \(C^{\mathrm{int},\mathrm{int}}\) is the interaction-stress autocorrelation, not a cross term.

For symmetric phonon stress, fix a Voigt ordering, for example \((xx,yy,zz,yz,xz,xy)\), and explicitly state the shear convention: tensorial shear \(\varepsilon_{yz}\), or engineering shear \(\gamma_{yz}=2\varepsilon_{yz}\). The associated stress/strain and response matrices must use work-conjugate conventions consistently. With six independent stress components per sector and the three declared sectors, there are 18 channels \((a,I)\), and the full sector-resolved correlation matrix is \(18\times18\), with nine \(6\times6\) blocks \(C^{ab}_{IJ}(t)\). This dimension assumes symmetric phonon stress; it is not changed merely by the presence of hyperstress. A \(3\times3\) matrix records only sector labels for one fixed pair of stress components. A \(27\times27\) matrix is appropriate only if the model independently defines nine stress components per sector, for example in a genuinely nonsymmetric-stress formulation.

The phason strain \(w_{ij}\) has its own conjugate stress,
\[
\Pi^w_{ij}(x)=-\frac{\delta H}{\delta w_{ij}(x)},
\]
with the independent components determined by the actual phason kinematics and constitutive model. In general \(w_{ij}\) need not be symmetric and has up to nine independent components in three dimensions. The phason response is therefore not obtained by relabeling the six phonon Voigt components. If both \(\varepsilon\) and \(w\) are treated as independent generalized strains, define a response matrix with explicitly specified conjugate fluxes and forces,
\[
\mathbf R=
\begin{pmatrix}
\mathbf R_{\varepsilon\varepsilon}&\mathbf R_{\varepsilon w}\\
\mathbf R_{w\varepsilon}&\mathbf R_{ww}
\end{pmatrix}.
\]
Its block dimensions follow from the independent components and any declared sector resolution; they are not fixed until those choices are made. The phonon-only sector-resolved block remains \(18\times18\) under the symmetric-stress assumption. Do not identify \(\Pi^w\), \(\Pi\), and the generalized momentum flux without a derivation from the same action/Hamiltonian.

Cross-correlations vanish when the centered observables are statistically independent under the equilibrium measure (for example, a factorized equilibrium measure with each observable depending only on its own sector), or when exact symmetries force the relevant entry to vanish. A nonzero interaction generally spoils factorization but does not force every cross-correlation to be nonzero.

Time-reversal relations are Onsager–Casimir relations, not a rule that an individual cross-correlation is odd in time. For observables with time-reversal parities \(\epsilon_a,\epsilon_b\) and external time-reversal-odd fields \(\mathcal B\),
\[
C_{ab}(t;\mathcal B)=\epsilon_a\epsilon_b C_{ba}(t;-\mathcal B),
\]
with tensor indices transposed as appropriate. For a response matrix, the corresponding reciprocal relation is
\[
L_{AB}(\mathcal B)=\epsilon_A\epsilon_B L_{BA}(-\mathcal B).
\]
Ordinary mechanical stress conjugate to strain is normally even under time reversal. At zero time-reversal-odd field, even stress variables therefore give the usual reciprocal symmetry; in a field, the Casimir reversal must be retained. The dissipative part is the symmetric Onsager part in work-conjugate flux/force coordinates. An antisymmetric part does not contribute to the quadratic entropy-production form and can describe a nondissipative Hall/gyroscopic response only when the symmetries permit it.

For numerical analysis, test symmetry-forced zeros and reciprocal relations, then assemble the total stress correlation from all consistently defined sector blocks. The correlation itself must decay or have a controlled long-time tail; it is the running Green–Kubo integral that should approach a stable plateau when the integral exists. In a three-dimensional diffusive hydrodynamic regime a \(t^{-3/2}\) tail is integrable but produces a slow \(t_{\max}^{-1/2}\) truncation error; a two-dimensional \(t^{-1}\) tail gives a logarithmic divergence and no finite plateau. These exponents apply only after the relevant slow modes and their diffusive \(k^2\) relaxation have been established. They are not assigned to Q6–PRISM without a derived dynamical model.



## 11. Q6 two-factor Walsh resolution: exact graph result versus material sectors

Use the factorization already fixed in T100, \(Q_6=Q_3^-\square Q_3^+\), and write a node field as \(Q(\ell,u)\). The normalized product-Walsh basis
\[
\phi_{A,B}(\ell,u)=\frac18(-1)^{|A\cap\ell|+|B\cap u|},\qquad A,B\subseteq\{1,2,3\},
\]
obeys
\[
L_-\phi_{A,B}=2|A|\phi_{A,B},\qquad L_+\phi_{A,B}=2|B|\phi_{A,B}.
\]
For \(L_g=g_-L_-+g_+L_+\), the joint eigenvalue is \(2(g_-|A|+g_+|B|)\) and the multiplicity at \((p,q)\) is \(\binom3p\binom3q\). The 64-dimensional space therefore splits exactly into a constant mode, 7 lower-only modes, 7 upper-only modes and 49 mixed modes.

This is a graph-factor decomposition, not a physical polarization theorem. The 7+7 one-factor subspaces are candidates for comparison with independently constructed displacement and internal-variable subspaces; the 49 mixed modes are part of the full Q6 state space and must be retained in any complete calculation. A physical identification requires an explicit map from site variables to material displacements \(u\), internal/phason variables \(w\), masses, and a common microscopic energy. In particular, a graph charge/circuit variable is not automatically a mechanical displacement.

For an uncoupled homogeneous RC realization, T100's exact mode correlations follow directly from the product-Walsh eigenvalues. For mechanical transport, instead construct a 64-dimensional Hessian (or a larger block Hessian if each graph site carries multiple physical coordinates) from a declared potential. Its mass-weighted eigenproblem remains the one in Sections 2–4. A graph Laplacian may contribute to a Hessian only when the constitutive energy and units justify that contribution.

If a 64-dimensional reversible OU benchmark is used to test the stress algebra, specify \(K=K^T\succ0\), \(H_\varepsilon=\tfrac12Q^TK(\varepsilon)Q\), and \(S_a=-\partial K/\partial\varepsilon_a\). Then \(\Sigma=k_BT K^{-1}\), \(E(t)=e^{-\mu Kt}\Sigma\), and the exact centered quadratic-stress correlation is
\[
C_{ab}(t)=\frac12\operatorname{tr}[S_aE(t)S_bE(t)^T].
\]
This provides a direct full-space extension of T132 without selecting arbitrary two-mode coordinates. It remains a benchmark until \(K(\varepsilon)\), its mechanical meaning, and the OU relaxation law are derived or calibrated. The lower/upper Walsh split alone does not supply these inputs and does not prove that the two factors are phonons and phasons.

**Acceptance tests for a physical sector claim:** (i) construct the material displacement/internal-variable map and report its rank and residual; (ii) derive the mass matrix and Hessian from the same geometry/potential; (iii) retain and report the 49 mixed graph modes; (iv) derive every stress channel by differentiating the same strain-dependent energy; (v) establish equilibrium noise/detailed balance or a justified non-equilibrium response theory; and (vi) compare the Green–Kubo integral with an independent linear-response calculation. Until then, retain the [P]/[N]/[O] classification of this record and do not relabel graph eigenmodes as material branches.
