# GEOM-NARESSI-24 — Fock-vacuum extraction and normalized scalar constitutive map

## 1. Objective and scope

GEOM-NARESSI-23 established that covariance alone does not determine the normalization of a map from the BBGN Fock field to scalar conductance channels. This dossier supplies an explicit map using the already fixed ordered splitting
\[
\mathbb R^6=A\oplus B,\qquad
A=\langle e_0,e_1,e_2\rangle,\quad B=\langle e_3,e_4,e_5\rangle,
\]
the fixed forms \(H_-=e_{012}-e_{345}\), \(H_+=e_{012}+e_{345}\), and the unit-baseline convention of GEOM-NARESSI-22.

The result is a **canonical normalized static constitutive map relative to this marked coframe**. It is not yet a derivation from an independent physical time-evolution law.

## 2. Recover the coframe characters directly from the Fock operator

At \(x=(a,b)\), let
\[
c_1(x)=\frac1{\sqrt3}(\chi_0(a),\chi_1(a),\chi_2(a),0,0,0),
\quad \chi_i(a)=2a_i-1,
\]
and \(c_2(x)=(0,0,0,-Mu(a))\), as in GEOM-NARESSI-22. Put
\[
\Xi_x=H_-\wedge c_2(x)+H_+\wedge c_1(x),\qquad
K_x=\varepsilon(\Xi_x)+\varepsilon(\Xi_x)^*.
\]
Let \(|0\rangle=1\in\Lambda^0(\mathbb R^6)\) be the unit exterior vacuum and \(P_4\) the degree-four projection. Since the adjoint creation term annihilates the vacuum,
\[
P_4K_x|0\rangle=\Xi_x.
\]

For \(i=0,1,2\), the coefficient of the ordered basis four-form \(e_i\wedge e_3\wedge e_4\wedge e_5\) in \(\Xi_x\) is
\[
-\frac{\chi_i(a)}{\sqrt3}.
\]
The minus sign is the reordering sign in \(e_{345}\wedge e_i=-e_i\wedge e_{345}\). Hence define the linear Fock readout
\[
\boxed{\mathcal C_i(K_x):=
-\sqrt3\,\langle e_{i345},P_4K_x|0\rangle.}
\]
It follows exactly that
\[
\boxed{\mathcal C_i(K_{(a,b)})=\chi_i(a)=2a_i-1.}
\]
No fit, regression, or free channel scale appears: \(\sqrt3\) is fixed by the unit-norm condition \(\|u(a)\|=1\), and the sign is fixed by the ordered exterior basis.

The complementary contraction also recovers the right-channel soldered character:
\[
\sqrt3\,\iota_{e_{012}}P_4K_x|0\rangle=-Mu(a)\,\sqrt3=-M\chi(a).
\]
Thus the same Fock vacuum readout recovers both members of the binocular frame, not only the left triplet.

## 3. Constitutive map to the anisotropic graph generator

Define the diagonal multiplication operators on functions on \(A=\mathbb F_2^3\):
\[
(D_i f)(a)=\mathcal C_i(K_{(a,b)})f(a)=\chi_i(a)f(a).
\]
The right-hand side is independent of \(b\), as required by the product decomposition \(Q_6=Q_3^A\square Q_3^B\).

Let \(L_B\) be the unit-conductance combinatorial Laplacian of the B-cube. The constitutive channel is
\[
\boxed{V_i=D_i\otimes L_B.}
\]
Equivalently, on each B-edge over \(a\), the perturbed conductance is
\[
w_\varepsilon(a)=1+\sum_{i=0}^2\varepsilon_i\mathcal C_i(K_{(a,b)})
=1+\sum_i\varepsilon_i\chi_i(a),
\]
while A-edge conductances remain one. Therefore
\[
L_\varepsilon=L+\sum_i\varepsilon_iV_i.
\]
The positivity condition is immediate:
\[
\sum_i|\varepsilon_i|<1\quad\Longrightarrow\quad
w_\varepsilon(a)>0\quad\text{for all }a.
\]

**Normalization convention.** The \(\varepsilon_i\) are fractional changes relative to the unit B-edge conductance. This fixes the parameter convention in which the first derivative is taken. Replacing \(\varepsilon\) by \(\lambda\varepsilon\) is a change of coupling units, not a second map with the same normalized convention. No claim is made that nature must choose this unit-conductance calibration; that remains physical input.

## 4. What this closes — and what it does not

The Fock-to-channel map is now explicit and exact:
\[
K_x\longmapsto
\big(\mathcal C_0(K_x),\mathcal C_1(K_x),\mathcal C_2(K_x)\big)
=\chi(a).
\]
It removes the mathematical ambiguity identified in GEOM-NARESSI-23 **once** the ordered coframe, unit Fock vacuum, unit baseline, and unit reference conductance are fixed.

For the previously certified scalar Green observable and J-pair sources, the resulting normalized family has
\[
\left.\nabla_\varepsilon
\langle\rho_+,L_\varepsilon^\dagger\rho_-\rangle
\right|_{\varepsilon=0}
=\frac{57}{320}
\begin{pmatrix}(-1)^{p_0}\\(-1)^{p_1}\\(-1)^{p_2}\end{pmatrix}.
\]
Thus \(57/320\) is the exact response coefficient **per unit fractional conductance modulation in this normalized static model**.

It is not yet a Spin/Fock dynamical matrix element. The present construction uses the Fock operator to read out the scalar channels, but the Green observable is still computed with the graph Laplacian. To claim a dynamical BBGN derivation, one must still define a coupled time generator on the vertex/Fock bundle and prove that its Kubo pairing reduces to this graph Green response.

## 5. Epistemic status

- **EXACT_CERTIFICATE:** \(P_4K_x|0\rangle=\Xi_x\).
- **EXACT_CERTIFICATE:** the Fock readout returns \(\chi_i(a)=2a_i-1\) and the companion channel \(-M\chi(a)\) for all eight A-fibres.
- **PROVED:** the resulting B-edge conductances are positive whenever \(\sum_i|\varepsilon_i|<1\).
- **EXACT_CERTIFICATE (in the normalized static graph model):** the previously audited Green response coefficient is \(57/320\).
- **CONDITIONAL:** physical identification of the marked coframe and unit reference conductance with measured binocular channels.
- **OPEN:** coupled vertex/Fock time generator and derivation of the same coefficient from its Spin/Fock Kubo dynamics.

## Reproducibility

Run:
\`\`\`bash
python scripts/audit_naressi_24_fock_vacuum_constitutive_map.py
\`\`\`
The audit uses exact rational arithmetic for the soldering matrix, all eight A-fibres, the exterior wedge signs, and the 64-dimensional Fock creation operator.
