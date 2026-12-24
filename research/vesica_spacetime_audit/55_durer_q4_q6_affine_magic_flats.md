# Dürer Q4 → Q6: exact affine-flat audit

**Status:** `EXACT_CERTIFICATE` for the finite combinatorial statements below.  
**Scope:** reconstruction of the (Q_4) affine-bit structure and one explicit, invertible six-bit extension. This does not claim that Dürer historically intended (Q_6).

## 1. Literature anchor

Anthony Sudbery, “Dürer's magic tesseract,” *The Mathematical Gazette* 97 (538) (March 2013), 8–12, DOI: [10.1017/S0025557200005374](https://doi.org/10.1017/S0025557200005374).

Sudbery subtracts 1 from Dürer's entries, writes each value as four bits, and indexes cells by ((i,j,k,\ell)\in\mathbb F_2^4), with row (r=2i+j) and column (s=2k+\ell). Direct reconstruction from the displayed square gives

\[
(a,b,c,d)=
(j+k+\ell+1,\ i+k+\ell+1,\ i+j+k+1,\ i+j+\ell+1)
\pmod 2,
\]

and the entry is (8a+4b+2c+d+1). (The accessible preprint's extracted last two coordinate formulas appear in the reverse order; the formula above is the one that reproduces the printed 4×4 array exactly.) Sudbery identifies 52 affine two-dimensional planes (four-point affine 2-flats) whose entries sum to 34; these are among 86 four-element subsets of ({1,\ldots,16}) with sum 34. The other 34 subsets are not affine 2-flats in this model.

## 2. Why the affine-flat sum is constant

Let (f_t:\mathbb F_2^n\to\mathbb F_2) be an output bit with nonzero linear part. On an affine 2-flat (x_0+V), if the restriction of its linear part to (V) is nonzero, that bit takes value 0 twice and 1 twice. Its contribution to the ordinary integer sum of labels is therefore (2\cdot 2^t).

If **every** output bit varies on (V), then for labels
\[
L(x)=1+\sum_{t=0}^{n-1}2^t f_t(x),
\]
we obtain
\[
\sum_{x\in x_0+V}L(x)
=4+2\sum_{t=0}^{n-1}2^t
=4+2(2^n-1).
\]

Thus the constant is 34 for (n=4), and 130 for (n=6). This is an ordinary integer sum, not a sum in (mathbb F_2).

## 3. Explicit invertible extension to six bits

For even (n), define
\[
f_t(x)=\bigoplus_{j\ne t}x_j\oplus1.
\]
The linear transformation is (I+J) over (mathbb F_2), where (J) is the all-ones matrix. Since (J^2=nJ=0) for even (n), ((I+J)^2=I); hence it is invertible. Dürer's (Q_4) labelling is this transform up to a permutation of the final two output bits. For (n=6), the displayed formula supplies a canonical six-bit extension.

Use the six output bits as two three-bit words, (z_L,z_R\in\{0,\ldots,7\}). Then
\[
Q_6=\mathbb F_2^3\times\mathbb F_2^3,
\qquad q=8z_L+z_R.
\]
The distinguished-reference decomposition remains
\[
64=1+7_L+7_R+49_{LR}.
\]

The global bitwise complement is (x\mapsto x\oplus(111111)_2), pairing each one-based label (m) with (65-m). There are 32 antipodal pairs and no fixed point.

## 4. Exact enumeration

The audit enumerates all two-dimensional linear subspaces (V\leq\mathbb F_2^n), then all their affine cosets. A direction is “good” exactly when each of the (n) output-bit linear forms is nonzero on (V).

| Quantity | (Q_4) | (Q_6) |
|---|---:|---:|
| Vertices / labels | 16 | 64 |
| Good 2D directions | 13 | 121 |
| Affine cosets per direction | 4 | 16 |
| Affine 2-flats with constant sum | 52 | 1,936 |
| Sum on each such flat | 34 | 130 |

The program also checks that exactly 86 four-element subsets of ({1,\ldots,16}) sum to 34, matching Sudbery's count.

## 5. Relation to Q6 and limitations

- **EXACT_CERTIFICATE:** the six-bit map is bijective; the 121 directions and 1,936 affine 2-flats have the stated property; every such flat sums to 130; antipodal labels sum to 65.
- **Structural interpretation:** the extension uses the same affine-bit mechanism as Sudbery's (Q_4) construction and is compatible with the (3+3) split (Q_6=T\times T).
- **Not proved:** that Dürer intended a six-dimensional construction; that every four-element subset summing to 130 is an affine 2-flat (not claimed); that the magic-flat family alone determines a unique spherical projection (Q_6\to S^2); or that the magic sum is a Hamming-weight distribution.
- The (1+7+7+49) split is the product decomposition relative to a chosen reference pair. It is not asserted to be preserved cell-by-cell by the global antipodal involution.

## 6. Reproduction

```bash
python scripts/audit_durer_q4_q6_magic_flats.py
python -m unittest discover -s tests -p 'test_durer_q4_q6_magic_flats.py' -v
```

The audit is dependency-free and uses exact integer and GF(2) operations.
