# Exact generic Lefschetz witness for the toroidal C4 surface

**Status: VERIFIED — exact rational witness; GitHub Actions PASS.** This is the closed 2-dimensional toroidal triangulation, with manifold parameter \(d=3\). It is not the 3-dimensional Q6 ambient-manifold instance.

## 1. Lefschetz map and pairing

For a closed triangulated surface \(M\), the \(k=1\) map in Theorem 9.2 is
\[
B^1(M) \xrightarrow{\cdot\ell} B^2(M).
\]
The exact degree-three multiplication pairing
\[
A^1(M)\times A^2(M)\longrightarrow A^3(M)\cong\mathbb Q
\]
has dimensions \(\dim A^1=9\), \(\dim A^2=15\), and rank 9. Its radical in the second factor is the degree-two interior socle, so it induces a perfect pairing \(A^1(M)\times B^2(M)\to\mathbb Q\).

The audit computes the degree-one interior socle as the kernel of multiplication by all degree-one basis generators into \(A^2\), and certifies that this kernel is zero. Thus \(B^1=A^1\) for this example.

Consequently, multiplication by \(\ell\) is an isomorphism \(B^1\to B^2\) exactly when
\[
Q_\ell(a,b)=\deg(a b\ell),\qquad a,b\in A^1(M),
\]
is nonsingular.

## 2. Exact rational witness

The script scripts/audits/adiprasito_torus_c4_generic_lefschetz.py constructs the cubic form over \(\mathbb Q\), searches a deterministic finite list of rational degree-one classes, and verifies the selected witness by exact rank and determinant calculations.

The certified witness is
\[
\ell=(1,1,1,1,1,1,1,1,1)
\]
in the free degree-one basis indexed by vertices
\[
(2,3,5,6,7,8,9,10,11).
\]
The exact determinant is
\[
\boxed{\det Q_\ell=-\frac{92}{8775}\ne0.}
\]
The matrix has rank 9. Therefore the determinant polynomial in the coordinates of \(\ell\) is not identically zero, and its nonvanishing locus is a nonempty Zariski-open dense subset of \(A^1(M)\). This certifies genericity in \(\ell\) for the chosen Artinian reduction.

## 3. CI evidence

The workflow run [48159815856](https://github.com/fabianleonaressi95/theorem/actions/runs/48159815856) completed successfully. In particular, job exact-degree-three-pairing passed:
- exact degree-three pairing and radical calculation;
- exact Artinian–geometric stress bridge;
- Verify generic Lefschetz element over Q;
- upload of the generic Lefschetz certificate.

Artifact: [adiprasito-c4-generic-lefschetz-exact-certificate](https://github.com/fabianleonaressi95/theorem/actions/runs/48159815856/artifacts/16214393357).

## 4. Scope boundary

This certifies the generic \(k=1\) Lefschetz map for this **2-manifold** and this Artinian reduction. It does not certify Theorem 9.2 for the 3-manifold required by the Q6 programme. The Q6 branch still needs an explicit triangulated 3-manifold containing the embedded graph as a subcomplex, an explicit geometric hereditary railway satisfying all structural conditions, and the corresponding dimension-four Artinian/socle and biased Poincaré audits.

Reference: Karim Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, Theorem 9.2 and §§9.3–9.4.
