# WP2/WP3 — Euclidean 4D FLRW Dirac spectral prototype

**Classification:** finite-dimensional numerical prototype / OPEN.

## Construction

Use a lattice of size $(N_t,N_s,N_s,N_s)$, open nearest-neighbour Euclidean time and periodic spatial directions with at least three sites per spatial axis (to avoid the two-site central-difference degeneracy). At time slice $j$, the spatial scale factor is $a_j>0$. Temporal edge coefficients are $1/\Delta t$; spatial edge coefficients are $1/(a_j\Delta x)$.

Each oriented edge contributes a skew-symmetric matrix $A_\mu$. With the repository's Hermitian Euclidean Clifford matrices $\gamma_\mu$, define

$$D_{\rm lat}=\sum_{\mu=0}^{3} A_\mu\otimes\gamma_\mu,
\qquad D_{\rm lat}^{\dagger}=-D_{\rm lat}.$$

Therefore $H_{\rm lat}=D_{\rm lat}^{\dagger}D_{\rm lat}\geq0$. The prototype computes its positive spectrum, heat trace, dimensionless half-log-determinant proxy, and finite-difference derivatives with respect to $\log a_j$.

## Tests

- Anti-Hermiticity of the discrete Dirac matrix.
- Hermiticity and positivity of $D^\dagger D$.
- Zero-mode separation before the logarithmic determinant.
- Heat trace at zero proper time and monotonicity.
- Dependence on the scale-factor profile.
- Finite-difference scale-factor response.

## Limitations

This is not yet a covariant discretization of the FLRW spin-Dirac operator. It omits the spin connection, a Wilson term or other controlled treatment of fermion doubling, a physical fermionic measure, gauge fixing and ghosts, continuum refinement, heat-kernel renormalization, metric variation, Lorentzian continuation, a conserved stress tensor, and QCD gauge topology.

The response $d\Gamma_{\rm toy}/d\log a_j$ is a derivative of a dimensionless finite-matrix proxy. It is not $T_{00}$ or an energy density. A geometry-dependent determinant does not establish $\rho_{\rm DE}\propto H\Lambda_{\rm QCD}^3$.

## Reproduction

Run pytest -q tests/test_qcd_de_flrw_dirac.py and python -m models.qcd_de_flrw_dirac.

**Epistemic status:** OPEN. Anti-Hermiticity follows algebraically from skew edge matrices and Hermitian Clifford generators. Numerical tests cover small finite lattices only.
