# Temporal-interface covariance and jump identities

**Record key:** TEMPORAL_INTERFACE_COVARIANCE_JUMP_2026-12-06  
**Area:** Maxwell / Lorentzian geometry / Q6  
**Status:** PROVED (standard conditional identities); OPEN (Q6 extension)  
**Related research note:** `research/TEMPORAL_INTERFACES_TETRAD_SPINOR_Q6_2026-12-06.md`

## Scope

This record collects three standard results relevant to temporal interfaces. It does not claim a new physical law, a new spacetime metric, or a completed Q6 discretization.

## 1. Coframe norm invariance

Let \(e^a{}_{\mu}\) be an invertible Lorentzian coframe, \(k_\mu\) a covector, and \(k_a=e_a{}^{\mu}k_\mu\). Under a local Lorentz change of frame, the components transform in the covector representation. Since \(\Lambda^T\eta\Lambda=\eta\),
\[
\eta^{ab}k'_ak'_b=\eta^{ab}k_ak_b.
\]

**Proof.** This is the defining quadratic-form invariance of the Lorentz group after applying the inverse representation to the covector components. **Classification: PROVED; standard identity.**

## 2. Temporal jump conditions

Assume a homogeneous source-free medium with instantaneous constitutive laws \(\mathbf D=\epsilon(t)\mathbf E\), \(\mathbf B=\mu(t)\mathbf H\), and finite step discontinuities in \(\epsilon,\mu\) at \(t_0\). Assume bounded fields and no delta-supported impulsive sources. Integrating
\[
\nabla\times\mathbf E=-\partial_t\mathbf B,\qquad
\nabla\times\mathbf H=\partial_t\mathbf D
\]
across a vanishing interval about \(t_0\) yields
\[
\mathbf B(t_0^+)=\mathbf B(t_0^-),\qquad
\mathbf D(t_0^+)=\mathbf D(t_0^-).
\]

**Proof.** The time integrals of the bounded spatial curls vanish as the interval shrinks; the remaining terms are the jumps of \(\mathbf B\) and \(\mathbf D\). Delta-supported source terms would contribute finite impulses and are excluded by assumption. **Classification: PROVED under stated hypotheses.**

## 3. Spatial Fourier-label conservation

If the constitutive coefficients depend on time only, the Maxwell operator remains spatially translation invariant. Fourier transformation in space diagonalizes the spatial translations, so each spatial Fourier label evolves independently through the temporal quench.

**Proof.** Spatial derivatives become multiplication by \(i\mathbf k\), and no coefficient mixes different spatial Fourier labels. **Classification: PROVED under spatial homogeneity.**

## 4. Open Q6 extension

A Q6 model with 64 vertices, 192 edges and 240 square faces does not automatically carry a Lorentzian coframe or a four-dimensional wave covector. An explicit vertex coframe, independent edge connection, gauge-covariant discrete phase derivative, constitutive operator and temporal update must be specified. A face holonomy is curvature data, not a temporal-reflection amplitude.

**Classification: OPEN.** No discrete jump theorem, continuum limit, or physical validation is claimed.


## 5. Reference implementation

A single-mode analytic temporal-scattering reference solver has been added at `src/temporal_maxwell_interface.py`. It solves the ideal 1D homogeneous constitutive-step matching problem and returns the two temporal branches and \(\mathbf D\)/\(\mathbf B\) jump residuals. Tests are in `tests/test_temporal_maxwell_interface.py`; CI is configured in `.github/workflows/temporal-maxwell-interface.yml`.

This implementation is not FDTD, does not include material dispersion/nonlocality or a microscopic pump model, and does not establish a Q6 continuum limit. Its output is a reference for the explicitly stated idealized model only. CI status remains pending until a workflow run completes successfully.


## 6. Finite Q6 cochain-level jump map

A finite-dimensional Q6 analogue is implemented in `src/q6_temporal_maxwell_interface.py`. With \(M_{\epsilon,\pm}\) SPD on \(C^1\) and \(M_{\mu,\pm}\) SPD on \(C^2\), it defines \(D_-=M_{\epsilon,-}E_-\), \(B_-=M_{\mu,-}H_-\), and sets \(E_+=M_{\epsilon,+}^{-1}D_-\), \(H_+=M_{\mu,+}^{-1}B_-\). The module uses the existing Q6 dimensions \((64,192,240)\) and checks \(D_1D_0=0\).

**Classification:** finite cochain constitutive matching is implemented and tested by a dedicated CI workflow; it is not a full discrete Maxwell evolution or gauge-covariant Lorentzian coframe/connection model. The latter remains OPEN.
