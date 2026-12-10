# Explicit degree-five spline basis and the reduced Riesz system

**Status: exact combinatorial basis and exact AHK degree vector certified; Gram entries have an exact Gaussian-cone integral reduction and numerical estimates; rigorous intervals and Riesz coefficients remain open.** This note replaces the vague instruction "choose a rational spline basis" by a canonical finite basis and a 126-dimensional invariant linear system.
**Status: exact combinatorial basis and exact AHK degree vector certified; Bergman Gram entries and Riesz coefficients remain uncomputed.** This note replaces the vague instruction "choose a rational spline basis" by a canonical finite basis and a 126-dimensional invariant linear system. It does not claim that the Bergman integrals or the coefficients have already been computed.

## 1. Stanley–Reisner model

Let \(\Sigma_{A_5}\) be the braid fan in
\[
V=\{x\in\mathbb R^6:\sum_i x_i=0\}.
\]
Its rays are indexed by nonempty proper subsets \(F\subsetneq[6]\), represented by the primitive ray vector
\[
u_F=\mathbf 1_F-\frac{|F|}{6}\mathbf 1.
\]
There are 62 rays. Two rays span a cone precisely when their subsets are comparable; more generally, cones are chains of proper nonempty subsets.

**Matroid quotient convention.** The original edge matroid \(U_{1,32}^{\oplus6}\) has 192 elements and a six-dimensional parallel-class lineality space in its ambient tropical vector space. The fan \(\Sigma_{A_5}\) used here is the Bergman fan after quotienting that lineality (equivalently, the Bergman fan of the simplification \(U_{6,6}\)), in the rank-five space \(V\). Thus statements identifying the Bergman fan with the braid fan are made in this quotient, not as a literal equality in \(\mathbb R^{192}/\mathbb R\mathbf1\).


The fan is smooth. Its ring of integral piecewise-polynomial functions is therefore the Stanley–Reisner ring
\[
\operatorname{PP}(\Sigma_{A_5};\mathbb Z)
\cong
\mathbb Z[y_F:\varnothing\ne F\subsetneq[6]]
\big/
\langle y_Fy_G: F,G\text{ incomparable}\rangle.
\]
Here \(y_F\) is the piecewise-linear function associated with the ray \(F\). In particular, a monomial is nonzero exactly when the distinct subsets appearing in its support form a chain.

## 2. Exact monomial basis in degree five

For \(1\le k\le5\), take a strict chain
\[
F_1\subsetneq F_2\subsetneq\cdots\subsetneq F_k
\]
and positive integers \(a_1,\ldots,a_k\) with \(a_1+\cdots+a_k=5\). Then
\[
m(F_\bullet,a)=\prod_{j=1}^k y_{F_j}^{a_j}
\]
is a degree-five monomial. These monomials form a \(\mathbb Z\)-basis of \(P_5=\operatorname{PP}^5(\Sigma_{A_5};\mathbb Z)\).

Every strict chain determines an ordered partition of \([6]\):
\[
B_1=F_1,\quad B_j=F_j\setminus F_{j-1}\ (2\le j\le k),\quad
B_{k+1}=[6]\setminus F_k.
\]
All blocks are nonempty. Thus an \(S_6\)-orbit of monomials is determined uniquely by:
- an ordered composition \(a=(a_1,\ldots,a_k)\) of 5;
- an ordered composition \(b=(b_1,\ldots,b_{k+1})\) of 6, giving the block sizes.

The size of this orbit is \(6!/\prod_j b_j!\). The exact enumeration is:

| Number of distinct chain rays \(k\) | Orbit labels | Monomials represented |
|---:|---:|---:|
| 1 | 5 | 62 |
| 2 | 40 | 2,160 |
| 3 | 60 | 9,360 |
| 4 | 20 | 7,200 |
| 5 | 1 | 720 |
| **Total** | **126** | **19,502** |

Hence
\[
\dim P_5=19,502,\qquad \dim(P_5^{S_6})=126.
\]
The invariant basis consists of the orbit sums
\[
B_{a,b}=\sum_{(B_1,\ldots,B_{k+1})\, :\, |B_j|=b_j}
\prod_{r=1}^k y_{B_1\cup\cdots\cup B_r}^{a_r}.
\]
The sum is over ordered set partitions with the prescribed block sizes. These orbit sums are linearly independent because their monomial supports are disjoint, and they span the invariant subspace because the monomial basis is permuted by \(S_6\).

## 3. Reduction of the canonical Riesz problem

Assume the AHK degree \(T:P_5\to\mathbb R\) is invariant under the Weyl group \(W(A_5)=S_6\), and the fixed Bergman tangent inner product is \(S_6\)-invariant. Then the unique Riesz representative \(h_B\in P_5\) is invariant. Consequently it has the form
\[
h_B=\sum_{q=1}^{126}c_q B_q,
\]
where \(B_q\) runs through the orbit-sum basis above.

Define the reduced Gram matrix and degree vector by
\[
G_{pq}=\int_{S_B(V)}B_p(x)B_q(x)\,d\omega_B(x),
\qquad
t_p=T(B_p).
\]
Then \(G\) is a positive-definite \(126\times126\) real matrix and
\[
Gc=t,\qquad c=G^{-1}t.
\]
Positive definiteness follows because the \(B_q\) are linearly independent continuous functions on the sphere and a nonzero homogeneous spline cannot vanish on the whole sphere. This is the explicit finite-dimensional construction of the canonical density; it reduces the invariant problem from 19,502 coordinates to 126.

## 4. Exact evaluation protocol

The entries are finite sums over the 720 Weyl chambers. On the chamber corresponding to a permutation \(\pi\), each \(y_F\) is the linear form \(\langle u_F,x\rangle\) on that cone. Thus
\[
G_{pq}=\sum_{\pi\in S_6}
\int_{S_B(V)\cap C_\pi}
B_p(x)B_q(x)\,d\omega_B(x).
\]
This formula fixes the integration domains and integrands without arbitrary triangulation choices.

The degree coordinates \(t_p\) are now computed exactly by reducing each orbit sum in the permutohedral Chow presentation. The complete 126-coordinate vector is committed in data/q6_ahk_degree5_chow_vector.csv; its exact recursion and regression test are recorded in Q6_AHK_DEGREE5_EXACT_CHOW_VECTOR.md and scripts/q6_ahk_degree5_chow_vector.py. The two computations must be kept separate: \(t\) is an algebraic intersection vector, while \(G\) depends on the chosen tangent metric and spherical measure.

**Important:** the combinatorial basis, exact cone-integral representation of \\(G\\), and positive-definiteness are proved. Scrambled-Sobol estimates are recorded as NUMERIC only. The coefficient solve is not reported because quadrature uncertainty is amplified by the conditioning of the 126-dimensional system. Do not label \\(G\\) rational or claim exact Riesz coefficients without certified moment enclosures.

## 5. Reproducibility

Run:
~~~bash
python scripts/q6_ahk_degree5_spline_basis.py
~~~

The script checks the 126 orbit labels and the total monomial count 19,502 using integer arithmetic only. It deliberately does not fabricate Gram entries or degree coordinates.
