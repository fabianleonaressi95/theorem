# Q6 nested link-band repair blueprint

**Status: local combinatorial compatibility PASS; global railway repair NOT YET CERTIFIED.**

## 1. Why the first defect can be locally repaired

The previous star-adapted model put the six port disks in coordinate order. At the third Gray prefix (W=\{0,1,3\}), the outside vertex (w=2) has selected neighbours (0) and (3), but their ports were disjoint and had no connecting collar.

The repair blueprint changes the port order separately in each vertex link. For each (w\in Q_6), order its six neighbours by their position in the global binary-reflected Gray order. The local port order is therefore
[
u_1(w),\ldots,u_6(w),\qquad
\operatorname{rank}(u_1)<\cdots<\operatorname{rank}(u_6).
]
For every prefix (W_r), the neighbours already in (W_r) form an initial interval of this order, and the neighbours not yet in (W_r) form the terminal interval. This is the nestedness property needed for a coherent local band pattern.

## 2. Local band model

Place the six port disks in this order along a simple arc in the link sphere. Introduce a band between each consecutive pair. At a cut after port (m):
- the selected side uses the first (m) port disks and the (m-1) bands joining them;
- the later side uses the last (6-m) port disks and the (5-m) bands joining them.

Each nonempty side has a path as its disk-band incidence graph. Its regular-neighbourhood Euler characteristic is
[
\chi=m-(m-1)=1
]
(and analogously (\chi=(6-m)-(5-m)=1)), so the abstract local regular neighbourhood is a disk. The two sides can be separated by a nested curve in the link sphere.

This is a local topological model for the required repair, not yet a globally glued simplicial complex. In particular, the band collar must be realized compatibly with the stars and the 192 edge-handle identifications.

## 3. Exact audit

Script: `scripts/audits/q6_nested_link_band_blueprint.py`.

The exact audit checks all 64 vertex links and all 65 cuts in each link: 4,160 local partitions. It verifies the prefix/suffix property, the path structure of both band systems, and Euler characteristic 1 for each nonempty side.

At the first previous obstruction:
[
w=2,qquad W_3=\{0,1,3\},
]
the Gray-ordered ports begin (0,3). The blueprint inserts the band joining those consecutive ports. Thus the original *ordering obstruction* is removed at this local-model level.

## 4. What is preserved, and what is not proved

The core subcomplex is kept exactly
[
\Delta=Q_6,quad (f_0,f_1,f_2)=(64,192,0).
]
No new vertices or faces are added to (Delta) by this abstract local prescription.

This does **not** prove that the degree-two stress envelope is unchanged. The ambient complex (U), its face ring, and the stress spaces can change when bands are triangulated. Therefore
[
\mathcal A^2(U)=\mathcal A^2(\Delta)
]
remains OPEN until a single global triangulation is constructed and the degree-two restriction map is certified exactly.

Still OPEN:
1. globally realize all local bands in one compatible triangulation of (U);
2. prove the repaired star-union identity in Condition (1);
3. check boundary regular-neighbourhood Condition (2);
4. check hereditary local Condition (3);
5. certify the degree-two envelope equality by exact rank/kernel computation.

No completed railway or Theorem 9.2 proof is claimed.
