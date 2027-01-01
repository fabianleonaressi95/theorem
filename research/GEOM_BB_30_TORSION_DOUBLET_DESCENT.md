# GEOM-BB-30 — Equivariant BBGN torsion doublet: central obstruction and minimal compensating module

## 1. Question and conclusion

GEOM-BB-29 found that the parity-even Spin exchange acts on the torsion plane
\[
\mathcal H_T=\operatorname{span}_{\mathbb R}\{H_-,H_+\},\qquad
H_-=e_{012}-e_{345},\quad H_+=e_{012}+e_{345},
\]
by
\[
A H_-=-H_+,\qquad A H_+=H_-.
\]
In the ordered basis \((H_-,H_+)\),
\[
A=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad A^2=-I_2.
\]

The tempting next step is to declare a nonzero torsion doublet \(h(x)\in\mathcal H_T\) equivariant over a base involution \(\tau^2=1\), by imposing
\[
h(\tau x)=A h(x).
\]
This is **impossible for an ordinary section**. Applying the condition twice gives
\[
h(x)=A^2h(x)=-h(x),
\]
hence \(h(x)=0\) at every point. The obstruction is not a failure of the two-plane to be invariant: it is the nontrivial central square of the Spin lift. The two-plane is invariant under the order-four lift, but it does not descend as a nonzero ordinary equivariant field to the order-two base.

A nonzero field can be obtained only after adding another real two-plane \(\mathcal C\) carrying an order-four action \(B\) with \(B^2=-I_2\), and forming the real tensor product
\[
\mathcal H_T\otimes_{\mathbb R}\mathcal C,\qquad
G=A\otimes B.
\]
Then \(G^2=I_4\), so this *combined* representation descends to the base involution. It has a nonzero invariant vector, for example
\[
v_+=H_-\otimes c_1+H_+\otimes c_2
\]
when \(B c_1=-c_2,\ B c_2=c_1\). This is an exact algebraic construction, but the auxiliary plane is **additional physical data**; neither the Vesica, Fano incidence, nor the existing BBGN torsion operator supplies it automatically.

Therefore the minimal result is an obstruction plus a conditional escape route, not a derivation of a new physical torsion field.

## 2. The order-four torsion representation

Use the GEOM-BB-29 Spin exchange \(E\). On the two oriented channel volume forms,
\[
\Lambda^3(E)e_{012}=-e_{345},\qquad
\Lambda^3(E)e_{345}=e_{012}.
\]
It follows that
\[
\Lambda^3(E)H_-=-H_+,\qquad
\Lambda^3(E)H_+=H_-.
\]
Thus the coefficient vector \((a,b)^T\) in \(H=aH_-+bH_+\) transforms by
\[
\begin{pmatrix}a'\\b'\end{pmatrix}
=A\begin{pmatrix}a\\b\end{pmatrix},
\quad A=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\quad A^2=-I_2.
\]
This agrees with the degree-three central action: \(E^2=-I_6\) acts as \((-1)^3=-1\) on \(\Lambda^3V\).

## 3. No-go theorem for an ordinary equivariant torsion section

Let \(X\) be any space with involution \(\tau:X\to X\), \(\tau^2=\mathrm{id}\), and let \(\mathcal H_T\to X\) be a real rank-two bundle whose exchange lift \(A_x:\mathcal H_{T,x}\to\mathcal H_{T,\tau x}\) satisfies
\[
A_{\tau x}A_x=-I.
\]
An ordinary equivariant section is a section \(h\) satisfying
\[
h(\tau x)=A_xh(x).
\]
At every \(x\),
\[
h(x)=h(\tau^2x)
=A_{\tau x}h(\tau x)
=A_{\tau x}A_xh(x)
=-h(x).
\]
Over a field of characteristic different from two, this forces \(h(x)=0\). No freeness assumption on \(\tau\) is needed; fixed points are not the source of the obstruction. The conclusion holds on every orbit.

This is the section-level counterpart of the fact that a \(\mathbb Z_4\) lift with its central element acting as \(-1\) has no invariant vectors in this representation. It also shows why simply promoting \((H_-,H_+)\) from a fixed form to a doublet does not solve the descent problem.

## 4. Minimal real compensator and a nonzero descended field

Introduce a real rank-two auxiliary bundle \(\mathcal C\to X\) with local frame \((c_1,c_2)\) and exchange lift
\[
B=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad B^2=-I_2.
\]
On the real tensor product define
\[
G=A\otimes B.
\]
Then
\[
G^2=A^2\otimes B^2=(-I_2)\otimes(-I_2)=I_4.
\]
Thus \(G\) is an honest order-two representation on the combined rank-four real fibre.

The vector
\[
v_+=H_-\otimes c_1+H_+\otimes c_2
\]
is fixed:
\[
Gv_+=H_-\otimes c_1+H_+\otimes c_2=v_+.
\]
So the combined bundle admits nonzero invariant sections, for example the constant section \(v_+\) in the trivial local model. The \(-1\) eigenspace is also nontrivial; the invariant subspace has real dimension two.

The auxiliary factor is not a decorative sign. It is an additional real two-dimensional degree of freedom carrying the same central character as the torsion doublet. Equivalently, it is a real plane with a specified complex structure and an order-four exchange lift. The tensor product is over \(\mathbb R\), not the complex tensor product of two complex lines.

This is the smallest real representation-theoretic cancellation of the central \(-1\): a one-dimensional real auxiliary representation cannot square to \(-I\), while a two-dimensional real rotation can.

## 5. Connection equivariance and dynamics

If the torsion and compensator bundles have local connections \(\nabla^T,\nabla^C\), their tensor-product connection is
\[
\nabla^{T\otimes C}=\nabla^T\otimes I+I\otimes\nabla^C.
\]
The combined exchange is connection-compatible only if the two individual connection data are exchanged equivariantly:
\[
\tau^*\nabla^T=A\nabla^T A^{-1},\qquad
\tau^*\nabla^C=B\nabla^C B^{-1},
\]
with the usual pullback/bundle-map interpretation. Then
\[
\tau^*\nabla^{T\otimes C}
=G\nabla^{T\otimes C}G^{-1}.
\]
This is a compatibility condition, not an automatic consequence of the algebraic matrices.

A quadratic kinetic term for a section \(\Psi\in\Gamma(\mathcal H_T\otimes\mathcal C)\), such as
\[
S_{\mathrm{kin}}[\Psi]
=\int_X\langle\nabla^{T\otimes C}\Psi,
\nabla^{T\otimes C}\Psi\rangle\,d\mathrm{vol},
\]
is exchange-invariant when the metric, measure, and connection are invariant under the combined lift. A mass/potential term is allowed only if its endomorphism is \(G\)-equivariant. This gives a consistent *template* for dynamics, not a derived BBGN action: no kinetic operator, coupling constant, or potential is fixed by the present geometry.

## 6. Relation to the BBGN operator \(K_T\)

Recall
\[
K(H)=\varepsilon(H)+\varepsilon(H)^*
\]
on the 64-dimensional exterior Fock fibre. GEOM-BB-29 established
\[
U_EK(H_-)U_E^{-1}=K(-H_+),
\]
where \(U_E=\Lambda^*(E)\). Consequently the operator-valued torsion potential itself transforms in the same two-component orbit. If it is coupled to the auxiliary real plane, the natural combined endomorphism is an operator-valued section on
\[
\Lambda^*(V)\otimes\mathcal C,
\]
with the combined exchange \(U_E\otimes B\). This removes the central-square obstruction at the representation level, but only if the compensator is actually part of the model and the operator coefficients are promoted consistently.

It does **not** make \(K_T\) a spin-connection coefficient. \(K_T\) remains a degree-zero self-adjoint endomorphism on the exterior Fock fibre. A Dirac/Bochner coupling requires a separately specified operator construction and analytic domain.

## 7. Exact finite-dimensional certificate

The companion audit uses exact rational/integer matrices and checks:
1. \(A^2=-I_2\), \(B^2=-I_2\);
2. the ordinary equivariance equation implies \((I-A^2)h=2h=0\);
3. \(G=A\otimes B\) satisfies \(G^2=I_4\);
4. \(v_+=e_1\otimes e_1+e_2\otimes e_2\) is a nonzero \(+1\) eigenvector;
5. the \(+1\) and \(-1\) eigenspaces of \(G\) each have dimension two;
6. the central square on the degree-three torsion plane agrees with \((-1)^3\).

**PROVED:** no nonzero ordinary equivariant section exists for the torsion doublet over an order-two base with this order-four lift.

**PROVED:** adding a real rank-two compensator with the same order-four central action yields an order-two combined representation with nonzero invariant vectors.

**EXACT_CERTIFICATE:** rational/integer matrix audit of all identities and eigenspace dimensions.

**CONDITIONAL:** interpreting the compensator as a physical internal degree of freedom and using the tensor-product kinetic template.

**OPEN:** deriving the compensator from binocular/Fano/Q6 microscopic data; selecting its connection and dynamics; constructing a BBGN Dirac/Bochner coupling; CSS zero-syndrome preservation; full Lorentz covariance and continuum limit.

## 8. Research consequence

The answer to the proposed GEOM-BB-30 question is deliberately sharper than “the doublet is equivariant”:

- The torsion doublet alone is **not** an ordinary equivariant section. It is an order-four representation over an order-two base.
- A nonzero descended torsion field requires a second order-four real plane, or another mechanism carrying the inverse central character.
- That extra plane is a new model ingredient and must be justified independently. Until then the BBGN torsion-to-Fock-bundle coupling remains **OPEN**.

This preserves the distinction between an exact representation-theoretic construction and a physical derivation.
