# GEOM-BB-31 — Binocular-baseline compensator and invariant four-form

## 1. Aim and conclusion

GEOM-BB-30 showed that the torsion plane
\[
\mathcal H_T=\operatorname{span}\{H_-,H_+\},\quad
H_-=e_{012}-e_{345},\quad H_+=e_{012}+e_{345}
\]
carries an order-four exchange \(A\), \(A^2=-I_2\). It cannot by itself support a nonzero ordinary equivariant section over an order-two base involution. A second real two-plane with the same central character cancels the obstruction.

This dossier derives a candidate compensator from the binocular baseline and then applies the canonical exterior product. The stronger result is that the combined invariant tensor maps to a **nonzero exchange-invariant 4-form on the original six-dimensional Majorana space**. Thus one need not retain an abstract auxiliary factor in the final Fock-space object.

## 2. Baseline-generated compensator plane

Let \(u_L\) be the unit binocular baseline direction, represented in the left rank-three channel. Use the already fixed exchange map
\[
E=\begin{pmatrix}0&M\\-M&0\end{pmatrix},\qquad
M=\frac19\begin{pmatrix}-1&-4&8\\-4&-7&-4\\8&-4&-1\end{pmatrix}.
\]
Define
\[
c_1=(u_L,0),\qquad c_2=E c_1=(0,-Mu_L).
\]
Since \(E^T=-E\), \(E^2=-I_6\), and \(\|u_L\|=1\), the pair \((c_1,c_2)\) is orthonormal and spans an \(E\)-invariant real two-plane
\[
\mathcal C_{\rm bino}=\operatorname{span}_{\mathbb R}\{c_1,c_2\}\subset V_L\oplus V_R.
\]
On this plane,
\[
Ec_1=c_2,\qquad Ec_2=-c_1.
\]
Thus the induced matrix in the ordered basis \((c_1,c_2)\) is
\[
B=\begin{pmatrix}0&-1\\1&0\end{pmatrix}=-A,
\]
where
\[
A=\begin{pmatrix}0&1\\-1&0\end{pmatrix}
\]
is the torsion-plane matrix in the ordered basis \((H_-,H_+)\). Both have square \(-I_2\); their relative sign determines the fixed tensor below.

In GEOM-BB-25 the ordered eyes and fixation point define the binocular frame
\[
e_1=\frac{O_R-O_L}{|O_R-O_L|},\quad
e_2=\frac{d_\perp}{|d_\perp|},\quad e_3=e_1\times e_2.
\]
Take \(u_L=e_1\) in the left observer frame. The right-channel representative is fixed by \(E\), not chosen independently. The residual choice of dual tetrahedron and the frame soldering \(M\) remain inputs: Fano incidence alone does not determine the baseline or this identification.

For the exact certificate choose \(u_L=(1,0,0)^T\). Then
\[
c_1=(1,0,0,0,0,0)^T,\quad
c_2=\frac19(0,0,0,1,4,-8)^T.
\]

## 3. Tensor cancellation

The torsion exchange is
\[
AH_-=-H_+,\qquad AH_+=H_-.
\]
On the baseline plane,
\[
Bc_1=c_2,\qquad Bc_2=-c_1.
\]
Therefore \(G=A\otimes B\) has \(G^2=I_4\), and the nonzero tensor
\[
v_{\rm bino}=H_-\otimes c_2+H_+\otimes c_1
\]
is fixed. The \(+1\) and \(-1\) eigenspaces both have dimension two.

This realizes the GEOM-BB-30 central-character cancellation using the binocular baseline and the already selected exchange map. It is conditional on those geometric data, not a consequence of abstract Fano incidence alone.

## 4. Canonical wedge descent: an invariant 4-form

The exterior product is a canonical \(GL(V)\)-equivariant map
\[
\wedge:\Lambda^3V\otimes V\longrightarrow\Lambda^4V.
\]
Apply it to \(v_{\rm bino}\):
\[
\Xi_{\rm bino}
=H_-\wedge c_2+H_+\wedge c_1.
\]
Naturality of wedge gives
\[
\Lambda^4(E)\Xi_{\rm bino}
=\wedge\big((\Lambda^3E\otimes E)v_{\rm bino}\big)
=\wedge(v_{\rm bino})
=\Xi_{\rm bino}.
\]
The central sign disappears also directly because \(E^2=-I_6\) acts on \(\Lambda^4V\) by \((-1)^4=+1\). This is an ordinary invariant section over the order-two base action, not merely an order-four doublet.

For \(u_L=e_1\), the exact form is
\[
\boxed{
\Xi_{\rm bino}
=\frac19 e_{0123}+\frac49 e_{0124}-\frac89 e_{0125}-e_{0345}.
}
\]
It is nonzero and is fixed exactly by \(\Lambda^4(E)\). This is the key new descent result: the compensator is absorbed by the canonical wedge map into a parity-even 4-form on the original Q6/Majorana vector space.

## 5. Fock-space operator

Define the self-adjoint Fock endomorphism
\[
K(\Xi_{\rm bino})=\varepsilon(\Xi_{\rm bino})
+\varepsilon(\Xi_{\rm bino})^*
\]
on \(\Lambda^*(V)\), where \(\varepsilon(\Xi)\) denotes left exterior multiplication. Since \(\Xi_{\rm bino}\) has even degree four, \(K(\Xi_{\rm bino})\) preserves total fermion parity. Since \(\Lambda^4(E)\Xi_{\rm bino}=\Xi_{\rm bino}\), naturality gives
\[
U_EK(\Xi_{\rm bino})U_E^{-1}=K(\Xi_{\rm bino}),
\qquad U_E=\Lambda^*(E).
\]
Thus the derived operator is exchange-invariant and parity-even.

This is a candidate **Fock-space potential/endormorphism**, not a connection coefficient: it has degree zero as an operator on Fock space and is self-adjoint. It is not a \(\mathfrak{so}(6)\)-valued one-form and is not added to the spin connection. A Dirac/Bochner coupling still requires an independently specified operator, domain, and dynamics.

## 6. Connection qualification

The ambient two-channel connection is
\[
\nabla^V=d+\Omega,\qquad \Omega=\operatorname{diag}(\omega_L,\omega_R).
\]
The plane \(\mathcal C_{\rm bino}\) need not be parallel: derivatives of the baseline can have components orthogonal to \(u_L\), and the ambient connection can rotate \(u_L\) out of its line. It would be incorrect to claim that the full \(SO(3)\oplus SO(3)\) connection preserves this rank-two plane.

There is a canonical induced metric connection
\[
\nabla^{\mathcal C}=P_{\mathcal C}\nabla^V|_{\mathcal C},
\]
where \(P_{\mathcal C}\) is the orthogonal projector. The discarded normal component
\[
\mathcal B=(I-P_{\mathcal C})\nabla^V|_{\mathcal C}
\]
is the second fundamental form. It can be nonzero and must not be discarded silently. The projected connection is exchange-compatible whenever the ambient connection and the projector are exchange-compatible.

In the block-diagonal two-channel model, the projected \(so(2)\) coefficient vanishes in the adapted frame because the two basis vectors lie in opposite channel summands and each diagonal metric connection has zero one-dimensional skew coefficient. This does **not** imply ambient parallelism; the second fundamental form can be nonzero.

## 7. Exact certificate and epistemic status

The companion audit uses rational matrices and verifies:
1. \(M^T=M\), \(M^2=I_3\), \(\det M=1\), \(E^T=-E\), \(E^2=-I_6\), \(\det E=1\);
2. orthonormality of \(c_1,c_2\), their exact exchange law, and invariance of \(P_{\mathcal C}\);
3. the induced matrix \(B=-A\), \(G=A\otimes B\), \(G^2=I_4\), and the fixed tensor \(v_{\rm bino}\);
4. the exact wedge image \(\Xi_{\rm bino}\), its nonvanishing, and \(\Lambda^4(E)\Xi_{\rm bino}=\Xi_{\rm bino}\);
5. self-adjointness, exchange invariance, and parity-evenness of \(K(\Xi_{\rm bino})\);
6. all nine pairs of block-connection generators, including zero projected \(so(2)\) coefficient and a nonzero normal-coupling witness.

**PROVED:** given the baseline vector and exchange map, the generated plane has the required order-four action; the tensor cancellation is exact; its wedge image is a nonzero invariant 4-form; the induced \(K(\Xi_{\rm bino})\) is exchange-invariant and parity-even.

**EXACT_CERTIFICATE:** rational matrix, exterior-power, wedge, and 64-dimensional Fock-operator audit.

**CONDITIONAL:** global identification of the physical binocular baseline with a section of \(V_L\), and of \(M\) with the physical channel soldering.

**OPEN:** deriving these data globally from Fano/Q6 without residual choices; second-fundamental-form dynamics; a dynamical BBGN action; Dirac/Bochner coupling; CSS preservation; full Lorentz covariance.

## 8. Research consequence

The GEOM-BB-30 compensator is no longer merely an abstract added factor. It can be realized from the binocular baseline and the exchange map, and its invariant tensor descends canonically to an invariant 4-form through wedge product. This supplies a parity-even, exchange-invariant Fock endomorphism candidate while preserving the strict distinction between a potential and a spin connection.
