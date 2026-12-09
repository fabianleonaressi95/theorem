# PSU–Q6 zero-point energy and ER=EPR
**Date:** 2026-12-08  
**Status:** exact finite oscillator model; physical mode spectrum and gravitational backreaction remain open.

## 1. Purpose and scope

Add zero-point energy (ZPE) to the two-face Q6 model in a way that depends on
its normal-mode spectrum and inter-face coupling. The implementation is a
finite-dimensional quadratic oscillator model. It does not claim that the
result is the absolute vacuum energy of quantum gravity, the observed
cosmological constant, or a derived source of PSU curvature.

The two faces remain the oriented sides of one surface. Their oscillator
Hilbert factors are a model choice; they are not automatically two asymptotic
universes.

## 2. Coupled Q6 oscillator Hamiltonian

Let each face carry 64 mass-normalized mode coordinates and momenta:
\[
q_\pm,p_\pm\in\mathbb R^{64}.
\]
For a positive frequency list \(\omega_A>0\), and nonnegative coupling
\(\kappa\), define
\[
H=\frac12p^Tp+\frac12q^TKq,
\quad
K=\begin{pmatrix}
D+\kappa I&-\kappa I\\
-\kappa I&D+\kappa I
\end{pmatrix},
\quad D=\operatorname{diag}(\omega_A^2).
\]
This is a phenomenological face-locking spring. It is not yet derived from
the QLG connection, PSU action, or a throat boundary condition.

The symmetric/antisymmetric variables
\[
q_s=(q_++q_-)/\sqrt2,\qquad
q_a=(q_+-q_-)/\sqrt2
\]
diagonalize the face coupling:
\[
K_s=D,\qquad K_a=D+2\kappa I.
\]
Therefore the exact finite-model vacuum energy is
\[
E_0(\kappa)=\frac{\hbar}{2}
\sum_{A=0}^{63}\left[\omega_A+\sqrt{\omega_A^2+2\kappa}\right].
\]
The uncoupled reference is \(E_0(0)=\hbar\sum_A\omega_A\), and
\[
\Delta E_{\rm ZPE}(\kappa)=\frac{\hbar}{2}
\sum_A\left[\sqrt{\omega_A^2+2\kappa}-\omega_A\right]\ge0.
\]
This difference is finite for the 64-mode truncation. For small coupling,
\[
\Delta E_{\rm ZPE}
=\frac{\hbar\kappa}{2}\sum_A\frac1{\omega_A}
+O(\kappa^2).
\]

## 3. Gaussian vacuum entanglement

For this quadratic Hamiltonian, the ground-state covariance matrices are
\[
Q=\langle qq^T\rangle=\frac{\hbar}{2}K^{-1/2},\qquad
P=\langle pp^T\rangle=\frac{\hbar}{2}K^{1/2},
\quad \langle\{q,p\}\rangle=0.
\]
Restrict Q and P to the plus-face blocks. The symplectic eigenvalues
\(\nu_A\) of the reduced covariance satisfy \(\nu_A\ge\hbar/2\), and
the face entanglement entropy is
\[
S_+=\sum_A\left[
(n_A+1)\log(n_A+1)-n_A\log n_A
\right],\qquad n_A=\nu_A/\hbar-1/2.
\]
For \(\kappa=0\), the faces factorize and \(S_+=0\). For \(\kappa>0\),
the coupled Gaussian ground state is entangled. In this symmetric paired
oscillator model, each Q6 mode contributes independently; more general
off-diagonal mode couplings can mix the 1+7+7+49 sectors.

## 4. Preserve the Q6 decomposition

The canonical single-face basis is ordered as
\[
64=1+7+7+49.
\]
The code reports the diagonal-block traces of \(\sqrt K\) in these four
subspaces, separately for each face. These projected weights sum to the
total ZPE, but they are not independent physical energies if \(\sqrt K\)
has off-diagonal blocks. The full 128-dimensional matrix must be retained
when adding geometry-derived mode mixing.

## 5. Relation to PSU geometry and ER=EPR

The model now has two calculable quantities:
- a coupling-dependent vacuum-energy shift \(\Delta E_{\rm ZPE}\);
- a coupling-dependent face entanglement entropy \(S_+\).

This is a useful diagnostic bridge, not yet ER=EPR. In the present spring
model both quantities depend on the same input parameter \(\kappa\), so
their correlation is imposed by construction. A physical result requires
deriving \(\kappa\) (or a full off-diagonal stiffness operator) from a
gauge-covariant relative connection, extrinsic geometry, or throat action.
It must then test whether the relation persists under basis changes and
refinement.

The next geometric extension should replace \(\kappa I\) with a
positive semidefinite matrix \(C[e_+,e_-,\omega_+,\omega_-,\Lambda_{+-}]\)
derived from the PSU/QLG data, preserving all 1+7+7+49 blocks and their
cross-couplings.

## 6. Renormalization and gravitational backreaction

The finite 64-mode value is a truncation-dependent vacuum energy. It is not
the physical absolute ZPE. In a continuum theory, \(\frac12\hbar\sum\omega\)
is generally divergent and requires a regulator, subtraction prescription,
and renormalization conditions. A Casimir-like observable is a difference
between specified configurations with the same regulator and boundary
conditions. The finite coupled-minus-uncoupled shift above is a well-defined
quantity of this finite model only.

To source gravity, one must derive the renormalized stress-energy tensor
from an action and include it in the gravitational field equations. One
must not simply add this oscillator number to the Penrose–Diósi
branch-difference energy or identify it with a cosmological constant.
