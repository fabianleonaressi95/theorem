# Q6 rational cubical refinement and the divisibility Mobius function

**Classification:** exact combinatorial construction and finite exact audit. This is a geometric realization of the divisibility poset by uniform rational cubical grids; it is not a derivation of the integers or primes from the unscaled Q6 complex.

## 1. Geometric scale family

Let Q=[0,1]^6. For each positive integer n, let K_n be the product cubical grid obtained by dividing each coordinate into n equal pieces. Its number of k-cells is
\[
#K_n^{(k)}={6\choose k}n^k(n+1)^{6-k}.
\]
At n=1, the dimensions for k=0,1,2 are (64,192,240), exactly the repository's Q6 square 2-skeleton.

## 2. Refinement order is divisibility

The one-dimensional vertex set is V_n={j/n: 0<=j<=n}. Exact rational containment gives
\[
V_n\subseteq V_m \Longleftrightarrow n\mid m.
\]
Thus K_n is a subcomplex of K_m precisely when n divides m. The order is tested from grid containment, not from prime factorization.

## 3. Chain-level refinement maps

For one coordinate, subdivision by a sends a vertex j to aj and an oriented edge to
\[
S_a([j,j+1])=\sum_{r=0}^{a-1}[aj+r,aj+r+1].
\]
The six-dimensional map is the tensor product of these one-dimensional maps. It has integer coefficients and satisfies
\[
\partial S_a=S_a\partial,\qquad S_b^{(an)}S_a^{(n)}=S_{ab}^{(n)}.
\]
The audit checks the chain-map identity cell-by-cell on the Q6 2-skeleton for factors 2 and 3, and checks compositions 1->2->6, 1->3->6 and 2->4->12.

## 4. Möbius inversion from the geometric poset

Compute the incidence inverse recursively:
\[
\mu_{ref}(n,n)=1,\qquad
\mu_{ref}(n,m)=-\sum_{n\preceq r\prec m}\mu_{ref}(n,r).
\]
This recursion uses only grid containment; it does not call a prime sieve or factor m/n. The resulting values agree with arithmetic mu(m/n) on every tested interval up to scale 32. For example, mu_ref(1,2)=-1, mu_ref(1,4)=0, mu_ref(1,6)=1.

## 5. Scope

**Established:** the rational uniform-refinement tower of the Q6 six-cube realizes the divisibility poset; its subdivision maps form a multiplicative direct system of chain maps; the incidence inverse recovers the classical Möbius function on scale ratios.

**Not established:** the unscaled 64-vertex Q6 complex alone selects the integer subdivisions; geometry predicts primes without scale labels; refinement maps intertwine the existing standard-inner-product Hodge Laplacians. A chain-map identity does not imply Hodge-heat intertwining; that needs compatible inner products/mass matrices and a separate proof.

Thus the Möbius coefficients need not be imported as a precomputed arithmetic sequence once the geometric refinement tower is specified. The choice of uniform integer subdivisions remains scale input. This is not a prime-prediction theorem.

## 6. Reproducibility

Run python -m pytest tests/test_q6_cubical_refinement_poset.py -q. The implementation uses exact integer chain coefficients and rational-grid containment. The poset Möbius recursion is independent of prime factorization; the arithmetic function is used only as a separate comparator after inversion.
