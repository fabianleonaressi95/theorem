# Quaternion–Jones–Stokes–Q6 Bridge v0.1

**Status:** numerical cross-audit; imports and respects the existing Jones–Stokes–Q6 obstruction audit. No experimental fit and no photon-to-Q6 encoding is asserted.

## 1. Continuous representation bridge

A unit quaternion q=(w,x,y,z) defines U(q)=wI-i(x sigma_x+y sigma_y+z sigma_z) in SU(2). For a polarization density matrix rho=(I+s.sigma)/2, the unitary action rho -> U(q) rho U(q)^dagger induces s -> R(q)s, where (0,R(q)s)=q(0,s)q^-1. This is the standard double covering SU(2)->SO(3). Its kernel is {+1,-1}: q and -q give opposite Jones matrices but the same density-matrix/Stokes action.

The audit checks this identity on deterministic seeded random samples.

## 2. The discrete Q6 interface is not automatic

The existing research/JONES_STOKES_Q6_INTERTWINER_AUDIT_2026-12-06.md and scripts/audit_jones_stokes_q6_intertwiner.py establish a parity obstruction for the proposed direct relation between the Jones antiunitary spin flip Theta^2=-I and the Q6-side unitary sheet exchange tau^2=+I. The direct intertwiner is zero; a scalar phase does not remove the mismatch.

The same audit records a restricted construction on W=C^2 tensor Cw, for real w, using Sigma_0=(i sigma_2 tensor I_3)K with Sigma_0^2=-I. This is not a full D6-covariant identification: the existing audit records loss of D6 rotation symmetry. It does not identify all Q6 states with photon polarizations.

## 3. What v0.1 establishes

- Quaternionic SU(2) action on Jones spinors induces the quaternion rotation on the Stokes 3-vector.
- The SU(2)->SO(3) double-cover property is numerically checked.
- The direct Jones-to-tau Q6 obstruction is imported and reported, not bypassed.
- The restricted Sigma_0 result and full-D6 obstruction remain as stated by the pre-existing audit.

## 4. What remains OPEN

- A calibrated map from optical modes, polarization, or measured Stokes data to Q6 vertices.
- Whether Q6 predicts held-out observations better than continuous SU(2), SO(3), or standard channel models.
- Atmospheric propagation, q-plate spin-orbit conversion, and the photon–ytterbium-ion interface.
- Whether a larger representation space supports a physically justified D6-compatible quaternionic structure.

## 5. Reproducibility

Run: python -m audits.quaternion_jones_stokes_q6_bridge
Tests: pytest -q tests/test_quaternion_jones_stokes_q6_bridge.py

A passing audit establishes the stated algebraic/numerical identities only. It does not establish an experimental result or a Q6 physical encoding.
