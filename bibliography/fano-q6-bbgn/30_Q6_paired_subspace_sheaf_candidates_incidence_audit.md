# Q6: paired subspace-sheaf candidates A/B — incidence audit

**Status:** CONDITIONAL / CONSTRUCTION. These are explicit, genuine cellular sheaves on the 2-skeleton of Q6. They are test candidates, not yet the canonical BBGN/Fano sheaves and not evidence of neural advantage.

## 1. Carrier and ambient space

Let K be the 2-skeleton of the six-cube. A cell is written as (u,I), where I is its set of varying coordinate directions, with |I| <= 2. Its face relations preserve inclusion of direction sets.

Work over Q in the four-dimensional ambient vector space V = Q e0 direct-sum Q^3. For each of six coordinate directions k, choose a nonzero vector v_k in Q^3. Define

W_I = span_Q({e0} union {v_k : k in I}) subset V,

and assign the stalk F_v = W_empty, F_e = W_{ {i} }, F_f = W_{ {i,j} }.

For every face inclusion sigma <= tau, define rho_{sigma,tau}: W_{I(sigma)} -> W_{I(tau)} to be the ordinary inclusion in V.

Whenever I(sigma) is a subset of I(tau), W_{I(sigma)} is a subspace of W_{I(tau)}. Thus every restriction map is well-defined and, for every chain sigma <= tau <= eta,

rho_{tau,eta} rho_{sigma,tau} = rho_{sigma,eta}

holds identically. This is a genuine cellular sheaf on the face poset, not a curved connection disguised as one.

## 2. Two explicit direction assignments

Use the ordered coordinate directions 0,...,5 and the following rational vectors in Q^3.

### Candidate A
- v0=(1,0,0), v1=(0,1,0), v2=(0,0,1)
- v3=(1,1,0), v4=(0,1,1), v5=(1,2,1)

### Candidate B
- v0=(1,0,0), v1=(0,1,0), v2=(0,0,1)
- v3=(1,1,0), v4=(0,1,1), v5=(1,1,1)

All six vectors in each assignment are pairwise non-proportional. Consequently, on the 2-skeleton, both candidates have the same stalk dimensions:
- every vertex: dim 1;
- every edge: dim 2;
- every square: dim 3.

The restriction maps are not arbitrary matrices: they are the canonical inclusions of the explicitly specified subspaces of V.

## 3. Exact distinction and its limitation

For A, v5=v3+v4, so rank_Q(v3,v4,v5)=2. For B, the determinant of the matrix with columns v3=(1,1,0), v4=(0,1,1), v5=(1,1,1) is 1, so rank_Q(v3,v4,v5)=3. This rank is invariant under a common GL(3,Q) change of ambient coordinates. Hence the two six-vector configurations are not linearly equivalent under a direction-preserving identification.

This distinction is a **triple-dependence** distinction. Since the carrier is only the 2-skeleton, every individual square sees only a pair of direction vectors; all such pairs are independent in both candidates. Therefore all stalk dimensions on vertices, edges and squares agree (1,2,3). Whether the global cellular coboundary/Laplacian data on the 2-skeleton detect the triple dependence is a separate computation and remains OPEN.

The sheaf construction and all face-poset composition laws are valid for both assignments. No spectral separation is claimed.

## 4. Fano caution

These are rational vector configurations inspired by selected binary labels. They are **not** a representation of the Fano matroid over Q: the Fano matroid is not representable in characteristic zero. The A/B construction is therefore a rational subspace-sheaf testbed, not yet a faithful Fano-incidence sheaf. A later Fano-derived construction must state its coefficient field and distinguish genuine F_2 incidence from a rational lift with limited claims.

## 5. Next exact tests

1. Enumerate every vertex-edge-square incidence and verify all restriction compositions in explicit stalk bases.
2. Build the cellular coboundary matrices from the resulting stalk bases.
3. Compute exact ranks, cohomology and sheaf Laplacians.
4. Compare gauge-invariant data, not raw matrix entries.
5. Determine whether any invariant on the 2-skeleton detects the triple dependence.
6. Only then test whether such an invariant can serve as a useful neural feature.

No claim of a canonical BBGN construction, new theorem, spectral separation, or benchmark advantage is made here.