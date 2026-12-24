# Q6 bridge to Adiprasito Theorem 9.2: dimension-three acceptance plan

> **Scope correction (2026-12-09):** this document concerns the separate 3-dimensional genus-129 handlebody thickening and its double. It is not the Q6 application of Theorem 9.2 to the 6-dimensional full-boundary double (S^6). For the latter, the relevant core is the cubical 2-skeleton (dimension 2), the theorem parameter is (d=7), and the railway maps (5′)–(6′) must be injective through (H_1), not only (H_0). See [the target and railway-degree audit](../research/Q6_THEOREM_9_2_TARGET_AND_RAILWAY_DEGREE_AUDIT_2026-12-09.md). The genus-129 and H0 certificates below must not be used as evidence for those 6-dimensional gates.

**Status:** Theorem 4.1 now formalizes the genus-129 PL handlebody thickening of Q6 and its double \(\#^{129}(S^1\times S^2)\), with a CI-checked explicit triangulation and induced 3-subdivision core. The §9.3 railway homotopy conditions and dimension-four Artinian/Lefschetz gates remain open.

## 1. Correct target in dimension three

For a triangulated rational 3-manifold, the parameter in Theorem 9.2 is \(d=4\). The \(k=1\) Lefschetz map is
\[
\mathcal B^1(M^3)\xrightarrow{\cdot\ell^2}\mathcal B^3(M^3).
\]
The test must be carried out after choosing an admissible Artinian reduction and quotienting by the interior socle. A witness for one fixed reduction establishes a nonzero determinant polynomial in \(\ell\) for that reduction; it does not, by itself, establish the open-dense statement in the space of Artinian reductions.

## 2. Ambient manifold and Q6 subcomplex — gate passed

The explicit cubical construction uses one 3x3x3 cubical 3-ball for each Q6 vertex, with six pairwise disjoint central-square ports. Each Q6 edge is represented by a cubical 1-handle attached to the corresponding ports. The resulting handlebody \(H\) deformation retracts onto Q6 and has genus
\[
\beta_1(Q_6)=192-64+1=129.
\]
Its double \(M=D(H)\) is the closed orientable 3-manifold
\[
M\cong\#^{129}(S^1\times S^2).
\]

The generator constructs the cubical double and its barycentric triangulation. It explicitly identifies 64 distinguished Q6 vertices and 192 edge paths, each subdivided into eight simplicial edges. Distinct paths meet only at their prescribed common endpoints.

The exact combinatorial CI certificate verifies 184,320 tetrahedra, two tetrahedra per triangle, connected tetrahedron adjacency, a coherent global orientation, 216,576 connected circular edge links, and 32,256 vertex links that are connected closed surfaces of Euler characteristic 2 (hence spheres). The cubical Euler characteristic is zero.

Artifacts:
- Generator: scripts/audits/q6_regular_neighborhood_double.py
- Workflow: .github/workflows/q6-regular-neighborhood-double.yml
- Construction and certificate description: Q6_REGULAR_NEIGHBORHOOD_DOUBLE.md
- Successful CI run: [48164274093](https://github.com/fabianleonaressi95/theorem/actions/runs/48164274093)
- Generated tetrahedra and certificate: [artifact 16219927085](https://github.com/fabianleonaressi95/theorem/actions/runs/48164274093/artifacts/16219927085)

This is an abstract PL thickening of Q6. It is not claimed to be a metric regular neighborhood of the earlier twisted-cubic coordinate embedding. The Q6 graph is included as a simplicial subdivision, with its paths explicitly recorded.

## 3. Jitterbug tetrahedral pair inside the trigram fibres — exact static certificate

The two distinguished Jitterbug tetrahedra are now identified with the two
parity classes of the eight states of a single trigram. With
\(p(b)=((-1)^{b_0},(-1)^{b_1},(-1)^{b_2})\), define
\[
T_+=\{b:|b|\equiv0\pmod2\},\qquad
T_-=\{b:|b|\equiv1\pmod2\}.
\]
Each is a regular tetrahedron with four vertices, six edges, squared edge
length 8 and volume 8/3. Their twelve edges are not Hamming-1 graph edges:
each of the six edges of either tetrahedron is a face diagonal of a unique
square of the trigram cube. The two tetrahedra give the two complementary
diagonal systems on the same six squares.

In Q6=T x T, fixing the other trigram lifts the six squares to six
plaquettes. Across the eight fibres this gives 48 upper-internal and 48
lower-internal plaquettes, in agreement with the exact 48+48+144 plaquette
split. This parity construction is independent of the K'un reference
decomposition 64=1+7+7+49, which remains unchanged.

Exact script: scripts/audits/q6_jitterbug_tetrahedra.py.
Detailed certificate: docs/Q6_JITTERBUG_TETRAHEDRA.md.
CI: [run 48165421726](https://github.com/fabianleonaressi95/theorem/actions/runs/48165421726) — PASS.

Scope is deliberately limited to the exact static coordinate/incidence
identification. It does not certify the continuous Jitterbug motion law,
tensegrity dynamics, or the §9.3 railway. It is also not the same object as
the 184,320 barycentric tetrahedra in the ambient manifold triangulation.
## 3. Topological input: railway conditions

The Q6 graph has dimension one. In a combinatorial 3-manifold, this is at the threshold \(d/2-1=1\) in §9.3. The railway parameter in (5′)–(6′) is then \(k=2\), so the required homology injections are only through dimension
\[
k-2=0.
\]
Thus these two clauses require injectivity on \(H_0(-;\mathbb Q)\), not injections on \(H_1\) or \(H_2\). The remaining railway requirements are not optional: conditions (1)–(3), codimension-zero métro structure where applicable, the actual initial-segment neighborhoods and complementary manifolds, and their maps into the ambient manifold must be constructed and checked.

The existing binary-reflected Gray audit verifies that every coordinate-face restriction is a Gray Hamiltonian path and that its nonempty prefixes are connected. This is a useful graph-order certificate, but it does **not** identify those prefixes with the geometric objects \(N_{W'}/U\) and the complementary manifold in (5′)–(6′). Consequently it is not yet a §9.3 railway certificate.

## 3A. Meaning of “octavian” — source definition and Q6 screen

The term is technical in Adiprasito, not a synonym for an eight-state or
two-tetrahedron configuration. In §7, “octavian” means the extra topological
simplicity conditions: the initial-segment regular-neighbourhood piece and
its complement are (k−2)-acyclic, with hereditary compatibility in vertex
links. In §9.3 for manifolds, (5′) and (6′) replace this by homology
injections into the ambient manifold through degree k−2.

For this Q6 application, d=4 and k=2, so the target is H0-injectivity.
Since M is connected, each relevant nonempty neighbourhood and each
complement must be connected. The new exact screen checks all 63 nonempty
proper prefixes and suffixes of the 6-bit Gray order in the induced Q6
graph; all are connected.

This is only the graph-level necessary-condition screen. It does not yet
identify the actual geometric N_W U and complementary manifolds with
thickenings of those subgraphs, nor verify Conditions (1)–(3), envelope
condition (4), or hereditary link compatibility. Therefore octavianity
remains OPEN.

The two Jitterbug tetrahedra are separate local geometric data: they encode
the two complementary square-diagonal systems in a trigram. They do not,
by themselves, imply Adiprasito's octavian conditions.

Details and exact source comparison: docs/Q6_OCTAVIAN_DEFINITION_AND_JITTERBUG.md.
Screen: scripts/audits/q6_octavian_h0_screen.py.
Workflow: .github/workflows/q6-octavian-h0-screen.yml.

## 3B. Explicit cubical initial-segment pieces — H0 gate strengthened

The handlebody (H) is now used as an explicit block/handle model for every
initial segment. Each Q6 vertex has a 3-ball (B_v), and each Q6 edge has a
product 1-handle (D^2\times[0,1]). For a prefix (W), every crossing
handle is cut at its midpoint. (N_W) contains the selected vertex balls,
the full handles internal to (W), and the selected half of each crossing
handle. Its complement (C_W) in (H) is defined symmetrically.

The product decomposition gives strong deformation retractions
(N_W\searrow Q6[W]) and
(C_W\searrow Q6[V(Q6)\setminus W]). Thus the graph connectivity checks
are now attached to explicit PL codimension-zero pieces and explicit
midpoint interfaces, not merely used as proxies without a geometric model.

Exact audit:
- `scripts/audits/q6_cubical_railway_neighbourhoods.py`
- `docs/Q6_CUBICAL_RAILWAY_NEIGHBOURHOODS.md`
- CI run [48166586810](https://github.com/fabianleonaressi95/theorem/actions/runs/48166586810): PASS, including the 63 prefix and 63 complement checks.

For all 63 proper nonempty prefixes, both pieces are connected. As (M=D(H))
is connected, the inclusions induce injections on (H_0(-;\mathbb Q)), as
required by (5′)–(6′) for (d=4,k=2).

**Scope:** this establishes the H0 gate for the explicit cubical thickening.
It does not yet certify the precise simplicial star realization in one
triangulation, Condition (2) on (partial H), Condition (3) and its local
link equivalences, hereditary recursion, or the degree-two envelope
identity (4). The full hereditary octavian métro remains OPEN.

## 3C. Star-adapted triangulation and first local repair obstruction

A second, star-adapted PL model is now added. It is an alternative triangulation of the same genus-129 handlebody type, not a subdivision-identification with the earlier 184,320-tetrahedron model.

Construction:
- a triangulated link sphere (L\cong S^2) has six pairwise disjoint triangular port disks;
- each of the 64 Q6 vertices is the apex of a cone (v*L_v), hence its closed star is a 3-ball;
- for each of the 192 Q6 edges, the corresponding port disks are glued with reversed boundary orientation;
- the 64 core vertices and 192 core edges form an induced 1-dimensional Q6 subcomplex;
- (U) has 1,024 vertices, 3,008 tetrahedra, (chi(U)=-128), and (chi(\partial U)=-256), hence genus 129;
- the double has 6,016 tetrahedra and passes closed-manifold and orientability checks.

Exact audit:
- `scripts/audits/q6_star_adapted_railway_obstruction.py`
- `docs/Q6_STAR_ADAPTED_RAILWAY_OBSTRUCTION.md`
- CI [run 48168184262](https://github.com/fabianleonaressi95/theorem/actions/runs/48168184262): PASS.

The audit checks all 63 Gray prefixes/suffixes, connectedness of the naive star unions and complements, and that all 63 boundary traces are PL subsurfaces. It also exposes a genuine obstruction: at the third prefix
(W_3=\{0,1,3\}), the outside vertex (2) has two selected neighbours (0 and 3). Their port disks are disjoint in (L_2), so the link of vertex 2 in the naive closed-star union has two components. Thus this union is not yet a 3-manifold with boundary. The complementary piece has the corresponding local defect.

This is precisely the link-repair step described in Adiprasito §7.1: the cubical midpoint decomposition from §3B is not enough to establish the simplicial star condition. The star-adapted model now makes the local port geometry explicit and identifies the first prefix where a repair is required. The repair itself, the full hereditary Condition (3), and the degree-two envelope identity remain OPEN.

## 3D. Nested local link-band repair blueprint — 4,160 cuts checked

The first local defect from §3C is now addressed at the local-order level. For each vertex (w\in Q_6), order its six incident ports by the Gray visitation rank of the corresponding neighbour. For every initial segment (W_r), the selected ports at an outside vertex form an initial interval; the not-yet-selected ports form the terminal interval.

The new exact audit checks all 64 links and all 65 cuts per link (4,160 cases). At every cut, each nonempty side's disk-band incidence graph is a path, so its abstract regular-neighbourhood disk has Euler characteristic 1. In the first former obstruction (w=2, W_3=\{0,1,3\}), the selected ports are now ordered (0,3) and are joined by the first band.

Files:
- `scripts/audits/q6_nested_link_band_blueprint.py`
- `docs/Q6_NESTED_LINK_BAND_BLUEPRINT.md`
- `.github/workflows/q6-nested-link-band-blueprint.yml`

This is a **local topological blueprint**, not yet a globally glued simplicial repair. The core (Delta=Q_6) is retained unchanged (64 vertices, 192 edges, no triangles), but this alone does not establish (mathcal A^2(U)=mathcal A^2(\Delta)): ambient triangulation changes can change stress spaces. Global realization, star-union identity, Conditions (2)–(3), and exact degree-two envelope invariance remain OPEN.


## 3E. Exact obstruction to realizing the local bands with disjoint ports

The 4,160-cut audit in §3D verifies an abstract local ordering and path-band incidence pattern. It does not show that the bands lie in the actual simplicial star-unions. In the existing star-adapted handlebody, each edge port is a closed triangular disk in the vertex link, and the six port disks at a vertex are pairwise disjoint.

For distinct core neighbours u,v of w, the closed stars of u and v in L_w can meet only if uv is an edge or u,v have a common neighbour x. The edge option creates the core triangle wuv, forbidden because Delta=Q6 is induced and one-dimensional. The common-neighbour option creates triangles wux and wvx, forcing x to lie in both edge-port disks D_(w,u) and D_(w,v), contrary to their disjointness. Therefore no band between distinct core-neighbour stars can be realized inside their union in this particular model.

The new audit enumerates all five consecutive pairs in each of the 64 Gray-ordered links: 320 constraints. It records a model-specific no-go, not a no-go theorem for every possible railway.

Files:
- scripts/audits/q6_link_band_disjoint_port_obstruction.py
- docs/Q6_LINK_BAND_DISJOINT_PORT_OBSTRUCTION.md
- .github/workflows/q6-link-band-disjoint-port-obstruction.yml

This invalidates the proposed interpretation of the abstract bands as an in-model simplicial repair. The local ordering result remains true, but the next construction must change the port-gluing architecture or the ambient block model. A replacement must preserve the induced core and be audited afresh as a 3-manifold; only then can its degree-two stress envelope be computed. The equality A^2(U)=A^2(Delta) remains OPEN.



## 3F. Split-port local sphere template

The §3E obstruction applies only to the *full-star port* convention. The replacement uses proper corner ports in the suspension of the alternating 12-cycle
\[
u_0,x_0,u_1,x_1,\ldots,u_5,x_5.
\]
The six \(u_i\) are independent; \(x_i\) is a common neighbour of \(u_i,u_{i+1}\). For each \(i\), split the shared edge \(P-u_i\) in both adjacent top faces \((P,x_{i-1},u_i)\) and \((P,u_i,x_i)\), insert \(a_i\) on that edge and \(c_i\) in the second face, and replace the pair by six triangles. The corner triangle
\[
D_i=(u_i,a_i,c_i)
\]
is the attaching port. The six ports are pairwise vertex-disjoint, while each \(x_i\) remains outside both adjacent ports and adjacent to \(u_i,u_{i+1}\).

The resulting link sphere has 26 vertices, 72 edges and 48 triangles. For the global block construction, each port triangle is subdivided by a centre \(b_i\), giving a 32-vertex, 90-edge, 60-triangle \(S^2\). The centre \(b_i\) becomes an interior vertex after the corresponding handle is attached. This is a local combinatorial template; by itself it is not a global railway.

Files:
- scripts/audits/q6_split_port_local_template.py
- docs/Q6_SPLIT_PORT_LOCAL_TEMPLATE.md
- .github/workflows/q6-split-port-local-template.yml


## 3G. Theorem on the global PL handlebody and its double

The local split-port sphere has now been assembled globally. The construction is formalized as **Theorem 4.1 (Q6 handlebody and double)** in [Q6_PL_HANDLEBODY_DOUBLE_THEOREM.md](Q6_PL_HANDLEBODY_DOUBLE_THEOREM.md).

It proves that:
- the 64 cone blocks and 192 edge handles form an orientable genus-129 PL handlebody \(H\);
- \(\partial H\) is the connected genus-129 surface;
- the simplicial double is a closed orientable PL 3-manifold
  \[
  D(H)\cong\#^{129}(S^1\times S^2);
  \]
- the induced core is exactly the 3-subdivision of Q6, with 448 vertices, 576 edges, no triangles and cycle rank 129.

The verified f-vectors are:

| Object | \(f_0\) | \(f_1\) | \(f_2\) | \(f_3\) | \(\chi\) |
|---|---:|---:|---:|---:|---:|
| \(H\) | 3,840 | 16,640 | 23,040 | 10,368 | −128 |
| \(\partial H\) | 2,048 | 6,912 | 4,608 | — | −256 |
| \(D(H)\) | 5,632 | 26,368 | 41,472 | 20,736 | 0 |

The proof object is the explicit tetrahedron construction and finite audit in scripts/audits/q6_global_split_port_handlebody_double.py. GitHub Actions run [48192494957](https://github.com/fabianleonaressi95/theorem/actions/runs/48192494957) passed, including the double, orientability, edge/vertex links, induced-core equality and relative-star checks.

This theorem settles the PL handlebody/double input. It does not settle the full railway: the strong deformation retractions, Condition (3) homotopy equivalences, degree-two envelope identity and Lefschetz/socle gates remain separate.
## 3H. Baseline obstruction in the unrefined double

The local link checks do not imply global connectedness of the complementary manifold. In the deterministic st-order used by the global certificate, the neighbourhood is connected for every proper prefix, but the complement is disconnected for 426 of the 447 proper prefixes. The first failure occurs at prefix size 22, where the neighbourhood has one component and the complement has two.

This is a genuine failure of the current ordered star-neighbourhood candidate for the §9.3 H0-injectivity gate. It is **not** a nonexistence proof for all possible orders or all relative subdivisions. The next step is to change the relative triangulation or construct a different filtration of regular neighbourhoods, then rerun the full prefix audit. Until that succeeds, the métro conditions, the maps (5′)–(6′), the degree-two envelope identity and the Lefschetz/socle gates remain OPEN. No full Q6 application of Theorem 9.2 is claimed.

## 3I. Relative star regularization: all H0 prefix gates pass

The failure in §3H belongs to the unrefined double triangulation. A relative subdivision now resolves that specific obstruction while preserving the induced Q6 core and the common-star bands.

For every core vertex, order its core neighbours by the st-numbering. For each consecutive pair, their stars in the vertex link share an edge. Protect the corresponding 2-face in the 3-manifold, together with all faces and edges of its two incident tetrahedra. In the current model this gives 704 protected band triangles and 1,408 protected tetrahedra. Keep those tetrahedra fixed. Subdivide every other edge not protected by a midpoint, every other face by a face centre and every remaining tetrahedron by coning its relatively triangulated boundary from an interior centre. The protected bands ensure that relative refinement does not destroy the local star intersections.

The resulting relative subdivision has:

| Object | Count |
|---|---:|
| Vertices | 83,136 |
| Edges | 505,664 |
| Triangles | 845,056 |
| Tetrahedra | 422,528 |
| Euler characteristic | 0 |

The core remains exactly the same 3-subdivision of Q6: 448 vertices, 576 edges, no triangles and cycle rank 129. No new core vertices or core-core edges are introduced.

The exhaustive audit checks:
- every tetrahedral face has incidence two;
- every ambient vertex link is \(S^2\);
- 121,600 initial-star neighbourhood/complement link cuts are empty, disks or spheres;
- all 447 proper core prefixes have connected star neighbourhoods **and** connected complements.

Consequently, for this relative subdivision the two §9.3 homology maps in degree zero,
\[
H_0(N_{W'}U)\longrightarrow H_0(M),\qquad
H_0(C(N_{W'}U,U))\longrightarrow H_0(M),
\]
are injective for every proper initial segment: all three spaces are connected.

This closes the H0 gate for the current candidate. It does **not** by itself prove the strong deformation retractions in Condition (1), the full homotopy equivalences in Condition (3), the degree-two envelope identity or the Lefschetz/socle statement. Those remain OPEN; no complete métro or Theorem 9.2 application is claimed until those gates are certified.

The refined-complex certificate, including the prefix Euler-characteristic comparison, was verified by GitHub Actions run [48192494957](https://github.com/fabianleonaressi95/theorem/actions/runs/48192494957).

Implementation:
- scripts/audits/q6_global_split_port_handlebody_double.py
- .github/workflows/q6-global-split-port-double.yml
- artifact q6-global-split-port-double

## 4. Exact algebraic certificate after the railway gate

For the resulting simplicial 3-manifold \(M\), construct over \(\mathbb Q\):

1. the Stanley–Reisner ideal \(I_M\), with all minimal nonfaces;
2. a rank-four linear system of parameters \(\Theta\), with an exact rank/regularity certificate;
3. graded bases and multiplication tables for \(A(M)=\mathbb Q[x_v]/(I_M+\Theta)\);
4. the interior socle in each relevant degree and the quotient spaces \(B^1(M),B^3(M)\);
5. the multiplication matrix \(L_{\ell^2}:B^1\to B^3\) for a rational \(\ell\).

The decisive fixed-reduction witness is
\[
\dim B^1=\dim B^3,\qquad
\det [x_i\ell^2]_{B^3}\ne0.
\]
For an equivalent pairing test, first certify that the relevant degree pairing identifies the target quotient with the dual of the source; then form the exact matrix of
\[
Q_{\ell}(a,b)=\deg(a b\ell^2),\qquad a,b\in B^1.
\]
Do not assume this equivalence before the pairing and socle quotient have been checked.

To support the full open-dense conclusion in Theorem 9.2, retain the determinant as a polynomial in the coordinates of \(\ell\) and certify the admissible open set of Artinian reductions separately. A single rational \(\ell\) is a witness, not a substitute for that quantifier.

## 5. Biased Poincaré / Hall–Laman gate

Theorem 9.2's biased Poincaré clause applies for \(k<d/2\), hence includes \(k=1\) when \(d=4\). It must be audited separately from the Lefschetz determinant. For every relevant squarefree monomial ideal \(J\), the exact pairing map must have the required nondegeneracy on the first factor. The certificate should enumerate the relevant monomial supports (or give a mathematically justified symmetry reduction), report exact ranks, and include the annihilator/dual formulation where used by the proof.

## 6A. Correct 6-sphere republic: exact simplicial degree-one screen

The companion research note [Q6 Gray-prefix/suffix H1 audit](../research/Q6_GRAY_PREFIX_SUFFIX_H1_AUDIT_2026-12-09.md) now fixes the 6-dimensional target separately from the genus-129 3-dimensional handlebody. It triangulates the cubical 2-skeleton by compatible Freudenthal diagonals, giving a simplicial republic with f-vector (64,432,480), embedded in the equatorial boundary of the doubled cubical 6-ball S^6.

For the binary-reflected Gray order on its 64 vertices, exact rational simplicial boundary ranks certify that all 63 induced prefixes and all 63 induced suffixes are connected and have H1=0. This is the earlier diagonal-triangulation screen and is superseded by §6B's face-centre republic, which also certifies all local link orders.

## 6B. Face-centre republic and hereditary link ordering

The stronger construction is recorded in [Q6 face-centre hereditary republic](../research/Q6_FACE_CENTRE_HEREDITARY_REPUBLIC_2026-12-09.md). Each of the 240 cubical squares is coned to its own face-centre, preserving the original 64-vertex Q6 graph as an induced subcomplex. The resulting simplicial republic has f-vector (304,1152,960).

A single global order is obtained by taking the 64-vertex binary-reflected Gray order and inserting each square-centre between the second and third Gray-ranked corners of its square. This is not a collection of separately chosen local orders. It gives an st-ordering on every one of the 304 vertex links:
- an original cube-vertex link is the subdivision of K6, with the 15 square-centres subdividing its 15 edges;
- a square-centre link is the boundary 4-cycle of that square.

The exact audit checks all 2,000 proper prefix/suffix cuts in these links and all 303 global cuts. The global degree-one calculation reduces to exact rational ranks of the cubical square-boundary matrices on the Gray prefixes/suffixes; the partial face-centre fans are cones over paths and cannot create H1. The dedicated workflow and regression tests are included in PR #1155.

**Scope:** this closes the explicit republic and its vertex-link order gates. The codimension-zero métro is still a candidate: the common relative subdivision and its star-union identities have not been realized.

**Correction of terminology:** for Theorem 9.2, §9.3 changes the railway to a codimension-zero métro in M. The hypersurface description in §7.1 is the sphere-case construction and must not be used as the ambient object for this manifold application.

## 6C. Codimension-zero métro in the 6-sphere

The status is corrected in [Q6 codimension-zero métro: status of the PL construction](../research/Q6_CODIM_ZERO_METRO_FILTERED_NEIGHBOURHOODS_2026-12-09.md): a regular neighbourhood of \(\Gamma\) exists, but this alone does not provide the simultaneous star-union identities or a single nested filtration satisfying Conditions (1)–(3). The abstract complement retraction applies to \(\Gamma\setminus\Gamma[W]\), not yet to the complement of an actual manifold piece.

A new ambient audit is recorded in [Q6 ambient-link prefix/suffix homology audit](../research/Q6_AMBIENT_LINK_PREFIX_SUFFIX_H1_2026-12-09.md). The explicit ambient \(S^6\) has 538 vertices and 46,080 six-simplices; \(\Gamma\) is full, with every ambient six-simplex meeting it in exactly one republic triangle. At the 234 external ambient vertices, all 111,990 nonempty local prefix/suffix cuts are connected and have \(H_1(-;\mathbb F_2)=0\), hence rational \(H_1=0\). Together with the 2,000 republic-vertex link cuts, this closes a substantial local homology screen for the PL link repair.

**Still not proved:** that the unions of closed stars are PL manifolds with boundary, the exact star-union identity and strong deformation retractions in Condition (1), the boundary clause (2), the terminal link-complement equivalence (3), or the actual manifold-piece injections (5′)–(6′).

**Definition note:** §9.3 defines the manifold métro as codimension zero and explicitly lists Conditions (1)–(3) and (5′)–(6′). Do not add the hypersurface envelope requirement as a separate métro condition. The algebraic §9.4 passage remains separate.

## 6D. Codimension-two link intervals and six-dimensional square-cap homology

The new audit [Q6 métro: codimension-two star links and complete cap homology](../research/Q6_METRO_CODIM2_AND_CAP_HOMOLOGY_2026-12-09.md) pushes the ambient screen one dimension deeper.

For the 304-prefix star unions in the explicit ambient (S^6), every one of the 222,720 codimension-two faces has a circular link: 184,320 links have length four and 38,400 have length six. Across all 303 cuts, the selected ambient facets form either the empty set, the full cycle, or one connected interval in every such link. The exact threshold sweep checks 67,484,160 link/cut pairs. This rules out multiple boundary arcs at codimension two; it does not recognize all higher-codimension links as PL balls or spheres.

The 111,990 external ambient-link prefix/suffix complexes have now also been audited in degree two. Their (H_2) is computed exactly by the kernel of the cubical boundary map on complete square-fan caps, independently checked against the simplicial triangle-boundary rank. The maximal local (eta_2) values are 1, 7, 31, and 101 for 3-face centres, 4-face centres, 5-face centres, and suspension apices respectively. Nonzero (H_2) is retained as genuine cap topology, not treated as a failed acyclicity gate.

**Terminology:** these six-dimensional square-fan caps are 2-chains in the republic and are distinct from the three-dimensional link disks, railway end balls, and terminal tetrahedral handle caps in [the separate cap calculus](Q6_PL_CAP_CALCULUS_AND_RAILWAY_REPAIR.md). The latter does not automatically supply the six-dimensional embedded cap system.

**Still open:** one common relative subdivision, the actual codimension-zero (U), full higher-codimension PL link recognition, Conditions (1)–(3), and the actual geometric injections (5′)–(6′).

## 6E. Codimension-three link disks and spheres

The next local PL layer is formalized in [Q6 métro: codimension-three link disks](../research/Q6_METRO_CODIM3_LINK_DISKS_2026-12-09.md). For each of the 153,600 ambient 3-faces \\(\\rho\\), the selected triangles in \\(\\operatorname{lk}_M(\\rho)\\cong S^2\\) are checked at every distinct threshold of the tabula filtration. The audit checks 359,656 states: 153,600 full 2-spheres and 206,056 proper disks, with no other state.

**Verification:** the dedicated GitHub Actions workflow for PR #1176 completed successfully (run 48215849039). PR #1176 was merged into the stacked branch \`q6-metro-codim2-caps-audit\`, not into \`main\`; its result is available to downstream branch \`q6-metro-codim4-6-link-screen\`. The codimension-two base PR #1167 remains open against \`main\`.

The disk recognition uses connected selected-triangle dual graph, edge incidences one or two, one connected boundary cycle, Euler characteristic one, and the vertex-link interval/circle condition supplied by the codimension-two audit. Thus these are CI-verified local PL certificates for the stated ambient link states, not evidence that a global codimension-zero métro exists.

**Still open:** links of faces of codimension at least four as PL balls/spheres, one common relative subdivision, the actual codimension-zero \\(U\\), Conditions (1)–(3), and the geometric injections (5′)–(6′).

## 6F. Higher-codimension link diagnostic (dimensions 3, 4 and 5)

The diagnostic in [Q6 higher-codimension link screen](../research/Q6_METRO_CODIM4_6_LINK_SCREEN_2026-12-09.md) enumerates distinct threshold states in links of ambient faces of dimensions 2, 1 and 0, hence link dimensions 3, 4 and 5. For each selected facet union, it records codimension-one incidences, facet-dual connectedness, Euler characteristic and boundary presence.

**Verification:** the dedicated workflow completed successfully in GitHub Actions run 48220713450, including the audit and regression tests. This verifies execution and the diagnostic's internal assertions only. The output is deliberately not a PL ball/sphere recognizer; no PL type is inferred from incidence, connectivity or Euler data.

The ambient face links themselves must also be certified as PL spheres, and the selected subcomplexes require all-face PL certificates. The current diagnostic does not establish either conclusion, nor does it construct the actual codimension-zero métro.

## 6G. All-face recognition of the selected 3-dimensional ambient links

The new theorem card [Q6 selected 3D links: PL manifold recognition](../theorems/Q6_SELECTED_3D_LINKS_PL_MANIFOLD_THEOREM.md) combines the three local strata into one all-face statement. For every ambient 2-face \\(\\tau\\) and prefix cut, let \\(K_{\\tau,r}\\) be the tetrahedron-generated selected subcomplex of \\(\\operatorname{lk}_M(\\tau)\\), whenever nonempty.

Every proper face link of this 3-complex is one of:
- a selected PL 2-disk or full 2-sphere, from the codimension-three gate;
- a selected PL 1-interval or full circle, from the codimension-two gate;
- a singleton or the full two-point sphere \\(S^0\\), from the new codimension-one gate.

The new exact (S^0) audit checks 161,280 ambient codimension-one faces over all 303 cuts, i.e. 48,867,840 states. Its dedicated workflow and regression tests passed (run 48224425375). Together with the earlier codimension-two and codimension-three certificates, Theorem 2.1 (all-link PL recognition) yields Theorem 3.1: every nonempty selected \\(K_{\\tau,r}\\) is a PL 3-manifold with boundary.

**Boundary of the conclusion:** this is a local manifold recognition theorem, not a 3-ball/3-sphere recognition theorem. It does not construct the codimension-zero métro \\(U\\), prove the simultaneous star-union identities, or establish Conditions (1)–(3) and (5′)–(6′). Theorem 9.2 remains open.
The next local PL layer is formalized in [Q6 métro: codimension-three link disks](../research/Q6_METRO_CODIM3_LINK_DISKS_2026-12-09.md). For each of the 153,600 ambient 3-faces \\(\\rho\\), the selected triangles in \\(\\operatorname{lk}_M(\\rho)\\cong S^2\\) are checked at every distinct threshold of the tabula filtration. The prior exploratory calculation found 359,656 states: 153,600 full 2-spheres and 206,056 proper disks, with no other state. The new script, regression test and dedicated workflow have been pushed on branch `q6-metro-codim3-link-disks`; this result is **pending CI**, not yet a CI-verified gate.

The disk recognition uses connected selected-triangle dual graph, edge incidences one or two, one connected boundary cycle, Euler characteristic one, and the vertex-link interval/circle condition supplied by the codimension-two audit. Thus the codimension-two and codimension-three checks are compatible local PL tests, not independent evidence that a global codimension-zero métro exists.

**Still open:** links of faces of codimension at least four, one common relative subdivision, the actual codimension-zero \\(U\\), Conditions (1)–(3), and the geometric injections (5′)–(6′).

## 6. Current status

Passed for the six-dimensional Theorem 9.2 target:
- the face-centre simplicial republic \(\Gamma\), with \(f=(304,1152,960)\), preserving the original 64-vertex Q6 graph as an induced subcomplex;
- one global 304-vertex order, all 2,000 local link prefix/suffix cuts connected;
- all 303 global prefix/suffix degree-one gates, with exact rational core boundary ranks;
- explicit combinatorial ambient \(S^6\) and full-subcomplex incidence audit;
- all 111,990 external ambient-link prefix/suffix homology gates, in addition to the 2,000 republic-vertex link connectivity cuts;\n- CI-verified codimension-two link-interval and codimension-three disk/sphere gates on the stacked railway branch;\n- a CI-passing codimension-four-to-six incidence/connectivity/Euler diagnostic, explicitly not a PL recognition certificate.

Still open:
- construct and serialize a codimension-zero PL métro, then machine-check the star-union identities, strong deformation retractions, boundary condition and terminal link-complement condition;
- complete the \(d=7\) Artinian/socle quotient and certify the four maps
  \[
  \ell^7:B^0\to B^7,\quad \ell^5:B^1\to B^6,\quad
  \ell^3:B^2\to B^5,\quad \ell:B^3\to B^4;
  \]
- certify the actual (5′)–(6′) injections on the geometric métro pieces;
- certify the required biased Poincaré nondegeneracy on squarefree monomial ideals.

The genus-129 3D handlebody and its double remain a separate, valid theorem, but are not the ambient \(S^6\) target for this application.

**Theorem 9.2 is not marked proved.**

Reference: Karim Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, Theorem 9.2 and §§9.3–9.4.



## 7. Cap calculus: local links versus railway ends

The three cap operations are now separated in [Q6_PL_CAP_CALCULUS_AND_RAILWAY_REPAIR.md](Q6_PL_CAP_CALCULUS_AND_RAILWAY_REPAIR.md): (i) 2-disk caps in vertex links, (ii) 3-ball collar caps at railway ends, and (iii) terminal tetrahedral caps inside the explicit Q6 1-handle blocks. Only type (iii) is part of the already certified genus-129 handlebody construction. The local PL link criterion and the collar-cap/double lemmas are formalized conditionally; a simultaneous embedded link-cap system for every Q6 prefix, its compatibility with complementary links, and the global railway Conditions (1)–(3) remain OPEN. In particular, the 4,160 local band cuts and the 121,600 relative link cuts are not a substitute for the global cap-realization and homotopy proof.


## 6F. Higher-codimension link diagnostic (dimensions 3, 4 and 5)

A new diagnostic in [Q6 higher-codimension link screen](../research/Q6_METRO_CODIM4_6_LINK_SCREEN_2026-12-09.md) enumerates the distinct threshold states in links of ambient faces of dimensions 2, 1 and 0. These links have dimensions 3, 4 and 5, respectively. For each selected facet union, the audit records codimension-one incidences, facet-dual connectedness, Euler characteristic and whether a boundary is present.

**Scope restriction:** this is an incidence/connectivity/Euler diagnostic. It is not a PL ball/sphere recognizer and does not establish the all-face hypotheses of Theorem 2.1. In particular, even a connected pure complex with the expected Euler characteristic need not be a PL ball. The actual codimension-zero métro and all its face links remain to be constructed and recognized.

The dedicated workflow is q6-metro-codim4-6-link-screen.yml. Numerical state counts and anomaly histograms are taken only from its Actions artifact after a successful run; no unexecuted count is asserted here.


## 6H. Boundary-disk shelling criterion for selected 3D links

The abstract **Boundary-disk shelling criterion** is formalized in
`theorems/Q6_SELECTED_3D_LINK_BOUNDARY_DISK_SHELLING_THEOREM.md`.
It proves by induction that a tetrahedron sequence is a PL 3-ball whenever
each new tetrahedron meets the preceding union exactly in a nonempty PL
2-disk contained in the boundaries of both pieces.

The Q6 audit now checks all parts of this sufficient certificate:
- shared triangles are a disk in the new tetrahedron boundary;
- each shared triangle has exactly one previous incident tetrahedron, hence
  lies in the preceding ball boundary;
- all lower-dimensional shared faces are generated by the shared triangles;
- vertex links of the attachment patch are intervals on its boundary and
  circles in its interior.

The deterministic order is supplemented by a bounded alternative-order
search (20 visited subsets per state). The audit distinguishes fixed-order
certificates, backtracking-recovered certificates, budget-exhausted searches,
and unresolved states. Failure of this bounded sufficient test is not a
non-ball certificate.

The 54,832 ambient 2-faces give 192,286 nonempty threshold states:
54,832 complete ambient (S^3)-links and 137,454 proper selected states.
The successful audit run 48295033962 certifies 95,752 proper states by the
fixed order and 5,100 by bounded backtracking: 100,852 of 137,454. The
remaining 36,602 states exhausted the 20-subset budget and remain unresolved.
Until every proper state is certified, universal 3-ball recognition remains
unproved.

This is still a link-level result. It does not construct the codimension-zero
metro (U), verify railway Conditions (1)–(3), establish (5′)–(6′), or prove
Adiprasito's Theorem 9.2.


## 6I. Conditional recognition of selected 4D links

The vertex-link criterion is formalized in
`theorems/Q6_SELECTED_4D_LINKS_PL_MANIFOLD_THEOREM.md`: if every vertex
link of a finite pure 4-complex is a PL 3-ball or PL 3-sphere, then every
proper face link is a PL ball or sphere, and the dimension-independent
all-face theorem recognizes the complex as a PL 4-manifold with boundary.

For an ambient edge \(\sigma\) and cut \(r\), each vertex link of the
selected 4D link \(K_{\sigma,r}\) is the selected 3D link associated with
\(\tau=\sigma\cup\{v\}\) at the same cut. The new audit invokes the
3D shelling certificates and accepts a 4D state only when every one of
these vertex-link keys is certified as a PL 3-ball or full ambient \(S^3\).
Complete ambient links are separately recognized as \(S^4\).

This is a conditional, partial 4D-manifold recognition result. Missing 3D
shelling certificates leave a 4D state unresolved; they do not prove it is
not a manifold. The audit does not recognize 4-balls/4-spheres, selected
5D links, or the codimension-zero métro, and it does not close
Adiprasito's Conditions (1)–(3), (5′)–(6′), or Theorem 9.2.
