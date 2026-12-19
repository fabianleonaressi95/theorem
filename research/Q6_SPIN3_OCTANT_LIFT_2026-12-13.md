# Q6–Kerr octants: Spin(3) lift and the 720-degree spinor return

**Status: EXACT_CERTIFICATE for the SU(2) double-cover identities and the eight signed octant axes. OPEN for the physical Q6 Dirac operator, cap boundary conditions, and independent dynamical mode count.**

## 1. Keep configuration and spinor fibre separate

Q6 has 64 configurations, (Q6=T\times T\), with the established decomposition
[
64=1+7+7+49.
]
A two-component spinor is not a second copy of the configuration set chosen arbitrarily: it is the fibre of the spin representation. The kinematic spinor space is therefore
[
\mathcal H_{\rm spin}=\mathbb C^{64}\otimes\mathbb C^2,
\qquad \dim_{\mathbb C}\mathcal H_{\rm spin}=128.
]
This count does not prove that 128 independent physical states survive constraints, gauge identifications, or field equations.

## 2. Spin lift of an octant rotation

For each signed octant (s=(s_x,s_y,s_z)\in\{\pm1\}^3), retain the signed local azimuthal axis
[
n_s=\frac{1}{\sqrt2}(-s_y,s_x,0).
]
The spin lift of a rotation by angle \(\vartheta\) around this axis is
[
U_s(\vartheta)=\exp\left[-\frac{i\vartheta}{2}
(n_{sx}\sigma_x+n_{sy}\sigma_y+n_{sz}\sigma_z)\right].
]
Since (n_s\cdot\sigma) squares to the identity,
[
U_s(2\pi)=-I_2,\qquad U_s(4\pi)=+I_2.
]
The first equality is the sign change after 360 degrees; the second is the return after 720 degrees. The script verifies both for all eight signed octant axes and checks unitarity.

## 3. Lifted Q6 operator structure

If (D_{64}\) is a future operator on the 64 configurations, its spinorial lift is not automatically (D_{64}\otimes I_2): the correct operator must include the spin connection along edges. In a discrete link formulation, each oriented edge (v\to w) carries a Spin(3) transporter
[
U_{vw}=\mathcal P\exp\left[-\frac14\int_{v}^{w}
\omega_{\mu ab}\gamma^{ab}\,dx^\mu\right],
\]
with (U_{wv}=U_{vw}^{-1}). Holonomy around closed paths is then compared in Spin(3), not only in SO(3). A loop representing a 2\pi frame rotation has lift (-I); a 4\pi loop has (+I).

The link paths, edge tetrads, and cap transition functions must be specified before numerical edge transporters or a physical (128\times128) Dirac matrix can be claimed. The present script audits the universal spin lift and octant sign data, not those missing geometric inputs.

## 4. What this resolves

The 720-degree property belongs to the spinorial representation. It is not a scalar property of the Kerr angular shift, nor is it obtained by merely changing the sign of \(\omega\) in selected octants. The signed octant axes determine the local rotation generators; the SU(2) lift supplies the double-valued representation.

## 5. Reproduction

```bash
python scripts/audit_q6_spin3_octant_lift.py
python -m unittest tests.test_q6_spin3_octant_lift -v
```
The script writes `research/data/Q6_SPIN3_OCTANT_LIFT_2026-12-13.json`.

## 6. Scope

This is an exact representation-theoretic certificate. It does not yet derive a spinorial connection from the full FPS metric, solve a PSU–Anti-Twin throat, or establish that the 49 mixed Q6 modes are independent eigenmodes.
