# T285 — Golden-field noncentral Fourier matrices for H3–Q6

## Objective

T284 produced the exact rational 4D and 5D blocks. T285 constructs the two
Galois-conjugate 3D representations over \(\mathbb Q(\sqrt5)\) and evaluates
the four corresponding noncentral Fourier matrices (two representations,
two \(C_2\)-sign sectors).

## Construction

Let \(C_5\leq A_5\) be a Sylow-5 subgroup. The left action of \(A_5\) on
\(A_5/C_5\) has degree 12. Its permutation character contains each of the
two 3D irreducibles with multiplicity one. For each character \(\chi\), the
exact central character projector
\[
P_\chi=\frac{3}{60}\sum_{g\in A_5}\chi(g)\rho_{12}(g)
\]
is formed over \(\mathbb Q(\sqrt5)\). Its image has dimension three.
A basis is extracted by exact Gaussian elimination, and the restricted
matrices \(\rho_\chi(g)\) are recovered by solving
\[
\rho_{12}(g)B=B\rho_\chi(g).
\]
The implementation verifies this equality in all twelve coordinates.

The two characters have values \((3,-1,0,\phi,\bar\phi)\) and
\((3,-1,0,\bar\phi,\phi)\) on the five \(A_5\) classes, where
\(\phi=(1+\sqrt5)/2\). The projectors are checked to be idempotent,
rank three, and mutually orthogonal.

## Fourier matrices

Using the same coefficients \(c(g)=A[e,g]\) as T283/T284, T285 computes
\[
B_{\chi,\varepsilon}=
\sum_{(g,b)\in A_5\times C_2}
c(g,b)(-1)^{\varepsilon b}\rho_\chi(g)
\]
for \(\chi=3,3'\) and \(\varepsilon=+,-\). Every entry is represented
exactly as \(a+b\sqrt5\), with rational \(a,b\).

The trace of each resulting 3-by-3 matrix is checked against the
independently computed T283 character trace.

## Epistemic status

| Claim | Status |
|---|---|
| Twelve-coset permutation model | EXACT_CERTIFICATE |
| Idempotent rank-three Galois projectors | EXACT_CERTIFICATE |
| Exact 3D and 3′D representations | EXACT_CERTIFICATE |
| Four 3×3 golden-field Fourier matrices | EXACT_GOLDEN_FIELD_NONCENTRAL_FOURIER_MATRIX_CERTIFICATE |
| Trace agreement with T283 | EXACT_CERTIFICATE |
| Spectral decomposition/eigenspaces | OPEN |
| PSU–Anti-Twin filter interpretation | OPEN |

The construction is representation-theoretic. It does not by itself
establish a physical particle assignment or a PSU–Anti-Twin selection rule.

## Reproduction

    python -m audits.t285_h3_q6_golden_fourier_blocks
    python -m unittest tests.test_t285_h3_q6_golden_fourier_blocks -v
