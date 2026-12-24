# Green–Kubo cross transport for the signed-l PSU–Anti-Twin throat

**Status: CONDITIONAL_FRAMEWORK / NUMERIC_ESTIMATOR_IMPLEMENTED / NO_PHYSICAL COEFFICIENT YET.**

## Why it is useful

The Kerr-inspired throat ansatz supplies a local rotation coupling:
\[
\omega_{\rm loc}=\omega-m\Omega(l,\theta),\qquad
\Delta V_{\rm odd}=-2\omega m\Omega/N^2.
\]
This is a term in the wave operator, not yet a macroscopic transfer rate.
Green–Kubo provides the bridge from dynamical current fluctuations to a
linear-response transport coefficient. It is distinct from the retarded
field Green function \(\mathcal G_R\): the latter propagates perturbations;
Green–Kubo integrates current correlations.

## Coupled transfer channels

Let \(Q\) be the operationally defined exchanged charge/polar observable and
\(J_z\) the angular momentum transferred through the throat. Define
\(I_Q=\dot Q_{\rm transfer}\) and \(I_J=\dot J_{z,\rm transfer}\).
Forces must ultimately follow from the model's free energy. A minimal
near-equilibrium convention is
\[
X_Q=-\Delta(\mu_Q/T),\qquad X_J=\Delta(\Omega/T),
\]
with \(\Delta\) denoting the difference between the two sides. Then
\[
\binom{\langle I_Q\rangle}{\langle I_J\rangle}
=
\begin{pmatrix}L_{QQ}&L_{QJ}\\L_{JQ}&L_{JJ}\end{pmatrix}
\binom{X_Q}{X_J}.
\]
For integrated currents in a volume-normalized convention,
\[
L_{ab}(a)=\frac{1}{Vk_BT}\int_0^\infty
\langle\delta I_a(t)\delta I_b(0)\rangle_a\,dt.
\]
For current densities the volume factor changes; physical units require an
explicit convention.

The target cross coefficient is
\[
\boxed{L_{QJ}(a)=\frac{1}{Vk_BT}\int_0^\infty
\langle\delta I_Q(t)\delta I_J(0)\rangle_a\,dt.}
\]
It tests whether an angular-momentum bias can drive polar/charge transfer
between PSU and Anti-Twin.

## Time reversal and spin reversal

If the underlying extensive variables have parities
\(\epsilon_Q=+1\) and \(\epsilon_J=-1\), Onsager–Casimir gives
\[
L_{QJ}(a)=-L_{JQ}(-a).
\]
At \(a=0\), the relation makes this cross block antisymmetric under the
stated parity assignment; it does **not** by itself force each off-diagonal
entry to vanish. Its antisymmetric part is nondissipative/reversible in the
linear entropy-production matrix. A spin-odd contribution can be isolated by
\[
L_{QJ}^{\rm odd}(a)=\tfrac12[L_{QJ}(a)-L_{QJ}(-a)].
\]
The parity assignment must be checked against the precise definition of
the exchanged observable; it is not automatic for an unspecified charge.

## Connection to Q6 and Kirchhoff

On Q6, an oriented edge-current vector \(j\in\mathbb R^{192}\) obeys
\[
\dot q+Bj=0,
\]
where \(B\) is the vertex-edge incidence matrix. This is the Kirchhoff layer:
it defines admissible transfer currents and vertex conservation.
Green–Kubo is the statistical-dynamical layer: it integrates correlations
of those currents. The two fit together, but neither determines the other.

The decomposition \(1+7_{AT}+7_{PSU}+49\) can project the currents only
after the 64 states have a justified product ordering and projectors in that
basis. The RGS seed ordering must not silently be treated as lexicographic
Q3×Q3.

## What the repository estimator does

The script scripts/q6_green_kubo_cross_transport.py accepts a user-supplied
NPZ trajectory with arrays time and currents. It subtracts sample means,
estimates lagged current correlations, integrates over a finite time window,
and reports symmetric and antisymmetric parts. It does not generate a
physical trajectory, infer temperature, choose the physical current, prove
convergence, or produce a physical coefficient without normalization.

## Required for a physical result

1. A dynamical action/equations and stationary reference state.
2. Operational definitions of exchanged \(Q\), angular momentum \(J_z\),
   and their currents through \(l=0\).
3. Boundary conditions and regular throat matching.
4. A justified map from currents to Q6 oriented edges and the
   \(1+7+7+49\) decomposition.
5. A trajectory or computed equilibrium correlator, plus long-time
   convergence and error analysis.

## References

- J. R. Dorfman, *An Introduction to Chaos in Nonequilibrium Statistical
  Mechanics*, Cambridge University Press, chapter “The Green–Kubo formulae”,
  DOI: 10.1017/CBO9780511628870.007.
- *Ab initio Green-Kubo theory*, arXiv:1802.08006, current-correlation
  formula and Onsager reciprocity discussion.
