# GEOM-NARESSI-25 — Covariant Fock-bundle generator and vacuum-sector selection rule

## 1. Bundle Hilbert space and covariant graph operator

Let \(Q_6\) be the 6-cube and let \(\mathcal F=\Lambda^*(\mathbb R^6)\), \(\dim\mathcal F=64\). The finite Hilbert space is
\[
\mathscr H=\ell^2(Q_6;\mathcal F).
\]
For an oriented edge \(e:x\to y\), let
\[
T_e=\Lambda^*(U_e):\mathcal F_x\to\mathcal F_y
\]
be the Fock transport from GEOM-NARESSI-22. It is unitary, degree-preserving, and \(T_e|0\rangle=|0\rangle\).

For positive edge conductances \(w_e\), define the covariant Dirichlet form
\[
\mathcal E_w(\Psi,\Phi)=
\sum_{\{x,y\}\in E(Q_6)}
w_{xy}\,
\langle \Psi(y)-T_{x\to y}\Psi(x),
        \Phi(y)-T_{x\to y}\Phi(x)\rangle_{\mathcal F}.
\]
Its associated operator is the nonnegative self-adjoint covariant graph Laplacian \(\mathbb L_w^\nabla\). This definition is gauge-covariant and requires no choice of edge orientation in the quadratic form.

Use the Fock-readout conductances of GEOM-NARESSI-24:
\[
w_{xy}(\varepsilon)=
\begin{cases}
1,&\text{if }xy\text{ is an A-edge},\\[2mm]
1+\sum_{i=0}^2\varepsilon_i\mathcal C_i(K_x),
  &\text{if }xy\text{ is a B-edge over }a.
\end{cases}
\]
On B-edges, GEOM-NARESSI-22 has \(U_e=I_6\), hence \(T_e=I_{\mathcal F}\). The weights are positive for \(\sum_i|\varepsilon_i|<1\).

## 2. Exact vacuum-sector reduction

Let \(\mathscr H_0=\ell^2(Q_6)\otimes\Lambda^0(\mathbb R^6)\). Since every \(T_e\) preserves exterior degree and fixes the unit vacuum, \(\mathscr H_0\) is a reducing subspace for \(\mathbb L_w^\nabla\). Its restriction is exactly
\[
\boxed{\mathbb L_w^\nabla|_{\mathscr H_0}=L_\varepsilon
=L+\sum_i\varepsilon_i(D_i\otimes L_B).}
\]
Thus the already certified scalar Green–Kubo response is reproduced *exactly* as the vacuum-sector response of the covariant Fock-bundle Laplacian:
\[
\left.\nabla_\varepsilon
\langle \rho_+\otimes0,(L_\varepsilon)^\dagger
(\rho_-\otimes0)\rangle\right|_0
=\frac{57}{320}
\begin{pmatrix}(-1)^{p_0}\\(-1)^{p_1}\\(-1)^{p_2}\end{pmatrix}.
\]
This is an exact bundle lift of the normalized static graph model. It is not yet a dynamical derivation from the Fock potential \(K_x\).

## 3. Grade-selection obstruction for a direct \(K_x\) potential

A tempting coupled operator is
\[
\mathbb H_{\varepsilon,\kappa}
=\mathbb L_w^\nabla+\kappa\mathbb K,\qquad
(\mathbb K\Psi)(x)=K_x\Psi(x).
\]
The operator \(K_x=\varepsilon(\Xi_x)+\varepsilon(\Xi_x)^*\) changes exterior degree by \(+4\) or \(-4\). Therefore
\[
P_0K_xP_0=0,
\]
where \(P_0\) projects onto \(\Lambda^0\). Since \(\mathbb L_w^\nabla\) preserves degree, its resolvent (or inverse on any degree-reducing domain) does too. For any spectral parameter \(z\) in the resolvent set, writing \(R_\varepsilon(z)=(\mathbb L_w^\nabla+z)^{-1}\), the first-order vacuum-to-vacuum resolvent correction is
\[
P_0R_\varepsilon(z)\mathbb K R_\varepsilon(z)P_0=0.
\]
Consequently,
\[
\left.\frac{\partial}{\partial\kappa}
P_0(\mathbb H_{\varepsilon,\kappa}+z)^{-1}P_0
\right|_{\kappa=0}=0.
\]
The direct linear Fock-potential coupling cannot be the source of a nonzero first-order vacuum Green response. Its first possible contribution is at order \(\kappa^2\), through excursions from degree zero to degree four and back.

This is a genuine selection rule, not a numerical failure.

## 4. What has been achieved

- **EXACT_CERTIFICATE:** the covariant Fock-bundle Dirichlet form is nonnegative and self-adjoint for positive conductances.
- **EXACT_CERTIFICATE:** the vacuum line is parallel and reducing; its restriction is precisely the scalar weighted Q6 Laplacian.
- **EXACT_CERTIFICATE:** the static vacuum-sector response inherits the coefficient \(57/320\) per unit fractional conductance modulation.
- **PROVED:** a direct perturbation by \(K_x\) has zero first-order vacuum-to-vacuum response by exterior-degree selection.
- **OPEN:** the second-order \(\kappa\)-response, a physically justified grade-changing observable/source, and a nontrivial coupled Spin/Fock Kubo derivation.

## 5. Next mathematical target

Compute the second-order vacuum Schur complement:
\[
\Sigma^{(2)}_\varepsilon(z)
=P_0\mathbb K Q_0
\big(Q_0(\mathbb L_w^\nabla+z)Q_0\big)^{-1}
Q_0\mathbb K P_0,
\qquad Q_0=I-P_0,
\]
and determine whether its three coframe components reproduce the same \(D_i\otimes L_B\) channels, or instead define a genuinely new response tensor. No equality with \(57/320\) is assumed.

## Reproducibility

Run:
\`\`\`bash
python scripts/audit_naressi_25_fock_bundle_selection_rule.py
\`\`\`
The audit enumerates all 64 exterior basis states and certifies the \(\pm4\) degree shift and the vacuum selection rule.
