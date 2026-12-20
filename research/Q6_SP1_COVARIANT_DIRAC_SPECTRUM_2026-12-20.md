# Q6 Sp(1)-covariant Dirac operator: exact active-plane spectrum

**Date:** 2026-12-20  
**Status:** exact finite-dimensional certificate for a two-direction covariant operator  
**Parent result:** Q6 quaternionic/Clifford construction and Sp(1) link connection (PR #676)

## 1. Purpose

This note advances the existing Q6 link construction by coupling the links to a Hermitian covariant Dirac operator and deriving its spectrum exactly. It does not claim a six-direction continuum Dirac limit.

The Q6 Hilbert space is
\[
\mathcal H=\mathbb C^8_{\rm spin}\otimes
\mathbb C^{64}_{\rm graph}\otimes\mathbb C^4_{\mathbb H},
\qquad \dim_{\mathbb C}\mathcal H=2048.
\]
The links are those already audited:
\[
q_1=i,\quad q_2=j,\quad q_3=\cdots=q_6=1.
\]

## 2. Covariant shifts on the active square

On the first two graph coordinates, let \(P_1,P_2\) be the two bit-flip permutation matrices on four vertices. Let \(R_i,R_j\) be right multiplication on \(\mathbb H\). Define
\[
U_1=P_1\otimes R_i,\qquad U_2=P_2\otimes R_j
\]
on the 16-dimensional active graph-fibre space.

Exact integer-matrix multiplication gives
\[
U_1^*=-U_1,\quad U_2^*=-U_2,\quad
U_1^2=U_2^2=-I_{16},\quad U_1U_2=-U_2U_1.
\]
The anticommutation is the operator-level expression of the noncommuting quaternionic links in the 12-plane.

## 3. Hermitian covariant Dirac operator

Let \(\gamma_1,\gamma_2\) be the first two Hermitian generators in the existing 8-dimensional complex Clifford representation, so
\[
\gamma_a^* = \gamma_a,\quad \gamma_a^2=I_8,\quad
\gamma_1\gamma_2=-\gamma_2\gamma_1.
\]
Define the active-plane operator
\[
D_{12}=-i(\gamma_1\otimes U_1+\gamma_2\otimes U_2)
\]
on \(\mathbb C^8\otimes\mathbb C^{16}\), of dimension 128. It is Hermitian because each \(U_a\) is anti-Hermitian.

Set
\[
K=(\gamma_1\gamma_2)\otimes(U_1U_2).
\]
Using the two anticommutation relations,
\[
K^2=(\gamma_1\gamma_2)^2\otimes(U_1U_2)^2
=(-I_8)\otimes(-I_{16})=I_{128}.
\]
Also \(\operatorname{tr}K=0\), since \(\operatorname{tr}(\gamma_1\gamma_2)=0\). Thus the eigenvalues of \(K\) are \(+1\) and \(-1\), each with multiplicity 64.

Expanding the square of \(D_{12}\) gives
\[
\boxed{D_{12}^2=2I_{128}-2K.}
\]
Therefore
\[
\operatorname{Spec}(D_{12}^2)=
\begin{cases}
0 & \text{multiplicity }64,\\
4 & \text{multiplicity }64.
\end{cases}
\]
The inherited chiral grading anticommutes with \(D_{12}\), so the nonzero eigenvalues pair:
\[
\boxed{\operatorname{Spec}(D_{12})=
\{0^{(64)},(+2)^{(32)},(-2)^{(32)}\}.}
\]

## 4. Lift to Q6

The remaining four Q6 coordinates are spectators for this selected connection and operator. Their multiplicity is \(2^4=16\). Hence on the full 2048-dimensional spin-graph-fibre space:
\[
\boxed{\operatorname{Spec}(D_{Q6}^{(12)})=
\{0^{(1024)},(+2)^{(512)},(-2)^{(512)}\}.}
\]
This is an exact algebraic spectrum, not a floating-point diagonalization.

## 5. Interpretation and limits

- **EXACT_CERTIFICATE:** quaternionic link identities, anti-Hermiticity, link anticommutation, the factorization of \(D_{12}^2\), and the multiplicities above.
- The operator is deliberately supported on the 12-plane, where the nontrivial \(Sp(1)\) curvature lives.
- The other four coordinates contribute degeneracy only; this is not yet a genuinely six-direction propagating Dirac operator.
- No continuum limit, Lorentzian signature, Einstein equation, dynamical gauge action, or physical identification of the spectrum is claimed.
- The spectrum is highly degenerate. The next gate is to introduce a controlled perturbation or a second noncommuting plaquette plane, then recompute the exact symmetry decomposition and spectral splitting.

## 6. Reproducibility

- Audit: `audits/q6_sp1_covariant_dirac_spectrum.py`
- Test: `tests/test_q6_sp1_covariant_dirac_spectrum.py`
- Workflow: `.github/workflows/q6-sp1-covariant-dirac.yml`

Run:
```bash
python audits/q6_sp1_covariant_dirac_spectrum.py
python -m pytest -q tests/test_q6_sp1_covariant_dirac_spectrum.py
```
