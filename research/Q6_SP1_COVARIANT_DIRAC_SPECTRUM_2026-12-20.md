# Q6 Sp(1)-covariant Dirac-type operator: exact active-plane spectrum

**Date:** 2026-12-20  
**Status:** exact finite-dimensional matrix certificate  
**Parent:** merged Q6 quaternionic/Clifford and Sp(1) connection audit, PR #676

## 1. Purpose and reuse of established work

This audit does not reconstruct the quaternion algebra or introduce a second quaternion convention. It imports the exact multiplication table, right-regular quaternion matrices, link assignment, and plaquette audit from:

- `audits/q6_quaternionic_sp1_connection.py`
- `audits/q6_quaternionic_clifford_dirac.py`

The inherited link assignment is
\[
q_1=i,\qquad q_2=j,\qquad q_3=q_4=q_5=q_6=1.
\]
The parent audit certifies 240 square faces, with holonomy (-I_4) on the 16 faces in coordinate plane 12 and (+I_4) on the other 224 faces.

The present task is narrower: couple the already-existing links to an explicitly constructed finite-dimensional Dirac-type matrix and verify its matrix identities directly.

## 2. Active-square covariant shifts

Let (P_1,P_2) be the two bit-flip permutation matrices on the four vertices of the active square. Let (R_i,R_j) be the right-regular matrices returned by the merged quaternionic connection implementation. Define
\[
U_1=P_1\otimes R_i,\qquad U_2=P_2\otimes R_j
\]
on the 16-dimensional active graph-fibre space.

The audit checks, using the inherited matrices,
\[
U_a^*=-U_a,\qquad U_a^2=-I_{16},\qquad
U_1U_2=-U_2U_1.
\]
In particular, no fresh quaternion matrices are defined in this audit.

## 3. Explicit Hermitian Dirac-type matrix

Use the six (8\times8) Hermitian Clifford generators already specified in the parent Q6 construction:
\[
\gamma_r\gamma_s+\gamma_s\gamma_r=2\delta_{rs}I_8.
\]
On the active 12-plane define
\[
D_{12}=-i\left(\gamma_1\otimes U_1+
                    \gamma_2\otimes U_2\right)
\]
on a 128-dimensional complex space. Since the (U_a) are anti-Hermitian, (D_{12}) is Hermitian.

Set
\[
K=(\gamma_1\gamma_2)\otimes(U_1U_2).
\]
The exact audit constructs the full (128\times128) matrices and verifies:
\[
K^*=K,\qquad K^2=I_{128},\qquad
\operatorname{tr}K=0,
\]
and, by direct Gaussian-integer matrix multiplication,
\[
\boxed{D_{12}^2=2I_{128}-2K.}
\]
Thus (K) has eigenvalues (+1,-1), each with multiplicity 64. Consequently (D_{12}^2) has eigenvalue 0 with multiplicity 64 and eigenvalue 4 with multiplicity 64.

The inherited six-dimensional chirality
\[
\Gamma_7=i\gamma_1\gamma_2\gamma_3\gamma_4\gamma_5\gamma_6
\]
is also constructed and checked directly. It anticommutes with (D_{12}), pairing the nonzero eigenvalues with opposite signs. Hence
\[
\boxed{\operatorname{Spec}(D_{12})=
\{0^{(64)},(+2)^{(32)},(-2)^{(32)}\}.}
\]

These claims are supported by actual matrix products, not by hard-coded assertions about the dimensions or the spectrum.

## 4. Lift to all 64 Q6 vertices

The selected connection is nontrivial only in the first two coordinate directions. The remaining four Q6 bits are spectators for this particular operator and contribute a factor (2^4=16). Equivalently, the full operator is (D_{12}\otimes I_{16}) with the tensor factors ordered as spin, active square plus quaternionic fibre, and spectator bits.

Therefore the full dimension is
\[
8\cdot4\cdot4\cdot16=2048,
\]
and
\[
\boxed{\operatorname{Spec}(D_{Q6}^{(12)})=
\{0^{(1024)},(+2)^{(512)},(-2)^{(512)}\}.}
\]

## 5. Evidence boundary

- **EXACT_CERTIFICATE:** reuse of the merged Sp(1) link data; the 240 plaquette count and 16/224 holonomy split; link anti-Hermiticity and anticommutation; Clifford relations; Hermiticity of the explicit (D_{12}) matrix; the explicit (K) involution and trace; the matrix factorization (D_{12}^2=2I-2K); and the chirality pairing.
- The operator is a finite-dimensional two-direction covariant Dirac-type/hopping matrix. It is not yet a standard continuum-consistent lattice discretization of a differential Dirac operator.
- The other four coordinates contribute degeneracy only. This is not a genuinely six-direction propagating operator.
- No continuum limit, Lorentzian signature, Einstein equation, dynamical gauge action, or physical identification of the spectrum is claimed.
- The high spectral degeneracy is real for this deliberately restricted operator. The next useful test is to add another independent curvature plane or a controlled symmetry-preserving perturbation and calculate the exact splitting and commutant.

## 6. Reproducibility

- Parent quaternionic connection: `audits/q6_quaternionic_sp1_connection.py`
- Parent Clifford construction: `audits/q6_quaternionic_clifford_dirac.py`
- This spectral audit: `audits/q6_sp1_covariant_dirac_spectrum.py`
- Test: `tests/test_q6_sp1_covariant_dirac_spectrum.py`
- Workflow: `.github/workflows/q6-sp1-covariant-dirac.yml`

Run:
```bash
python audits/q6_sp1_covariant_dirac_spectrum.py
python -m pytest -q tests/test_q6_sp1_covariant_dirac_spectrum.py
```
