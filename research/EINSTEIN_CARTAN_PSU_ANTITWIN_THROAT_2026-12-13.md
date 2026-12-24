# Einstein–Cartan spin source at the generalized PSU–Anti-Twin throat

**Status: EXACT_CARTAN_ALGEBRA; METRIC_BACKREACTION OPEN.**

## 1. Independent connection and Cartan equation

Use an independent metric-compatible connection
\[
\Gamma^\rho{}_{\mu\nu}=\{^\rho{}_{\mu\nu}\}+K^\rho{}_{\mu\nu},
\qquad
T^\rho{}_{\mu\nu}=2\Gamma^\rho{}_{[\mu\nu]}.
\]
With the index convention used by the audit, define
\[
T_a=T_{ab}{}^b,\qquad
T_{ab}{}^c+\delta_a^cT_b-\delta_b^cT_a
=\kappa\,\sigma_{ab}{}^c,
\quad \kappa=8\pi G\ (c=1).
\]
Here \(\sigma_{ab}{}^c\) is the spin current, antisymmetric in its first two indices. Contracting \(c=b\) gives
\[
T_a=-\frac{\kappa}{2}\sigma_{ab}{}^b.
\]
Substitution yields the exact algebraic solution
\[
\boxed{T_{ab}{}^c=\kappa\sigma_{ab}{}^c
+\frac{\kappa}{2}
(\delta_a^c\sigma_b-\delta_b^c\sigma_a)},
\qquad \sigma_a=\sigma_{ab}{}^b.
\]
The script verifies the Cartan equation component by component.

## 2. Dirac-type axial source

For minimally coupled Dirac matter, the spin current is totally antisymmetric and can be represented (up to the stated epsilon/sign convention) by
\[
\sigma_{ab}{}^c=\frac14\epsilon_{ab}{}^c{}_d A^d,
\qquad A^d=\bar\psi\gamma^d\gamma^5\psi.
\]
It has zero trace. Therefore
\[
\boxed{T_{ab}{}^c=\kappa\sigma_{ab}{}^c}
\]
is purely axial. This is the algebraic Cartan sector, not yet a solution for the spinor field or its stress tensor. In ordinary Einstein–Cartan theory torsion is algebraically tied to spin; it is not an independently propagating wave in the minimal theory. Eliminating it produces a local spin–spin (four-fermion) interaction. The coefficient/sign of that interaction depends on action and gamma-matrix conventions; the code deliberately fixes the Cartan normalization and does not infer a stress tensor from an unspecified spin state.

## 3. What the throat geometry requires

The previously verified Levi-Civita throat contraction is
\[
G_{\hat a\hat b}k_r^ak_r^b=-2\frac{r_2}{r_0},
\qquad k_r=(1,1,0,0).
\]
If the metric equation is written after eliminating torsion as
\[
G^{(LC)}_{\mu\nu}=8\pi G
\big(T^{\rm matter}_{\mu\nu}+T^{\rm spin}_{\mu\nu}\big),
\]
then the total effective source must obey
\[
\boxed{T^{\rm matter}_{kk}+T^{\rm spin}_{kk}
=-\frac{r_2}{4\pi G r_0}}
\]
(with \(G=1\) in the numeric audit). Hence, if the ordinary matter sector is assumed to satisfy \(T^{\rm matter}_{kk}\ge0\), the torsion-induced spin correction must be sufficiently negative:
\[
T^{\rm spin}_{kk}
=-\frac{r_2}{4\pi G r_0}-T^{\rm matter}_{kk}.
\]
This is a necessary throat-level condition, not proof that the Dirac/EC spin interaction actually supplies it. The Cartan equation alone fixes torsion from spin; it does not fix \(T^{\rm spin}_{kk}\) without the matter action, state, and metric variation of the eliminated interaction.

## 4. What is and is not established

- **EXACT_CARTAN_ALGEBRA:** general algebraic solution for torsion from the spin current.
- **EXACT_CARTAN_ALGEBRA:** trace-free Dirac axial current gives purely axial torsion; component tests verify the Cartan equation.
- **EXACT_GEOMETRIC_REQUIREMENT:** the throat metric requires a negative total radial null source proportional to \(-r_2/r_0\).
- **OPEN:** choose a concrete spinor or spin-fluid state, derive its stress tensor including the induced four-fermion term, solve the coupled Dirac–Cartan equations on the two-ended rotating geometry, and recompute the metric.
- **OPEN:** only after that should the Frolov–Zelnikov nonlocal operator be added. Mixing a spectral damping factor into the Cartan equation without deriving it from an action would not be a valid Einstein–Cartan–Frolov–Zelnikov solution.

## 5. References

1. M. Tecchiolli, “On the Mathematics of Coframe Formalism and Einstein–Cartan Theory—A Brief Review,” *Universe* 5 (2019), 206. https://doi.org/10.3390/universe5100206.
2. F. Cabral, F. S. N. Lobo, D. Rubiera-Garcia, “Einstein–Cartan–Dirac gravity with U(1) symmetry breaking,” *Eur. Phys. J. C* 79 (2019), 1023. https://doi.org/10.1140/epjc/s10052-019-7536-3.
3. “The phase structure of Einstein–Cartan theory,” arXiv:0804.4619 (2008), for the algebraic Cartan relation and induced axial four-fermion term.



The executable audit and regression suite are wired to the `PSU–Anti-Twin Einstein–Cartan Cartan-source audit` GitHub Actions workflow.
