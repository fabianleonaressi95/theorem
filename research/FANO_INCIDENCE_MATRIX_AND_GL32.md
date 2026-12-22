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

## 6. Reproducibility and epistemic status

Run:
```bash
python3 scripts/audits/t301_q6_fano_c6_intertwiner_audit.py
```
The script enumerates all $3\times3$ matrices over $\mathbb F_2$, retains the invertible ones, checks the group order and element-order distribution, enumerates Q6's $1+7+7+49$ partition, checks the incidence degrees and pair uniqueness, and tests contragredient incidence preservation.

- **PROVED:** matrix/design identities and the group-order formula above.
- **EXACT_CERTIFICATE:** the finite enumeration and assertions in the accompanying Python audit, once executed successfully.
- **OPEN / not claimed:** any metric or physical realization of this incidence model, and any identification with analytic theta coefficients.
