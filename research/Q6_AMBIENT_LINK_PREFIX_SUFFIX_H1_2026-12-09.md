# Q6 ambient-link prefix/suffix homology audit

**Status: PASS — 111,990 ambient-link cuts; local connectivity and rational H1 vanish. This is not yet a PL-manifold certificate for the star unions.**

## 1. Explicit ambient triangulated sphere

Let \(C=[0,1]^6\). Triangulate each face of \(C\) recursively:
- retain the original cube edges without subdivision;
- triangulate each square by coning its boundary 4-cycle to its square-centre;
- for every face of dimension 3, 4, or 5, cone its already triangulated boundary to a new face-centre.

The boundary \(\partial C\) is thereby triangulated as a combinatorial \(S^5\). Its suspension by two distinct vertices is a combinatorial \(S^6\), denoted \(M\).

The resulting ambient triangulation has
\[
f_0(M)=538,\qquad f_6(M)=46,080.
\]
There are 64 cube vertices, 240 square-centres, 160 three-face centres, 60 four-face centres, 12 five-face centres, and two suspension vertices.

## 2. The republic is an induced subcomplex

Let \(\Gamma\) consist of the 64 cube vertices and the 240 square-centres, with the four-triangle fan in each square. Thus
\[
f(\Gamma)=(304,1152,960).
\]

A direct exact facet audit establishes a stronger incidence statement: **every one of the 46,080 ambient 6-simplices intersects the republic vertex set in exactly one triangle of \(\Gamma\)**, and every one of the 960 republic triangles occurs. Therefore \(\Gamma\) is a full (induced) subcomplex of \(M\).

The strengthened incidence audit also counts every fibre: each of the 960 republic triangles is contained in **exactly 48** ambient 6-simplices. In symbols,
\\[
\\#\\{F\\in M^{(6)}:F\\cap V(\\Gamma)=\\sigma\\}=48
\\quad(\\forall\\sigma\\in\\Gamma^{(2)}).
\\]
The complete incidence histogram is therefore \\(48\\mapsto960\\), with total \\(960\\cdot48=46,080\\). The regression test checks the full histogram and both extremal multiplicities.

This is the needed compatibility between the ambient triangulation and the original tabula; it is not inferred merely from the f-vector.

## 3. Links of the 234 external ambient vertices

For each ambient vertex \(x\notin V(\Gamma)\), form
\[
L_x=\operatorname{lk}_M(x)[V(\Gamma)].
\]
Because \(\Gamma\) is full, this is precisely \(\operatorname{lk}_M(x)\cap\Gamma\). Every such link-intersection is two-dimensional. Their f-vectors depend only on the type of x:

| Ambient vertex type | Number of x | \(f(L_x)\) |
|---|---:|---:|
| 3-face centre | 160 | (14, 36, 24) |
| 4-face centre | 60 | (40, 128, 96) |
| 5-face centre | 12 | (112, 400, 320) |
| suspension apex | 2 | (304, 1152, 960) |

The last row is the full republic \(\Gamma\).

## 4. Prefix/suffix audit in every external link

Use the single 304-vertex order from the face-centre republic construction: binary-reflected Gray order on the 64 cube vertices, with each square-centre inserted between the second and third Gray-ranked corners.

For every external ambient vertex x and every cut r=1,…,303, restrict the global prefix and suffix to \(V(L_x)\), discard an empty side, and compute the induced simplicial subcomplex. For every nonempty side the audit verifies:
1. the 1-skeleton is connected;
2. \(H_1(-;\mathbb F_2)=0\), by an explicit bitset Gaussian elimination of the triangle-boundary matrix.

The total is
\[
73,476+30,594+6,708+1,212=111,990
\]
nonempty prefix/suffix checks, all passing.

Since \(H_0\) is free, the universal coefficient theorem gives
\[
H_1(X;\mathbb F_2)=0\quad\Longrightarrow\quad H_1(X;\mathbb Q)=0.
\]
Thus every nonempty external-link prefix and suffix also passes the rational degree-one acyclicity gate.

The existing republic audit separately checks the 2,000 prefix/suffix cuts in the 304 links \(\operatorname{lk}_\Gamma(v)\), all connected. Together these cover the local tabula link tests at every vertex of the ambient triangulation.

## 5. What this does and does not prove

**Proved by the executable audit:**
- an explicit combinatorial \(S^6\) containing \(\Gamma\) as a full subcomplex;
- exact incidence: every ambient 6-simplex meets \(\Gamma\) in one of its 960 triangles;
- all 111,990 external ambient-link prefix/suffix induced complexes are connected and have rational \(H_1=0\);
- all 2,000 republic-vertex link prefix/suffix cuts are connected by the companion audit.

**Not proved by this audit:**
- that the unions of closed stars \(N_W U=\bigcup_{w\in W}\operatorname{st}_w U\) are PL manifolds with boundary for every prefix;
- the existence of subcomplexes \(U[W]\) giving the exact star-union identity and strong deformation retractions in Condition (1);
- the boundary regular-neighbourhood clause (2);
- the terminal link-complement regular-neighbourhood equivalence in Condition (3);
- the actual inclusions (5′)–(6′) for the geometric pieces.

The homology checks are necessary local inputs for a general-position/derived-neighbourhood repair, not substitutes for that repair. Theorem 9.2 remains open.
