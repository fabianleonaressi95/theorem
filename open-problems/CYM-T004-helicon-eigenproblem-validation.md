# CYM-T004 — convergence and validation of the cylindrical helicon eigenproblem

**Status:** open problem / numerical-physics validation gate  
**Work package:** C05

## Question

Can a radially resolved frequency-domain Maxwell solver, coupled to the linear cold-fluid dielectric response, reproduce a recognized cylindrical helicon/whistler benchmark with controlled convergence and correct boundary/interface conditions?

## Required specification

A candidate implementation must declare:
- harmonic convention and SI units;
- species, charges, masses, equilibrium densities, collision frequencies, and signed cyclotron frequencies;
- static magnetic field and density profiles;
- plasma, vacuum, and wall radii;
- conducting-wall or open-boundary conditions;
- azimuthal mode number and axial wavenumber (or the corresponding finite-length boundary conditions);
- discretization, field variables, constraints, and normalization.

## Acceptance criteria

1. Recover a published or independently derived uniform-plasma dispersion limit in its stated regime.
2. Demonstrate mesh convergence of eigenfrequencies and eigenfunctions.
3. Report Maxwell residual and divergence-constraint residual.
4. Recover rotational symmetry relations for an axisymmetric equilibrium.
5. Quantify sensitivity to density profile, magnetic field, collisions, and wall location.
6. Compare against a classical FEM/FDM reference before testing an RGS/PRISM lift.
7. Freeze a parameter set from a source before comparison; do not tune against the held-out observable.

## Falsification / failure conditions

The model is not validated if the branch identification depends only on visual field patterns, if convergence is absent, if boundary conditions are underspecified, or if the solver violates Maxwell constraints beyond declared tolerances. An RGS/PRISM claim fails if it requires post-hoc weights or mode matching and does not improve a held-out prediction over the classical baseline.

## Explicit non-claims

This problem does not establish plasma current drive, ion heating, fusion gain, or net-energy performance. Those belong to C06 and require additional kinetic/absorption physics and source-resolved experimental data.
