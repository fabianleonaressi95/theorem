# GEOM-NARESSI-31 — BB-31 projected connection and the Majorana-holonomy obstruction

## 1. Question and conclusion

GEOM-NARESSI-30 identified the exact parity-preserving Spin candidate
\[
U_\gamma=\gamma_3\gamma_4
=\exp\!\left(\frac{\pi}{2}\gamma_3\gamma_4\right),
\qquad
U_\gamma|_{\mathcal H_{\rm log}}=iZ_M.
\]
GEOM-BB-31, however, supplies a binocular compensator plane and an invariant four-form, not a spin connection. This dossier asks whether the **canonical projected connection already specified by BB-31** generates the required nontrivial loop transport.

The answer is an exact no-go for the present block-diagonal model:

\[
\boxed{\mathcal A_{\mathcal C}=0,\qquad
\operatorname{Hol}_{\gamma}(\nabla^{\mathcal C})=I_2}
\]
for every closed baseline path with fixed channel-soldering matrix \(M\), under the BB-31 block-diagonal ambient \(so(3)\oplus so(3)\) connection.

Consequently, the current BB-31 projected connection does not derive \(U_\gamma\). A channel-mixing connection, a varying soldering with additional connection data, or another independently derived geometric mechanism is required. None is silently added here.

## 2. BB-31 data and the moving compensator plane

Fix
\[
M=\frac19\begin{pmatrix}
-1&-4&8\\-4&-7&-4\\8&-4&-1
\end{pmatrix},
\quad M^T=M,\quad M^2=I_3,
\]
and
\[
E=\begin{pmatrix}0&M\\-M&0\end{pmatrix},
\quad E^T=-E,\quad E^2=-I_6.
\]
For a unit baseline \(u(s)\in\mathbb R^3\), define
\[
c_1(s)=(u(s),0),\qquad c_2(s)=(0,-Mu(s)),
\qquad C(s)=(c_1(s)\ c_2(s)).
\]
Then \(C^TC=I_2\), and \(E c_1=c_2,\ Ec_2=-c_1\). The rank-two projector is \(P_{\mathcal C}=CC^T\).

The BB-31 ambient connection is block diagonal:
\[
\nabla^V=d+\Omega,\qquad
\Omega=\operatorname{diag}(\omega_L,\omega_R),
\quad \omega_L,\omega_R\in so(3).
\]
The canonical induced metric connection on the plane is
\[
\nabla^{\mathcal C}=P_{\mathcal C}\nabla^V|_{\mathcal C}.
\]

## 3. Exact projected-connection calculation

Write \(v=\dot u\). Differentiating the moving frame gives
\[
\dot c_1=(v,0),\qquad \dot c_2=(0,-Mv).
\]
Its connection matrix in the orthonormal frame \(C\) is
\[
\mathcal A_{\mathcal C}
=C^T(\dot C+\Omega C).
\]
The off-diagonal entries vanish because the two columns occupy opposite channel summands. The diagonal entries are
\[
u^Tv+u^T\omega_Lu,\qquad
u^Tv+u^TM^T\omega_RMu.
\]
Since \(\omega_L,\omega_R\) are skew and \(M\) is orthogonal,
\[
u^T\omega_Lu=0,\qquad
u^TM^T\omega_RMu=0.
\]
Since \(u\) is a unit path, \(u^Tv=\tfrac12\frac d{ds}|u|^2=0\). Therefore
\[
\boxed{\mathcal A_{\mathcal C}(s)=0}
\]
identically, for every smooth unit baseline path and every block-diagonal \(so(3)\oplus so(3)\) connection.

For a closed path \(u(1)=u(0)\), the adapted frame \(C(1)=C(0)\) also closes. Parallel coefficients in this frame are constant, hence
\[
\boxed{\operatorname{Hol}_{\gamma}(\nabla^{\mathcal C})=I_2.}
\]
This is stronger than checking one numerical loop: it is an identity for the full stated class of BB-31 connections.

## 4. The normal term is not zero

The vanishing of the projected connection does **not** mean that the plane is parallel in the ambient six-dimensional bundle. The second fundamental form is
\[
\mathcal B=(I-P_{\mathcal C})\nabla^V|_{\mathcal C}.
\]
It is generically nonzero.

An exact rational witness is \(u=e_1\), \(\dot u=e_2\), \(\omega_R=0\), and
\[
\omega_L=\begin{pmatrix}0&1&0\\-1&0&0\\0&0&0\end{pmatrix}.
\]
For these data, the normal-coupling matrix has rank one. Thus the compensator plane can bend into its normal bundle even though its intrinsic projected \(SO(2)\) connection is trivial.

This distinction is essential: normal coupling is not itself a Berry/spin connection on the rank-two plane. To turn it into one requires a specified spectral subspace, adiabatic projection, or other dynamical construction, with its gap and domain stated.

## 5. What would be needed to obtain the Majorana holonomy

In the fixed PR #2013 Jordan–Wigner convention,
\[
X_M=i\gamma_4\gamma_5,\qquad Z_M=i\gamma_5\gamma_6,
\]
and on the ordered logical basis \((|010\rangle,|001\rangle)\),
\[
\gamma_3\gamma_4
=\begin{pmatrix}-i&0\\0&i\end{pmatrix}
=iZ_M.
\]
This exact spin candidate is not in dispute. The missing step is a connection whose spin lift has this monodromy.

For an oriented real two-plane with \(SO(2)\) holonomy angle \(\theta\), use the spin-lift convention
\[
S(\theta)=\exp\!\left(\frac{\theta}{2}\gamma_3\gamma_4\right).
\]
The target \(S(\pi)=\gamma_3\gamma_4\) requires a nontrivial vector-plane holonomy of angle \(\pi\), together with a chosen Spin lift. The BB-31 projected connection above has \(\theta=0\), so it gives \(S(0)=I\), not \(S(\pi)\).

A possible extension would allow a channel-mixing ambient term
\[
\Omega=\begin{pmatrix}\omega_L&K\\-K^T&\omega_R\end{pmatrix},
\qquad K\in\operatorname{Mat}_{3\times3}(\mathbb R).
\]
For fixed \(M\), its contribution to the induced plane connection is
\[
(\mathcal A_{\mathcal C})_{12}=-u^TKMu,\qquad
(\mathcal A_{\mathcal C})_{21}=u^TM^TK^Tu
=-(\mathcal A_{\mathcal C})_{12}.
\]
This identifies the missing coefficient explicitly. But BB-31 currently specifies \(K=0\); choosing a nonzero \(K\) with the required integrated angle would be an additional ansatz, not a consequence of the existing compensator or four-form. It must be derived from a physical or geometric law and checked for exchange covariance.

## 6. Why the invariant four-form does not fill the gap

BB-31 proves
\[
\Lambda^4(E)\Xi_{\rm bino}=\Xi_{\rm bino}
\]
and constructs the self-adjoint, parity-even, exchange-invariant operator
\[
K(\Xi_{\rm bino})=\varepsilon(\Xi_{\rm bino})+
\varepsilon(\Xi_{\rm bino})^*
\]
on the 64-dimensional regular exterior module.

These facts make \(K(\Xi_{\rm bino})\) a valid invariant Fock-space potential/endomorphism. They do not specify a one-form on the base, an edge transport, or a connection on the logical rank-two bundle. In particular, an invariant self-adjoint potential is not automatically a connection coefficient. The 8-dimensional irreducible spinor representation and the 64-dimensional regular exterior module also remain distinct.

## 7. Epistemic status

- **EXACT_CERTIFICATE:** for the BB-31 fixed orthogonal \(M\), moving baseline \(u(s)\), and block-diagonal \(so(3)\oplus so(3)\) ambient connection, the induced \(2\times2\) connection is identically zero; every closed-loop holonomy on the compensator plane is \(I_2\). The normal-coupling witness is nonzero and has rank one.
- **EXACT_CERTIFICATE:** in the PR #2013 logical convention, \(\gamma_3\gamma_4\) restricts to \(iZ_M\), preserves parity and the selected logical fibre, and is the desired Spin candidate.
- **PROVED:** the current BB-31 projected connection cannot produce the nontrivial GEOM-NARESSI-29 holonomy.
- **OPEN:** deriving a channel-mixing \(K\), a nontrivial soldering connection, or a dynamical Berry connection from the binocular/Fano/Q6 geometry; constructing the bundle intertwiner from the compensator plane to the Majorana \(3\)-\(4\) plane; proving reflection equivariance and physical gap/parity protection.

## 8. Next mathematically legitimate step

Do not assign \(\gamma_3\gamma_4\) to BB-31 by matching matrices. First derive \(K(x)\) or an equivalent connection from the binocular geometry and prove its transformation law under the exchange. Then compute its exact Wilson loop, its Spin lift, and its restriction to the PR #2013 logical fibre. Until that is done, the correct conclusion is a precise no-go for the present projected connection and an OPEN extension problem.
