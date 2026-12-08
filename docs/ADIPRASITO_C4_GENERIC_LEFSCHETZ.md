# Exact generic Lefschetz witness for the toroidal C4 surface

**Status:** exact rational audit script committed; Actions execution is pending. Applies to the closed 2-dimensional toroidal triangulation, with manifold parameter d=3. It is not the 3-dimensional Q6 ambient-manifold theorem instance.

## 1. Why this is the next test

For a closed triangulated surface M, the parameter in Adiprasito's Theorem 9.2 is d=3. The k=1 Lefschetz map is
\[
B^1(M) \xrightarrow{\cdot\ell} B^2(M).
\]
The exact degree-three multiplication pairing
\[
A^1(M)\times A^2(M)\longrightarrow A^3(M)\cong\mathbb Q
\]
has already been certified to have rank 9, with \(\dim A^1=9\) and \(\dim A^2=15\). Its radical in the second factor is the degree-two interior socle, so it induces a perfect pairing \(A^1(M)\times B^2(M)\to\mathbb Q\).

The new script additionally computes the degree-one socle directly as the kernel of multiplication by all degree-one basis generators into \(A^2\), and requires that kernel to vanish. This verifies \(B^1=A^1\) for this example.

Consequently multiplication by \(\ell\) is an isomorphism \(B^1\to B^2\) exactly when the symmetric form
\[
Q_\ell(a,b)=\deg(a b\ell),\qquad a,b\in A^1(M),
\]
is nonsingular.

## 2. Exact witness

The audit script scripts/audits/adiprasito_torus_c4_generic_lefschetz.py constructs the cubic form over \(\mathbb Q\), searches a deterministic finite list of rational degree-one classes, and checks an explicit witness by an exact determinant and rank calculation. It independently checks the rank-9 pairing needed to identify \(B^2\) with the dual of \(A^1\).

A single nonzero determinant proves that the determinant polynomial in the coordinates of \(\ell\) is not identically zero. Its nonvanishing locus is therefore a nonempty Zariski-open dense subset of \(A^1(M)\), which is the genericity conclusion for this k=1 Lefschetz map.

The CI artifact is configured to record the coefficient vector of \(\ell\), the exact matrix \(Q_\ell\), its determinant, and its rank. Do not mark this audit verified until the workflow has completed successfully.

## 3. Scope boundary

Once CI passes, this certifies the generic k=1 Lefschetz map for this **2-manifold** example. It does not certify Theorem 9.2 for the 3-manifold required by the Q6 programme. The Q6 branch still needs an explicit triangulated 3-manifold containing the embedded graph as a subcomplex, the full hereditary railway conditions (including the required homology injections), and the corresponding generic Lefschetz/nondegeneracy tests in that 3-manifold.

Reference: Karim Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, Theorem 9.2 and §§9.3–9.4.
