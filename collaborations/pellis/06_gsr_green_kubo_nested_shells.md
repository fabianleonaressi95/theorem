# GSR–Green–Kubo model for ten golden-ratio nested shells

**Date:** 2026-12-13  
**Status:** MODEL SPECIFICATION / REPRODUCIBLE NUMERICAL KERNEL; physical identification OPEN  
**Relation:** Stergios Pellis, *Fine-Structure Constant via the Golden Spheres Resonance*; see the existing Pellis audit documents 04 and 05.

## 1. Scope and claim discipline

This note specializes the Pellis golden-sphere hierarchy to ten concentric spherical annuli and couples one radial Dirichlet mode on each annulus to a harmonic scalar bath. It supplies a finite-dimensional generalized Langevin model and a numerical implementation of its Green–Kubo memory kernel.

It does **not** claim that this scalar bath is the electromagnetic field, that the chosen spectral density is forced by the Pellis preprint, that the model describes a physical balloon, or that it derives the fine-structure constant.

Statuses:
- **EXACT:** consequence of the declared annular geometry and boundary conditions.
- **MODEL:** explicit modelling choice, not a theorem about nature.
- **NUMERIC:** evaluated by the supplied quadrature code for specified inputs.
- **OPEN:** requires additional physical input or a separate proof.

## 2. Golden annular geometry

Let
\[
\phi=(1+\sqrt5)/2,\quad R_n=R_0\phi^{-n},\quad n=0,\ldots,9,
\]
and
\[
D_n=\{x\in\mathbb R^3:a_n<|x|<R_n\},\quad
a_n=R_n/\phi,\quad d_n=R_n-a_n.
\]
The annuli are disjoint up to their boundary spheres. The scale ratio is exact:
\[
R_{n+1}/R_n=\phi^{-1}.
\]

## 3. Exact radial Dirichlet modes

Retain the fundamental radial sector \ell=0,q=1. With
\[
Y_{00}=1/\sqrt{4\pi},\quad
\psi_n(r,\Omega)=\sqrt{2/d_n}\,
\frac{\sin[p_n(r-a_n)]}{r}Y_{00}(\Omega),\quad p_n=\pi/d_n,
\]
the mode is normalized in L²(D_n,d³x) and vanishes at both boundaries. Its wave number is p_n, hence
\[
\Omega_n=cp_n=\frac{\pi c\phi^{n+2}}{R_0}.
\]
Thus Ω_(n+1)/Ω_n=φ and the Laplacian eigenvalues scale by φ². These statements are exact for the declared annular Dirichlet problem.

## 4. Exact spherical form factor

Define
\[
F_n(k)=\int_{D_n}\overline{\psi_n(x)}j_0(k|x|)\,d^3x,\quad
j_0(z)=\sin(z)/z.
\]
Angular integration gives
\[
F_n(k)=\sqrt{8\pi/d_n}\frac1k
\int_{a_n}^{R_n}\sin[p_n(r-a_n)]\sin(kr)\,dr.
\]
For k≠0,p_n:
\[
\boxed{F_n(k)=\sqrt{8\pi/d_n}\,
\frac{p_n[\sin(kR_n)+\sin(ka_n)]}{k(p_n^2-k^2)}.}
\]
The apparent singularities are removable:
\[
F_n(0)=\sqrt{8\pi/d_n}\frac{R_n+a_n}{p_n},\quad
F_n(p_n)=\sqrt{8\pi/d_n}\frac{d_n\cos(p_na_n)}{2p_n}.
\]
The implementation uses these limits near the removable singularities.

## 5. Microscopic oscillator bath and generalized Langevin equation

**MODEL.** Let Q_n,P_n be ten collective shell coordinates and x_α,p_α harmonic bath coordinates. Take
\[
H=\sum_n(P_n^2/(2M_n)+M_n\Omega_n^2Q_n^2/2)
+\sum_\alpha(p_\alpha^2/(2m_\alpha)+m_\alpha\nu_\alpha^2x_\alpha^2/2)
-\sum_{n,\alpha}Q_nc_{n\alpha}x_\alpha+H_{\rm ct}.
\]
The counterterm is chosen in the standard completed-square convention so that M_nΩ_n² are the renormalized static stiffnesses. The projected bath force is X_n=Σ_α c_(nα)x_α. For a classical canonical harmonic bath,
\[
\Gamma_{nm}(t)=\beta\langle\delta X_n(t)\delta X_m(0)\rangle
=\sum_\alpha\frac{c_{n\alpha}c_{m\alpha}}{m_\alpha\nu_\alpha^2}
\cos(\nu_\alpha t).
\]
The reduced dynamics is
\[
\sum_m M_{nm}\ddot Q_m+\sum_mK_{nm}Q_m+
\sum_m\int_0^t\Gamma_{nm}(t-s)\dot Q_m(s)\,ds=\xi_n(t),
\]
with M_nm=M_nδ_nm and K_nm=M_nΩ_n²δ_nm in the uncoupled-shell reference model. In classical equilibrium,
\[
\langle\xi_n(t)\xi_m(s)\rangle=k_BT\Gamma_{nm}(|t-s|).
\]

## 6. Spectral density: explicit phenomenological choice

Define
\[
J_{nm}(\nu)=\frac{\pi}{2}\sum_\alpha
\frac{c_{n\alpha}c_{m\alpha}}{m_\alpha\nu_\alpha}
\delta(\nu-\nu_\alpha).
\]
Then
\[
\Gamma_{nm}(t)=\frac2\pi\int_0^\infty
\frac{J_{nm}(\nu)}{\nu}\cos(\nu t)\,d\nu.
\]
**MODEL CHOICE, not a Pellis theorem:** choose
\[
\boxed{J_{nm}(\nu)=\gamma\nu e^{-\nu/\Lambda}
F_n(\nu/c)F_m(\nu/c).}
\]
Consequently,
\[
\boxed{\Gamma_{nm}(t)=\frac{2\gamma}{\pi}
\int_0^\infty e^{-\nu/\Lambda}
F_n(\nu/c)F_m(\nu/c)\cos(\nu t)\,d\nu.}
\]
For each ν, J(ν) is positive semidefinite: it is a nonnegative scalar times the rank-one outer product F(ν)F(ν)^T. Off-diagonal entries need not be positive. The kernel is real and symmetric in shell indices.

The parameters R₀,c,γ,Λ,M_n must be supplied in consistent units. Dimensionless test values are numerical benchmarks, not material calibration.

## 7. Frequency-domain response

With the causal transform
\[
\widehat\Gamma_{nm}(\omega)=\int_0^\infty
\Gamma_{nm}(t)e^{i\omega t-0^+t}\,dt,
\]
the inverse response matrix is
\[
D_{nm}(\omega)=K_{nm}-\omega^2M_{nm}
-i\omega\widehat\Gamma_{nm}(\omega).
\]
Resonances are poles/zeros of the analytically continued retarded response, equivalently roots of det D(ω)=0 on the appropriate sheet. A real-frequency determinant zero is not generally the correct criterion for a damped open system. The first implementation computes Γ(t) and the spectral-density integrand; it does not yet locate complex resonance poles.

## 8. Reproducibility

From the repository root, run:
    python -m audits.pellis_gsr_kubo_nested_shells
    python -m unittest tests.test_pellis_gsr_kubo_nested_shells -v

The audit script reports shell radii and a sample 10×10 kernel for explicit user-supplied (R₀,c,γ,Λ,t). It does not silently select physical parameter values. Tests check scale identities, the analytic form factor against direct quadrature, kernel symmetry, and positive semidefiniteness of J(ν).

## 9. Extensions

1. Replace the scalar monopole form factor by the full (ℓ,m,q) spherical Bessel/Hankel mode family used in the Pellis overlap construction.
2. Derive the bath spectral density from a specified microscopic field and coupling, rather than stipulating an Ohmic cutoff.
3. For electromagnetism, use a gauge-consistent vector-field expansion and derive shell forces from the Maxwell stress tensor; scalar j₀ form factors are not an electromagnetic substitute.
4. Define the quartic tensor W_nmpq from the same Hamiltonian before using the nonlinear variational equation.
5. For PSU–Anti-Twin, specify both sectors and their cross-couplings in the Hamiltonian; a block label alone does not establish a wormhole or charge exchange.
6. Only after an independently specified observable and state-selection rule exist may spectral weights be compared with the Pellis function. No derivation of α⁻¹ is claimed.

## 10. Evidence ledger

| Claim | Status |
|---|---|
| Golden annular radii and scale ratio | EXACT |
| Fundamental ℓ=0 Dirichlet eigenfrequency | EXACT |
| Closed form and removable limits of F_n(k) | EXACT |
| Harmonic-bath Green–Kubo formula | EXACT under stated classical equilibrium model |
| Ohmic-exponential factorized J_nm | MODEL |
| Numerical evaluation of Γ_nm(t) | NUMERIC for supplied parameters |
| Complex resonance spectrum | OPEN |
| Electromagnetic Maxwell-stress realization | OPEN |
| PSU–Anti-Twin physical interpretation | OPEN |
| Derivation of fine-structure constant | OPEN |
