# Q6: two Fibonacci–Singer channels on the 64 states

**Status:** exact integer-matrix audit with SymPy. This is a vertex-space transport and energy construction; it is not a chain map on the full Q6 cell complex and it does not identify Fibonacci transport with the Hamming/Kristall Laplacian.

## 1. One eight-state factor

Identify one trigram factor with $T=\mathbb F_2^3$. Its zero vector is a fixed state; its seven nonzero vectors are ordered along a Singer orbit. In that ordered basis, let $P$ be the cyclic shift, $P^7=I_7$, and let
\[
f_F(x)=1+x+2x^2+3x^3+5x^4+8x^5+13x^6,
\qquad F=f_F(P).
\]
The Fibonacci coefficients are $F_1,\ldots,F_7$. Since $f_F(1)=33$, define the eight-state operator
\[
A=\operatorname{diag}(33,F).
\]
Then $A\mathbf1_8=33\mathbf1_8$. The characteristic polynomial is
\[
\chi_A(x)=(x-33)^2
\bigl(x^6+26x^5+571x^4+8756x^3+89098x^2+529658x+1403081\bigr).
\]
The repeated root $33$ consists of the isolated zero-state eigenvalue and the constant Fourier mode on the seven-cycle.

## 2. Left and right channels on Q6

Order the 64 states as $T\times T$, with the first trigram as the left factor and the second as the right factor. Set
\[
A_L=A\otimes I_8,\qquad A_R=I_8\otimes A.
\]
These are two distinct commuting channels:
\[
[A_L,A_R]=0.
\]
Their simultaneous transport is
\[
A_{LR}=A_LA_R=A\otimes A.
\]
Because $A$ preserves the decomposition $T=\{0\}\sqcup(T\setminus\{0\})$, all four orbit blocks are invariant:
\[
T\times T=
\underbrace{\{(0,0)\}}_{1}
\sqcup
\underbrace{(T^*\times\{0\})}_{7_L}
\sqcup
\underbrace{(\{0\}\times T^*)}_{7_R}
\sqcup
\underbrace{(T^*\times T^*)}_{49}.
\]
In this decomposition:
- on the $1$ block, $A_L=A_R=33$ and $A_{LR}=1089$;
- on $7_L$, $A_L=F$ and $A_R=33I_7$;
- on $7_R$, $A_L=33I_7$ and $A_R=F$;
- on $49$, $A_L=F\otimes I_7$, $A_R=I_7\otimes F$, and $A_{LR}=F\otimes F$.

Thus the $1+7+7+49$ partition is not merely a count: it is an invariant block decomposition for both channels and their product. The all-ones vector on 64 states has eigenvalue 33 for each one-sided channel and 1089 for simultaneous transport.

The eigenvalues of $A_{LR}$ are all pairwise products $\lambda_i\lambda_j$, where the eight eigenvalues of $A$ are $33$ (twice) and $f_F(\zeta^m)$ for $m=1,\ldots,6$, with $\zeta=e^{2\pi i/7}$. This describes the transport spectrum; it is not the Hodge spectrum.

## 3. Positive Fibonacci energy

The transport $A$ is generally not symmetric. To obtain a canonical positive symmetric operator, define
\[
G=A^{\mathsf T}A.
\]
It is positive definite because $\det A=33\cdot46{,}301{,}673\ne0$. Its exact characteristic polynomial is
\[
\boxed{\chi_G(x)=(x-1089)^2
(x^3-411x^2+44750x-1403081)^2.}
\]
Now define the two-factor energy
\[
\boxed{\mathscr E_6=G\otimes I_8+I_8\otimes G.}
\]
For every nonzero $v\in\mathbb R^{64}$,
\[
v^{\mathsf T}\mathscr E_6v
=\|(A\otimes I_8)v\|^2+\|(I_8\otimes A)v\|^2>0,
\]
so $\mathscr E_6$ is symmetric positive definite. Its eigenvalues are all pairwise sums $\gamma_i+\gamma_j$, where $\gamma_i$ range over the eight positive eigenvalues of $G$. This is a Kronecker-sum spectrum and should be kept separate from the graph Laplacian spectrum.

## 4. Separation from the Kristall/Hamming operator

Let $H_3$ be the adjacency matrix of the three-dimensional binary cube in the same eight-state basis, and let
\[
K_6=H_3\otimes I_8+I_8\otimes H_3
\]
be the adjacency operator of the six-cube. The exact audit gives
\[
\operatorname{rank}(AH_3-H_3A)=6,
\]
and consequently
\[
\operatorname{rank}(A_LK_6-K_6A_L)
=\operatorname{rank}(A_RK_6-K_6A_R)=48.
\]
Also $\operatorname{rank}(GH_3-H_3G)=6$. Thus these Fibonacci–Singer channels do **not** commute with the Hamming/Kristall adjacency in this chosen Singer ordering. This is an important structural distinction, not a defect to conceal: the two operators encode different structures and cannot be simultaneously diagonalized by assuming a nonexistent common symmetry.

A future coupling can therefore be studied as a sum or a noncommutative pair of observables, with its commutator measured explicitly. Any claim of a common eigenbasis or a shared symmetry must be proved separately.

## 5. Exact reproduction script

```python
import sympy as sp

P = sp.zeros(7)
for k in range(7):
    P[(k + 1) % 7, k] = 1
I7, I8 = sp.eye(7), sp.eye(8)
F = I7 + P + 2*P**2 + 3*P**3 + 5*P**4 + 8*P**5 + 13*P**6
A = sp.zeros(8)
A[0, 0] = 33
A[1:8, 1:8] = F

# Singer orbit of (1,0,0) for S^3 = S + I over F_2
S = sp.Matrix([[0, 0, 1], [1, 0, 1], [0, 1, 0]])
v = sp.Matrix([1, 0, 0])
orbit = []
for k in range(7):
    orbit.append(tuple(int(z) % 2 for z in S**k * v))
states = [(0, 0, 0)] + orbit
H = sp.zeros(8)
for i, a in enumerate(states):
    for j, b in enumerate(states):
        if sum(x != y for x, y in zip(a, b)) == 1:
            H[i, j] = 1

AL = sp.kronecker_product(A, I8)
AR = sp.kronecker_product(I8, A)
K6 = sp.kronecker_product(H, I8) + sp.kronecker_product(I8, H)
G = A.T * A
EL = sp.kronecker_product(G, I8)
ER = sp.kronecker_product(I8, G)

assert P**7 == I7
assert F.det() == 46301673
assert A * sp.ones(8, 1) == 33 * sp.ones(8, 1)
assert AL * AR == AR * AL
assert AL * AR == sp.kronecker_product(A, A)
assert AL * sp.ones(64, 1) == 33 * sp.ones(64, 1)
assert AR * sp.ones(64, 1) == 33 * sp.ones(64, 1)
assert (AL * AR) * sp.ones(64, 1) == 1089 * sp.ones(64, 1)
assert (A * H - H * A).rank() == 6
assert (AL * K6 - K6 * AL).rank() == 48
assert (AR * K6 - K6 * AR).rank() == 48
assert (G * H - H * G).rank() == 6
assert G.det() == 2334647120710233681
assert sp.factor(G.charpoly().as_expr()) == (
    (sp.Symbol("x") - 1089)**2
    * (sp.Symbol("x")**3 - 411*sp.Symbol("x")**2
       + 44750*sp.Symbol("x") - 1403081)**2
)
```

## 6. Epistemic boundary

**Exact in this finite model:** the invariant $1+7+7+49$ block decomposition; commuting left/right Fibonacci–Singer transports; their product spectrum by pairwise products; the positive Kronecker-sum energy; and the stated noncommutation ranks with the Hamming adjacency.

**Not established here:** a canonical identification of the Fibonacci transport with the Kristall geometry, a common eigenbasis with the Hamming Laplacian, or an extension of these vertex operators to a chain endomorphism of the full Q6 cell complex. Those are separate problems.
