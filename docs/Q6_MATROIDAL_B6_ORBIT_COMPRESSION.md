# Q6 graphic matroid: exact B6 orbit compression

## Purpose and mathematical boundary

Let (G=Q_6^{(1)}) be the one-skeleton of the six-cube and let (M(G))
be its graphic matroid. Its automorphism group contains the full cube
isometry group
[
B_6=C_2^6\rtimes S_6,\qquad |B_6|=2^6\,6!=46,080.
]

This contribution implements an exact canonicalizer for the action of
(B_6) on flats, represented as connected-component partitions of the
64 vertices. It is a reusable compression primitive. It does **not** claim
that all flat orbits have been enumerated, nor that an orbit quotient is the
Chow ring.

## Flats as partitions

A flat of a graphic matroid is determined by a partition
[
\pi=\{B_1,\ldots,B_s\}
]
of (V(Q_6)). Its edge set is
[
F_\pi=\{uv\in E(Q_6):u,v\in B_i\text{ for some }i\},
]
and its matroid rank is
[
r(F_\pi)=\sum_i(|B_i|-1)=64-s.
]

Represent each vertex by an integer (v\in\{0,\ldots,63\}), whose binary
digits are its six cube coordinates. A cube automorphism is
[
g_{\sigma,\epsilon}(v)=\epsilon\oplus \sigma(v),
\quad \sigma\in S_6,\quad \epsilon\in\{0,1\}^6.
]
It acts on every block by its image. The canonical key is the
lexicographically least sorted list of transformed block masks over all
46,080 group elements.

The implementation also computes the orbit size and stabilizer size and
checks the orbit-stabilizer identity
[
|B_6\cdot F|\,|\operatorname{Stab}_{B_6}(F)|=46,080.
]

## Exact checks in the current certificate

The script tests:
- the rank-one flat consisting of a single edge; its orbit has size 192
  and stabilizer size 240;
- a rank-two flat induced by a three-vertex path;
- a rank-two flat induced by two disjoint edges;
- invariance of the canonical key under a cube automorphism;
- exact rank and induced-flat edge-set calculations for the sample inputs.

The two rank-two examples are deliberately kept as separate representatives:
the cube group need not identify different geometric configurations merely
because their matroid ranks agree.

## Why this is not yet a Lefschetz matrix computation

The matroidal Chow ring is not the invariant ring obtained by identifying
all flats in the same (B_6)-orbit. Such an identification generally loses
nontrivial stabilizer representations and multiplicity spaces. In particular,
an orbit count is not a basis of (A^k(M(G))), and orbit sizes cannot be used
as multiplicities without proving the relevant representation-theoretic
decomposition.

The next exact construction must therefore retain the (B_6)-action:
1. enumerate flat orbits rank by rank, with canonical keys;
2. construct the orbit-incidence operators and stabilizer actions;
3. decompose each graded Chow component into irreducible (B_6)-modules
   (or use an equivalent exact equivariant linear-algebra representation);
4. construct multiplication by the ample class on every isotypic
   multiplicity space;
5. certify full rank of each Lefschetz block and the signatures of the
   primitive Hodge--Riemann forms.

Only after steps 1--5 can the symmetry compression be called a complete
matrix verification. The abstract Hard Lefschetz theorem of
Adiprasito--Huh--Katz remains valid independently of this computation.

## Reproducibility

Run:

```bash
python scripts/q6_matroidal_b6_orbits.py
```

The script writes `q6_matroidal_b6_orbit_certificate.json`. All assertions
use integer and finite-set arithmetic; no floating-point computation is
used.
