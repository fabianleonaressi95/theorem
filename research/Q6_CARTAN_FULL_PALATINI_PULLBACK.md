# Q6 Palatini action — full link pullback by chain rule

**Date:** 3 December 2026  
**Base:** \`main\` @ \`e1a386a11c55fc3431f7e122d11752c9768b04f7\`  
**Scope:** the implemented finite Q6 action and its 80-term logarithm polynomial. This is a derivation of the exact first variation of that *discrete implementation*, not a continuum theorem.

## 1. The object being differentiated

For a positively oriented 4-cell \(C=(\mathrm{free},b)\), write the four averaged coframes as \(e_p^a(C)\), \(p=0,\ldots,3\), and the complementary averaged face curvatures as \(F_{kl}^{cd}(C)\). The implemented cell action is

\[
S_C=\sum_{0\le p<r\le3}
s_{prkl}\sum_{a,b,c,d=0}^3
\frac{\epsilon_{abcd}}{\eta_d}
e_p^a e_r^b F_{kl}^{cd},
\qquad
\{k,l\}=\{0,1,2,3\}\setminus\{p,r\},
\]
where \(s_{prkl}=\epsilon(p,r,\operatorname{pos}(k),\operatorname{pos}(l))\) is exactly the coordinate-orientation factor in \`palatini_cell_from_links()\`, and \(\eta=(-1,1,1,1)\). The full action is the sum over all 60 Q6 four-cells.

The dependence on a link is not only through the face holonomy. A link also occurs in the path transports used to bring edge coframes and face logarithms to the cell base. This is the source of the term missed by a pairing that samples only one complementary edge per 3-face.

## 2. First variation at the cell level

Define the cell momenta by ordinary partial differentiation of the displayed finite-dimensional polynomial:

\[
\Pi_{p,a}(C):=\frac{\partial S_C}{\partial e_p^a},
\qquad
\Psi_{kl,cd}(C):=\frac{\partial S_C}{\partial F_{kl}^{cd}}.
\]

Explicitly, each pair \(p<r\) contributes

\[
\delta S_C\big|_{pr}
=s_{prkl}\frac{\epsilon_{abcd}}{\eta_d}
\left[
(\delta e_p^a)e_r^bF_{kl}^{cd}
+e_p^a(\delta e_r^b)F_{kl}^{cd}
+e_p^ae_r^b\delta F_{kl}^{cd}
\right],
\]
with summation over repeated internal indices. Summing all six pairs gives the exact identity

\[
\boxed{\displaystyle
\delta S_C=\sum_{p=0}^3\Pi_{p,a}(C)\,\delta e_p^a(C)
+\sum_{p<r}\Psi_{kl,cd}^{(pr)}(C)\,\delta F_{kl}^{cd}(C).}
\]

This identity is algebraic; no field equation, torsion condition, Levi-Civita connection, or integration-by-parts assumption is used.

## 3. Pullback through the averaged coframes

For a direction \(p\) of the 4-cell, the code defines

\[
e_p(C)=\frac18\sum_{\sigma\in\{0,1\}^3}
\rho(P_{C\to v_\sigma})\,E_{(v_\sigma,v_\sigma+2^{i_p})},
\]
where \(P_{C\to v_\sigma}\) is the ordered link product along the coordinate path from the cell base to the edge source, and \(\rho(P)X=PXP^\dagger\) in the Hermitian-vector representation.

For a link variation \(U_e(t)=\exp(tX)U_e\), the edge coframe data \(E\) are held fixed. Thus

\[
\delta_X e_p(C)=\frac18\sum_\sigma
d\rho_{P_{C\to v_\sigma}}[\delta_XP_{C\to v_\sigma}]\,E_{e_\sigma}.
\]

Here, in matrix form,

\[
d(P E P^\dagger)
=(\delta P)EP^\dagger+PE(\delta P)^\dagger.
\]

The path derivative is obtained by the exact product rule. If \(P=L_1\cdots L_m\),

\[
\delta P=\sum_{j=1}^m L_1\cdots L_{j-1}\,(\delta L_j)\,
L_{j+1}\cdots L_m.
\]

For a canonical link \(U_e\), the left-trivialized convention gives

\[
\delta_X U_e=XU_e,\qquad
\delta_X(U_e^{-1})=-U_e^{-1}X.
\]

Consequently, a link contributes to the coframe sector whenever it lies on one of the cell-base-to-edge-source transport paths. It need not be the edge selected as a complementary edge by a 3+1 pairing.

## 4. Pullback through the averaged face curvature

For each of the four parallel \(kl\)-faces in the cell, the implementation forms

\[
H_f=L_1L_2L_3L_4,\qquad
\Omega_f=\log_{80}(H_f)
=\sum_{n=1}^{80}\frac{(-1)^{n+1}}{n}(H_f-I)^n,
\]
and transports this logarithm to the cell base. In the Lorentz representation,

\[
F_{kl}(C)=\frac14\sum_{\sigma\in\{0,1\}^2}
\rho_{\mathrm{ad}}(P_{C\to f_\sigma})\,\Omega_{f_\sigma}.
\]

The first variation has two distinct pieces:

\[
\delta_X F_{kl}(C)=\frac14\sum_\sigma
\left[
d\rho_{\mathrm{ad},P_\sigma}[\delta_XP_\sigma]\,\Omega_{f_\sigma}
+\rho_{\mathrm{ad}}(P_\sigma)
D\log_{80}|_{H_{f_\sigma}}[\delta_XH_{f_\sigma}]
\right].
\]

The holonomy variation is

\[
\delta_XH_f=\sum_{j=1}^{4}
L_1\cdots L_{j-1}\,(\delta_XL_j)\,
L_{j+1}\cdots L_4.
\]

The derivative of the truncated logarithm is the Fréchet derivative of the *polynomial actually implemented*. With \(Z=H-I\),

\[
D\log_{80}|_H[\Delta]
=\sum_{n=1}^{80}\frac{(-1)^{n+1}}{n}
\sum_{j=0}^{n-1}Z^j\Delta Z^{n-1-j}.
\]

This is exact for \(\log_{80}\). It is not asserted to equal the Fréchet derivative of the untruncated principal matrix logarithm.

Thus the curvature sector includes both (i) link appearances in face-boundary holonomies and (ii) link appearances in the face-base transport paths.

## 5. The full link covector

Combining the two pullbacks gives the required link derivative:

\[
\boxed{\displaystyle
K_e[X]=\sum_{C\ni e}\left[
\sum_{p=0}^3\Pi_{p,a}(C)\,
\delta_Xe_p^a(C)
+\sum_{p<r}\Psi_{kl,cd}^{(pr)}(C)\,
\delta_XF_{kl}^{cd}(C)
\right].}
\]

The sum is over every 4-cell whose cell-coframe or cell-curvature construction depends on the varied link; equivalently, one may sum over all 60 cells because terms with no link occurrence vanish. This is the full transpose of the implemented action's computational graph. It has two sectors:

- **coframe-transport sector** \(\sum\Pi\,\delta_Xe\);
- **face-curvature sector** \(\sum\Psi\,\delta_XF\).

The existing \`action_directional_derivative()\` evaluates their sum by forward-mode propagation. The added \`action_directional_derivative_split()\` exposes the two terms separately, and \`link_covector_split()\` constructs all 192×6 left-trivialized components in the fixed real basis of \(\mathfrak{sl}(2,\mathbb C)\).

This basis covector is the appropriate object to compare with any proposed discrete Cartan pairing. A proposed pairing is complete only if it reproduces **both** sectors, with the same path ordering, orientation, transport, and logarithm convention.

## 6. Why the current 3+1 pairing cannot be the full transpose

The current \`pairing_3_1()\` places its varied link on the complementary edge whose source is the top vertex of the selected 3-face. It therefore has no support on the six links leaving the origin. But those links occur in the cell-base transport paths in both \(e_p(C)\) and \(F_{kl}(C)\), and also in face holonomies when they lie on the face boundary.

The exact chain rule above therefore explains the structural omission: the current pairing is not the transpose of the full action graph. The U1 representative-cell mismatch is one explicit numerical witness; the missing path-transport derivatives are the general mechanism.

## 7. Implementation and verification status

Added in \`audits/rgs_q6_cartan_analytic_variation.py\`:

- \`action_directional_derivative_split(...)\`: returns coframe-sector, curvature-sector, and their sum;
- \`link_covector_split(...)\`: all 192 links × 6 Lie-algebra basis directions, separated by sector.

Added regression tests in \`tests/test_rgs_q6_palatiniaction_pullback_split.py\`:

1. split equals the existing forward-mode derivative for all six generators on a representative cell;
2. an independent coframe variation lies entirely in the coframe sector;
3. the split equals the existing derivative for one link over the full 60-cell action.

**CI verification:** GitHub Actions run [#47155108706](https://github.com/fabianleonaressi95/theorem/actions/runs/47155108706) completed successfully on 3 December 2026. The `Pellis Q6 finite operator theorem checks` workflow passed, including the analytic Q6 Cartan variation audit, cubical Cartan 3-cochain audit, weighted cubical adjoint audit, 3+1 and 2+2 pairing audits, and focused pytest suite. This verifies the tests executed by that workflow on this PR commit; it does not establish the continuum claims listed below.

## 8. What this does and does not establish

**Established by the derivation:** the full first variation of the implemented finite-dimensional action factors through the two displayed pullbacks. No Levi-Civita assumption is needed.

**Not yet established:** that this link covector equals \(D_A(E\wedge_hE)\) under a pairing; that a covariant discrete Stokes identity holds; that the 2+2 pairing is correct; that the 80-term logarithm has the untruncated principal-log derivative; or that any continuum Einstein–Cartan/Palatini equation follows.

The next comparison should use the sector-resolved covector as the target and test candidate face/3-cell pairings against it. It should not try to repair the current 3+1 expression by a scalar normalization.
