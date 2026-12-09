# Aquarius Q6 AC impedance and mutual inductance

**Date:** 2026-12-04  
**Status:** finite phasor model with numerical regression; external magnetic-flux calibration and physical winding interpretation remain open.  
**Predecessor:** merged Ohm/Kirchhoff extension in PR #842 and Aquarius A6–A8 bridge in PR #701.

## 1. From Ohm's law to AC impedance

The resistor-only edge law (v=Ri) is replaced, for sinusoidal steady state at angular frequency (omega), by the phasor relation
\[
\widehat v=Z_e(\omega)\widehat i,
\qquad Z_e(\omega)=R+i\omega L.
\]
Here (R) is a positive diagonal edge-resistance matrix and (L=L^T\succeq0) is a real reciprocal inductance matrix. The off-diagonal entries of (L) represent mutual inductive coupling. Symmetry is the reciprocity condition; positive semidefiniteness ensures non-negative stored magnetic energy (W_m=\tfrac12 i^TLi) for real instantaneous currents.

This is an RL model. Capacitance, dielectric loss, skin effect, frequency-dependent permeability and radiation are not included. They require additional constitutive operators and, for capacitors, a charge/voltage or nodal-admittance formulation.

## 2. Loop coordinates on the cubical Q6 complex

Let (D_0\in\mathbb Z^{192\times64}) and (D_1\in\mathbb Z^{240\times192}), with (D_1D_0=0). Select (m) linearly independent oriented square faces and let
\[
C=D_1[\mathcal F,:]^T\in\mathbb R^{192\times m}.
\]
Each column is the edge-boundary 1-chain of a selected face. Therefore
\[
D_0^TC=0
\]
exactly: any loop current (widehat i=Cwidehat I) automatically satisfies KCL. This is a finite topological construction, not a choice of physical wire routing.

The reduced loop impedance and induced emf are
\[
Z_{\rm loop}(\omega)=C^T(R+i\omega L)C,
\qquad
\widehat{\mathcal E}=-i\omega\widehat\Phi,
\]
where \(\widehat\Phi\) is the externally prescribed flux phasor through the selected oriented faces. The loop-current system is
\[
\boxed{Z_{\rm loop}(\omega)\widehat I=-i\omega\widehat\Phi.}
\]
This is the discrete Faraday–Ohm–Kirchhoff system in a chosen cycle subspace. The branch voltage drop is (\widehat v=(R+i\omega L)C\widehat I), and the projected KVL residual is (C^T\widehat v-\widehat{\mathcal E}).

For symmetric (R,L), (Z_{\rm loop}^T=Z_{\rm loop}): the reduced network is reciprocal. The imaginary part produces inductive phase lag. The model uses peak phasors, so average real power contains a factor (1/2).

## 3. Power identity

Taking the real part of the phasor power equation gives
\[
\frac12\Re(\widehat I^*\widehat{\mathcal E})
=\frac12\widehat i^*R\widehat i\ge0.
\]
The left side is average power supplied by the induced emf; the right side is average Joule dissipation. The ideal inductance contributes reactive power but no cycle-averaged dissipation. The identity is exact algebraically for a solved finite RL network; the numerical test checks the implementation to floating-point tolerance.

## 4. Reproducible two-loop audit

The audit selects two independent Q6 square faces, uses strictly positive edge resistances, and builds a symmetric positive-definite edge-inductance matrix
\[
L=0.02I+0.005\,ww^T,
\qquad w=C_1+\tfrac12C_2.
\]
The rank-one term creates a nonzero mutual-inductance entry while preserving positive definiteness. At \(\omega=50\,\mathrm{rad/s}\), the test imposes the flux phasors \((10^{-3},0.7\times10^{-3})\,\mathrm{Wb}\) and checks:

- KCL: \(D_0^T\widehat i=0\);
- loop KVL: \(C^T\widehat v=-i\omega\widehat\Phi\);
- reciprocity: \(Z_{\rm loop}=Z_{\rm loop}^T\);
- positive inductance spectrum and nonzero mutual inductance;
- equality of source average power and Joule average power.

The deterministic test is an algebraic/numerical unit test, not a fit to measured apparatus.

## 5. Relation to the rotating magnetic field and Aquarius

The rotating three-phase field established in the Kathara/Kristall note supplies a possible time-dependent magnetic-flux source. In the present module, that source enters only through \(\widehat\Phi\). A calibrated map from the field \(\mathbf B(t)\) to the selected face fluxes requires physical face areas, normals, winding geometry, permeability and placement. These are not inferred from the abstract Q6 cube or from Kathara diagrams.

The resulting modelling chain is now:
\[
\text{three-phase drive}\to\mathbf B(t)\to\widehat\Phi
\to\widehat{\mathcal E}\to Z_{\rm loop}(\omega)
\to\widehat I\to\widehat i.
\]
The Aquarius A6/A7/A8 force expressions remain separate: a reciprocal RL circuit model does not derive the Kelvin-force or Lorentz-force ansatz, and does not generate Cartan torsion.

## 6. Exact, numerical and open status

| Statement | Status |
|---|---|
| (D_0^TC=0) for selected face boundaries | EXACT from (D_1D_0=0) |
| (Z_{\rm loop}=C^T(R+i\omega L)C) | EXACT reduction given the constitutive matrices |
| Reciprocal (L=L^T) gives symmetric (Z_{\rm loop}) | EXACT algebra |
| (L\succeq0) gives non-negative magnetic energy | EXACT algebra |
| KCL/KVL and average-power regression on two Q6 loops | NUMERICALLY VERIFIED in deterministic unit test |
| Physical values of (R,L), mutual coupling and flux | OPEN; require measured or independently derived calibration |
| Capacitance, skin effect, hysteresis, radiation and full Maxwell field solve | OUT OF SCOPE |
| Kathara/Kristall geometry determines a real winding or inductance matrix | OPEN; no such map has been derived |

The result is a reproducible finite AC circuit layer. It does not claim that a geometric 45°/90° step determines an electrical phase, that an abstract face is a physical coil, or that the network by itself establishes a new electromagnetic force law.


## 7. Explicit geometry-to-flux interface

The follow-on module [aquarius_rotating_field_flux.py](../audits/aquarius_rotating_field_flux.py) supplies the previously external flux phasor from an explicit planar loop polygon. It computes the oriented area vector, applies the balanced three-phase field phasor, multiplies by the declared turn count, and returns \(\widehat\lambda=N\mathbf A\cdot\widehat{\mathbf B}\) and \(\widehat{\mathcal E}=-i\omega\widehat\lambda\). Its tests cover orientation, translation invariance, phase, frequency scaling and polygon planarity.

This closes the analytic field-to-flux step **for a uniform prescribed field and an explicitly specified physical polygon**. It does not embed Q6 in physical space: the Q6-face-to-winding assignment, physical scale, finite-field gradients and measured parameters remain open. See [AQUARIUS_ROTATING_FIELD_FLUX_MAP_2026-12-04.md](AQUARIUS_ROTATING_FIELD_FLUX_MAP_2026-12-04.md).
