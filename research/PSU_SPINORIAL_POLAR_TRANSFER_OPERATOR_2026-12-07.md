# PSU–Anti-Twin: polar flux and spinorial transfer operator

**Date:** 7 December 2026  
**Status:** conditional field-theoretic construction. Operator algebra is exact once bundle matching and interface coupling are specified; no PSU polar solution has yet been computed.

## 1. Result and scope

The discrete shift
\[
(n_P,n_A)\mapsto(n_P-k,n_A+k)
\]
can arise from a local, Hermitian interface hopping term between charged spinor fields on the two sheets. This is a coupling between fields at an identified interface, not proof of material traversal through a traversable throat.

## 2. Spin-bundle bridge map

Let the sheets carry independent coframes and Lorentz connections \((e_P,\omega_P)\), \((e_A,\omega_A)\), with spinor bundles \(S_P,S_A\). A cross-sheet spinor bilinear requires a map between endpoint fibres. Along a specified bridge path \(\gamma\), define
\[
\mathcal W_{\rm spin}(\gamma)=
\mathcal P\exp\left[-\int_\gamma\frac14\omega_{ab}\gamma^{ab}\right],
\quad \gamma^{ab}=\frac12[\gamma^a,\gamma^b].
\]
Under independent local Lorentz transformations,
\[
\mathcal W_{\rm spin}\mapsto
S_A(\Lambda_A)\mathcal W_{\rm spin}S_P(\Lambda_P)^{-1}.
\]
This is the spin lift of parallel transport. It is not fixed by the metric alone when the two connections are independent.

For independent \(U(1)_P\times U(1)_A\) gauge transformations, introduce a link field \(\Phi\) transforming as
\[
\Phi\mapsto e^{iq(\alpha_A-\alpha_P)}\Phi.
\]
With \(\psi_s\mapsto e^{iq\alpha_s}S_s\psi_s\), the interface bilinear
\[
\bar\psi_A\mathcal W_{\rm spin}\Phi\psi_P
\]
is gauge- and local-Lorentz-invariant. For a single diagonal \(U(1)\), the link can instead be a Wilson-line phase. The choice of gauge group is physical input.

Thus the bridge map is \(\mathcal U_{AP}=\mathcal W_{\rm spin}\Phi\) (or spin transport times a Wilson line). The spin factor belongs to \(Spin^+(1,3)\simeq SL(2,\mathbb C)\). Unit quaternions \(SU(2)\) describe only a chosen spatial/rest-frame reduction, not the full Lorentz spin group.

**Matching requirement:** the throat/interface must specify the relation between tetrads, spin structures and gauge fibres. Without endpoint matching at \(l=0\), this transporter is formal only.

## 3. Interface action and conserved transfer

A minimal Hermitian interface action is
\[
S_{\rm int}=\int_\Sigma d^3y\sqrt{|h|}
\left[\lambda(y)\bar\psi_A\mathcal W_{\rm spin}\Phi\psi_P+
\lambda(y)^*\bar\psi_P\Phi^\dagger\mathcal W_{\rm spin}^{-1}\psi_A\right].
\]
Here \(\lambda,\Phi\), and the matching data are additional inputs, not predictions of the current PSU ansatz.

In Hamiltonian form, suppressing spatial and spinor indices,
\[
T=\int_\Sigma d^2x\,\psi_A^\dagger U_{AP}\psi_P,\qquad
H_{\rm int}=\lambda T+\lambda^*T^\dagger.
\]
For canonical charged fields let \(N_P,N_A\) be the sheet number operators. Since \(T\) annihilates one excitation on \(P\) and creates one on \(A\),
\[
[N_P+N_A,T]=0,\qquad [N_P-N_A,T]=-2T.
\]
Consequently
\[
[H_{\rm int},N_P+N_A]=0,\qquad
[H_{\rm int},N_P-N_A]\ne0
\]
for a nonzero transfer coupling. The interface current is
\[
\mathcal I_A=\frac{i}{\hbar}[H_{\rm int},N_A],\qquad
\mathcal I_P=-\mathcal I_A.
\]
This derives equal-and-opposite sheet source terms for the assumed coupling. It does not identify the conserved \(U(1)\) as electric rather than another gauge or topological charge.

## 4. Polar localization and orientation

If the rotating/axisymmetric PSU geometry supplies an axis, choose polar interface patches \(\Sigma_N,\Sigma_S\) and smooth support functions \(f_N,f_S\):
\[
\lambda(y)=\lambda_Nf_N(y)+\lambda_Sf_S(y).
\]
The relative sign of the two integrated contributions must follow from the globally chosen orientation and interface normal, not from the words “north” and “south”.

For a gauge flux one may define
\[
Q_s=\frac1g\int_{\mathcal S_s}{*F_s}.
\]
The orientation of the two-ended hypersurface determines whether the conserved signed combination is \(Q_P+Q_A\) or \(Q_P-Q_A\). This must be obtained by applying Stokes' theorem with one global orientation, just as for two-ended Komar charges; it must not be guessed by assigning local outward normals independently.

A spherical metric alone has no preferred poles. Polar support requires an axial Killing field, rotation axis, distinguished field, or boundary data. If the PSU solution is not axisymmetric, the two-pole ansatz is unjustified.

## 5. One-particle transfer block

For a unitary bridge map \(U_{AP}\) in a specified positive-definite one-particle Hilbert-space inner product, define
\[
B=\begin{pmatrix}0&U_{AP}^\dagger\\U_{AP}&0\end{pmatrix},
\qquad
Z=\begin{pmatrix}I&0\\0&-I\end{pmatrix}.
\]
Then
\[
B^\dagger=B,\qquad B^2=I,\qquad\{B,Z\}=0.
\]
The anticommutation is with sheet grading, not Q6 complement. If \(U_{AP}\) is not unitary, Hermiticity can still hold with the adjoint blocks, but \(B^2=I\) does not follow.

Important: \(SL(2,\mathbb C)\) membership does not imply ordinary unitary matrix evolution. A Lorentz spin transporter must be combined with a chosen physical inner product and Hamiltonian evolution before calling the resulting map unitary.

## 6. Q6 coupling and preserved decomposition

Q6 remains \(T\times T\), with K'un reference and
\[
64=1+7+7+49.
\]
The complement involution on six line bits yields 32 two-element orbits and parity ranks 32/32. It acts on the label factor; \(B\) acts on sheet/spinor factors. With independent tensor factors they commute.

A Q6-dependent bridge would have matrix elements
\[
\langle y,A|H_{\rm int}|x,P\rangle.
\]
Their selection rules across \(1,7,7,49\), especially the 49 mixed sector, must be calculated from the interface fields. They do not follow from the number 64 or from complement parity alone.

## 7. Exact conditional conclusions and open obligations

**Exact conditional algebra:** a covariant interface bilinear exists once the spin-bundle map and gauge link are supplied; its Hermitian Hamiltonian transfers excitations; diagonal \(U(1)\) total charge is conserved; relative sheet charge changes; the one-particle block anticommutes with sheet grading.

**Still open:** existence/regularity of the throat interface and spin structure; tetrad matching; gauge group and charge quantum; dynamical origin of \(\lambda,\Phi\); polar localization and global orientation signs; Q6-to-spin-bundle intertwiner; unitarity, causality and stability.

## 8. Decisive next computation

Using the actual stationary axisymmetric PSU metric/coframe:
1. compute \(\omega_P,\omega_A\) from the independent connections;
2. impose explicit tetrad/spin-structure matching at \(l=0\);
3. compute \(\mathcal W_{\rm spin}\) along a specified throat/interface path;
4. define the gauge link and evaluate the polar interface current;
5. project the resulting matrix elements onto Q6 \(1+7+7+49\);
6. check the signed Gauss law on the globally oriented two-ended hypersurface.

Until these steps are done, this is a covariant candidate mechanism, not a derived PSU prediction.
