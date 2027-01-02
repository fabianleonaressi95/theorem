# GEOM-NARESSI-21 — Exact non-identifiability of the Q6 link transport

## 1. Question

GEOM-NARESSI-20 constructs an exact map from the marked Fano bivector triplets to the three scalar Q6 edge cochains
\[
c_i((a,b),(a,b+e_j))=2a_i-1
\]
on the 96 B-block edges, and proves that their weighted-incidence Laplacians are
\[
V_i=D_i\otimes L_B.
\]
The next desired object is an edgewise orthogonal transport \(U_e\in SO(6)\), from which one could form plaquette holonomy and a transported Fock operator.

The scalar edge map does **not** determine such a transport. This is an exact information/identifiability obstruction, not a numerical failure.

## 2. Structural reason

The weighted graph Laplacian is constructed from scalar conductances:
\[
(L_c f)(v)=\sum_{e=vw}c(e)(f(v)-f(w)).
\]
No matrix-valued link variable occurs in this expression. Therefore, for a fixed scalar cochain \(c\), every assignment
\[
U:E^{\rm or}(Q_6)\longrightarrow SO(6),\qquad U_{\bar e}=U_e^{-1},
\]
has exactly the same scalar Laplacian. In particular, the assignment \(U_e=I_6\) and any non-flat assignment give identical \(L_c\).

This remains true for the three-channel family \(L_\varepsilon=L+\sum_i\varepsilon_iV_i\): the conductance data constrain the scalar operator, not the independent matrix-valued connection.

## 3. Exact finite witness

On an oriented square \(v_0\to v_1\to v_2\to v_3\to v_0\), compare:

1. Flat transport: \(U_0=U_1=U_2=U_3=I_6\).
2. Non-flat transport: \(U_0=R\), \(U_1=U_2=U_3=I_6\), where
\[
R=\begin{pmatrix}
3/5&-4/5\\
4/5&3/5
\end{pmatrix}\oplus I_4\in SO(6).
\]

Both assignments satisfy edge reversal by setting \(U_{\bar e}=U_e^{-1}\), and both leave every scalar conductance and every \(V_i\) unchanged. Their Wilson products are respectively
\[
W_0=I_6,\qquad W_1=R,
\]
which are not conjugate because their traces are \(6\) and \(26/5\). Hence they are not related by a vertex gauge transformation.

The rational matrix is an exact witness; no floating-point tolerance is involved.

## 4. Consequence for the BBGN Fock operator

A Fock-space transport requires additional typed data, for example a specified representation
\[
\rho:\mathrm{Spin}(6)\to U(\mathcal F)
\]
together with a Spin lift of each link, or a separately defined connection one-form whose holonomy is then lifted. The scalar edge cochains \(c_i\), even with their Fano origin, S3 covariance, J-oddness, and positivity, do not provide either object.

Likewise, the four-form \(\Xi_{\rm bino}\) defines a fibre endomorphism through Clifford multiplication once a Clifford module and convention are fixed; it is not by itself a link one-form. It cannot be exponentiated into a parallel transport without a path-dependent generator and normalization.

Therefore no derivation of \(U_e\), \(K(\Xi_{\rm bino})\)-transport, or the Green–Kubo normalization follows from GEOM-NARESSI-20 alone.

## 5. Minimal additional datum needed

To continue without inserting arbitrary matrices, the construction must supply at least one of:

- an oriented orthonormal frame \(F_v\) at every Q6 vertex and a specified rule \(U_{vw}=\operatorname{Polar}(F_v^TF_w)\) (with invertibility and orientation conditions checked);
- an explicit \(\mathfrak{so}(6)\)-valued edge 1-cochain \(A_e\), geometrically derived from the binocular baseline/Fano flag, with \(A_{\bar e}=-A_e\), followed by \(U_e=\exp(A_e)\);
- a principal Spin(6) bundle with a specified discrete connection and a fixed lift convention.

These are alternative inputs, not consequences already established by the scalar edge soldering. The first is useful only if the frames and overlap rule are themselves derived, not freely assigned.

## 6. Epistemic status

- **PROVED / EXACT_CERTIFICATE:** the scalar weighted Laplacian is independent of any SO(6) edge transport.
- **EXACT_CERTIFICATE:** two rational SO(6) link assignments with identical scalar data and inequivalent square Wilson products.
- **OPEN:** deriving a canonical frame/connection from the physical binocular baseline and marked Fano flag; lifting it to Spin(6); deriving the BBGN Fock transport and testing whether the exact \(57/320\) coefficient follows.

This dossier narrows the next task: obtain the missing geometric connection datum. It does not claim that the physical model cannot provide it.
