# Q6-LATTICE Level 3 research note: Green–Kubo, Hodge structure, and a viscous protocol

**Classification:** research specification / falsifiable proposal. Not an implementation, validated estimator, or normative block-acceptance rule.  
**Parent:** `docs/Q6_LATTICE_LEVEL1_LEVEL2_SPEC.md` (PR #627, merged).  
**Purpose:** establish a physically legitimate bridge from Q6 cochains to measurable viscous response without identifying graph energy with viscosity.

## 0. Executive conclusion

Green–Kubo provides the physical bridge: in equilibrium linear response, a transport coefficient is the time integral of an equilibrium autocorrelation of the corresponding microscopic flux. For shear viscosity, that flux is the microscopic shear-stress tensor, not an arbitrary graph energy or transaction-flow residual.

Keep three objects separate:

1. **Ledger 1-cochain** (f_W\in\mathbb R^{192}\): deterministic transaction encoding from Level 1. It is not physical stress.
2. **Physical velocity/coframe field** (u(t)\in C^1(Q6;\mathbb R)\), with declared metric/Hodge-star data: candidate discrete fluid state.
3. **Physical stress observable** (\sigma(t)\in\mathrm{Sym}(3)\): microscopic momentum flux (kinetic plus configurational/virial and model-specific terms). This is the direct Green–Kubo input.

Only object 3 directly yields Green–Kubo viscosity. Object 2 can define a compatible discrete hydrodynamic evolution and Q6 projection. Object 1 can carry signed diagnostics but cannot be reinterpreted as stress without an independently calibrated observation model. If the data source contains transactions only, the protocol must return **viscosity unavailable**.

## 1. Green–Kubo foundation

For a stationary equilibrium system in the linear-response regime, a shear component is

\[
\eta_{xy}=\frac{V}{k_B T}\int_0^\infty
\langle\delta\sigma_{xy}(t)\,\delta\sigma_{xy}(0)\rangle\,dt.
\]

Here (V\) is physical volume, (T\) absolute temperature, and the stress convention/sign must be fixed. Subtract the mean before correlation. For an isotropic fluid, equivalent shear components may be averaged only after isotropy and sampling equivalence are independently checked.

For an anisotropic material retain the six symmetric-stress channels. Let (E_A\), (A=1,\ldots,6\), be a fixed orthonormal basis of symmetric (3\times3\) tensors under the Frobenius product, and set

\[
s_A(t)=E_A:\delta\sigma(t),\quad
C_{AB}(t)=\langle s_A(t)s_B(0)\rangle,\quad
\eta_{AB}=\frac{V}{k_BT}\int_0^\infty C_{AB}(t)\,dt.
\]

This is a six-channel representation of a linear stress-response operator, not necessarily six independent scalar viscosities. Retain cross-correlations and check Onsager reciprocity under the relevant equilibrium/microscopic-reversibility assumptions.

A transparent orthonormal basis consists of three normal modes (xx,yy,zz\) and three normalized shear modes (yz,zx,xy\), where (E_{yz}=(e_y\otimes e_z+e_z\otimes e_y)/\sqrt2\), etc. This is a physical coordinate system, **not** a claim that the existing Q6 base/fibre triplets already coincide with it. A Q6 map (U\) to this basis is a testable model choice; fix it before fitting, and test covariance under allowed frame transformations. Do not silently rotate or average away anisotropy.

Bulk viscosity is a separate scalar-pressure autocorrelation with its own thermodynamic projection and ensemble corrections; do not reuse the shear formula.

## 2. Memory kernel and frequency-dependent viscosity

The causal linear viscoelastic relation is

\[
\sigma_A(t)=\sum_B\int_{-\infty}^{t}
G_{AB}(t-s)\,\dot\gamma_B(s)\,ds.
\]

For the Fourier convention (e^{-i\omega t}\), define

\[
\eta^*_{AB}(\omega)=\int_0^\infty G_{AB}(t)e^{i\omega t}\,dt.
\]

The zero-frequency limit must agree with the static Green–Kubo coefficient when the integral converges and normalizations match. Maxwell single-time relaxation is a candidate fit, not a universal law; compare multi-exponential, stretched-exponential and non-parametric kernels by held-out predictive performance. For nonlinear or strongly driven flows, equilibrium Green–Kubo is only the small-perturbation reference. Validate separately with controlled shear-rate sweeps, startup/cessation, oscillatory shear, or a justified nonequilibrium response theory.

## 3. Q6 discrete Hodge bridge

Level 1 fixes

\[
C^0\xleftarrow{B_1}C^1\xleftarrow{B_2}C^2,
\quad B_1\in\mathbb Z^{64\times192},\quad
B_2\in\mathbb Z^{192\times240}.
\]

The unweighted matrix is (\Delta_1=B_1^TB_1+B_2B_2^T\). A physical DEC/FEEC discretization needs declared positive Hodge/mass matrices. A representative weighted edge operator is

\[
L_1=M_1^{-1}(B_1^TM_0B_1+B_2M_2B_2^T),
\]

with primal/dual conventions and dimensions fixed by implementation. It satisfies

\[
u^TM_1L_1u=(B_1u)^TM_0(B_1u)+(B_2^Tu)^TM_2(B_2^Tu)\geq0.
\]

A candidate linear viscous evolution is (\dot u=-\nu L_1u\), or the appropriate projected/constitutive operator. This is not automatically full Navier–Stokes: advection, pressure constraint, forcing, stress divergence, metric and boundary conditions remain to be specified.

For this Q6 2-skeleton, (\beta_1=0\). Hence there is no nonzero harmonic 1-cochain sector in this finite complex. With the stated ranks, (\ker B_1=\operatorname{im}B_2\); an edge flow satisfying (B_1u=0\) lies in the coexact image of the face-boundary map. On that subspace the unweighted Hodge Laplacian reduces to the (B_2B_2^T\) term. This is an exact finite-complex identity, not a statement about every continuum fluid topology.

**Terminology correction:** Level 1's (E(f)=\tfrac12f^T\Delta_1f\) is a cochain Dirichlet energy under its declared inner product. It is not measured dissipated power, a stress autocorrelation, or viscosity. Physical interpretation requires mass/Hodge matrices, units, time scale, velocity interpretation and a constitutive coefficient.

## 4. Proposed GK-Q6 protocol

### A. Physical observation contract

Every sample must include:
- timestamp and sampling interval;
- physical temperature and volume (or area for a genuinely 2D material);
- full symmetric microscopic stress tensor, with kinetic, virial/configurational, constraint and stochastic terms identified separately;
- ensemble, thermostat/barostat, boundary conditions, density, model/version;
- physical coordinate frame and declared map between physical axes and Q6 base/fibre channels.

A transaction stream (f_W\) alone is insufficient. It may produce Q6/Hodge descriptors, but must return **viscosity unavailable**.

### B. Equilibrium and linear-response checks

1. Establish stationarity of temperature, density, pressure and stress statistics.
2. Verify that dynamics samples the intended equilibrium distribution.
3. For DPD/stochastic dynamics, verify conservation of the transported quantity (especially momentum for hydrodynamic viscosity) and detailed balance; split deterministic and random stress terms where required by the integrator.
4. Confirm the linear regime for any driven cross-check.
5. Record whether thermostatting alters momentum transport; prefer NVE or a demonstrably weakly coupled thermostat for equilibrium viscosity estimation.

### C. Six-channel estimator

1. Project measured stress onto fixed (E_A\).
2. Subtract the mean in every channel.
3. Estimate (C_{AB}(\tau)\) with multiple time origins and independent replicas.
4. Compute (\eta_{AB}(t_c)=\frac{V}{k_BT}\int_0^{t_c}C_{AB}(\tau)d\tau\).
5. Preserve the full matrix, cross-channel correlations, units, eigenvalues/eigenvectors and uncertainty.
6. For Q6 anisotropy, report base/fibre blocks and cross-blocks separately. No isotropic averaging without evidence of isotropy.

### D. Numerical reliability and validation

- Use independent trajectories/replicas and block averaging with block lengths longer than measured correlation times.
- Plot both stress autocorrelation and cumulative Green–Kubo integral with uncertainty bands.
- Select integration cutoff using a predeclared plateau/noise criterion; do not choose it by eye after seeing the desired result.
- Quantify truncation bias versus integrated-tail noise; report cutoff and fit-family sensitivity.
- Check time step, sampling frequency, trajectory length, finite-size and thermostat/ensemble sensitivity.
- Where applicable compare Einstein–Helfand and controlled NEMD estimates. For DPD-like stochastic models, assess whether Einstein–Helfand is more robust for that integrator.
- Check reciprocity and positive semidefiniteness within uncertainty. A significant violation is a failed estimator/model check, not a value to clip silently.

### E. Q6 coupling and falsifiable hypotheses

Q6 may provide a discrete velocity/coframe, fixed six-channel projection, compatible Hodge viscous operator, comparison of Q6 relaxation modes with stress-correlation spectra, and signed commitments in the Level 2 envelope.

- **H1:** Q6 Hodge relaxation eigenmodes predict identifiable components/timescales in measured stress relaxation.
- **H2:** the Q6 base/fibre split predicts reproducible anisotropic viscosity blocks beyond isotropic/standard anisotropic baselines.
- **H3:** a Q6 reduced-order memory kernel predicts held-out oscillatory-shear or startup/cessation response better than a Maxwell baseline.
- **H4:** the weighted discrete viscous operator is energy dissipative and converges under a declared refinement/embedding sequence to the intended continuum operator.

Each requires a null model, train/test split, preregistered metrics and falsification condition. H1/H2 fail if the relation disappears under axis permutation, frame rotation, random Q6 relabelling or a matched graph baseline.

## 5. Level 3 gate: strict limits

Green–Kubo viscosity is a physical estimate with sampling uncertainty, not a cryptographic proof and not a universal block-validity bit.

A future hard gate may reject a **physical-analysis record** for objectively verifiable protocol failures: missing stress channels/units; invalid timestamps/sampling; failed signature/commitment; raw-data/estimator-version mismatch; failure of preregistered stationarity/QC; statistically significant reciprocity/positivity violation beyond the uncertainty model.

A viscosity outside an expected interval is not automatically invalid: it may be a phase change or real material variation. Domain alarms require labelled calibration data and false-positive/false-negative rates. Consensus can order records but cannot make an invalid physical estimate true.

## 6. Minimum acceptance suite

| ID | Test | Required outcome |
|---|---|---|
| GK-01 | Reference isotropic fluid | Agreement with trusted reference within combined uncertainty |
| GK-02 | Six-channel tensor estimator | Correct normalization, units and symmetry |
| GK-03 | Isotropic limit | Shear channels agree statistically; anisotropy blocks collapse |
| GK-04 | Synthetic anisotropic relaxation | Recover planted tensor/kernel within confidence intervals |
| GK-05 | Detailed balance/conservation audit | Reject dynamics failing required hypotheses |
| GK-06 | Time-step/trajectory/cutoff sweep | Stable estimate or explicit convergence failure |
| GK-07 | Einstein–Helfand cross-check | Agreement within uncertainty where applicable |
| GK-08 | NEMD cross-check | Linear-response slope agrees with equilibrium GK |
| GK-09 | Q6 frame/permutation adversary | No spurious anisotropy from arbitrary relabelling |
| GK-10 | Hodge energy test | (u^TM_1L_1u\geq0\) for all test vectors |
| GK-11 | Refinement/embedding study | Convergence rate reported before continuum claim |
| GK-12 | Ledger-only negative test | Must return “viscosity unavailable” |

## 7. Literature register

1. R. Kubo, “The fluctuation-dissipation theorem,” *Reports on Progress in Physics* 29 (1966), 255. DOI: https://doi.org/10.1088/0034-4885/29/1/306.
2. D. C. Malaspina et al., “Green–Kubo expressions for transport coefficients from dissipative particle dynamics simulations revisited,” *Physical Chemistry Chemical Physics* 26 (2024), 1328–1339. Conservation, detailed balance, stochastic stress decomposition and Einstein–Helfand comparison. DOI: https://doi.org/10.1039/D3CP03791F.
3. “Sampling the Bulk Viscosity of Water with Molecular Dynamics Simulation in the Canonical Ensemble,” *Journal of Physical Chemistry B* (2022). Shear/bulk stress correlations and finite-time plateau/noise. DOI: https://doi.org/10.1021/acs.jpcb.2c06035.
4. “Method to manage integration error in the Green-Kubo method,” *Physical Review E* 95, 023308 (2017). Tail-noise bias/variance and uncertainty. DOI: https://doi.org/10.1103/PhysRevE.95.023308.
5. A. Zaccone, “General theory of the viscosity of liquids and solids from nonaffine particle motions,” *Physical Review E* 108, 044101 (2023). Memory kernel, vibrational spectrum and viscoelastic interpolation. DOI: https://doi.org/10.1103/PhysRevE.108.044101.
6. M. S. Mohamed, A. N. Hirani, R. Samtaney, “Discrete exterior calculus discretization of incompressible Navier–Stokes equations over surface simplicial meshes,” *Journal of Computational Physics* 312 (2016), 175–191. DOI: https://doi.org/10.1016/j.jcp.2016.02.028.
7. R. Ayoub, A. Hamdouni, D. Razafindralandy, “A new Hodge operator in discrete exterior calculus. Application to fluid mechanics,” *Communications on Pure and Applied Analysis* 20 (2021), 2155–2185. DOI: https://doi.org/10.3934/cpaa.2021062.
8. “A LiveCoMS Best Practices Guide,” viscosity section (2019): EMD/GK setup, simulation length versus plateau time, and NEMD for highly viscous systems. NIST-hosted: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=925953.
9. “The fluctuation–dissipation relations: Growth, diffusion, and beyond,” *Physics Reports* 1141 (2025), 1–43. DOI: https://doi.org/10.1016/j.physrep.2025.07.004.
10. “A Hybrid Green–Kubo (hGK) Framework for Calculating Viscosity from Short MD Simulations,” *Journal of Physical Chemistry Letters* 17 (2026), 4016–4022. Recent hybrid estimator to benchmark, not assume superior. DOI: https://doi.org/10.1021/acs.jpclett.5c03863.

## 8. Open decisions before implementation

1. Select the physical system/data source: atomistic MD, DPD/mesoscopic, experimental rheometry, or an environmental-fluid dataset.
2. Fix Q6-to-physical-frame map (U\), including whether base/fibre triplets map to normal/shear channels or to two distinct physical sheets.
3. Choose discrete metric/Hodge-star matrices and physical length/time units.
4. Specify stress convention, stochastic/constraint terms and ensemble corrections.
5. Select baseline constitutive model and validation target (Newtonian, generalized Maxwell, Carreau–Yasuda, or another independently justified model).
6. Preregister estimator, cutoff and uncertainty policy.
7. Decide whether Level 3 is an analysis-quality gate only or whether calibrated anomaly scores may trigger separate alerts. It must not silently become consensus truth.

**Bottom line:** Green–Kubo supplies the physical bridge from equilibrium fluctuations to viscosity. Q6/DEC can supply a compatible discrete kinematic/geometric layer and anisotropic mode organization. The bridge is established only after physical stress, metric, dynamics, units and validation are specified. The transaction 1-cochain and its Hodge energy remain ledger diagnostics unless a separate measurement model proves otherwise.
