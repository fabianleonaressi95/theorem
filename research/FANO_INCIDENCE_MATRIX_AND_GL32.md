# Fano plane: incidence matrix and the collineation group

**Purpose.** An ordinary, reproducible mathematical verification of the Fano incidence structure used by the Q6/Fano model. This note is independent of Lean. The accompanying standard-library audit is `scripts/audits/t301_q6_fano_c6_intertwiner_audit.py`.

## 1. Coordinates and incidence

Let $V=\mathbb F_2^3$. Since the only nonzero scalar in $\mathbb F_2$ is 1, the seven nonzero vectors are exactly the seven projective points. Use the same ordered list for point vectors and nonzero covectors:
$$
001,\ 010,\ 011,\ 100,\ 101,\ 110,\ 111.
$$
For a nonzero covector $r$, the corresponding line is
$$
\ell_r=\{x\ne0:r\cdot x=0\}.
$$
Rows below are indexed by $r$, columns by $x$, and an entry is 1 precisely when $r\cdot x=0$:
$$
M=
\begin{pmatrix}
0&1&0&1&0&1&0\\
1&0&0&1&1&0&0\\
0&0&1&1&0&0&1\\
1&1&1&0&0&0&0\\
0&1&0&0&1&0&1\\
1&0&0&0&0&1&1\\
0&0&1&0&1&1&0
\end{pmatrix}.
$$
Every row and every column has exactly three 1s. Thus there are seven lines, seven points, three points on each line, and three lines through each point; the total number of flags is 21.

## 2. The symmetric design identity

Direct multiplication over the integers gives
$$
\boxed{MM^T=M^TM=2I_7+J_7.}
$$
The diagonal entries are 3: a line has three points. Every off-diagonal entry is 1: two distinct nonzero covectors are linearly independent, so their two kernels in a 3-dimensional vector space intersect in a 1-dimensional subspace, i.e. exactly one projective point. The transposed identity says equivalently that every pair of distinct points lies on exactly one line.

This is the symmetric design $2-(7,3,1)$. It also gives
$$
\operatorname{rank}_{\mathbb R}(M)=7,
$$
because $2I_7+J_7$ is positive definite (eigenvalues 9 on the constant vector and 2 on its 6-dimensional orthogonal complement). This is a real-rank statement; it should not be confused with rank over $\mathbb F_2$.

The 49 ordered point-line pairs split into 21 incident flags and 28 nonincident pairs.

## 3. Join and meet

For distinct points $x,y\in V\setminus\{0\}$, the vectors are linearly independent over $\mathbb F_2$. Their span has dimension 2 and is the unique line containing them. Its nonzero vectors are $x,y,x+y$.

For distinct line covectors $r,s$, they are linearly independent. The simultaneous kernel
$$
\ker(r)\cap\ker(s)
$$
has dimension $3-2=1$, hence consists of zero and one nonzero vector. That vector is the unique intersection point.

## 4. The order of the collineation group

A collineation of $\mathrm{PG}(2,2)$ is induced by an invertible linear map on $V$, modulo nonzero scalar matrices. Over $\mathbb F_2$, the only nonzero scalar is 1, so the scalar kernel is trivial and
$$
\mathrm{PGL}(3,2)=\mathrm{GL}(3,2).
$$
Choose the columns of an invertible $3\times3$ matrix successively:
- first column: 7 nonzero choices;
- second column: 6 choices outside the span of the first;
- third column: 4 choices outside the 2-dimensional span of the first two.

Therefore
$$
\boxed{|\mathrm{GL}(3,2)|=(8-1)(8-2)(8-4)=168.}
$$
The action on the seven points is faithful: a linear map fixing every one-dimensional subspace fixes each nonzero vector, since there is no nontrivial scalar, and is the identity.

The contragredient action on covectors is
$$
x\longmapsto gx,\qquad r\longmapsto g^{-T}r.
$$
It preserves incidence exactly:
$$
(g^{-T}r)^T(gx)=r^Tx.
$$
Thus the same 168-element group acts simultaneously on the point and line channels and preserves the Fano incidence matrix (up to the induced row/column permutations).

## 5. Relation to Q6

Under $Q_6=V\oplus V^*\cong\mathbb F_2^3\times\mathbb F_2^3$, the four sectors are:
$$
(0,0):1,\quad (x\ne0,0):7,\quad(0,r\ne0):7,\quad(x\ne0,r\ne0):49.
$$
The last sector is the set of all ordered point-line pairs, not a set of 49 incident flags: it contains 21 flags and 28 nonflags. The diagonal contragredient action is the natural $\mathrm{GL}(3,2)$-action on this decomposition.

This is an exact finite combinatorial identification. It does **not** by itself identify a Euclidean metric realization, a physical interaction, or an analytic theta-series eigenspace with the 49-state sector.

## 6. The complex permutation modules of the 7, 21, 28 and 49 states

Let $G=\mathrm{GL}(3,2)\cong\mathrm{PSL}(2,7)$. It acts on point-line pairs by
$$
g\cdot(x,r)=(gx,g^{-T}r).
$$
There are exactly two orbits on the 49 pairs: the 21 flags $r^Tx=0$, and the 28 nonflags $r^Tx=1$. Transitivity follows by extending a point and a compatible covector to a basis: for a flag choose a basis $x,y,z$ with $r(x)=r(y)=0$ and $r(z)=1$; for a nonflag choose $x$ with $r(x)=1$ and complete it by a basis of $\ker r$. Thus the stabilizer orders are respectively $168/21=8$ and $168/28=6$.

For a group element $g$, a fixed pair must have $x\in\ker(g-I)$ and $r\in\ker(g^{-T}-I)$. Exhaustive enumeration gives the two permutation characters, in class order $1A,2A,4A,3A,7A,7B$:
$$
\chi_{\mathrm{flag}}=(21,5,1,0,0,0),\qquad
\chi_{\mathrm{nonflag}}=(28,4,0,1,0,0).
$$
The corresponding class sizes are $1,21,42,56,24,24$. The fixed-pair counts are constant on the classes and are also independently checked element-by-element by the audit script.

For the complex decomposition, use the ordinary irreducible character table of $\mathrm{PSL}(3,2)\cong\mathrm{PSL}(2,7)$. In the same class order its irreducible degrees are $1,3,3,6,7,8$; the degree-3 characters are conjugate and have order-7 values $A,\bar A$, where $A=(-1-\sqrt{-7})/2$. The character inner product
$$
\langle\alpha,\chi\rangle_G=\frac1{168}\sum_C |C|\,\alpha(C)\overline{\chi(C)}
$$
then gives:
$$
\boxed{\mathbb C[\mathrm{Flags}]=\mathbf1\oplus 2\,W_6\oplus W_8,}
$$
$$
\boxed{\mathbb C[\mathrm{Nonflags}]=\mathbf1\oplus 2\,W_6\oplus W_7\oplus W_8.}
$$
Here $W_d$ denotes the irreducible complex representation of dimension $d$. In particular, neither degree-3 irreducible occurs. Adding the two orbits gives the full mixed sector:
$$
\boxed{\mathbb C[\mathrm{Points}\times\mathrm{Lines}]
=2\,\mathbf1\oplus4\,W_6\oplus W_7\oplus2\,W_8,}
$$
with dimension check $2+24+7+16=49$.

The point permutation module itself is
$$
\mathbb C[\mathrm{Points}]=\mathbf1\oplus W_6,
$$
and the line module is its contragredient copy, also isomorphic to $\mathbf1\oplus W_6$. Consequently
$$
W_6\otimes W_6\cong\mathbf1\oplus2W_6\oplus W_7\oplus2W_8.
$$
This is the representation-theoretic refinement of the $7\times7=49$ Q6 mixed sector. The extra $W_7$ occurs in the nonincident-pair orbit and not in the flag orbit. This statement concerns the ordinary complex permutation representation; it is not a decomposition over $\mathbb F_2$, nor does it identify a physical or theta-series operator.

## 7. Reproducibility and epistemic status

Run:
```bash
python3 scripts/audits/t301_q6_fano_c6_intertwiner_audit.py
```
The script enumerates all $3\times3$ matrices over $\mathbb F_2$, retains the invertible ones, checks the group order and element-order distribution, enumerates Q6's $1+7+7+49$ partition, checks the incidence degrees and pair uniqueness, tests contragredient incidence preservation, and computes the two pair characters and their irreducible multiplicities using the cited ordinary character table.

- **PROVED:** matrix/design identities and the group-order formula above.
- **EXACT_CERTIFICATE:** the finite enumeration and assertions in the accompanying Python audit, once executed successfully.
- **OPEN / not claimed:** any metric or physical realization of this incidence model, and any identification with analytic theta coefficients.


## References for the character table

- Gareth A. Jones and Alexander K. Zvonkin, “Hurwitz groups as monodromy groups of dessins: several examples” (2020), §3.2 and Table 1. The authors display the six conjugacy classes and the ordinary character table of \(\mathrm{PSL}_3(2)\cong\mathrm{PSL}_2(7)\), noting that the degree-7 permutation character is \(\chi_1+\chi_6\). [arXiv:2012.07107](https://arxiv.org/abs/2012.07107).
- Peter Webb, *A Course in Finite Group Representation Theory*, character-table entry for \(\mathrm{GL}(3,2)\cong\mathrm{PSL}(2,7)\), including ordinary and modular character tables.
