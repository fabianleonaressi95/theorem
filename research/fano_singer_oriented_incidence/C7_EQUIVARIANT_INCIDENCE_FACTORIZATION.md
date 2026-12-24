# Positive C7-equivariant factorization through bipyramid face-edge incidence

**Status: EXACT_CERTIFICATE.** This note gives an explicit integer, C7-equivariant, non-invertible factorization of the Heawood incidence operator through the bipyramid face-edge incidence operator.

## 1. Operators and coordinate order

Let R_F be the 14-by-21 Fano flag-to-Heawood-vertex incidence matrix. Its rows are P_0,...,P_6,L_0,...,L_6. Its columns are flags (i,a), in interleaved order 3i+a, with a=0,1,2 and incident point i+s_a for s=(0,1,3), on line L_i.

Let B be the 14-by-21 bipyramid face-edge incidence matrix. Its rows are F_0^+,...,F_6^+,F_0^-,...,F_6^-. Its columns are e_0,...,e_6,t_0,...,t_6,b_0,...,b_6.

Both are equivariant for the shift i↦i+1. The ranks are different: rank(R_F)=13 and rank(B)=14, so no invertible two-sided equivalence U R_F = B V is possible.

## 2. Explicit factorization

There is nevertheless a useful positive result. Define a 21-by-21 integer matrix V from flag coordinates to bipyramid-edge coordinates by

    V[(r,j),(i,a)] = c[r,a](j-i mod 7),

where r=0,1,2 denotes the edge family e,t,b. The coefficient vectors are listed in order d=0,...,6:

| edge family r | flag label a | c[r,a](0),...,c[r,a](6) |
|---|---:|---|
| e (r=0) | 0 | (1,0,0,0,0,0,0) |
| e (r=0) | 1 | (1,0,0,0,0,0,0) |
| e (r=0) | 2 | (1,0,0,0,0,0,0) |
| t (r=1) | 0 | (0,0,0,0,0,0,0) |
| t (r=1) | 1 | (-1,0,1,-1,1,-1,1) |
| t (r=1) | 2 | (-1,0,0,0,1,-1,1) |
| b (r=2) | 0,1,2 | (0,0,0,0,0,0,0) |

Then direct integer multiplication gives

    B V = R_F.

Thus every Fano flag-incidence column is represented as a signed integer combination of bipyramid face-edge incidence columns, with the same 14-dimensional output coordinates after identifying point-orbit rows with plus-face rows and line-orbit rows with minus-face rows.

The matrix is C7-equivariant because its entries depend only on the cyclic difference j-i:

    V[(r,j+1),(i+1,a)] = V[(r,j),(i,a)].

The factorization is not an incidence-preserving bijection. It is a linear factorization with signed coefficients.

## 3. Rank and non-invertibility

An exact rational row reduction gives

    rank_Q(V)=13.

This is forced from B V = R_F and rank(R_F)=13, together with the displayed matrix's exact rank computation. In particular V is not invertible. This is consistent with the earlier theorem that no invertible U,V can satisfy U R_F = B V.

The factorization therefore resolves the apparent tension:
- no invertible equivalence of the two incidence operators exists;
- a non-invertible, C7-equivariant factorization does exist.

## 4. Fourier interpretation

The convolution form of V means it is a 3-by-3 matrix over the group algebra Q[C7], acting between the three flag-orbits and three edge-orbits. After Fourier transform, the factorization becomes seven independent 2-by-3 block equations

    B(k) V(k) = R_F(k).

The trivial character is where R_F loses one row rank. V(0) correspondingly has rank one; each of the six nontrivial character blocks has rank two. The total rank is 1+6·2=13.

This gives a concrete algebraic bridge between the two incidence constructions without identifying their graphs or their geometric meanings.

## 5. Reproducibility

Run:

    python3 scripts/audits/fano_singer_equivariant_incidence_factorization.py

The standard-library audit verifies:
- the complete 14-by-21 matrices R_F and B;
- the explicit 21-by-21 integer convolution matrix V;
- the exact identity B V = R_F;
- C7-equivariance entry by entry;
- rank_Q(V)=13 by exact rational Gaussian elimination.

## 6. Epistemic status

- **EXACT_CERTIFICATE:** B V = R_F over the integers.
- **EXACT_EQUIVARIANCE:** V commutes with the common Singer shift.
- **EXACT_RANK:** rank_Q(V)=13.
- **NOT CLAIMED:** a bijection of flags with edges preserving incidence; an isomorphism of Heawood and prism graphs; a Euclidean realization of the Fano plane.
- **OPEN:** classify all C7-equivariant factorizations, optimize support/norm of V, and determine whether the signed factorization has a useful interpretation in a chain complex or quotient construction.

No merge is implied.
