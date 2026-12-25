# Fibonacci polynomial transport on the heptagonal bipyramid chain complex

**Status:** exact algebraic construction. The formulas below define a chain endomorphism over the integers and give its exact spectral description. This note does not claim a Lean proof or CI run.

## 1. Singer shift and Fibonacci polynomial

Let $P$ be the cyclic shift on the equatorial index set $\mathbb Z/7\mathbb Z$:
\[
P e_k=e_{k+1},\qquad P^7=I_7.
\]
Use the first seven positive-index Fibonacci numbers
\[
(F_1,\ldots,F_7)=(1,1,2,3,5,8,13)
\]
to define
\[
f_F(x)=\sum_{j=0}^{6}F_{j+1}x^j
=1+x+2x^2+3x^3+5x^4+8x^5+13x^6,
\qquad \mathcal F=f_F(P).
\]
Then $\mathcal F$ is an integer circulant matrix and
\[
\mathcal F P=P\mathcal F.
\]
This is a Fibonacci-weighted operator commuting with the Singer $C_7$ action. It is not itself the Singer permutation and the coefficient list is not a permutation of the seven residues.

The augmentation eigenvalue is
\[
f_F(1)=\sum_{j=1}^{7}F_j=33.
\]

## 2. Chain extension

Use the ordered bases and boundary matrices in the boundary-matrix audit:
\[
\partial_1:C_1\to C_0,\qquad \partial_2:C_2\to C_1.
\]
Define
\[
\mathcal F_0=\operatorname{diag}(33,33,f_F(P))
\quad\text{on }C_0,
\]
\[
\mathcal F_1=\operatorname{diag}(f_F(P),f_F(P),f_F(P))
\quad\text{on }C_1,
\]
\[
\mathcal F_2=\operatorname{diag}(f_F(P),f_F(P))
\quad\text{on }C_2.
\]
The two scalar entries of $\mathcal F_0$ act on the north and south apex vertices; the $7\times7$ block acts on the equatorial vertices. The three blocks of $\mathcal F_1$ act on equatorial, north-spoke, and south-spoke edges. The two blocks of $\mathcal F_2$ act on upper and lower faces.

Since every block of the boundary matrices is built from $I_7$, $P-I_7$, or constant row/column vectors, and
\[
P f_F(P)=f_F(P)P,\qquad
\mathbf1^{\mathsf T}f_F(P)=f_F(1)\mathbf1^{\mathsf T}=33\mathbf1^{\mathsf T},
\]
the chain-map identities hold:
\[
\boxed{\partial_1\mathcal F_1=\mathcal F_0\partial_1,\qquad
\partial_2\mathcal F_2=\mathcal F_1\partial_2.}
\]
Thus $\mathcal F_\bullet$ induces a well-defined endomorphism on homology.

## 3. Fundamental cycle and homology action

For
\[
Z_2=\sum_{k=0}^6(U_k+D_k),
\]
the face coefficient vector is $(\mathbf1,\mathbf1)^{\mathsf T}$. Since $P\mathbf1=\mathbf1$,
\[
\boxed{\mathcal F_2 Z_2=f_F(1)Z_2=33Z_2.}
\]
The connected component generator in $H_0$ is also multiplied by 33. Since the bipyramid has $H_0\cong\mathbb Z$, $H_1=0$, $H_2\cong\mathbb Z$, the induced homology maps are multiplication by 33 on $H_0$ and $H_2$, and the unique map on $H_1=0$.

This is an integral chain endomorphism, not an integral chain automorphism: multiplication by 33 on $H_2\cong\mathbb Z$ is not surjective.

## 4. Fourier spectrum

Let $\zeta=e^{2\pi i/7}$. The seven eigenvalues of the circulant block are exactly
\[
\boxed{\mu_m=f_F(\zeta^m),\qquad m=0,1,\ldots,6.}
\]
In particular $\mu_0=33$, and $\mu_{7-m}=\overline{\mu_m}$. The determinant is
\[
\det f_F(P)=\prod_{m=0}^6 f_F(\zeta^m)
=\operatorname{Res}(x^7-1,f_F(x))
=46{,}301{,}673\ne0.
\]
Hence $f_F(P)$ is invertible over $\mathbb Q$ (but not unimodular over $\mathbb Z$). The full chain operators have Fourier eigenvalues with the block multiplicities specified by their definitions. This spectrum is the spectrum of the Fibonacci transport operators, not the spectrum of the weighted Hodge Laplacians.

## 5. Reproduction (SymPy)

```python
import sympy as sp

x = sp.symbols("x")
n = 7
I = sp.eye(n)
P = sp.zeros(n)
for k in range(n):
    P[(k + 1) % n, k] = 1

f = 1 + x + 2*x**2 + 3*x**3 + 5*x**4 + 8*x**5 + 13*x**6
F = sp.eye(n) + P + 2*P**2 + 3*P**3 + 5*P**4 + 8*P**5 + 13*P**6
assert P**7 == I
assert F*P == P*F
assert F*sp.ones(7, 1) == 33*sp.ones(7, 1)
assert F.det() == 46301673
assert sp.resultant(x**7 - 1, f, x) == 46301673

one = sp.ones(1, n)
C = P - I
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

F0 = sp.diag(33, 33, F)
F1 = sp.diag(F, F, F)
F2 = sp.diag(F, F)
assert d1*F1 == F0*d1
assert d2*F2 == F1*d2
assert d2*F2*sp.ones(14, 1) == sp.zeros(21, 1)
```

## 6. Interpretation and limits

The construction cleanly separates two structures:
- Singer geometry: the cyclic shift $P$ of order 7;
- Fibonacci transport: the polynomial operator $f_F(P)$.

They commute, and the latter extends to a chain map. This supplies a precise algebraic bridge between the seven-cycle and Fibonacci weights. It does **not** show that the cyclic successor $k+1$ is itself a Fibonacci number, nor that the Fibonacci sequence generates the Fano plane or the heptagon. Such stronger claims would require an additional, independently defined geometric or representation-theoretic map.
