# GEOM-NARESSI-22 — Fano-coframe geodesic Spin connection on Q6

## 1. Purpose

GEOM-NARESSI-21 proved that the scalar Fano-to-Q6 edge conductances do not determine an SO(6) connection. This dossier supplies a geometric rule for the missing link variables, using only the marked, ordered A-coframe triplet from GEOM-NARESSI-20 and the binocular channel soldering already audited in GEOM-BB-31.

The result is a canonical connection **relative to the marked oriented coframe**. It is not claimed to be absolute before the physical binocular baseline is calibrated to that coframe.

## 2. The baseline section from the three coframe characters

Write a Q6 vertex as \(x=(a,b)\), with \(a,b\in\mathbb F_2^3\). The three Fano-soldered coframe characters are
\[
\chi_i(a)=2a_i-1,\qquad i=0,1,2.
\]
Use the Euclidean metric of the ordered coframe to combine all three components, rather than selecting one axis:
\[
\boxed{u(a)=\frac1{\sqrt3}(\chi_0(a),\chi_1(a),\chi_2(a))^T\in S^2.}
\]
This is the normalized body-diagonal direction determined by the marked Fano triplet and the vertex \(a\). It is unit length, \(u(a\oplus111)=-u(a)\), and transforms as \(u(\sigma a)=P_\sigma u(a)\) under the selected \(S_3\).

This is the natural candidate for the vertexwise binocular baseline section. Identifying it with the measured physical baseline remains a calibration condition, not a theorem of incidence alone.

## 3. Unique shortest-geodesic link on the left channel

For an oriented A-edge \(x=(a,b)\to y=(a\oplus e_i,b)\), adjacent baseline directions satisfy
\[
u=u(a),\quad u'=u(a\oplus e_i),\quad u\cdot u'=\frac13,\quad
\|u\times u'\|=\frac{2\sqrt2}{3}.
\]
They are not antipodal. There is a unique shortest great-circle arc between them and a unique minimal rotation taking \(u\) to \(u'\). Set
\[
v=u\times u',\qquad K=[v]_\times,
\]
and define its Rodrigues form
\[
\boxed{R_{a\to a'}=I_3+K+\frac{K^2}{1+u\cdot u'}
=I_3+K+\frac34K^2.}
\]
This formula is exact and rational: the factors \(1/\sqrt3\) cancel in \(v\). It is the shortest-geodesic parallel transport in the ambient oriented three-space, restricted to the sampled baseline directions. It is not an arbitrary fitted matrix.

For a B-edge, \(a\) is unchanged, so set \(R_e=I_3\). Reverse links are defined by \(R_{y\to x}=R_{x\to y}^{-1}=R_{x\to y}^T\).

## 4. Six-dimensional binocular link

Use the already fixed symmetric orthogonal channel soldering
\[
M=\frac19\begin{pmatrix}-1&-4&8\\-4&-7&-4\\8&-4&-1\end{pmatrix},
\qquad M^T=M,\quad M^2=I_3,\quad\det M=1,
\]
and the order-four exchange
\[
E=\begin{pmatrix}0&M\\-M&0\end{pmatrix},\qquad E^2=-I_6.
\]
The six-dimensional link is
\[
\boxed{U_e=\operatorname{diag}(R_e,MR_eM)\in SO(6).}
\]
For every edge,
\[
U_eE=EU_e.
\]
Thus the link is exchange-compatible by construction, while its left channel is fixed by the geodesic rule above.

Let
\[
c_1(x)=(u(a),0),\qquad c_2(x)=Ec_1(x)=(0,-Mu(a)).
\]
Then the defining property is exact:
\[
U_{x\to y}c_1(x)=c_1(y),\qquad
U_{x\to y}c_2(x)=c_2(y).
\]
Consequently the binocular plane is now a parallel rank-two subbundle for this particular connection. This is stronger than the earlier spherical-chart sample, where the chosen baseline was moved by curvature.

## 5. Covariant four-form and Fock operator

With \(H_-=e_{012}-e_{345}\), \(H_+=e_{012}+e_{345}\), define the vertexwise form
\[
\Xi_x=H_-\wedge c_2(x)+H_+\wedge c_1(x)\in\Lambda^4(\mathbb R^6).
\]
Naturality of wedge and the two frame-transport identities give
\[
\boxed{\Lambda^4(U_{x\to y})\Xi_x=\Xi_y.}
\]
For the associated Fock endomorphism
\[
K_x=\varepsilon(\Xi_x)+\varepsilon(\Xi_x)^*
\quad\text{on }\Lambda^*(\mathbb R^6),
\]
the induced exterior representation \(\mathcal U_e=\Lambda^*(U_e)\) therefore satisfies
\[
\boxed{\mathcal U_eK_x\mathcal U_e^{-1}=K_y.}
\]
This is an actual covariant transport law for the BBGN binocular Fock potential. \(K_x\) remains a self-adjoint degree-zero Fock endomorphism, not a connection one-form.

## 6. Canonical Spin lift

Let \(\Omega_e=\log(U_e)\) be the principal skew logarithm. On an A-edge the left and right \(3\times3\) blocks have the same rotation angle
\[
\theta=\arccos(1/3)<\pi,
\]
so the principal logarithm is unambiguous; on B-edges it is zero. For Euclidean Clifford generators \(\gamma_p^2=1\), fix the lift by the path starting at the identity:
\[
\boxed{\widetilde U_e=
\exp\!\left(\frac12\sum_{0\le p<q\le5}
(\Omega_e)_{pq}\gamma_p\gamma_q\right)\in\operatorname{Spin}(6).}
\]
The reverse edge carries \(\widetilde U_e^{-1}\). This fixes the Spin sign by the shortest-geodesic path, rather than choosing a sign independently on each link.

## 7. Exact finite curvature and Bianchi audit

The exact audit enumerates all 64 vertices, 192 positive edges, 240 squares, and 160 cubes.

- All 192 links lie in \(SO(6)\), commute with \(E\), and transport \(c_1,c_2,\Xi\) exactly.
- The construction is invariant under the antipodal map \(J(a,b)=(a\oplus111,b\oplus111)\) at the link level; the baseline and \(\Xi\) are J-odd.
- It is covariant under all six selected \(S_3\) permutations, with six-dimensional action \(\operatorname{diag}(P_\sigma,MP_\sigma M)\).
- Exactly 48 A-A plaquettes are curved; the other 192 plaquettes are flat.
- Every active SO(6) plaquette holonomy has exact trace \(0\), fixes the local baseline plane, and has order exactly three. In the left \(SO(3)\) block it is a \(120^\circ\) rotation about \(u(a)\); the right block is its \(M\)-conjugate.
- All 160 oriented cubical boundary products, with the audit's based face ordering, are exactly the identity.

The order-three plaquette holonomy is geometrically significant: the geodesic quadrilateral on the sampled sphere encloses the residual \(2\pi/3\) curvature angle. Its Spin lift has order three as well. Each individual \(SO(3)\) block's \(120^\circ\) lift cubes to \(-1\), while the two commuting channel lifts multiply, so the two central signs cancel in \(\operatorname{Spin}(6)\).

Thus the connection is curved but preserves the binocular baseline plane and the associated \(\Xi_x\) section. Curvature acts in the stabilizer of that section; it does not destroy its covariant existence.

## 8. Relation to the exact Green response

The same baseline components recover the previous scalar anisotropy:
\[
\chi_i(a)=\sqrt3\,u_i(a),\qquad
L_\varepsilon=L+\sum_{i=0}^2\varepsilon_iV_i,\quad
V_i=D_i\otimes L_B.
\]
Hence the three conductance channels are the components of the very same marked-frame baseline section used to construct \(U_e\). Under simultaneous \(S_3\) action on the baseline and on \(\varepsilon\), the scalar perturbation is invariant.

The previously exact Green audit still gives, for every canonically oriented J-pair \\(p,Jp\\),
\\[
\\nabla_\\varepsilon
\\langle\\rho_+,L_\\varepsilon^\\dagger\\rho_-\\rangle\\big|_{\\varepsilon=0}
=\\frac{57}{320}
\\begin{pmatrix}(-1)^{p_0}\\\\(-1)^{p_1}\\\\(-1)^{p_2}\\end{pmatrix}
=-\\frac{57\\sqrt3}{320}u(p).
\\]
This now has a common geometric source with the connection: the marked-frame baseline \(u(a)\). However, the coefficient is still a scalar weighted-Laplacian Green response. The present dossier does **not** prove that \(57/320\) is a contraction of the non-Abelian Spin holonomy or a matrix element of \(K_x\). That final dynamical identification remains OPEN.

## 9. Epistemic status

- **PROVED / EXACT_CERTIFICATE:** shortest-geodesic formula gives a unique \(SO(3)\) link for each A-edge; all 192 \(SO(6)\) links, exchange identities, baseline transport, Fock-form covariance, \(S_3\) covariance, J link symmetry, 48 order-three plaquettes, and 160 cubical boundary products pass exact rational/algebraic checks.
- **PROVED:** the binocular rank-two plane and \(\Xi_x\) are parallel for this constructed connection, although the connection has nonzero curvature.
- **CONDITIONAL:** interpreting \(u(a)\) as the physical binocular baseline section and \(M\) as the physical channel soldering; this requires calibration of the marked Fano frame to the measured eye/baseline geometry.
- **EXACT_CERTIFICATE (inherited):** the three scalar Green-response components and coefficient \(57/320\) for the stated weighted Q6 family.
- **OPEN:** deriving the scalar Green response from the Spin holonomy/Fock dynamics, and deriving the physical baseline calibration and connection from measurement rather than the chosen marked frame.

This resolves the mathematical non-identifiability of GEOM-NARESSI-21 **after** the marked coframe baseline is supplied: the shortest-geodesic rule selects the links uniquely. It does not erase the physical calibration condition.
