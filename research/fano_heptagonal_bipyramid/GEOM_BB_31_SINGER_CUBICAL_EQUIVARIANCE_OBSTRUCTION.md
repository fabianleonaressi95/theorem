# GEOM-BB-31 — Singer equivariance obstruction for a strictly cubical B7→Q6 realization

**Parent:** GEOM-BB-30 / PR #2035.  
**Branch:** `research/t381-integral-b7-q6-chain-map-v01`.  
**Status:** exact group-theoretic obstruction; twisted/gauge-equivariant realization remains open.

## 1. Why the sparse chain map is not yet a local Fano map

GEOM-BB-30 constructs an integral exchange-equivariant chain map whose only nonzero degree-two images are the two cap faces:
`F_2(U_0)=c_L` and `F_2(L_0)=-c_R`.
It sends the B7 fundamental cycle to `z=c_L-c_R`, and its mod-2 reduction is nonzero. This is an exact algebraic chain map, but it does not assign the seven Fano/Singer face pairs locally.

A tempting next step would be to demand that the Singer generator of order seven act by a cubical automorphism of the six-cube Q6, carrying the seven local face labels cyclically.

## 2. Exact obstruction to strict cubical Singer symmetry

The full graph/cubical automorphism group of the six-dimensional cube is the signed coordinate-permutation group
[
operatorname{Aut}_{cub}(Q_6)cong (C_2)^6times S_6,
qquad
|operatorname{Aut}_{cub}(Q_6)|=2^6,6!=46080.
]
Since
[
7
mid 46080,
]
this group has no element of order seven (by Lagrange's theorem).

Consequently there is no nontrivial homomorphism
[
C_7longrightarrowoperatorname{Aut}_{cub}(Q_6).
]
In particular, no strictly cubical Singer action can cyclically permute seven distinct local Q6 face/fibre labels while preserving the cubical incidence structure through base automorphisms.

This is a genuine obstruction to that *specific strict-equivariance ansatz*. It is not an obstruction to an arbitrary chain map, to a non-faithful action, or to an action on an enlarged bundle with internal transport.

## 3. Correct replacement: Singer action on the Fano base, transport in the fibre

The Fano incidence structure has a genuine Singer action
[
C_7curvearrowrightmathcal L,qquad |mathcal L|=7,
]
on its seven lines. The Q6 cubical base cannot carry this as a strict cubical automorphism. Therefore a local construction must separate:

1. the Singer permutation of the seven Fano labels;
2. the chosen assignment of each label to Q6 local data;
3. a fibre transport/cocycle compensating for the failure of the assignment to be strictly equivariant.

The appropriate target is an associated bundle/groupoid action, not an asserted subgroup (C_7subsetoperatorname{Aut}_{cub}(Q_6)). One should seek maps (F_ell) and transport maps (T(g,ell)) satisfying a cocycle law and
[
T(g,ell),F_ell = F_{gell},ho_{B7}(g),
]
with all domains/codomains explicitly specified. The transport may be internal (for example Q8/2O or an explicitly constructed chain-level gauge); it must not be silently identified with a cubical base symmetry.

## 4. Falsifiable next audit

A valid local/Fano-facewise extension must separately certify:

- seven labelled Fano fibres and their Singer permutation;
- the seven local chain maps and their supports in Q6;
- the transport maps for a chosen Singer generator;
- the order-seven cocycle/holonomy identity after seven steps;
- compatibility with B7 pole exchange;
- the chain-map identities over `Z` and their reduction over `F2`.

The order-seven closure must be checked on the actual fibre transport, not inferred from the Singer action on the Fano labels.

## 5. Epistemic status

- **EXACT_CERTIFICATE:** `Aut_cub(Q6)=(C2)^6⋊S6`, its order is 46080, and it contains no element of order seven.
- **EXACT_NO_GO:** no strict Singer `C7` action by cubical automorphisms of the Q6 base.
- **OPEN:** a gauge-/groupoid-equivariant local Fano-to-Q6 chain map; order-seven fibre holonomy; Hodge-Laplacian and Cartan-torsion intertwining.

This obstruction narrows the construction rather than ending it: Singer symmetry must live in the Fano base plus a separately audited fibre-transport law.
