# C05 — Helicon-wave propagation: cold-plasma eigenmode specification

**Status:** model specification / not yet numerically validated against experiment  
**Parent programme:** `projects/CYMATICS_WAVE_MORPHOGENESIS.md`

## 1. Scope and separation from cymatics

C05 concerns radio-frequency electromagnetic waves in a magnetized plasma column. It is not a Chladni-plate model. The only present methodological overlap is spectral: both problems involve operators, boundary conditions, eigenmodes, degeneracies, and perturbation sensitivity. A visual resemblance between their field patterns is not evidence of physical equivalence.

The target is a reproducible baseline for helicon/whistler propagation in a cylindrical plasma, before any RGS/PRISM discretization is proposed.

## 2. Conventions and equilibrium

Use SI units and harmonic convention
\[
\mathbf E(\mathbf x,t)=\Re\{\widetilde{\mathbf E}(\mathbf x)e^{-i\omega t}\}.
\]
Start with a uniform static magnetic field \(\mathbf B_0=B_0\hat{\mathbf z}\), a prescribed equilibrium density \(n_{0s}(r)\) for each species, and a stationary neutralizing equilibrium. The simplest benchmark is a uniform, singly ionized plasma with electrons and one ion species. Equilibrium profiles, collision frequencies, and wall model must be declared in each run.

## 3. Cold-fluid dielectric response

For each species \(s\), linearize the cold-fluid momentum equation:
\[
-i\omega m_s\widetilde{\mathbf v}_s
=q_s\left(\widetilde{\mathbf E}+\widetilde{\mathbf v}_s\times\mathbf B_0\right)
-m_s\nu_s\widetilde{\mathbf v}_s.
\]
The perturbed current is
\[
\widetilde{\mathbf J}=\sum_s n_{0s}q_s\widetilde{\mathbf v}_s
=\boldsymbol\sigma(\omega,r)\widetilde{\mathbf E},
\qquad
\boldsymbol\epsilon_r=\mathbf I+\frac{i\boldsymbol\sigma}{\epsilon_0\omega}.
\]
This definition fixes the sign convention and avoids importing a Stix-tensor sign convention without checking the Fourier convention and signed cyclotron frequencies. For a uniform axial field, the dielectric tensor has the familiar gyrotropic form in a Cartesian basis aligned with \(\mathbf B_0\); it should be assembled from the species response above and checked for Hermitian symmetry in the collisionless limit.

## 4. Maxwell eigenproblem

With the same \(e^{-i\omega t}\) convention, solve
\[
\nabla\times\nabla\times\widetilde{\mathbf E}
-\frac{\omega^2}{c^2}\boldsymbol\epsilon_r(\omega,r)
\widetilde{\mathbf E}=0,
\]
together with
\[
\nabla\cdot(\boldsymbol\epsilon_r\widetilde{\mathbf E})=0
\]
where the latter follows from source-free Gauss law and should be enforced or monitored consistently by the discretization.

For an axially uniform cylinder, separate
\[
\widetilde{\mathbf E}(r,\theta,z)
=\mathbf E_m(r)e^{im\theta+ik_z z},
\qquad m\in\mathbb Z.
\]
The radial boundary-value problem must state the plasma radius, any vacuum annulus, conducting-wall radius, and interface conditions. For a perfect conductor impose vanishing tangential electric field at the wall. At a plasma-vacuum interface enforce continuity of tangential \(\mathbf E\) and \(\mathbf H\), absent imposed surface sources. Open-boundary radiation conditions are a separate model, not interchangeable with a conducting wall.

## 5. Helicon/whistler identification

A computed eigenmode is not to be labelled “helicon” solely because it is an electromagnetic eigenvector. Identify the branch by its parameter continuation and polarization/dispersion properties in a declared regime (frequency below the relevant electron cyclotron scale, magnetized electrons, and the appropriate ion/electron response). Compare its dispersion against an independently derived cold-plasma or published cylindrical benchmark. State explicitly when a reduced whistler approximation is used and which terms it neglects.

## 6. Numerical acceptance tests

A C05 implementation is acceptable only after it reports:

1. dimensional and nondimensional parameters, species, density and magnetic-field profiles, collision model, geometry, and wall/interface conditions;
2. convergence of eigenfrequencies and radial eigenfunctions under mesh refinement;
3. residual norms for Maxwell's equation and the divergence constraint;
4. recovery of a uniform-plasma dispersion benchmark in its stated asymptotic regime;
5. symmetry/degeneracy checks under rotations when the geometry and equilibrium are axisymmetric;
6. sensitivity to density profile, magnetic field, collision frequency, and wall radius;
7. comparison with a classical finite-element or finite-difference implementation before any RGS/PRISM comparison.

No plasma experiment, fusion performance, or current-drive efficiency is inferred from passing these numerical tests.

## 7. RGS/PRISM bridge: explicit gate

A future discrete lift must specify the map from the continuum field degrees of freedom to discrete states, discrete differential operators, inner product/energy norm, boundary trace, and convergence map. It must preserve the relevant Maxwell constraints and gyrotropic response. Q6's graph Laplacian spectrum is only a graph control; it is not a Maxwell operator and cannot be substituted for the cylindrical plasma eigenproblem. No cube-sphere weights or mode correspondences may be chosen post hoc.

## 8. Epistemic status

- **Classical equations:** linearized cold-fluid response and frequency-domain Maxwell system under the stated assumptions.
- **Proposed benchmark:** cylindrical, radially resolved helicon eigenproblem and the acceptance tests above.
- **Not yet established:** a validated numerical solver in this repository; agreement with a specific helicon experiment; a predictive RGS/PRISM advantage; any implication for net fusion energy.

## References to pin during implementation

The implementation phase must pin primary sources for the cold-plasma dielectric tensor, helicon/whistler dispersion, and the selected experimental benchmark. Record exact editions/DOIs and parameter tables in the benchmark metadata; do not cite a popular-press report as a quantitative plasma dataset.
