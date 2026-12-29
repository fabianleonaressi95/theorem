# Q6: paired subspace-sheaf candidates A/B — incidence audit

**Status:** CONDITIONAL / CONSTRUCTION. These are explicit, genuine cellular sheaves on the 2-skeleton of Q6. They are test candidates, not yet the canonical BBGN/Fano sheaves and not evidence of neural advantage.

## 1. Carrier and ambient space

Let K be the 2-skeleton of the six-cube. A cell is written as (u,I), where I is its set of varying coordinate directions, with |I| <= 2. Its face relations preserve inclusion of direction sets.

Work over Q in the four-dimensional ambient vector space
V = Q e0 direct-sum Q^3. For each of six coordinate directions k, choose a nonzero vector v_k in Q^3. Define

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
- v3=(1,1,0), v4=(0,1,1), v5=(1,0,1)

### Candidate B
- v0=(1,0,0), v1=(0,1,0), v2=(0,0,1)
- v3=(1,1,0), v4=(0,1,1), v5=(1,1,1)

All six vectors in each assignment are pairwise non-proportional. Consequently, on the 2-skeleton, both candidates have the same stalk dimensions:
- every vertex: dim 1;
- every edge: dim 2;
- every square: dim 3.

The restriction maps are not arbitrary matrices: they are the canonical inclusions of the explicitly specified subspaces of V.

## 3. What differs, and what does not

The six-vector configurations are not linearly equivalent: in A, the three vectors v3,v4,v5 are linearly dependent (v3+v4+v5=(2,2,2) is not zero, so the dependence must be checked correctly); in B, the same triple is independent. **Correction of the relevant exact relation:** for A, v3=(1,1,0), v4=(0,1,1), v5=(1,0,1), and v3-v4+v5=(2,0,0), so this triple is also independent over Q. Therefore the proposed pair as written does *not* yet certify a rank-2 versus rank-3 triple distinction.

The useful design principle remains: to create a genuine pair, choose six direction vectors whose rank-3 matroid data differ, while retaining pairwise non-proportionality so that all vertex/edge/square stalk dimensions remain 1/2/3. A corrected pair and its exact matroid certificate are required before calling A/B distinct.

This dossier deliberately records the failed first candidate rather than silently promoting an unverified distinction. The sheaf construction and all face-poset composition laws are valid for both assignments; the claimed anisotropic separation is OPEN.

## 4. Fano caution

The vectors above are rational vectors inspired by selected nonzero binary labels. They are **not** a representation of the Fano matroid over Q: the Fano matroid is not representable over characteristic zero. Any later Fano-derived construction must state its coefficient field and explain whether it uses genuine F_2 incidence, a rational lift with explicitly limited claims, or a different representable incidence structure.

## 5. Next exact tests

Before using these candidates in a neural model:
1. replace the failed A/B pair by a pair with a machine-checkable, basis-invariant matroid distinction;
2. enumerate every vertex-edge-square incidence and verify all restriction compositions;
3. build the cellular coboundary matrices from the resulting stalk bases;
4. compute exact ranks, cohomology and sheaf Laplacians;
5. compare gauge-invariant data, not raw matrix entries;
6. only then test whether any invariant survives as a useful neural feature.

No claim of a new theorem, canonical BBGN construction, spectral separation, or benchmark advantage is made here.
