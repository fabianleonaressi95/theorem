# PSU–Anti-Twin: covariant scalar–torsion field equations

Date: 2026-12-10

**Status:** \`EXACT_CERTIFICATE\` for the covariant variational system written below, its flat-spin-connection equation, and the vanishing of the antisymmetric constraint on the diagonal \(T^2\) ansatz. **EXACT_CERTIFICATE** for the corrected symmetry-reduced variation. **OPEN** for a global solution, perturbative stability, and microscopic PSU identification.

## 1. Convention audit: the sign is fixed

Use signature \((-+++)\), the torsion convention
\[
T^\rho{}_{\mu\nu}=\Gamma^\rho{}_{\nu\mu}-\Gamma^\rho{}_{\mu\nu},
\]
and the superpotential convention
\[
S_\rho{}^{\mu\nu}
=K^{\mu\nu}{}_\rho-\delta^\mu_\rho T_\sigma{}^{\sigma\nu}
+\delta^\nu_\rho T_\sigma{}^{\sigma\mu},
\quad
K^\rho{}_{\mu\nu}
=\frac12(T_\mu{}^\rho{}_\nu+T_\nu{}^\rho{}_\mu-T^\rho{}_{\mu\nu}).
\]
The torsion scalar is
\[
\mathbb T=\frac12T^\rho{}_{\mu\nu}S_\rho{}^{\mu\nu}.
\]
For
\[
e^0=N(l)dt,\quad e^1=dl,\quad
e^2=H_1(l)dx,\quad e^3=H_2(l)dy,
\]
with inertial spin connection zero in this proper Cartesian-product frame, direct contraction gives
\[
\boxed{\mathbb T=-2[ab+A(a+b)]},
\quad A=N'/N,\quad a=H_1'/H_1,\quad b=H_2'/H_2.
\]
This is the convention used in the covariant scalar–torsion literature cited below. The earlier reduced audit used the opposite sign. Its sign has now been corrected; all equations in this document use \(\mathbb T\), not the earlier \(+2[ab+A(a+b)]\).

## 2. Covariant action

Take the test action
\[
S=\frac1{2\kappa_g}\int d^4x\,e\,
\left[(M^2+2F(\phi))\mathbb T
-g^{\mu\nu}\partial_\mu\phi\partial_\nu\phi
-2V(\phi)\right]+S_m[e,\chi].
\]
Here \(e=\det(e^a{}_\mu)\), \(\kappa_g>0\), \(F\) and \(V\) are functions to be determined, and \(S_m\) is any additional matter action independent of \(\phi\) and locally Lorentz invariant. For the source-free scalar–torsion test set \(S_m=0\). The flat spin connection \(\omega^a{}_{b\mu}\) is an independent variable subject to \(R^a{}_{b\mu\nu}(\omega)=0\), not a field that may be set to zero in every Lorentz frame.

In the notation of Hohmann–Järv–Ualikhanova, this corresponds to
\[
f(\mathbb T,\phi)=(M^2+2F(\phi))\mathbb T-2V(\phi),
\qquad Z(\phi)=-1.
\]
The overall normalization \(\kappa_g\) is kept separate from the matter convention.

## 3. Full tetrad equations

Let \(\mathring\nabla\) denote the Levi–Civita derivative. The symmetric tetrad equations are
\[
\boxed{\begin{aligned}
&\frac12 f g_{\mu\nu}
+\mathring\nabla_\rho\!\left(f_{\mathbb T}S_{(\mu\nu)}{}^\rho\right)
-\frac12 f_{\mathbb T}
 S_{(\mu}{}^{\rho\sigma}T_{\nu)\rho\sigma}\\
&\qquad
+\partial_\mu\phi\,\partial_\nu\phi
-\frac12g_{\mu\nu}(\partial\phi)^2
=\kappa_g\,\Theta_{\mu\nu},
\end{aligned}}
\]
where
\[
f_{\mathbb T}=M^2+2F(\phi),\qquad
f= (M^2+2F)\mathbb T-2V.
\]
\(\Theta_{\mu\nu}\) is defined by the normalization chosen for \(S_m\); it vanishes in the source-free test. These are the ten symmetric equations; they are not replaced by the four equations of the diagonal truncation.

The scalar Euler–Lagrange equation is
\[
\boxed{\mathring\Box\phi-V_{,\phi}+F_{,\phi}\mathbb T=0.}
\]

## 4. Flat spin-connection equation and antisymmetric tetrad equation

Vary the inertial spin connection by a flatness-preserving variation
\[
\delta\omega^{ab}{}_\mu=-D_\mu\lambda^{ab},
\qquad \lambda^{ab}=-\lambda^{ba}.
\]
The resulting six connection equations are equivalent to the antisymmetric part of the tetrad equations:
\[
\boxed{\partial_{[\rho}f_{\mathbb T}\,
T^\rho{}_{\mu\nu]}=0.}
\]
Since
\[
\partial_\mu f_{\mathbb T}
=2F_{,\phi}\partial_\mu\phi,
\]
this is a genuine condition whenever \(F_{,\phi}\partial_\mu\phi\ne0\). It must be imposed together with the symmetric equations; setting the spin connection to zero before checking it is not generally legitimate.

For the present diagonal ansatz, \(\phi=\phi(l)\), and the only nonzero torsion components are
\[
T^t{}_{lt}=A,\qquad T^x{}_{lx}=a,\qquad T^y{}_{ly}=b
\]
and their antisymmetric partners. There is no component with upper index \(l\), and the traces \(T^\rho{}_{t\rho}\), \(T^\rho{}_{x\rho}\), \(T^\rho{}_{y\rho}\) vanish. Every component of
\(\partial_{[\rho}f_{\mathbb T}T^\rho{}_{\mu\nu]}\) therefore vanishes: the connection equation is **identically satisfied** by this diagonal proper-distance coframe with \(\omega=0\). This verifies that this particular frame is admissible for the radial scalar profile. It does not imply that \(\omega=0\) remains admissible after an arbitrary local Lorentz transformation; the spin connection must transform with the tetrad.

## 5. Corrected reduced equations

Substitution of the same ansatz into the action, followed by direct variation of \(N,H_1,H_2,\phi\), gives
\[
\boxed{\begin{aligned}
0={}&(M^2+2F)(a'+a^2+b'+b^2+ab)
+2F_{,\phi}\phi'(a+b)-V-\tfrac12\phi'^2,\\
0={}&(M^2+2F)(A'+A^2+b'+b^2+Ab)
+2F_{,\phi}\phi'(A+b)-V-\tfrac12\phi'^2,\\
0={}&(M^2+2F)(A'+A^2+a'+a^2+Aa)
+2F_{,\phi}\phi'(A+a)-V-\tfrac12\phi'^2,\\
0={}&\phi''+(A+a+b)\phi'-V_{,\phi}
-2F_{,\phi}[ab+A(a+b)].
\end{aligned}}
\]
The last line is exactly \(\phi''+(A+a+b)\phi'-V_{,\phi}+F_{,\phi}\mathbb T=0\).

For smooth even \(N,H_1,H_2,\phi\), at the throat \(A=a=b=\phi'=\mathbb T=0\). If \(M^2+2F(\phi_0)\ne0\), the first three equations imply
\[
(M^2+2F_0)(a'_0+b'_0)-V_0=0,\quad
(M^2+2F_0)(A'_0+b'_0)-V_0=0,\quad
(M^2+2F_0)(A'_0+a'_0)-V_0=0,
\]
hence
\[
\boxed{a'_0=b'_0=A'_0.}
\]
If \(M^2+2F_0=0\), these equations instead force \(V_0=0\); the coefficient of the tensor kinetic operator degenerates at the throat, so this branch is not accepted without a separate constraint and strong-coupling analysis.

## 6. What is now established, and what is not

- The covariant action, tetrad equations, scalar equation, and flat-spin-connection equation are specified with one consistent torsion convention.
- The antisymmetric/connection equation is checked and vanishes on the diagonal radial ansatz. This is not an omitted equation.
- The corrected reduced equations follow from direct one-dimensional variation and are consistent with the scalar equation.
- The full symmetric tetrad equations still have to be evaluated component by component on the ansatz and compared with the reduced equations. The reduced variation alone does not certify that all off-diagonal tetrad equations vanish.
- No regular two-ended solution \(N(l),\phi(l)\) has yet been constructed.
- No perturbation analysis has been done. In particular, \(M^2+2F>0\) is at most a necessary tensor-kinetic sign condition in this normalization; it is not a proof of scalar stability, absence of ghosts, hyperbolicity, or absence of strong coupling.
- The model is a test scalar–torsion completion, not a derived microscopic PSU–Anti-Twin action. No Q6 coupling is inferred.

## 7. Reproducibility

\`\`\`bash
python scripts/audit_psu_scalar_torsion_minisuperspace.py
python -m unittest tests.test_psu_scalar_torsion_minisuperspace
python scripts/audit_psu_covariant_scalar_torsion.py
python -m unittest tests.test_psu_covariant_scalar_torsion
\`\`\`

| Claim | Status |
|---|---|
| Torsion scalar for diagonal \(T^2\) coframe | \`EXACT_CERTIFICATE\` |
| Covariant tetrad/scalar/spin-connection variational equations | \`EXACT_CERTIFICATE\` (general variational identities) |
| Antisymmetric constraint on radial diagonal ansatz | \`EXACT_CERTIFICATE\` |
| Corrected reduced Euler–Lagrange equations | \`EXACT_CERTIFICATE\` |
| Full component reduction of all symmetric tetrad equations | \`OPEN\` |
| Regular two-ended solution and stability | \`OPEN\` |
| Microscopic PSU–Anti-Twin identification | \`OPEN\` |

## References

- M. Hohmann, L. Järv, U. Ualikhanova, “Covariant formulation of scalar-torsion gravity,” *Phys. Rev. D* 97, 104011 (2018), [arXiv:1801.05786](https://arxiv.org/abs/1801.05786). In particular, the covariant tetrad equations, constrained flat-spin-connection variation, and equivalence of the antisymmetric tetrad and connection equations.
