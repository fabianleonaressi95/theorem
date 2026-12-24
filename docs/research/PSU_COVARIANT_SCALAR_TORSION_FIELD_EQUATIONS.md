# PSU–Anti-Twin: covariant scalar–torsion field equations

Date: 2026-12-10

**Status:** `EXACT_CERTIFICATE` for the covariant variational system, the six antisymmetric constraints, and the component-by-component reduction of all ten symmetric tetrad equations on the diagonal \(T^2\) ansatz. `OPEN` for the residual degenerate subbranch (C_0=V_0=V_{phi0}=0), its higher-order/global completion, full perturbation stability, and microscopic PSU identification.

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


## 6. Full component reduction of the ten symmetric tetrad equations

Set
\[
C(\phi)=M^2+2F(\phi),\qquad C'=2F_{,\phi}\phi'.
\]
For the field equation (44) of Hohmann–Järv–Ualikhanova, with
\(f=C\mathbb T-2V\) and \(Z=-1\), direct contraction of the
superpotential and the Levi–Civita divergence gives the four mixed
diagonal components
\[
\boxed{\begin{aligned}
E^t{}_t={}&C(a'+a^2+b'+b^2+ab)+C'(a+b)-V-\tfrac12\phi'^2,\\
E^l{}_l={}&C[A(a+b)+ab]-V+\tfrac12\phi'^2,\\
E^x{}_x={}&C(A'+A^2+b'+b^2+Ab)+C'(A+b)-V-\tfrac12\phi'^2,\\
E^y{}_y={}&C(A'+A^2+a'+a^2+Aa)+C'(A+a)-V-\tfrac12\phi'^2.
\end{aligned}}
\]
The six off-diagonal symmetric components vanish identically:
\[
E_{tl}=E_{tx}=E_{ty}=E_{lx}=E_{ly}=E_{xy}=0.
\]
The six antisymmetric components are not counted again here: they are
precisely the flat-spin-connection constraints of Section 4, already
verified to vanish for the radial scalar and this diagonal coframe.

The three equations obtained by varying \(N,H_1,H_2\) after imposing
\(g_{ll}=1\) agree respectively with
\[
E^t{}_t=0,\qquad E^x{}_x=0,\qquad E^y{}_y=0.
\]
There is, however, a fourth diagonal equation:
\[
\boxed{E^l{}_l=C[A(a+b)+ab]-V+\tfrac12\phi'^2=0.}
\]
It is the radial Hamiltonian constraint. It is absent from the gauge-fixed
one-dimensional variation because \(g_{ll}=1\) was imposed before
variation. It must be imposed as a constraint on initial/throat data; the
three gauge-fixed metric equations alone are not a complete list of the
four diagonal tetrad equations.

This constraint is related to the other equations by radial
diffeomorphism invariance. Writing \(\mathcal E_\phi\) for the scalar
Euler–Lagrange residual, the exact radial identity is
\[
\boxed{
(E^l{}_l)' +(A+a+b)E^l{}_l
-AE^t{}_t-aE^x{}_x-bE^y{}_y
=\phi'\mathcal E_\phi.
}
\]
Thus, when the scalar equation and the other three diagonal equations
hold,
\[
(NH_1H_2 E^l{}_l)'=0.
\]
The radial constraint is a first integral, not an additional propagating
degree of freedom. Its integration constant must nevertheless be fixed
to zero by the constraint on admissible initial data (or by a boundary
condition that forces it to vanish); it cannot simply be dropped.

### Consequence at a smooth-even throat

At a smooth-even throat, \(A=a=b=\phi'=0\). The radial constraint gives
\(V(\phi_0)=0\). Substitution into the other three diagonal equations gives,
for \(C(\phi_0)\ne0\),
\[
a'_0+b'_0=0,\qquad A'_0+b'_0=0,\qquad A'_0+a'_0=0,
\]
hence
\[
\boxed{A'_0=a'_0=b'_0=0.}
\]
For the fixed two-torus profile
\[
H_1=c_1\sqrt{r_0^2+l^2},\qquad
H_2=c_2(R+\sqrt{r_0^2+l^2}),
\quad r_0,R,c_1,c_2>0,
\]
one instead has
\[
a'_0=\frac1{r_0^2}>0,\qquad
b'_0=\frac1{r_0(R+r_0)}>0.
\]
Therefore the source-free scalar–torsion model with a smooth-even scalar,
lapse and torus radii has **no solution on this fixed throat profile on
the nondegenerate branch \(C(\phi_0)\ne0\)**. This is a conditional
no-go theorem for the stated action and symmetry assumptions, not a
no-go for every scalar–torsion theory or for branches with additional
matter. The only loophole within this action and even ansatz is the
degenerate branch \(C(\phi_0)=0\), which also requires \(V(\phi_0)=0\)
and needs a separate constraint/strong-coupling analysis.

### Degenerate branch \(C(\phi_0)=0\): exact second-order throat-jet test

At the throat, the radial constraint gives \(V(\phi_0)=0\). The scalar
equation gives
\[
q:=\phi''(0)=V_{,\phi}(\phi_0).
\]
Write the smooth-even expansions
\[
\phi=\phi_0+\frac12q\,l^2+O(l^4),\quad
A=\alpha l+O(l^3),\quad a=\beta l+O(l^3),\quad
b=\gamma l+O(l^3),
\]
and, since \(C(\phi_0)=0\),
\[
C(l)=c_2l^2+O(l^4),\qquad
c_2=F_{,\phi}(\phi_0)q.
\]
The coefficients of \(l^2\) in \(E^t{}_t=E^x{}_x=E^y{}_y=0\) are
\[
\begin{aligned}
3c_2(\beta+\gamma)-q^2&=0,\\
3c_2(\alpha+\gamma)-q^2&=0,\\
3c_2(\alpha+\beta)-q^2&=0.
\end{aligned}
\]
If \(q\ne0\), these equations require \(c_2\ne0\) and force
\[
\boxed{\alpha=\beta=\gamma=\frac{q^2}{6c_2}.}
\]
But for the prescribed two-torus profile,
\[
\beta=\frac1{r_0^2},\qquad
\gamma=\frac1{r_0(R+r_0)},\qquad
\beta-\gamma=\frac{R}{r_0^2(R+r_0)}>0.
\]
Therefore the degenerate branch with
\(V_{,\phi}(\phi_0)\ne0\) is also excluded for this fixed anisotropic
\(T^2\) throat. The only remaining smooth-even degenerate subbranch has
\[
\boxed{C(\phi_0)=V(\phi_0)=V_{,\phi}(\phi_0)=0.}
\]
This is a local jet obstruction only. It does not prove that the last
subbranch has a global solution; higher-order equations and boundary
conditions remain OPEN.

### Perturbative meaning of \(C(\phi_0)=0\)

At the throat \(A=a=b=0\), so the background Weitzenböck torsion tensor
vanishes there. The torsion scalar is quadratic in torsion; consequently
its first variation about that point vanishes:
\[
\overline{T^\rho{}_{\mu\nu}}(0)=0,\qquad
\delta\mathbb T^{(1)}(0)=0.
\]
Also smooth-evenness gives \(C(\phi_0)=0\) and \(C'(0)=0\). Freezing the
background coefficients at the throat, the principal two-derivative
tensor perturbation term is therefore multiplied by
\[
Q_T(0)\propto f_{\mathbb T}(0)=C(\phi_0)=0.
\]
The scalar's canonical kinetic term does not restore the missing
transverse-traceless graviton kinetic term. Thus the quadratic tensor
kinetic operator loses rank at the throat. This is an exact local
degeneracy of the quadratic theory, not merely a sign change. Nonlinear
terms may then dominate arbitrarily close to the throat; calling this
"strong coupling" is the standard diagnosis, but its scale and the full
constraint structure require a dedicated higher-order perturbation
calculation. No stable or weakly coupled completion is established.

### Component-level certificate

The reproducible audit constructs \(T^\rho{}_{\mu\nu}\), \(K^\rho{}_{\mu\nu}\),
\(S_\rho{}^{\mu\nu}\), the symmetric superpotential divergence, and the
quadratic torsion contraction from the definitions, then evaluates all
16 components of the symmetric field equation. It checks the six
off-diagonal zeros, all four diagonal formulae, and the radial Bianchi
identity. Run:
\`\`\`bash
python scripts/audit_psu_scalar_torsion_full_components.py
python -m unittest tests.test_psu_scalar_torsion_full_components
\`\`\`

## 7. What is now established, and what is not

- The covariant action, tetrad equations, scalar equation, and flat-spin-connection equation are specified with one consistent torsion convention.
- The antisymmetric/connection equation is checked and vanishes on the diagonal radial ansatz. This is not an omitted equation.
- The corrected reduced equations follow from direct one-dimensional variation and are consistent with the scalar equation.
- The full symmetric tetrad equations have now been evaluated component by component: all six off-diagonal equations vanish, three diagonal equations reproduce the gauge-fixed variation, and the fourth is the radial Hamiltonian constraint. The constraint is retained explicitly.
- No regular two-ended solution \(N(l),\phi(l)\) has yet been constructed.
- The residual degenerate branch has a vanishing local quadratic tensor kinetic coefficient at the throat. This establishes loss of the linear tensor kinetic operator there; the nonlinear strong-coupling scale, scalar/vector perturbations, constraints, and hyperbolicity remain to be calculated.
- The model is a test scalar–torsion completion, not a derived microscopic PSU–Anti-Twin action. No Q6 coupling is inferred.

## 8. Reproducibility

\`\`\`bash
python scripts/audit_psu_scalar_torsion_minisuperspace.py
python -m unittest tests.test_psu_scalar_torsion_minisuperspace
python scripts/audit_psu_covariant_scalar_torsion.py
python -m unittest tests.test_psu_covariant_scalar_torsion
python scripts/audit_psu_scalar_torsion_full_components.py
python -m unittest tests.test_psu_scalar_torsion_full_components
\`\`\`

| Claim | Status |
|---|---|
| Torsion scalar for diagonal \(T^2\) coframe | \`EXACT_CERTIFICATE\` |
| Covariant tetrad/scalar/spin-connection variational equations | \`EXACT_CERTIFICATE\` (general variational identities) |
| Antisymmetric constraint on radial diagonal ansatz | \`EXACT_CERTIFICATE\` |
| Corrected reduced Euler–Lagrange equations | \`EXACT_CERTIFICATE\` |
| Full component reduction of all symmetric tetrad equations | \`EXACT_CERTIFICATE\` |
| Smooth-even nondegenerate scalar–torsion throat on the fixed T² profile | \`PROVED\` (excluded under stated assumptions) |
| Degenerate branch with \(V_{,\phi}(\phi_0)\ne0\) on fixed anisotropic T² throat | \`PROVED\` (excluded at order \(l^2\)) |
| Residual degenerate subbranch \(C_0=V_0=V_{,\phi0}=0\) | \`OPEN\` |
| Local tensor quadratic kinetic coefficient at degenerate throat | \`PROVED\` (vanishes) |
| Regular two-ended solution and stability | \`OPEN\` |
| Microscopic PSU–Anti-Twin identification | \`OPEN\` |

## References

- M. Hohmann, L. Järv, U. Ualikhanova, “Covariant formulation of scalar-torsion gravity,” *Phys. Rev. D* 97, 104011 (2018), [arXiv:1801.05786](https://arxiv.org/abs/1801.05786). In particular, the covariant tetrad equations, constrained flat-spin-connection variation, and equivalence of the antisymmetric tetrad and connection equations.
- H. Abedi, S. Capozziello, R. D’Agostino, O. Luongo, “Effective gravitational coupling in modified teleparallel theories,” [arXiv:1803.07171](https://arxiv.org/abs/1803.07171). Their scalar–torsion expressions show the effective gravitational coupling scaling inversely with the nonminimal torsion coefficient; this supports treating its zero as a singular gravitational-kinetic limit, not as a regular Einstein-frame point.
