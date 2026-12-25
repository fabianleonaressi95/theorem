# Exact boundary-matrix audit of the heptagonal bipyramid

**Status:** exact integer-matrix verification performed with SymPy; this is not a Lean proof and does not claim a GitHub Actions/CI run.

## Ordered bases and orientations

Vertices: $(N,S,V_0,\ldots,V_6)$.

Edges: $(e_0,\ldots,e_6,n_0,\ldots,n_6,s_0,\ldots,s_6)$, where
\[
e_k=[V_k,V_{k+1}],\quad n_k=[N,V_k],\quad s_k=[S,V_k].
\]

Faces: $(U_0,\ldots,U_6,D_0,\ldots,D_6)$, where
\[
U_k=[N,V_k,V_{k+1}],\qquad D_k=[S,V_{k+1},V_k].
\]
All indices are modulo 7. In particular,
\[
\partial_2U_k=e_k-n_{k+1}+n_k,\qquad
\partial_2D_k=-e_k-s_k+s_{k+1}.
\]

## Block matrices

Let $P$ be the cyclic permutation matrix defined by $P\mathbf e_k=\mathbf e_{k+1}$, let $C=P-I_7$, and let $\mathbf1$ denote the all-ones column in $\mathbb Z^7$. With row blocks $(N;S;V_0,\ldots,V_6)$ and column blocks $(e;n;s)$,
\[
\partial_1=
\begin{pmatrix}
0&-\mathbf1^{\mathsf T}&0\\
0&0&-\mathbf1^{\mathsf T}\\
C&I_7&I_7
\end{pmatrix}
\quad (9\times21).
\]
With row blocks $(e;n;s)$ and column blocks $(U;D)$,
\[
\partial_2=
\begin{pmatrix}
I_7&-I_7\\
I_7-P&0\\
0&-I_7+P
\end{pmatrix}
\quad (21\times14).
\]

## Exact algebraic check

The product vanishes blockwise. The vertex block is
\[
C+(I_7-P)=(P-I_7)+(I_7-P)=0
\]
on upper faces, and
\[
-C+(-I_7+P)=-(P-I_7)-I_7+P=0
\]
on lower faces. The apex rows vanish because $\mathbf1^{\mathsf T}P=\mathbf1^{\mathsf T}$. Thus $\partial_1\partial_2=0$.

For the all-ones face vector $z=(\mathbf1,\mathbf1)^{\mathsf T}\in\mathbb Z^{14}$,
\[
\partial_2z=
\begin{pmatrix}
I_7\mathbf1-I_7\mathbf1\\
(I_7-P)\mathbf1\\
(-I_7+P)\mathbf1
\end{pmatrix}=0,
\]
since $P\mathbf1=\mathbf1$. Hence $Z_2=\sum_{k=0}^6(U_k+D_k)$ is a closed fundamental 2-cycle.

An exact rational/integer symbolic computation gives:
- $\operatorname{rank}(\partial_1)=8$;
- $\operatorname{rank}(\partial_2)=13$;
- $\partial_1\partial_2=0$ entrywise;
- $\partial_2z=0$ entrywise.

Consequently $b_0=9-8=1$, $b_1=21-8-13=0$, and $b_2=14-13=1$. The ranks also agree with connectedness and the single fundamental 2-cycle of the triangulated sphere.

## Reproduction (SymPy)

```python
import sympy as sp

n = 7
I = sp.eye(n)
P = sp.zeros(n)
for k in range(n):
    P[(k + 1) % n, k] = 1

C = P - I
one = sp.ones(1, n)
Z = sp.zeros(n)

d1 = sp.BlockMatrix([
    [sp.zeros(1, n), -one, sp.zeros(1, n)],
    [sp.zeros(1, n), sp.zeros(1, n), -one],
    [C, I, I],
]).as_explicit()

d2 = sp.BlockMatrix([
    [I, -I],
    [I - P, sp.zeros(n)],
    [sp.zeros(n), -I + P],
]).as_explicit()

assert d1.shape == (9, 21)
assert d2.shape == (21, 14)
assert d1 * d2 == sp.zeros(9, 14)
assert d2 * sp.ones(14, 1) == sp.zeros(21, 1)
assert d1.rank() == 8
assert d2.rank() == 13
```

This audit verifies the corrected lower-face signs $-e_k-s_k+s_{k+1}$. It does not certify the weighted Hodge spectra, a discrete connection/torsion, or a Lean formalization.
