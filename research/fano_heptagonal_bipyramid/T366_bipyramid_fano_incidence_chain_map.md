# T366 — Incidence-graph chain map from the heptagonal bipyramid to the Fano Levi graph

## Construction

Let indices lie in Z/7Z. Write the bipyramid vertices as N,S,p_0,...,p_6; its edges as equatorial edges e_i={p_i,p_(i+1)} and spokes n_i={N,p_i}, s_i={S,p_i}. Its faces are N_i=(N,p_i,p_(i+1)) and S_i=(S,p_i,p_(i+1)).

Use the Singer-indexed Fano lines L_i={p_i,p_(i+1),p_(i+3)}. Define maps on the two sides of the bipartite incidence graphs:
- face-nodes: N_i,S_i -> L_i;
- edge-nodes: e_i -> p_(i+3), n_i,s_i -> p_i.

For N_i the three incident bipyramid edges map to p_(i+3),p_i,p_(i+1), exactly L_i; the same holds for S_i. Thus every source face-edge incidence maps to a genuine Fano line-point incidence.

## Chain complexes and exact certificate

Take the source graph to be the face-edge incidence graph of the bipyramid: 14 face-nodes, 21 edge-nodes, 42 incidence edges (35 vertices total). Take the target graph to be the Fano Levi graph (Heawood graph): 7 line-nodes, 7 point-nodes, 21 incidence edges (14 vertices total).

Orient every source incidence edge from face-node to edge-node, and every target incidence edge from line-node to point-node. The vertex and edge maps induce matrices F_0 and F_1. The audit verifies the chain-map identity

  d_target F_1 = F_0 d_source.

Every target incidence has exactly two source-incidence preimages. The source and target connected graphs both have cycle rank 8. Exact rational linear algebra gives rank 1 for the induced map on H_1, hence a 7-dimensional kernel over Q.

## Interpretation and limitations

This is stronger than the T365 map of free face-label modules: it respects the boundary operator of the *incidence graphs*. It is not a simplicial map from the bipyramid to the Fano plane, and it is not a chain map between the original 2-dimensional simplicial complexes. The Fano plane is represented here by its incidence graph, not by a 2-dimensional cell complex.

The induced H_1 map is highly non-injective (rank 1 of 8). Therefore this construction preserves only one rational cycle direction and collapses seven; it does not identify the two graph homologies. No Q6 chain map, Hodge Laplacian intertwining, or geometric deformation is implied.

Status labels: exact finite construction and exact rational rank computation; no claim about a Q6 lift.
