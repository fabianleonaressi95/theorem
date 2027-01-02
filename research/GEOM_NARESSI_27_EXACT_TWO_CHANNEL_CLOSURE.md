# GEOM-NARESSI-27 — Exact closure of the Fock vacuum–four-form sector

## 1. Algebraic closure of the BBGN potential

At each vertex \(x\), let
\[
K_x=\varepsilon(\Xi_x)+\varepsilon(\Xi_x)^*,
\qquad \Xi_x\in\Lambda^4(\mathbb R^6),
\qquad \|\Xi_x\|^2=2.
\]
The vacuum and four-form actions are
\[
K_x|0\rangle=\Xi_x,\qquad K_x\Xi_x=2|0\rangle.
\]
Indeed, \(\varepsilon(\Xi_x)\Xi_x=\Xi_x\wedge\Xi_x=0\), since it has degree eight in a six-dimensional space, while
\[
\varepsilon(\Xi_x)^*\Xi_x
=\langle\Xi_x,\Xi_x\rangle |0\rangle=2|0\rangle.
\]
Thus the two-dimensional fibre \(\operatorname{span}\{|0\rangle,\Xi_x/\sqrt2\}\) is exactly invariant under \(K_x\), and in its orthonormal basis the potential is
\[
K_x\big|_{\{0,\Xi/\sqrt2\}}
=\sqrt2\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]

## 2. Covariant transport preserves the same two-channel bundle

GEOM-NARESSI-22/26 establish
\[
\Lambda^4(U_{x\to y})\Xi_x=\Xi_y,
\qquad
\Lambda^0(U_{x\to y})|0\rangle=|0\rangle.
\]
The two line bundles are parallel. With the GEOM-NARESSI-24 conductances, both restrictions of the covariant graph Laplacian are the same scalar weighted Laplacian \(L_\varepsilon\).

Let \(Jf(x)=f(x)\Xi_x/\sqrt2\). The orthogonal sum
\[
\mathscr S_0=\operatorname{Ran}P_0\oplus\operatorname{Ran}J
\]
is therefore a reducing subspace for the *full* operator
\[
\mathbb H_{\varepsilon,\kappa}=\mathbb L^\nabla_\varepsilon+\kappa\mathbb K.
\]
Under the unitary identification \(\mathscr S_0\simeq\ell^2(Q_6)\oplus\ell^2(Q_6)\),
\[
\boxed{
\mathbb H_{\varepsilon,\kappa}\big|_{\mathscr S_0}
=
\begin{pmatrix}
L_\varepsilon&\sqrt2\kappa I\\
\sqrt2\kappa I&L_\varepsilon
\end{pmatrix}.}
\]
This is an exact invariant block, not a low-energy approximation.

## 3. Exact Feshbach map at all coupling strengths

For \(z>0\), set \(A=L_\varepsilon+zI\). Eliminating the four-form channel gives
\[
\boxed{F_0(z,\kappa)=A-2\kappa^2A^{-1}.}
\]
Equivalently, the vacuum block of the full resolvent is
\[
\boxed{
P_0(\mathbb H_{\varepsilon,\kappa}+z)^{-1}P_0
=\big(A-2\kappa^2A^{-1}\big)^{-1}
=A(A^2-2\kappa^2I)^{-1},
}
\]
whenever the displayed inverses exist. The self-energy is exactly \(2A^{-1}\), independent of \(\kappa\); all higher self-energy corrections vanish identically.

The power-series statement is therefore stronger than the cubic test:
- the \(\kappa^3\) coefficient is zero;
- every coefficient of order \(\kappa^n\), \(n\ge3\), in the Feshbach self-energy is zero;
- the Feshbach map itself is exactly quadratic in \(\kappa\).

The *vacuum resolvent* is not quadratic in \(\kappa\); it is the inverse of this exact quadratic Feshbach map and has a nontrivial even expansion.

## 4. Green response and normalization

On the mean-zero subspace, let \(z\downarrow0\). The second-order self-energy remains
\[
\Sigma_\varepsilon(0)=2L_\varepsilon^\dagger.
\]
Consequently the J-pair derivative of its matrix element is exactly
\[
\left.\nabla_\varepsilon
\langle\rho_+,\Sigma_\varepsilon(0)\rho_-\rangle\right|_0
=\frac{57}{160}
\begin{pmatrix}(-1)^{p_0}\\(-1)^{p_1}\\(-1)^{p_2}\end{pmatrix}.
\]
The induced term in the effective vacuum operator has the opposite sign, \(-\kappa^2\Sigma_\varepsilon(0)\).

This does **not** by itself establish a physical-time Kubo theorem. It establishes an exact finite-dimensional resolvent/Feshbach reduction for the specified self-adjoint graph operator.

## 5. Status

- **PROVED:** \(K_x|0\rangle=\Xi_x\) and \(K_x\Xi_x=2|0\rangle\).
- **EXACT_CERTIFICATE:** the vacuum–\(\Xi\) two-channel bundle is reducing for transport and potential.
- **PROVED:** its full operator is the displayed \(2\times2\) matrix block.
- **PROVED:** the Feshbach map is exactly \(A-2\kappa^2A^{-1}\) wherever defined; no higher self-energy terms occur.
- **EXACT_CERTIFICATE:** the self-energy Green derivative is \(57/160\), with the negative sign in the effective operator.
- **OPEN:** physical-time dynamics, a stochastic/quantum Kubo theorem, and calibration of \(\kappa\) to an observable.

## Reproducibility

Run:
\`\`\`bash
python scripts/audit_naressi_27_exact_two_channel_closure.py
\`\`\`
The audit verifies the norm, wedge-square vanishing, adjoint contraction, and edgewise parallelism using exact SymPy arithmetic.
