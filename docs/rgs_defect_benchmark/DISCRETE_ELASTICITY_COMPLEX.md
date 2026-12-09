# Discrete elasticity complex: first compatible periodic prototype

## Scope and epistemic status

**Status: DERIVED algebraic identities + NUMERICALLY_VERIFIED implementation tests.**

This module introduces a periodic-grid compatible finite-difference complex for
two-dimensional linear elasticity. It is the first concrete algebraic bridge
between the Volterra Airy benchmark and the repository's discrete Hodge/FEEC
programme. It is deliberately not labelled a complete FEEC discretization.

Implementation:
- `models/discrete_elasticity_complex.py`
- `tests/test_discrete_elasticity_complex.py`

Related benchmark:
- `scripts/rgs_volterra_elastic_limit.py`
- `docs/rgs_defect_benchmark/VOLTERRA_AIRY_STRESS_ENERGY_AUDIT.md`

## 1. Periodic commuting differences

On an nx by ny periodic grid, define forward differences
[
D_x f_{i,j}=(f_{i,j+1}-f_{i,j})/h_x,qquad
D_y f_{i,j}=(f_{i+1,j}-f_{i,j})/h_y.
]
Periodic shifts commute: (D_xD_y=D_yD_x).

For displacement (u=(u_x,u_y)), define
[
arepsilon_{xx}=D_xu_x,quad
arepsilon_{yy}=D_yu_y,quad
arepsilon_{xy}=\tfrac12(D_yu_x+D_xu_y).
]
The discrete Saint-Venant incompatibility is
[
\operatorname{inc}_h\varepsilon
=D_y^2\varepsilon_{xx}+D_x^2\varepsilon_{yy}
-2D_xD_y\varepsilon_{xy}.
]
Substitution gives
[
\operatorname{inc}_h(\operatorname{symgrad}_h u)=0,
]
because the periodic difference operators commute. This is an algebraic
identity; floating-point tests should return a residual at roundoff level.

## 2. Adjoint operators and equilibrium

The tensor inner product uses the Frobenius convention
[
\langle e,s\rangle_F
=\sum(e_{xx}s_{xx}+e_{yy}s_{yy}+2e_{xy}s_{xy}).
]
The adjoint of a forward difference is the negative backward difference.
With this convention, symgrad-star is minus the discrete divergence of
symmetric stress. The implementation tests the adjoint identity directly.

A discrete Airy stress is defined by
[
\sigma_{xx}=D_y^2\Phi,\quad
\sigma_{yy}=D_x^2\Phi,\quad
\sigma_{xy}=-D_xD_y\Phi.
]
It satisfies
[
D_x\sigma_{xx}+D_y\sigma_{xy}=0,\qquad
D_x\sigma_{xy}+D_y\sigma_{yy}=0
]
up to floating-point roundoff, by commutation.

For isotropic plane strain,
[
\sigma_{xx}=\lambda(\varepsilon_{xx}+\varepsilon_{yy})
+2\mu\varepsilon_{xx},\quad
\sigma_{yy}=\lambda(\varepsilon_{xx}+\varepsilon_{yy})
+2\mu\varepsilon_{yy},\quad
\sigma_{xy}=2\mu\varepsilon_{xy},
]
and the energy density is \(\frac12\sigma:\varepsilon\).

## 3. Relation to the Volterra benchmark

The existing Volterra benchmark compares two regularized incompatibility
sources (a wedge-disclination dipole and a matched edge-dislocation source)
through one periodic Fourier Airy solver. Its small-separation parameter is
(d/\sigma), with Burgers magnitude (b=\Omega d).

The present module supplies a compatible discrete differential structure:
displacement to symmetric strain to incompatibility, plus the adjoint
equilibrium operator and a divergence-free Airy stress construction. The two
pieces are related at the Saint-Venant/Airy operator level, but the existing
Fourier benchmark has **not** yet been rerun using this finite-difference
complex. No cross-discretization agreement, convergence rate, or FEEC error
estimate is claimed by this PR.

## 4. Relation to Q6 and Hodge theory

The repository's Q6 incidence complex has the cochain identity
(D_1D_0=0). The present elasticity complex has the analogous identity
[
\operatorname{inc}_h\circ\operatorname{symgrad}_h=0.
]
This is a structural analogy supported by an explicit operator identity,
not an identification of Q6's incidence matrices with elasticity operators.
A Q6 elasticity model requires a separate choice of tensor-valued cochains,
constitutive/Hodge stars, and boundary or relative-complex data.

The full cubical 6-cube is contractible. A nontrivial dislocation class cannot
be asserted on it without specifying a punctured domain, relative pair, or an
enclosing cycle and its integral cohomology. The Q6 2-skeleton Betti data must
not be conflated with the full cube.

## 5. Next mathematical milestones

1. Assemble the finite-difference operators as sparse matrices and certify
   their exact integer/rational chain identity.
2. Build a discrete Airy solve with the same periodic source and constitutive
   parameters as the Volterra benchmark.
3. Compare stress, strain, energy, and residuals under grid refinement.
4. Implement a conforming displacement/stress FEEC or mixed formulation and
   establish a commuting projection diagram.
5. Only then construct a Q6 tensor-valued elasticity complex on a specified
   defect domain and compute its integral cohomology class.

## 6. Reproduction

Run `pytest -q tests/test_discrete_elasticity_complex.py`.
