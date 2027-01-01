# GEOM-NARESSI-19 — Fano channels, oriented coframe, and exact Q6 edge soldering

## 1. Result

The coframe-to-Q6-edge map is explicit and exactly checked. It produces the three GEOM-NARESSI-15 perturbations, not merely operators in the same symmetry class.

Let \(Q_6=Q_3^A\square Q_3^B\), with vertices \(x=(a,b)\in\{0,1\}^3\times\{0,1\}^3\). For each coframe direction \(i=0,1,2\), the centered squared norm of the T386.9 coframe vector is
\[
\chi_i(a)=\frac{2\|b_{a,i}\|^2-(2+\tau^2)}{\tau^2}=2a_i-1
\]
in the normalized convention. It obeys \(\chi_i(Ja)=-\chi_i(a)\) for \(J(a,b)=(a+(1,1,1),b)\).

Define an edge 1-cochain on the 192 edges in the B-block by
\[
c_i\big((a,b),(a,b+e_j)\big)=\chi_i(a),\qquad j=0,1,2,
\]
and zero on A-block edges. Its weighted-incidence Laplacian is exactly
\[
\boxed{L(c_i)=D_i\otimes L_B=V_i,\qquad D_i(a,a)=\chi_i(a).}
\]
Thus the three \(V_i\) are the exact graph Laplacians induced by the three coframe norm characters.

## 2. Equivariance and positivity

For \(\sigma\in S_3\) permuting the A-coframe axes,
\[
\chi_i(\sigma a)=\chi_{\sigma(i)}(a),
\]
so the edge-cochain map
\[
\mathscr C:\mathbb R^3_{\rm coframe}\longrightarrow C^1(E(Q_6);\mathbb R),
\quad e_i\longmapsto c_i
\]
is \(S_3\)-equivariant for the natural permutation action. It is also \(J\)-odd.

For \(\varepsilon=(\varepsilon_0,\varepsilon_1,\varepsilon_2)\), set
\[
c_\varepsilon(e)=1+\sum_i\varepsilon_i c_i(e)
\]
on B-block edges, with unit weights on A-block edges. Since each \(\chi_i\in\{-1,+1\}\), all conductances are strictly positive whenever
\[
\sum_i|\varepsilon_i|<1.
\]
The corresponding Laplacian is
\[
L_\varepsilon=L+\sum_i\varepsilon_iV_i.
\]
This is an exact weighted graph construction.

The S3-invariant direction \(\varepsilon_0=\varepsilon_1=\varepsilon_2\) exists, but it does not give a uniform Green response on all 32 J-pairs: the pairwise response contraction takes four values \(-3,-1,1,3\). The vector triplet must therefore be retained if the goal is a pair-independent norm or a covariant three-channel response.

## 3. What the Fano representation contributes

The exact Fano map \(\Phi=N/168\) has image \(V_8\), and the selected point stabilizer \(S_4\) decomposes it as
\[
V_8|_{S_4}=V_2\oplus V_3\oplus V_{3'}.
\]
The two triplets are inequivalent over \(S_4\), but become equivalent on \(A_4\). GEOM-BB-35 supplies the unique-up-to-sign orthogonal \(A_4\) channel soldering and the order-four exchange.

For the Q6 coframe, the selected axis-permutation subgroup is \(S_3\). Its natural triplet is \(1\oplus2\), while the proper Majorana triplet is \(\mathrm{sgn}\oplus2\). The difference is precisely the orientation line:
\[
\det(\mathbb R^3_{\rm coframe})\otimes
\mathbb R^3_{\rm coframe}
\cong \mathrm{sgn}\oplus2.
\]
Consequently the correct typed bridge is orientation-line-valued, not an unadorned map from a proper Majorana triplet to scalar coframe coordinates. After choosing an orientation of the binocular coframe, that line can be trivialized and the resulting scalar edge channels are the \(c_i\) above.

## 4. The remaining obstruction is sharply localized

The \(A_4\) soldering and the selected \(S_3\) axis action cannot both be promoted to one ordinary \(S_4\)-equivariant identification of \(V_3\) with \(V_{3'}\). The selected \(S_3\) contains odd permutations; together with \(A_4\), it generates \(S_4\). Such an identification would contradict the inequivalence of the two \(S_4\) irreducibles.

Therefore the correct construction is a twisted-frame/groupoid one:
- \(A_4\) transports the two Fano triplet channels through the exact order-four compensator;
- the \(S_3\) frame acts on the Q6 coframe axes;
- the determinant/orientation line records the odd transition;
- the edge map \(\mathscr C\) is ordinary and exact after an oriented coframe trivialization.

What is still not fixed by the present data is the actual identification of the chosen Fano \(S_3\) frame with the physical binocular coframe frame. The projectors determine the Fano summands, and the coframe determines the Q6 edge map, but an oriented frame isomorphism between them must be specified by the geometric baseline (or an equivalent marked flag). Without that datum, a numerical 3-by-3 matrix would only hide a basis choice.

## 5. Exact audit

Run the script scripts/audit_naressi_19_fano_q6_edge_soldering.py.

The script checks:
- all 64 Q6 vertices and 192 B-block edges;
- exact equality of each edge-incidence Laplacian with \(V_i=D_i\otimes L_B\);
- J-oddness of all three channels;
- covariance under all six A-axis permutations;
- positivity on the open \(\ell^1\) parameter ball;
- nonuniformity of the S3-invariant scalar contraction across the 32 J-pairs.

## 6. Epistemic status

- **PROVED / EXACT_CERTIFICATE:** the coframe-defined edge 1-cochains induce exactly the three \(V_i\).
- **PROVED / EXACT_CERTIFICATE:** S3 covariance, J-oddness, and positivity domain \(\sum|\varepsilon_i|<1\).
- **PROVED:** the orientation line is required to identify the proper Majorana triplet with the natural coframe triplet.
- **PROVED obstruction:** no simultaneous ordinary S4 intertwiner between the two inequivalent Fano triplets.
- **OPEN:** the physical Fano-flag-to-binocular-frame identification and its transition cocycle; derivation of the Green coefficient from the full Fano/Majorana transport rather than from the already-defined weighted Q6 family.

The exact \(57/320\) Green derivative from GEOM-NARESSI-15 is unchanged. This dossier supplies the geometric edge realization of its \(V_i\), but does not yet claim that the Fano/BBGN connection uniquely fixes its normalization or the physical stochastic model.
