# Q6 bridge to Adiprasito Theorem 9.2: dimension-three acceptance plan

**Status:** the closed combinatorial 3-manifold and a simplicial subdivision of Q6 are now generated and CI-certified. The §9.3 railway and dimension-four Artinian/Lefschetz gates remain open.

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


## 3G. Symmetric global split-port handlebody and double

For each Q6 vertex \(w\), take a cone 3-ball over a copy of the subdivided 32-vertex port sphere. The six distinguished vertices \(p_i\) are assigned to the six Q6 neighbours of \(w\), in the order determined by a deterministic st-numbering of the 3-subdivided Q6 core.

For each Q6 edge \(uv\), let \(p,q\) be its endpoint port vertices and let \((a,b,c)\), \((a',b',c')\) be the two subdivided port triangles, with \(b,b'\) their interior disk centres. Introduce two further handle vertices \(r,s\), and use the path
\[
a,b,c,r,s,a',b',c'.
\]
The handle 3-ball is the join of the core edge \(pq\) with consecutive edges of this path, together with the two cap tetrahedra
\[
(q,a,b,c),\qquad (p,a',b',c').
\]
The handle has nine tetrahedra before the middle-cell subdivisions. The three middle tetrahedra are stellarly subdivided. A further 768 interior faces whose vertices all lie on the boundary are stellarly subdivided so that doubling along the boundary yields an honest simplicial complex.

The deterministic GitHub Actions certificate reports:

| Object | Vertices | Edges | Triangles | Tetrahedra | Euler characteristic |
|---|---:|---:|---:|---:|---:|
| Handlebody \(H\) | 3,840 | 16,640 | 23,040 | 10,368 | −128 |
| Boundary \(\partial H\) | 2,048 | 6,912 | 4,608 | — | −256 |
| Closed double \(D(H)\) | 5,632 | 26,368 | 41,472 | 20,736 | 0 |

The double passes closed face-incidence, connectedness, orientability, spherical vertex-link and circular edge-link checks. The core is the exact 3-subdivision of Q6: 448 vertices, 576 edges, no triangles and cycle rank 129. No additional core edges or triangles are introduced.

The script checks 18,624 ambient vertex-link cuts: for every ambient vertex and every prefix cut through its core neighbours, both the neighbourhood link and its complementary link are empty, disks or spheres. The core order is an st-numbering, so every proper prefix and suffix of the core graph is connected.

The global construction workflow passed on run [48189378353](https://github.com/fabianleonaressi95/theorem/actions/runs/48189378353). Its uploaded artifact is named q6-global-split-port-double.

Files:
- scripts/audits/q6_global_split_port_handlebody_double.py
- .github/workflows/q6-global-split-port-double.yml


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

The implementation and artifact were verified by the passing GitHub Actions run [48191842896](https://github.com/fabianleonaressi95/theorem/actions/runs/48191842896).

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

## 6. Current status

Passed:
- exact Q6 cubical chain-complex ranks and boundary identities;
- K'un-referenced split \(64=1+7+7+49\);
- rational straight-line graph embedding with exact pairwise edge checks;
- Gray-code coordinate-face/prefix connectivity audit;
- exact C4 surface Lefschetz witness and exact C4 envelope/stress checks;
- explicit closed combinatorial 3-manifold containing a simplicial subdivision of Q6, with complete triangle, edge-link, vertex-link, connectedness, and orientability checks.

Still open:
- explicit hereditary/octavian railway/métro and the actual (5′)–(6′) maps;
- dimension-four Artinian/socle computation and \(\ell^2\) witness on this manifold;
- biased Poincaré nondegeneracy audit for the required squarefree monomial ideals.

**No full Q6 application of Theorem 9.2 is claimed by this plan.**

Reference: Karim Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, Theorem 9.2 and §§9.3–9.4.


## 3G. Global split-port handlebody double — explicit construction under audit

The local corner-port template now has a global PL realization strategy. For each of the 64 Q6 vertices, take a cone 3-ball over a copy of the split-port link sphere. Subdivide each of its six port triangles by a center vertex. For each of the 192 Q6 edges, attach a triangulated triangular-prism handle \(D^2\times I\) between the corresponding port disks. Each port disk is subdivided into three triangles. The prism is triangulated by the three-tetrahedron staircase on each subtriangle; the ordering puts the distinguished core port vertex last in the two subtriangles containing it. Consequently the only cross-handle edge between core port vertices is the matched pair.

The handlebody has the expected Euler characteristic
\[
\chi(H)=64-192=-128,
\]
and its boundary is expected to be the connected genus-129 surface, with Euler characteristic \(-256\). Doubling along the full boundary gives a closed orientable 3-manifold candidate. The induced core is the 3-subdivision of Q6: 64 block apices plus 384 port vertices, with 576 edges, no triangles, and cycle rank
\[
576-448+1=129.
\]
The block apices and port-boundary vertices are all interior vertices after doubling.

The implementation is in:
- scripts/audits/q6_global_split_port_handlebody_double.py
- .github/workflows/q6-global-split-port-double.yml

The script constructs the tetrahedra explicitly and checks triangle incidences, the boundary surface, the Euler characteristics, orientability, all vertex links, all edge links, and the exact induced-core edge set. It also checks the initial-interval star unions at every core vertex. The workflow artifact is q6-global-split-port-double.

**Scope warning:** even a successful global PL-double certificate is not yet a proof of the full railway. In particular, the regular-neighborhood property must be checked at every ambient vertex for every initial segment, together with the boundary-trace and link-complement requirements. Conditions (1)–(3), the §9.3 maps (5′)–(6′), the degree-two envelope identity, and the Lefschetz/socle gates remain OPEN until separately certified.
