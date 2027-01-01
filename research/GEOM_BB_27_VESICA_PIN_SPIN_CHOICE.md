# GEOM-BB-27 — Vesica orientation, binocular channel exchange, and the Pin/Spin choice

## 1. Question and conclusion

GEOM-BB-25 derives the eye-exchange rotation on the oriented binocular frame and shows that both dual inscribed tetrahedra are preserved. GEOM-BB-26 distinguishes the plain Majorana-channel swap from its orientation-compensated version.

This dossier asks whether the oriented Vesica selects the compensation and therefore canonically chooses Spin rather than Pin.

**Conclusion:** with the natural model in which the left and right Majorana triples are attached to the left and right eyes and are exchanged without an extra sign, binocular eye exchange acts by an orientation-reversing involution on the six-dimensional Majorana space. In the Euclidean Majorana convention \\(\gamma_a^2=+1\\), its lift is Pin^+-type. The oriented Vesica determines the spatial frame rotation but does not supply the additional one-channel orientation reversal needed to turn this action into a Spin element. The Spin alternative remains available, but requires an extra relative channel-orientation/complex-structure datum.

This is a conditional identification of the eye channels with the Majorana triples, not a claim that the biological eye is itself a Majorana degree of freedom.

## 2. Vesica geometry and the oriented binocular frame

Let
\\[
C=\frac{O_L+O_R}{2},\qquad b=O_R-O_L,\qquad d=F-C.
\\]
Assume (b\ne0) and (d) is not parallel to (b). Put
\\[
e_1=\frac b{|b|},\quad
d_\perp=d-(d\cdot e_1)e_1,\quad
e_2=\frac{d_\perp}{|d_\perp|},\quad
e_3=e_1\times e_2.
\\]
The ordered frame (E=(e_1,e_2,e_3)) is positively oriented.

For two equal circles of radius (R\ge |b|/2), centred at (O_L,O_R), their intersections are
\\[
P_\pm=C\pm h e_2,\qquad
h=\sqrt{R^2-|b|^2/4}.
\\]
For the classical Vesica with (R=|b|), (h=\sqrt3|b|/2). The fixation direction selects which intersection is (P_+) by requiring ((P_+-C)\cdot e_2>0). The ordered bivector
\\[
\mathcal V=b\wedge(P_+-C)
\\]
encodes the orientation of the Vesica plane; its Hodge dual is proportional to (e_3).

Under eye exchange (O_L\leftrightarrow O_R), (b\mapsto-b), while (C,d,e_2,P_+) are unchanged. Consequently
\\[
e_1\mapsto-e_1,\quad e_2\mapsto e_2,\quad e_3\mapsto-e_3,
\\]
and
\\[
\mathcal V\mapsto-\mathcal V.
\\]
The induced frame transformation is
\\[
Q_{\rm bino}=\operatorname{diag}(-1,1,-1)\in SO(3),\quad Q_{\rm bino}^2=I.
\\]
Thus the Vesica orientation line is an odd one-dimensional character of eye exchange, while the actual three-dimensional frame transformation is a proper half-turn.

## 3. The dual tetrahedra do not provide the missing sign

The eight cube-corner directions split into two regular tetrahedra
\\[
\mathcal T_\eta=
\left\{\frac{(s_1,s_2,s_3)}{\sqrt3}:
s_i\in\{\pm1\},\ s_1s_2s_3=\eta\right\},
\qquad \eta\in\{+1,-1\}.
\\]
The frame determines the two sets, but not a physically preferred value of (\eta).

Under (Q_{\rm bino}), the sign product transforms as
\\[
(-s_1)s_2(-s_3)=s_1s_2s_3.
\\]
Therefore
\\[
Q_{\rm bino}(\mathcal T_{+})=\mathcal T_{+},\qquad
Q_{\rm bino}(\mathcal T_{-})=\mathcal T_{-}.
\\]
The residual tetrahedral (\mathbb Z_2) label is invariant under eye exchange; it is **not** the sign character needed to compensate the channel swap. Choosing the other dual tetrahedron does not change the Pin/Spin conclusion.

## 4. The induced six-dimensional action

Use the T306 coordinates from GEOM-BB-24/26:
\\[
M=\frac19
\begin{pmatrix}
-1&-4&8\\
-4&-7&-4\\
8&-4&-1
\end{pmatrix}.
\\]
It is the matrix of the geometric half-turn in the chosen T306 basis and satisfies
\\[
M^T M=I_3,\quad M^2=I_3,\quad\det M=1,\quad\operatorname{tr}M=-1.
\\]

Assume the two Majorana triples are attached to the two eyes, in the ordered direct sum
(V_M=V_L\oplus V_R\cong\mathbb R^3\oplus\mathbb R^3), and that the same local T306 frame change (M) is applied to either triple. The natural, unsigned relabelling of the channels is
\\[
S_0=\begin{pmatrix}0&I_3\\I_3&0\end{pmatrix}.
\\]
The induced eye-exchange map is therefore
\\[
E_0=\operatorname{diag}(M,M)S_0
=\begin{pmatrix}0&M\\M&0\end{pmatrix}.
\\]
Since exchanging two blocks of dimension three has determinant ((-1)^{3\cdot3}=-1),
\\[
E_0^2=I_6,\qquad\det E_0=-1.
\\]
The geometric half-turn itself is orientation-preserving; the negative determinant comes from exchanging the two three-dimensional channel blocks.

Hence (E_0\in O(6)\setminus SO(6)). It has no Spin(6) lift. Its natural Clifford lift belongs to Pin(6).

## 5. Explicit Pin lift and its square

The matrix (M) has the following mutually orthogonal eigenvectors:
\\[
u_+=(2,-1,2),\quad Mu_+=u_+;
\\]
\\[
u_1=(1,2,0),\quad Mu_1=-u_1;
\qquad
u_2=(-4,2,5),\quad Mu_2=-u_2.
\\]
In (V_L\oplus V_R), define
\\[
w_1=(u_+,-u_+),\quad
w_2=(u_1,u_1),\quad
w_3=(u_2,u_2).
\\]
They are pairwise orthogonal, have squared norms (18,10,90), and satisfy
\\[
E_0w_i=-w_i.
\\]
Their normalized versions (r_i=w_i/\lVert w_i\rVert) are an orthonormal basis of the (-1)-eigenspace of (E_0). The (+1)-eigenspace is its orthogonal complement. Thus (E_0) is the product of the three commuting hyperplane reflections with normals (r_1,r_2,r_3).

In the Euclidean Clifford convention (r_i^2=+1), the Pin^+ lift can be chosen as
\\[
\widetilde E_0=r_1r_2r_3.
\\]
Because the (r_i) are orthogonal Clifford generators, they anticommute, and
\\[
\widetilde E_0^{\,2}
=(-1)^{3(3-1)/2}r_1^2r_2^2r_3^2
=(-1)^3=-1.
\\]
For the alternative Pin^- convention (r_i^2=-1), the same three-reflection lift squares to (+1). This difference is the standard distinction between the two Euclidean Pin extensions; it is fixed only after the Clifford quadratic-form convention is fixed. Here the Majorana convention is (\gamma_a^2=+1), so the relevant lift is Pin^+ and squares to (-1).

## 6. What is required to obtain the Spin alternative?

GEOM-BB-26 defined the orientation-compensated channel exchange
\\[
S=\begin{pmatrix}0&I_3\\-I_3&0\end{pmatrix}.
\\]
Composing it with the same geometric frame rotation gives
\\[
E=\operatorname{diag}(M,M)S
=\begin{pmatrix}0&M\\-M&0\end{pmatrix}.
\\]
Equivalently,
\\[
E=E_0C,\qquad C=\operatorname{diag}(-I_3,I_3).
\\]
Here (C) reverses the orientation of one selected three-dimensional channel. It has (C^2=I_6), (det C=-1). Consequently
\\[
E^2=-I_6,\qquad\det E=+1.
\\]
So (E\in SO(6)) and has a Spin(6) lift. A lift \\(\widetilde E\\) obeys
\\[
\widetilde E^{\,2}=\pm\omega=\pm iP_f,
\\]
where (\omega=\gamma_1\cdots\gamma_6), (\omega^2=-1), and (P_f=-i\omega) is the parity convention inherited from the Q6 Majorana dossier.

The correction (C) is not determined by the Vesica frame: (Q_{\rm bino}) is proper and acts on both triples in the same way, while the tetrahedral duality label (\eta) is invariant. To choose (C), one must additionally specify a relative orientation of the two channel fibres, or equivalently a rule that twists exactly one channel by the sign line. The Vesica orientation line changes sign under eye exchange, but there is no canonical map from that one-dimensional line to the orientation of just (V_L) or just (V_R). Such a coupling is extra bundle data, not a consequence of the Euclidean Vesica alone.

## 7. Relative complex structures

For
\\[
J_Q=\begin{pmatrix}0&-Q^T\\Q&0\end{pmatrix},\qquad Q\in O(3),
\\]
the two candidate actions are
\\[
E_0J_QE_0^{-1}=-J_{M Q^T M^{-1}},
\\]
and
\\[
EJ_QE^{-1}=J_{M Q^T M^{-1}}.
\\]
The induced map
\\[
\Phi(Q)=MQ^TM^{-1}
\\]
is an involution because (M=M^T=M^{-1}). At (Q=I), the unsigned geometric exchange reverses the chosen complex structure, whereas the Spin-compensated exchange preserves it.

This gives a clean interpretation:
- **Pin branch:** natural eye/channel relabelling; complex orientation is reversed.
- **Spin branch:** an additional one-channel orientation twist; complex orientation is preserved.

The geometry by itself selects the first branch under the stated channel-identification assumption. A physical theory that requires preservation of the Fock complex structure must supply and justify the extra twist.

## 8. Exact audit

The companion pure-Python audit uses integer arithmetic and checks:
1. the exact T306 matrix identities for (M);
2. the binocular frame half-turn and invariance of both tetrahedral parity classes;
3. the (+1/-1) eigenspace data for (E_0), including the explicit orthogonal (-1)-eigenvectors;
4. (E_0^2=I_6), (det E_0=-1), and (E^2=-I_6), (det E=+1);
5. (E=E_0C) and (det C=-1);
6. the two relative-complex-structure identities for all 48 signed permutation matrices (Q\in O(3));
7. involutivity of (Q\mapsto MQ^TM^{-1}).

The audit does not claim that a biological visual system realizes Majorana operators, nor does it prove CSS-code preservation, a dynamical spin structure, or a BBGN torsion coupling.

## 9. Epistemic status

- **PROVED:** the oriented Vesica frame transforms by a proper half-turn under eye exchange.
- **PROVED:** both dual tetrahedral parity classes are individually invariant; the residual (\mathbb Z_2) does not compensate the channel swap.
- **PROVED:** under the explicit eye-to-channel identification, the unsigned exchange (E_0) is an orientation-reversing involution of the six-dimensional Majorana space.
- **PROVED:** (E_0) has a Pin^+ lift squaring to (-1) for (\gamma_a^2=+1); Pin^- would give square (+1).
- **PROVED:** the compensated map (E=E_0C\in SO(6)) is a Spin alternative, but (C) is an extra one-channel orientation reversal.
- **EXACT_CERTIFICATE:** rational/integer matrix audit and all 48 signed-permutation (Q) checks.
- **CONDITIONAL:** interpreting the ocular left/right exchange as the unsigned exchange of the two Q6 Majorana triples.
- **OPEN:** deriving a canonical channel-orientation twist from a richer binocular bundle, proving a physical Fock implementation, coupling to BBGN torsion, and preserving the CSS zero-syndrome code.

## 10. References and relation to prior literature

1. H. B. Lawson and M.-L. Michelsohn, *Spin Geometry*, Princeton University Press, 1989. Standard reference for Clifford algebras, the Cartan–Dieudonné theorem, and the Spin/Pin double covers. [Online scan](https://djvu.online/file/6BtLPauD7Ucil).
2. A. Dąbrowski, *Clifford Algebras and Spin Groups*, lecture notes, sections 6.3–6.4: reflections generate (O(n)), even products generate (SO(n)), and Pin/Spin arise from the Clifford algebra. [PDF](https://users.fuw.edu.pl/~derezins/clifford.pdf).
3. “Pin groups: lifting reflections and choosing a structure,” *Groups for Physics*, for the explicit distinction (Pin^+(n)\subset Cl_{n,0}), (Pin^-(n)\subset Cl_{0,n}), and their different reflection squares. [Reference](https://groups.qft.org/learn/pin-groups/).
4. M. Hansard and R. Horaud, “Cyclopean geometry of binocular vision,” *JOSA A* 25(9) (2008), 2357–2369, DOI: 10.1364/JOSAA.25.002357. This supports the binocular/cyclopean geometric setting, not the proposed Majorana identification. [PubMed](https://pubmed.ncbi.nlm.nih.gov/18758564/).

The standard literature supplies the Pin/Spin mathematics and binocular geometry separately. The present dossier establishes the finite-dimensional bridge conditionally and isolates the additional geometric datum needed for a Spin rather than Pin implementation.
