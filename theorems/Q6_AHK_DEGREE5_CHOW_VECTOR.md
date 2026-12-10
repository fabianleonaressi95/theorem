# Exact degree-five AHK Chow vector for the type-A5 braid fan

**Status: EXACT_CERTIFICATE.** This document records the exact top-degree vector on the 126 Weyl-invariant degree-five spline orbit sums. It does not claim the Bergman-spherical Gram matrix or the Riesz coefficients have been computed.

## Setup and basis

Use the ordered basis (B_{a,b}) from `Q6_AHK_D5_RIESZ_EXPLICIT_BASIS.md), ordered lexicographically by:
1. the number (k) of distinct rays, increasing from 1 to 5;
2. the positive composition (a=(a_1,\ldots,a_k)) of 5;
3. the positive composition (b=(b_1,\ldots,b_{k+1})) of 6.

Here (a) gives the exponents on the chain rays and (b) gives the ordered block sizes of the associated ordered partition of ([6]). The orbit size is (6!/\prod b_j!). The basis element is the sum of all monomials in that orbit.

The AHK degree vector is (t_{a,b}=\deg(B_{a,b})). Since the degree is (S_6)-invariant, it equals the orbit size times the degree of one representative monomial.

## Exact computation

For the smooth permutohedral toric variety, use equivariant localization. On the maximal cone indexed by a permutation \(\pi\), the dual-cone weights are
\[
d_j=x_{\pi_j}-x_{\pi_{j+1}},\qquad j=1,\ldots,5.
\]
For a chain with cumulative block sizes \(s_r=b_1+\cdots+b_r\), its fixed-point contribution is
\[
\frac{\prod_{r=1}^k d_{s_r}^{a_r}}{\prod_{j=1}^5d_j}.
\]
Only permutations refining the prescribed ordered partition contribute. Summing these rational terms over the \(\prod b_j!\) internal block permutations gives the representative degree. The computation uses exact rational arithmetic.

The result is checked at two distinct generic rational points, \((1,2,4,8,16,32)\) and \((1,3,7,15,31,63)\); both give the same vector. The maximal-chain monomial has degree 1, fixing the standard toric/AHK normalization.

## Full 126-entry vector

| Index | Exponents (a) | Block sizes (b) | Orbit size | (t_{a,b}) |
|---:|---|---|---:|---:|
| 1 | (5) | (1,5) | 12 | 6 |
| 2 | (5) | (2,4) | 21 | 60 |
| 3 | (5) | (3,3) | 26 | 120 |
| 4 | (5) | (4,2) | 21 | 60 |
| 5 | (5) | (5,1) | 12 | 6 |
| 6 | (1,4) | (1,1,4) | 36 | -30 |
| 7 | (1,4) | (1,2,3) | 66 | -180 |
| 8 | (1,4) | (1,3,2) | 66 | -180 |
| 9 | (1,4) | (1,4,1) | 36 | -30 |
| 10 | (1,4) | (2,1,3) | 66 | 0 |
| 11 | (1,4) | (2,2,2) | 96 | 0 |
| 12 | (1,4) | (2,3,1) | 66 | 0 |
| 13 | (1,4) | (3,1,2) | 66 | 0 |
| 14 | (1,4) | (3,2,1) | 66 | 0 |
| 15 | (1,4) | (4,1,1) | 36 | 0 |
| 16 | (2,3) | (1,1,4) | 36 | 0 |
| 17 | (2,3) | (1,2,3) | 66 | -60 |
| 18 | (2,3) | (1,3,2) | 66 | -240 |
| 19 | (2,3) | (1,4,1) | 36 | -90 |
| 20 | (2,3) | (2,1,3) | 66 | -60 |
| 21 | (2,3) | (2,2,2) | 96 | -180 |
| 22 | (2,3) | (2,3,1) | 66 | -60 |
| 23 | (2,3) | (3,1,2) | 66 | 0 |
| 24 | (2,3) | (3,2,1) | 66 | 0 |
| 25 | (2,3) | (4,1,1) | 36 | 0 |
| 26 | (3,2) | (1,1,4) | 36 | 0 |
| 27 | (3,2) | (1,2,3) | 66 | 0 |
| 28 | (3,2) | (1,3,2) | 66 | -60 |
| 29 | (3,2) | (1,4,1) | 36 | -90 |
| 30 | (3,2) | (2,1,3) | 66 | 0 |
| 31 | (3,2) | (2,2,2) | 96 | -180 |
| 32 | (3,2) | (2,3,1) | 66 | -240 |
| 33 | (3,2) | (3,1,2) | 66 | -60 |
| 34 | (3,2) | (3,2,1) | 66 | -60 |
| 35 | (3,2) | (4,1,1) | 36 | 0 |
| 36 | (4,1) | (1,1,4) | 36 | 0 |
| 37 | (4,1) | (1,2,3) | 66 | 0 |
| 38 | (4,1) | (1,3,2) | 66 | 0 |
| 39 | (4,1) | (1,4,1) | 36 | -30 |
| 40 | (4,1) | (2,1,3) | 66 | 0 |
| 41 | (4,1) | (2,2,2) | 96 | 0 |
| 42 | (4,1) | (2,3,1) | 66 | -180 |
| 43 | (4,1) | (3,1,2) | 66 | 0 |
| 44 | (4,1) | (3,2,1) | 66 | -180 |
| 45 | (4,1) | (4,1,1) | 36 | -30 |
| 46 | (1,1,3) | (1,1,1,3) | 126 | 120 |
| 47 | (1,1,3) | (1,1,2,2) | 186 | 360 |
| 48 | (1,1,3) | (1,1,3,1) | 126 | 120 |
| 49 | (1,1,3) | (1,2,1,2) | 186 | 0 |
| 50 | (1,1,3) | (1,2,2,1) | 186 | 0 |
| 51 | (1,1,3) | (1,3,1,1) | 126 | 0 |
| 52 | (1,1,3) | (2,1,1,2) | 186 | 0 |
| 53 | (1,1,3) | (2,1,2,1) | 186 | 0 |
| 54 | (1,1,3) | (2,2,1,1) | 186 | 0 |
| 55 | (1,1,3) | (3,1,1,1) | 126 | 0 |
| 56 | (1,2,2) | (1,1,1,3) | 126 | 0 |
| 57 | (1,2,2) | (1,1,2,2) | 186 | 180 |
| 58 | (1,2,2) | (1,1,3,1) | 126 | 240 |
| 59 | (1,2,2) | (1,2,1,2) | 186 | 180 |
| 60 | (1,2,2) | (1,2,2,1) | 186 | 180 |
| 61 | (1,2,2) | (1,3,1,1) | 126 | 0 |
| 62 | (1,2,2) | (2,1,1,2) | 186 | 0 |
| 63 | (1,2,2) | (2,1,2,1) | 186 | 0 |
| 64 | (1,2,2) | (2,2,1,1) | 186 | 0 |
| 65 | (1,2,2) | (3,1,1,1) | 126 | 0 |
| 66 | (1,3,1) | (1,1,1,3) | 126 | 0 |
| 67 | (1,3,1) | (1,1,2,2) | 186 | 0 |
| 68 | (1,3,1) | (1,1,3,1) | 126 | 120 |
| 69 | (1,3,1) | (1,2,1,2) | 186 | 0 |
| 70 | (1,3,1) | (1,2,2,1) | 186 | 360 |
| 71 | (1,3,1) | (1,3,1,1) | 126 | 120 |
| 72 | (1,3,1) | (2,1,1,2) | 186 | 0 |
| 73 | (1,3,1) | (2,1,2,1) | 186 | 0 |
| 74 | (1,3,1) | (2,2,1,1) | 186 | 0 |
| 75 | (1,3,1) | (3,1,1,1) | 126 | 0 |
| 76 | (2,1,2) | (1,1,1,3) | 126 | 0 |
| 77 | (2,1,2) | (1,1,2,2) | 186 | 0 |
| 78 | (2,1,2) | (1,1,3,1) | 126 | 0 |
| 79 | (2,1,2) | (1,2,1,2) | 186 | 180 |
| 80 | (2,1,2) | (1,2,2,1) | 186 | 180 |
| 81 | (2,1,2) | (1,3,1,1) | 126 | 0 |
| 82 | (2,1,2) | (2,1,1,2) | 186 | 180 |
| 83 | (2,1,2) | (2,1,2,1) | 186 | 180 |
| 84 | (2,1,2) | (2,2,1,1) | 186 | 0 |
| 85 | (2,1,2) | (3,1,1,1) | 126 | 0 |
| 86 | (2,2,1) | (1,1,1,3) | 126 | 0 |
| 87 | (2,2,1) | (1,1,2,2) | 186 | 0 |
| 88 | (2,2,1) | (1,1,3,1) | 126 | 0 |
| 89 | (2,2,1) | (1,2,1,2) | 186 | 0 |
| 90 | (2,2,1) | (1,2,2,1) | 186 | 180 |
| 91 | (2,2,1) | (1,3,1,1) | 126 | 240 |
| 92 | (2,2,1) | (2,1,1,2) | 186 | 0 |
| 93 | (2,2,1) | (2,1,2,1) | 186 | 180 |
| 94 | (2,2,1) | (2,2,1,1) | 186 | 180 |
| 95 | (2,2,1) | (3,1,1,1) | 126 | 0 |
| 96 | (3,1,1) | (1,1,1,3) | 126 | 0 |
| 97 | (3,1,1) | (1,1,2,2) | 186 | 0 |
| 98 | (3,1,1) | (1,1,3,1) | 126 | 0 |
| 99 | (3,1,1) | (1,2,1,2) | 186 | 0 |
| 100 | (3,1,1) | (1,2,2,1) | 186 | 0 |
| 101 | (3,1,1) | (1,3,1,1) | 126 | 120 |
| 102 | (3,1,1) | (2,1,1,2) | 186 | 0 |
| 103 | (3,1,1) | (2,1,2,1) | 186 | 0 |
| 104 | (3,1,1) | (2,2,1,1) | 186 | 360 |
| 105 | (3,1,1) | (3,1,1,1) | 126 | 120 |
| 106 | (1,1,1,2) | (1,1,1,1,2) | 366 | -360 |
| 107 | (1,1,1,2) | (1,1,1,2,1) | 366 | -360 |
| 108 | (1,1,1,2) | (1,1,2,1,1) | 366 | 0 |
| 109 | (1,1,1,2) | (1,2,1,1,1) | 366 | 0 |
| 110 | (1,1,1,2) | (2,1,1,1,1) | 366 | 0 |
| 111 | (1,1,2,1) | (1,1,1,1,2) | 366 | 0 |
| 112 | (1,1,2,1) | (1,1,1,2,1) | 366 | -360 |
| 113 | (1,1,2,1) | (1,1,2,1,1) | 366 | -360 |
| 114 | (1,1,2,1) | (1,2,1,1,1) | 366 | 0 |
| 115 | (1,1,2,1) | (2,1,1,1,1) | 366 | 0 |
| 116 | (1,2,1,1) | (1,1,1,1,2) | 366 | 0 |
| 117 | (1,2,1,1) | (1,1,1,2,1) | 366 | 0 |
| 118 | (1,2,1,1) | (1,1,2,1,1) | 366 | -360 |
| 119 | (1,2,1,1) | (1,2,1,1,1) | 366 | -360 |
| 120 | (1,2,1,1) | (2,1,1,1,1) | 366 | 0 |
| 121 | (2,1,1,1) | (1,1,1,1,2) | 366 | 0 |
| 122 | (2,1,1,1) | (1,1,1,2,1) | 366 | 0 |
| 123 | (2,1,1,1) | (1,1,2,1,1) | 366 | 0 |
| 124 | (2,1,1,1) | (1,2,1,1,1) | 366 | -360 |
| 125 | (2,1,1,1) | (2,1,1,1,1) | 366 | -360 |
| 126 | (1,1,1,1,1) | (1,1,1,1,1,1) | 726 | 720 |
 
## Algebraic ideal audit

The degree map must annihilate the linear ideal generated by
\[
L_{ij}=\sum_{S\ni i}x_S-\sum_{S\ni j}x_S.
\]
The certificate enumerates every degree-four Stanley–Reisner monomial (8,162 monomials) and checks \(\deg(L_{ij}m)=0\) for all 15 pairs \(i<j\), using the exact localization values and the Stanley–Reisner rule that incomparable products vanish.

**Result:** 122,430 exact linear-relation checks; zero failures. This verifies that the computed top-degree functional descends through the stated linear and Stanley–Reisner presentation. All 126 orbit-sum coordinates are integers.

Reproduce with:
```bash
python scripts/q6_ahk_degree5_chow_vector.py
pytest -q tests/test_q6_ahk_degree5_chow_vector.py
```

The script emits the complete labelled basis and degree vector as JSON.

## Scope

This closes the algebraic vector (t) for the invariant basis. It does **not** close
\[
G_{pq}=\int_{S_B(V)}B_pB_q\,d\omega_B
\quad\text{or}\quad
c=G^{-1}t.
\]
Those are the separate metric/spherical-moment stage. In particular, no rationality of the Gram entries is asserted.
