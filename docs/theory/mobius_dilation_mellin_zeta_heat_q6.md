# Möbius dilation operators, Mellin transforms, and a zeta–heat operator on finite Hodge complexes

**Status:** proved operator identities plus a proposed, fully defined finite-complex construction. This note does not claim that the construction is already a theorem about prime distribution or that it identifies the classical Möbius dilation operator with a Q6 incidence operator.

## 1. The scale-dilation operators

For a function f on (0,infinity), define formally
\[
(\mathcal S f)(x)=\sum_{m\ge1}\frac1m f(x^{1/m}),\qquad
(\mathcal T f)(x)=\sum_{m\ge1}\frac{\mu(m)}m f(x^{1/m}).
\]
To make the algebra pointwise finite, first work on the class
\[
\mathcal F_2=\{f:(0,\infty)\to\mathbb C:\ f(y)=0\text{ for }0<y<2\}.
\]
For every fixed x, only indices m with x^{1/m}>=2 contribute. Thus both sums are finite. The prime-power function satisfies J=S pi, and Mobius inversion says pi=T J.

### Theorem 1 (exact inverse operators on \mathcal F_2)

On \mathcal F_2,
\[
\boxed{\mathcal T\mathcal S=\mathcal S\mathcal T=I.}
\]

**Proof.** For either composition, collect terms with product r=mn:
\[
(\mathcal T\mathcal S f)(x)
=\sum_{r\ge1}\frac{f(x^{1/r})}{r}
\sum_{m\mid r}\mu(m).
\]
The divisor identity \(\sum_{m\mid r}\mu(m)=1\) if r=1 and 0 otherwise leaves only f(x). The sums are finite at each x because f is supported in [2,infinity). The same calculation applies in the reverse order. \(\square\)

This is the operator-theoretic form of the exact prime-power/Mobius inversion pair. It is not merely asymptotic.

## 2. Mellin transform: dilation becomes a scale-shift operator

Use the Mellin transform
\[
\mathcal M f(s)=\int_1^\infty f(x)x^{-s-1}\,dx
\]
whenever it converges. For a single dilation, substitution x=y^m gives
\[
\mathcal M[f(x^{1/m})](s)=m\,\mathcal M f(ms).
\]
Consequently, whenever interchange of sum and integral is justified,
\[
\boxed{\mathcal M[\mathcal S f](s)=\sum_{m\ge1}\mathcal M f(ms),}
\qquad
\boxed{\mathcal M[\mathcal T f](s)=\sum_{m\ge1}\mu(m)\mathcal M f(ms).}
\]
The Mellin-side operators are therefore Dirichlet dilation/shift operators. They are **not** multiplication by \(1/\zeta(s)\) on an arbitrary Mellin transform. The argument s is rescaled to ms.

A useful sufficient condition for the displayed interchange is
\[
\sum_{m\ge1}|a_m|\int_1^\infty
|f(x^{1/m})|x^{-\sigma-1}\,dx<\infty
\]
on the vertical line Re(s)=sigma, with a_m=1/m or mu(m)/m as appropriate before the substitution. One must state a function space and such a condition before treating these formulas as bounded operators.

## 3. Exponential characters are eigenfunctions

For f_z(x)=x^z, the sums converge absolutely when Re(z)>0:
\[
\mathcal S f_z(x)=x^z\sum_{m\ge1}m^{-z-1}
=\zeta(z+1)x^z,
\]
and
\[
\mathcal T f_z(x)=x^z\sum_{m\ge1}\frac{\mu(m)}{m^{z+1}}
=\frac{x^z}{\zeta(z+1)}.
\]
Thus
\[
\boxed{\lambda_{\mathcal T}(z)=1/\zeta(1+z),\quad
\lambda_{\mathcal S}(z)=\zeta(1+z),\quad \Re z>0.}
\]

These are genuine eigenfunction identities on a class where the defining series converge. They do **not** by themselves determine the spectrum of an operator on a Banach or Hilbert space: that requires specifying the space, norm, domain, and closure. In particular, nontrivial zeros of zeta lie outside the half-plane Re(1+z)>1 used for this absolutely convergent Dirichlet-series argument; no claim about them being eigenvalues of this operator is made here.

## 4. The Gram series samples the Möbius eigenvalue

Put t=log x. The Gram series for the Riemann R-function is
\[
R(e^t)=1+\sum_{k\ge1}\frac{t^k}{k\,k!\,\zeta(k+1)}.
\]
Since the eigenvalue of T on x^k is 1/zeta(k+1), this can be written
\[
\boxed{R(e^t)=1+\sum_{k\ge1}
\frac{t^k}{k\,k!}\lambda_{\mathcal T}(k).}
\]
This is a precise relation: the Gram coefficients sample the Möbius dilation eigenvalue at positive integer exponents. It does not imply that R itself is an eigenfunction or that the Gram series is the operator exponential of T.

## 5. A zeta–heat operator on a finite Hodge complex

There is a rigorous route to a discrete spectral construction. Let (C^k,d_k) be any finite-dimensional Hilbert cochain complex, and let
\[
\Delta_k=d_{k-1}d_{k-1}^*+d_k^*d_k
\]
be its nonnegative Hodge Laplacian. Define
\[
g(0)=0,\qquad g(\lambda)=\frac1{\zeta(1+\lambda)}
\quad(\lambda>0),
\]
and set
\[
\boxed{G_k=g(\Delta_k)}
\]
by finite-dimensional spectral functional calculus.

For every positive eigenvalue lambda, the absolutely convergent Dirichlet series gives
\[
g(\lambda)=\sum_{n\ge1}\frac{\mu(n)}{n^{1+\lambda}}
=\sum_{n\ge1}\frac{\mu(n)}n
e^{-(\log n)\lambda}.
\]
Therefore, on the orthogonal complement of harmonic cochains,
\[
\boxed{
G_k=\sum_{n\ge1}\frac{\mu(n)}n
e^{-(\log n)\Delta_k}.
}
\]
Each exponential is the discrete Hodge heat operator at time log(n). Since the complex is finite-dimensional, the positive spectrum has a positive minimum; the series converges absolutely and in operator norm on that subspace. On harmonic cochains the series is **not** termwise convergent; G_k is defined there as zero by g(0)=0. This convention is essential and avoids assigning a value to the divergent series sum mu(n)/n.

### Theorem 2 (zeta–heat operator is a chain map)

For every k,
\[
\boxed{d_kG_k=G_{k+1}d_k.}
\]

**Proof.** The Hodge Laplacians intertwine with the differential:
\[
d_k\Delta_k=\Delta_{k+1}d_k.
\]
Hence the same intertwining holds for every polynomial in the Laplacian, then for its finite-dimensional spectral functional calculus. Equivalently, it holds termwise for the heat operators
\[
d_ke^{-t\Delta_k}=e^{-t\Delta_{k+1}}d_k
\]
and therefore for the absolutely convergent Möbius–heat series on positive spectral subspaces. Harmonic cochains are annihilated by d and by G, so the identity extends to the full complex. \(\square\)

### Corollary 2.1 (kernel and harmonic sector)

Because zeta(1+lambda)>0 for lambda>0, g(lambda)>0 on the positive spectrum. Thus
\[
\ker G_k=\ker\Delta_k=\mathcal H^k.
\]
The operator preserves the Hodge decomposition and annihilates exactly the harmonic sector.

### Corollary 2.2 (spectral data)

If lambda_1,...,lambda_N are the eigenvalues of Delta_k, counted with multiplicity, then the eigenvalues of G_k are g(lambda_j). In particular, this construction requires no numerical diagonalization beyond the spectral information already available for Delta_k.

## 6. Application to Q6: what is proved and what remains a research test

For the finite Q6 cellular/cochain complex, choose one of its already defined nonnegative Hodge Laplacians Delta_k and form
\[
G_{Q6,k}=
\left[\lambda\mapsto
\begin{cases}
0,&\lambda=0,\\
1/\zeta(1+\lambda),&\lambda>0
\end{cases}\right](\Delta_k).
\]
Theorem 2 applies to any finite cochain complex, so it applies to Q6 without changing its incidence matrices or its boundary identities. The result is a well-defined zeta-weighted heat operator on Q6 cochains, and the family across degrees is a chain map.

This is a **newly defined spectral deformation/filter**, not the original prime-counting Möbius operator acting on Q6 vertices. The exact connection is through the common scalar multiplier 1/zeta(1+lambda) and its Möbius/heat expansion. A stronger identification would require a separately constructed map between Q6 scale data and the real dilation action x -> x^(1/m); no such canonical map is asserted here.

### Concrete Q6 tests

1. Insert the exact certified eigenvalues and multiplicities of each selected Q6 Hodge Laplacian and tabulate g(lambda).
2. Construct G_k by spectral calculus and verify numerically that d_k G_k - G_{k+1} d_k is zero to precision.
3. Compare the heat-series partial sums with g(Delta_k) on the positive spectral subspace; report the operator-norm tail bound using the smallest positive eigenvalue.
4. Check that the harmonic projector is exactly the kernel projector of G_k.
5. Compare this operator with existing Q6 Hodge/Whitney operators only after matching inner products and Laplacian conventions.

No claim is made that the resulting Q6 operator reproduces a prime-counting function, the fine-structure constant, or any geometric constant. Those would be separate conjectures requiring independent evidence.

## 7. Research conclusions

**Proved here:** (i) S and T are exact inverse operators on the pointwise-finite support class; (ii) their Mellin transforms are scale-shift operators under explicit convergence hypotheses; (iii) powers x^z are eigenfunctions in the absolute-convergence half-plane, with eigenvalues zeta(1+z) and its reciprocal; (iv) the Gram coefficients sample the reciprocal eigenvalue; (v) the zeta–heat operator on any finite Hodge complex is a well-defined chain map with kernel equal to the harmonic sector.

**Not proved:** a Banach/Hilbert-space spectrum for the unbounded dilation operators; an extension of the absolutely convergent Dirichlet-series eigenvalue identity across zeta's critical strip; a canonical equivalence between the real dilation action and Q6 incidence operators; any physical interpretation of the new Q6 filter.

The next mathematical deliverable should be the exact Q6 table and the chain-map/heat-series residual test, using the repository's certified incidence matrices and inner products.
