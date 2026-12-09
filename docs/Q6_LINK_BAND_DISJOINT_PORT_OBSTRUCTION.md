# Q6 nested link-band blueprint: obstruction to realization in the current model

**Status: exact local-order blueprint PASS; its proposed bands cannot be realized inside the existing disjoint-port star-union model.** This is a model-specific no-go for the full-star port convention, not a no-go theorem for every possible railway or every choice of attaching disk.

## 1. The missing simplicial condition

The earlier local audit orders the six neighbours of each vertex w by Gray rank. This makes every selected set an initial interval and every unselected set a terminal interval. It then draws a band between consecutive port disks.

That last step is not licensed by the simplicial complex. For a band to connect the two pieces of the actual link of a star-union, it must lie in the union of the corresponding closed stars in L_w. In particular, those two stars must have a nonempty intersection along the band attachment.

## 2. Exact obstruction

Let u,v be two distinct neighbours of w. In a simplicial complex, a nonempty intersection of the closed stars of u and v requires either:

1. uv is an edge; or
2. u,v have a common neighbour x, giving the two triangles wux and wvx in the ambient complex.

The first alternative adds the core triangle wuv, contrary to the requirement that the core Delta=Q6 remain an induced one-dimensional subcomplex.

In the second alternative, x belongs to both edge-port disks D_(w,u) and D_(w,v), because these disks are precisely the port neighbourhoods in L_w through which the corresponding edge stars are glued. But the current star-adapted construction requires all six port disks in L_w to be pairwise disjoint. This is a contradiction.

Thus, in the current model, distinct core-neighbour stars cannot be joined by a band contained in their union while preserving both the induced Q6 core and the pairwise-disjoint port gluing.

## 3. Exhaustive finite audit

The new script enumerates the five consecutive pairs in each of the 64 Gray-ordered links:

\[
64\cdot 5=320
\]

For each pair it verifies that the two Q6 neighbours differ in two bits, so adding their edge would create a forbidden triangle with w. The common-neighbour alternative is excluded by the disjoint-port condition. The JSON certificate records every one of the 320 constraints.

Files:
- scripts/audits/q6_link_band_disjoint_port_obstruction.py
- .github/workflows/q6-link-band-disjoint-port-obstruction.yml
- q6_link_band_disjoint_port_obstruction.json (CI artifact)

## 4. Consequence for the proof strategy

The previous 4,160 checks remain valid as checks of an abstract ordering and path-incidence blueprint. They do **not** certify a realizable simplicial repair. The new result explains why: the required bands cannot be inserted into the actual star-union without changing one of the structural assumptions.

A viable next construction must therefore change the ambient gluing architecture, for example by replacing the pairwise-disjoint port model with a globally compatible incidence pattern, while separately preserving the induced core and rebuilding the ambient manifold. Any such change requires a fresh exact manifold audit and a new degree-two stress-envelope computation.

Still open:
- a globally compatible simplicial railway construction;
- Conditions (1)–(3) and the §9.3 homology maps for that construction;
- exact verification of A^2(U)=A^2(Delta);
- the dimension-four Artinian/socle and Lefschetz gates.

**No full railway or Theorem 9.2 application is claimed.**


## 5. Scope refinement: proper corner ports

A new local S² template shows how the full-star hypothesis can be changed: use proper corner subdisks whose port vertices lie on their boundaries, leaving connector sectors outside the attaching disks. See `docs/Q6_SPLIT_PORT_LOCAL_TEMPLATE.md` and CI run [48172083993](https://github.com/fabianleonaressi95/theorem/actions/runs/48172083993).

This does not invalidate the no-go for the original full-star model. It gives a local alternative that now needs a global 64-link / 192-handle gluing and a fresh manifold audit. In particular, the fact that the port vertices lie on the boundaries of the attaching disks is a topological point that must be checked in the handle attachment.
