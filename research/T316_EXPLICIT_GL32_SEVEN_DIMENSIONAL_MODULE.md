# T316 — explicit integral 7D representation of GL(3,2)

**Status:** EXACT_INTEGRAL_7D_MODULE_AND_SIGN_LINE.

## Construction

Let \(G=GL(3,2)\). Use the explicit matrices (columns are images of the standard basis)
\[
A=(2,4,3),\quad B=(1,4,6),\quad T=(1,2,5).
\]
They have orders \(7,3,2\), respectively; \(BAB^{-1}=A^2\), the subgroup
\(\langle A,B\rangle\) has order \(21\), and \(\langle A,B,T\rangle=G\).

Put \(H=\langle A,B\rangle\cong 7{:}3\). The left coset space \(G/H\)
has eight elements. Its permutation action is faithful. Let
\[
P=\mathbb Q[G/H],\qquad
W=\ker\!\left(P\longrightarrow\mathbb Q,\ 
\sum_x a_x[x]\longmapsto\sum_x a_x\right).
\]
Then \(\dim W=7\). In the basis \(b_i=[c_i]-[c_0]\), \(i=1,\ldots,7\),
the induced matrices are integral \(7\times7\) matrices. In the fixed coset
ordering and basis used by the audit, the three generator matrices are

\[
\rho(A)=
\begin{pmatrix}
0&0&0&0&0&0&1\\
0&0&0&1&0&0&0\\
0&1&0&0&0&0&0\\
0&0&0&0&1&0&0\\
0&0&0&0&0&1&0\\
1&0&0&0&0&0&0\\
0&0&1&0&0&0&0
\end{pmatrix},\quad
\rho(B)=
\begin{pmatrix}
0&0&0&0&1&0&0\\
0&1&0&0&0&0&0\\
0&0&0&0&0&1&0\\
1&0&0&0&0&0&0\\
0&0&0&1&0&0&0\\
0&0&0&0&0&0&1\\
0&0&1&0&0&0&0
\end{pmatrix},
\]

\[
\rho(T)=
\begin{pmatrix}
-1&-1&-1&-1&-1&-1&-1\\
0&0&1&0&0&0&0\\
0&1&0&0&0&0&0\\
0&0&0&0&1&0&0\\
0&0&0&1&0&0&0\\
0&0&0&0&0&0&1\\
0&0&0&0&0&1&0
\end{pmatrix}.
\]
The audit exports these matrices as data and checks the representation law
for every pair of the 168 group elements.

It obtains the character
\[
\chi_W=(7,-1,1,-1,0,0)
\]
on the six conjugacy classes of sizes \((1,21,56,42,24,24)\) and
orders \((1,2,3,4,7,7)\). Its exact character norm is
\[
\frac{49+21+56+42}{168}=1,
\]
so \(W\) is absolutely irreducible over \(\mathbb Q\).

## Restriction to the Q6 stabilizer \(S_4\)

Embed \(S_4\) as the stabilizer of one nonzero vector in the Fano
seven-point action, using the six complementary points labelled by the
six 2-subsets of \(\{0,1,2,3\}\). The exact sign projector is
\[
P_{\mathrm{sgn}}=\frac1{24}\sum_{g\in S_4}\operatorname{sgn}(g)\rho_W(g).
\]
The audit verifies \(P_{\mathrm{sgn}}^2=P_{\mathrm{sgn}}\) and
\(\operatorname{rank}_{\mathbb Q}P_{\mathrm{sgn}}=1\). In the specified coset
basis its image is spanned by
\[
v=(-1,1,1,-1,-1,1,1)^T,
\]
and every \(g\in S_4\) acts on this vector by \(\operatorname{sgn}(g)\).

Thus one copy of this 7D irreducible contains exactly one S4-sign line.
This is the explicit module-level explanation for the one-per-copy
statement used in the full \(H_2\) character extension.

## Important distinction

This construction is an explicit representation of \(GL(3,2)\), not yet
an intertwiner from its 111D direct sum
\[
4(3+\bar3)_{\mathbb Q}\oplus6\oplus7W\oplus4(8)
\]
to the original cubical \(H_2(Q_6;\mathbb Q)\) basis. It does not canonically
identify the seven multiplicity copies with the seven Fano points, nor does
it give a cubical automorphism action. The latter is separately ruled out
by the order obstruction in the companion audit.

## Reproduction

\`\`\`sh
python3 scripts/audits/t316_explicit_gl32_seven_dimensional_module.py
python3 -m unittest discover -s tests -p "test_t316_explicit_gl32_seven_dimensional_module.py" -v
\`\`\`

Standard-library Python only; no Lean.
