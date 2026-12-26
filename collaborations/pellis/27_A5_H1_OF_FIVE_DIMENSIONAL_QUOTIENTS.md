# Cohomology of the two five-dimensional quotients

**Status: EXACT_CERTIFICATE** for the finite-presentation computation in the accompanying standalone script. This is an algebraic calculation over \(\mathbb F_2\), not a numerical approximation.

For each candidate \(E_i\), the script constructs the contragredient action on \(E_i^*\). It uses an explicit generating pair \(s,t\in SL(2,4)\cong A_5\) satisfying
\[
s^2=t^3=(st)^5=1,\qquad \langle s,t\rangle=A_5.
\]
A 1-cocycle is determined by \(z(s),z(t)\in E_i^*\). The three relators give a linear system with ten unknowns over \(\mathbb F_2\). Coboundaries are the vectors \(( (s-I)m,(t-I)m )\).

## Results

| Module | \(\dim Z^1\) | \(\dim B^1\) | \(\dim H^1\) |
|---|---:|---:|---:|
| \(E_1^*\) | 6 | 5 | 1 |
| \(E_2^*\) | 6 | 4 | 2 |

Consequently,
\[
\boxed{H^1(A_5,E_1^*)\cong\mathbb F_2},\qquad
\boxed{H^1(A_5,E_2^*)\cong\mathbb F_2^2}.
\]

The script also prints representatives for a basis of the quotient \(Z^1/B^1\), encoded as ten-bit integers: the low five bits encode \(z(s)\), the high five encode \(z(t)\). In the selected basis these are:
- \(E_1^*\): \(32\);
- \(E_2^*\): \(772,256\).

Thus the corresponding extension spaces contain respectively 2 and 4 cohomology classes, including the zero class. This counts extension classes with the fixed quotient and kernel identifications; it is not yet a classification up to arbitrary isomorphism of the middle six-dimensional modules.

## Reproduction

Run:
```sh
python3 scripts/audits/q6_a5_h1_5d.py
```
The script asserts the presentation relators, the generated group order, the cocycle equations, and that every coboundary lies in the cocycle kernel.

## Next open question

Enumerate the six-dimensional extensions represented by these classes and compute their antipodal odd-sector fixed-point characters. The effect of quotient automorphisms on the extension-class orbits must also be accounted for before claiming a classification up to isomorphism.
