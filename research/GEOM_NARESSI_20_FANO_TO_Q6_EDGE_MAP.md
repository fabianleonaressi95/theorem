# GEOM-NARESSI-20 — Explicit Fano-to-coframe-to-Q6 edge map

## 1. Construction

Fix the Fano point already used in GEOM-BB-34. Its stabilizer is \(S_4\), acting on the four nonincident Fano lines. Mark one of those four lines; its stabilizer is a concrete \(S_3\), acting by permutations on the other three. Match those three ordered lines with the three ordered A-coframe axes of \(Q_3^A\).

The two Fano triplets are the standard \(S_4\)-module \(H_0\) and its sign twist:
\[
H_0=\{(x_1,x_2,x_3,x_4)\in\mathbb R^4:\sum x_i=0\},
\qquad V_3\simeq H_0,\quad V_{3'}\simeq\mathrm{sgn}\otimes H_0.
\]
The two isomorphisms from the exact GEOM-BB-34 projector images are unique up to scale by Schur's lemma. Their invariant metrics fix the scale; the chosen orientation fixes the remaining sign.

In the basis \(f_i=e_i-e_4\), write \(x=\sum h_i f_i\). The coordinate-difference map to the three coframe axes is \(y_i=x_i-x_4\). Its metric-normalized form is
\[
\boxed{C=I_3+\frac13\mathbf1\mathbf1^T,\qquad C^TC=I_3+\mathbf1\mathbf1^T.}
\]
It is an isometry from the standard \(S_4\)-module metric in the \(f_i\) basis to the Euclidean coframe metric, and it commutes with the selected \(S_3\) permutation action.

Thus, after the marked-line and orientation choices, the explicit Fano maps are
\[
A_3=C\,U_3,\qquad
A_{3'}=C\,U_{3'},
\]
where \(U_3\) and \(U_{3'}\) are the unique metric-normalized intertwiners computed from the exact rational projectors. The second map has domain \(\det(\mathbb R^3_{\rm coframe})\otimes V_{3'}\): the determinant line cancels the sign twist. Both then land in the same natural coframe triplet.

## 2. Composition with the Q6 edge map

For \(a=(a_0,a_1,a_2)\), the centered coframe norm characters are
\[
\chi_i(a)=2a_i-1.
\]
On every B-block edge \((a,b)\leftrightarrow(a,b+e_j)\), \(j=0,1,2\), define
\[
c_i\big((a,b),(a,b+e_j)\big)=\chi_i(a).
\]
There are 96 such edges. The linear map
\[
\mathscr C:\mathbb R^3_{\rm coframe}\to C^1(E(Q_6);\mathbb R),
\quad e_i\mapsto c_i
\]
is \(S_3\)-equivariant and \(J\)-odd. The weighted-incidence Laplacian is exactly
\[
L(c_i)=D_i\otimes L_B=V_i.
\]
The requested Fano-to-edge map is therefore the composition
\[
\boxed{\mathscr A=\mathscr C\circ A_3\circ(\Phi|_{V_3})^{-1}}
\]
on the physical Fano bivector triplet \(\Phi(V_3)\). The orientation-twisted companion uses \(A_{3'}\) on \(\det\otimes V_{3'}\). Because \(\Phi\) is injective on both three-dimensional summands, these are genuine maps on the physical bivector image, not just on an auxiliary incidence module.

## 3. A4 exchange and the odd transition

On \(A_4\), the sign character is trivial. Consequently both Fano channels, after the above soldering, carry the same three-dimensional action. In this gauge the normalized order-four channel exchange is
\[
E_{\rm coframe}=
\begin{pmatrix}0&I_3\\-I_3&0\end{pmatrix},
\qquad E_{\rm coframe}^2=-I_6,
\]
and it commutes with the diagonal \(A_4\) action.

The selected \(S_3\) and \(A_4\) intersect in \(C_3\) and generate \(S_4\). Therefore the orientation line is not optional: an untwisted simultaneous identification of \(V_3\) and \(V_{3'}\) under all of \(S_4\) would contradict their inequivalence. The odd \(S_3\) transition acts on the second channel with the determinant sign; the line records precisely that cocycle.

## 4. Exact audit

The audit imports the exact GEOM-BB-34 rational projectors, computes the two unique \(S_4\) intertwiners into the standard and sign-twisted standard models, normalizes their metrics exactly, and verifies the \(C\) isometry. It then checks the \(A_4\) exchange, the selected \(S_3\) covariance, injectivity of \(\Phi\) on both triplets, and all three Q6 weighted-incidence Laplacian identities on 64 vertices and 96 B-block edges.

Run scripts/audit_naressi_20_fano_to_q6_edge_map.py.

## 5. Epistemic status

- **PROVED / EXACT_CERTIFICATE:** the two Fano triplet projectors map uniquely (up to orientation sign) to the standard and sign-twisted \(S_4\) models.
- **EXACT_CERTIFICATE:** metric-normalized map \(C=I+\mathbf1\mathbf1^T/3\), selected \(S_3\) equivariance, and orientation-line cancellation.
- **PROVED / EXACT_CERTIFICATE:** \(\Phi\) is injective on both triplets, so the construction factors through the physical bivector image.
- **PROVED / EXACT_CERTIFICATE:** the resulting coframe edge maps induce exactly \(V_0,V_1,V_2\), with J-oddness and S3 covariance.
- **PROVED:** the A4 channel exchange has square \(-I_6\) in the coframe gauge.
- **CONDITIONAL:** the physical Fano line marking and residual orientation sign must be fixed by the binocular baseline. The map is canonical relative to this marked oriented frame, not absolute before it is supplied.
- **OPEN:** deriving the actual edgewise \(U_e\) from the Fano-to-Q6 map, and deriving the BBGN Fock operator \(K(\Xi_{\rm bino})\) or the Green–Kubo normalization from that transport. The exact \(57/320\) coefficient remains a certificate for the specified weighted Q6 family, not yet a consequence of the full Fano/Majorana dynamics.
