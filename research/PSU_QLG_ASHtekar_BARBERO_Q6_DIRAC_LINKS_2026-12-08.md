# QLG → Ashtekar–Barbero → Q6 Dirac edge links

**Status:** finite construction from sampled Lorentz-connection data; CI-tested algebraic reduction. The connection samples are inputs. This does not yet solve the QLG/Einstein–Cartan connection field equation or establish a continuum limit.

## 1. Purpose

PR #1102 introduced a Hermitian four-component Dirac–Wilson Hamiltonian on the two-sheet Q6 graph, but accepted SU(2) edge links as external data. This supplement supplies a reproducible adapter from a Lorentz spin-connection sample to those SU(2) links.

The canonical QLG repository already contains `src/rgs_spin_connection.py`, whose `levi_civita_spin_connection` routine computes a torsion-free Lorentz spin connection from a differentiable coframe first jet. Its documented output is `omega_lower[a,b,mu]`. It explicitly does not choose an independent Einstein–Cartan connection or a teleparallel inertial connection. Those remain separate branches.

## 2. Time-gauge reduction

Adopt internal signature
[
\eta_{IJ}=\mathrm{diag}(-1,+1,+1,+1)
]
and the repository convention
[
\Gamma_a^i=-\frac12\epsilon^i{}_{jk}\,\omega_a{}^{jk},
\qquad
K_a^i=-\omega_a{}^{0i},
\qquad
A_a^i=\Gamma_a^i+\gamma K_a^i,
]
where (\gamma\) is the real Barbero–Immirzi parameter.

For the Lorentz-lowered connection (\omega_{IJ\mu}), this becomes
[
\Gamma_\mu^i=-\frac12\epsilon^i{}_{jk}\omega_{jk\mu},
\qquad
K_\mu^i=+\omega_{0i\mu},
\qquad
A_\mu^i=\Gamma_\mu^i+\gamma\omega_{0i\mu}.
]
The sign in the boost term follows from raising the time index with (\eta^{00}=-1). This convention is stated explicitly so it can be compared with the source QLG module rather than inferred from notation.

For an oriented Q6 edge (i\to j), use the embedded displacement
[
\Delta x^\mu_{ij}=(0,X_j-X_i).
]
The current implementation uses one midpoint sample of (\omega_{IJ\mu}) and computes
[
a^k_{ij}=\int_i^j A_\mu^k dx^\mu
\simeq A_\mu^k(x_{ij}^{\rm mid})\Delta x^\mu_{ij}.
]
With (\tau_k=-i\sigma_k/2), the link used in the Hamiltonian block ((i,j)), which transports the spinor at (j) back to (i), is
[
U_{i\leftarrow j}
=\exp(-a^k_{ij}\tau_k)
=\cos\frac{|a|}{2}\,I
-i\sin\frac{|a|}{2}\frac{a^k\sigma_k}{|a|}.
]
The reverse link is its Hermitian adjoint. The exact exponential is evaluated analytically for this single constant/midpoint generator. For a varying noncommuting connection, path ordering and quadrature refinement are still required.

## 3. Implemented API

`derive_q6_spin_links_from_lorentz_connection(positions, lorentz_connection_lower, barbero_immirzi)`

Inputs:
- positions: `(64,3)` or `(2,64,3)`;
- Lorentz-lowered connection samples: `(2,192,4,4,4)`, indexed as `[sheet, edge, I, J, mu]`;
- real Barbero–Immirzi parameter.

The function validates finiteness and antisymmetry in Lorentz indices, performs the time-gauge reduction, returns all `(2,192,2,2)` SU(2) links, and records the integrated Ashtekar–Barbero edge vectors and orientation convention.

`build_q6_two_sheet_dirac` now accepts either externally supplied `spin_links` or `lorentz_connection_lower`, never both. With the latter it derives the links internally and then assembles the same (512\times512) Hermitian two-sheet operator. All 64 modes, including the 49-dimensional mixed sector, remain present.

## 4. Tests

The added tests check:
1. zero Lorentz connection gives identity links;
2. a pure spatial rotation contributes to (\Gamma^i) with the declared sign;
3. a pure boost contributes (\gamma K^i) with the declared Lorentz-signature conversion;
4. derived links feed the two-sheet Dirac Hamiltonian and preserve Hermiticity;
5. non-antisymmetric Lorentz data and simultaneous duplicate link inputs are rejected.

These are finite algebraic convention tests, not evidence that the physical QLG connection has been reconstructed from the PSU geometry.

## 5. What is and is not derived

**Derived in this finite adapter:** the time-gauge SU(2) Ashtekar–Barbero edge link from a supplied Lorentz connection sample, under the displayed conventions and midpoint rule.

**Not derived:** the connection samples themselves; a solution of the independent Einstein–Cartan connection equation; the teleparallel inertial spin connection; a full path-ordered (Spin^+(1,3)) holonomy; boosts as dynamical link degrees of freedom; a 4D temporal link/lapse-shift discretization; or a continuum Dirac limit.

The QLG source `src/rgs_spin_connection.py` currently provides the torsion-free Levi–Civita connection from a coframe jet. It is suitable as a geometric benchmark input. Minimal Einstein–Cartan with fermions instead has an independent connection whose torsion is algebraically sourced by spin current (in the minimal model without torsion kinetic terms); it must not be silently replaced by the Levi–Civita connection. A teleparallel inertial connection is a third, distinct construction.

## 6. Literature and source conventions

- Ashtekar–Barbero variables and their holonomy/flux role: https://arxiv.org/abs/gr-qc/0402053
- Canonical gravity with fermions and the connection/constraint structure: https://arxiv.org/abs/0710.5722
- QLG implementation source: https://github.com/fabianleonaressi95/rgs-qlg-quaternion-bridge/blob/main/src/rgs_spin_connection.py
- QLG convention audit: https://github.com/fabianleonaressi95/rgs-qlg-quaternion-bridge/blob/main/docs/LEVI_CIVITA_SPIN_CONNECTION_CORE.md

## 7. Next gates

1. Supply coframe jets on each Q6 edge midpoint from a declared refinement/interpolation family.
2. Run the existing Levi–Civita kernel on those jets and feed its `omega_lower` output to this adapter as the torsion-free benchmark.
3. Separately solve or prescribe the independent Einstein–Cartan connection and compare its spin links with the Levi–Civita links.
4. Implement path-ordered integration with convergence under edge subdivision.
5. Check local SU(2) gauge covariance, inverse-edge consistency and plaquette conjugacy on all 240 Q6 faces.
6. Only then study the spectrum, zero modes, spectral flow and the 49-mode block response.
