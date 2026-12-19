# Q6 Track B — explicit relative métro by staircase triangulation

**Status: EXACT_CONSTRUCTION for one common relative triangulation (T_U), the regular-neighbourhood (U), and all 305 literal vertex-star identities. Prefix manifold/SDR gates remain OPEN.**

## 1. The ambient pair

Use the fixed combinatorial (6)-sphere (M) with 538 vertices and 46,080 six-simplices, and the full induced face-centre republic (Gamma), with
[
f(Gamma)=(304,1152,960).
]
Every ambient six-simplex (F) meets (Gamma) in exactly one triangle (A=FcapGamma); write its other four vertices as (B=Fsetminus A). The frozen order on the 304 vertices is the existing hereditary order.

## 2. A proper codimension-zero regular neighbourhood

Let (lambda_v) be the ambient barycentric coordinate functions and set
[
s_Gamma(x)=sum_{vin V(Gamma)}lambda_v(x),qquad
U={xin |M|:s_Gamma(x)ge 	frac12}.
]
This is the standard PL regular neighbourhood of the full subcomplex (Gamma): the level (1/2) contains no ambient vertex and cuts every simplex meeting (Gamma) transversely. In a six-simplex (F=A*B), the cell (P_F=Ucap F) is the truncated simplex
[
P_F={xin F:sum_{ain A}lambda_a(x)ge	frac12}.
]
Its vertices are the three vertices (ain A) and the twelve edge midpoints (m_{ab}=(a+b)/2), (ain A,bin B). Its facet incidences are those of the product (Delta^2	imesDelta^4): the three facets (x_a=0), the four facets (x_b=0), and the cut facet (s_A=1/2). Thus it is a combinatorial product, not the entire ambient simplex.

There is an exact strong deformation retraction (UsearrowGamma). For (s_Gamma>0), put (s_O=1-s_Gamma) and define
[
H(x,t)=
sum_{ainGamma}left(1+trac{s_O}{s_Gamma}ight)lambda_a(x)a
+sum_{b
otinGamma}(1-t)lambda_b(x)b.
]
The coefficients remain nonnegative and sum to one; (s_Gamma(H(x,t))=s_Gamma(x)+t s_O(x)ge1/2). At (t=1) this is the normalized (Gamma)-coordinate retraction, and points of (Gamma) are fixed.

## 3. One compatible triangulation of all clipped cells

Order (A=(a_0,a_1,a_2)) by the frozen republic rank and (B=(b_0,ldots,b_3)) by ambient vertex ID. Order the 15 vertices of (P_F) lexicographically as
[
(a_i,a_infty)=a_i,qquad (a_i,b_j)=m_{a_i b_j},
]
where (infty) is the cone-apex column preceding the four (B)-columns.

Triangulate (P_Fcong_{m comb}Delta^2	imesDelta^4) by its standard pulling/staircase triangulation. Its 15 maximal six-simplices correspond to monotone paths from ((0,0)) to ((2,4)), with a step increasing exactly one coordinate. Each path has seven vertices and starts at ((0,0)), so **every maximal simplex contains (a_0)**. The induced triangulations on every face are the pulling triangulations for the inherited vertex order; therefore adjacent ambient cells agree on their intersections. This gives one global triangulation (T_U), not 46,080 unrelated local triangulations.

The cut boundary (s_Gamma=1/2) is (Delta^2	imesDelta^3); its staircase triangulation has ten five-simplices per ambient six-simplex. Exact barycentric-coordinate determinants of the 15 six-simplices have numerators
[
(4,2,2,2,2,1,1,1,1,1,1,1,1,1,1)
]
over denominator (64), summing to (22/64=11/32), the exact volume fraction of the truncated cell. The generator checks this integer certificate.

All new vertices are midpoints of edges with one endpoint in (Gamma) and one outside. Hence no new (Gamma)-vertices or (Gamma)-to-(Gamma) edges are introduced, and the induced subcomplex on the original 304 vertices remains exactly (Gamma).

## 4. Simultaneous literal star-union identities

For each ambient facet (F), define its birth rank
[
b(F)=min{operatorname{rank}(v):vin Fcap V(Gamma)}.
]
Let (W_r={v_1,ldots,v_r}), (r=0,ldots,304). The least-ranked vertex (a_0) of (A=FcapGamma) is selected exactly when (b(F)<r). Since every maximal simplex of the local staircase triangulation contains (a_0), the entire triangulated cell (P_F) lies in the closed star of a selected vertex exactly when (b(F)<r). Conversely, a maximal simplex containing a selected republic vertex lies in a parent cell with (b(F)<r). Therefore, simultaneously for every prefix,
[
oxed{N_r=igcup_{vin W_r}operatorname{st}_{T_U}(v)
=igcup_{F:,b(F)<r}T_U(P_F).}
]
This is literal equality of subcomplexes in the one common (T_U), not equality after another subdivision or merely a homotopy equivalence. In particular (N_0=arnothing) and (N_{304}=U).

The generator creates the actual six-simplex list, the boundary five-simplex list, midpoint-edge table, parent-cell indices, and all birth ranks. It also checks the 304/1152/960 induced-republic counts, 15/10 local simplex counts, and the exact local volume certificate.

## 5. What this closes and what remains open

**Closed by this construction**
- A proper codimension-zero PL regular neighbourhood (Usubset M).
- One explicit common relative triangulation (T_U) with (Gamma) preserved as the prescribed induced subcomplex.
- The exact collapse/retraction (UsearrowGamma).
- All 305 literal closed-vertex-star identities in that same (T_U).
- An executable export of (T_U) as compressed NPZ.

**Still OPEN**
1. Prove/compute that each (N_r) is a PL 6-manifold with boundary; the star identity alone does not imply it.
2. Certify (N_rsearrowGamma[W_r]) for all 305 prefixes.
3. Verify the boundary-trace regular-neighbourhood condition and terminal-link/complement conditions in this same (T_U).
4. Compute the actual inclusion maps and certify the (H^0,H^1) gates for the two manifold pieces.
5. Only after these gates close, build the global Artinian/socle algebra and Lefschetz witnesses.

The ambient link-connectivity screens remain diagnostics, not substitutes for these gates. No proof of Adiprasito Theorem 9.2 is claimed.
