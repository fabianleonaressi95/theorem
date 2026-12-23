# T308 — Kabai's eight circles, tetrahedral sections, and the In2Infinity / S4 bridge

**Status:** exact certificate for the tetrahedral face-circle model, with an exact similarity derivation from the Wolfram Language excerpt supplied for Kabai's construction. The original Cloud notebook itself has not been independently downloaded; source correspondence is therefore **SOURCE-EXTRACT-BASED / EXACT-SIMILARITY**, conditional only on the supplied excerpt faithfully representing the relevant notebook definitions. No continuous Jitterbug motion or physical interpretation is claimed.

## 1. Primary source: Kabai's eight-circle construction

Sándor Kabai published *Eight circles of the sphere* in Wolfram Community on 20 September 2023 under his account unico. The post contains four renderings and links directly to his Wolfram Cloud document. This is the primary source for the eight-circle construction and its visual geometry:

- https://community.wolfram.com/t/eight-circles-of-the-sphere/22848
- https://www.wolframcloud.com/obj/c9fd2b1f-6e82-4045-a4cb-d76873860326

The four original image attachments are:
- e2: https://global.discourse-cdn.com/wolfram/original/3X/2/3/2366bff5c54e81823ec207bd8896427ef39a2105.jpeg
- e3: https://global.discourse-cdn.com/wolfram/original/3X/1/a/1a50b2078b0d886151cbd04165bd6217bd2711d8.jpeg
- e5: https://global.discourse-cdn.com/wolfram/original/3X/0/9/09eb3378ac24c4516ef8c2946c033b0fc840482a.jpeg
- e6: https://global.discourse-cdn.com/wolfram/original/3X/9/b/9be58e12e41074eae0fa1d1a043d80e2b890fe9d.jpeg

Visual inspection of e5 confirms four highlighted red points and a family of eight circular curves arranged around the sphere. The post's discussion explicitly distinguishes these from great circles. The images are evidence for the published visual construction, but do not by themselves determine exact plane equations, circle radii, or the full incidence graph. We therefore attribute the eight-circle construction and its visual presentation to Kabai, not to this repository.

### Source-extraction attempt (23 December 2026)

The original Wolfram Community post and its four attached JPEG renderings were retrieved and inspected. The “Open in Wolfram Cloud” link resolves to the UUID cloud object above, but the object exposes no readable notebook cells in the available public rendering. The documented Wolfram static-HTML endpoint for this UUID was also not accessible to the retrieval client. A direct download attempt did not return notebook bytes. Therefore the source code and exact parameter definitions have **not** been extracted; no equations are reverse-engineered from the pictures and represented as Kabai's own.

To complete the exact comparison, the original owner-accessible notebook must be exported as a .nb or .wl file (or its Input cells copied verbatim).

### Related peer-reviewed work (2003)

T. Tarnai, P. W. Fowler, and S. Kabai, “Packing of regular tetrahedral quartets of circles on a sphere,” *Proceedings of the Royal Society A* **459** (2003), 2847–2859 (published online 10 September 2003), DOI https://doi.org/10.1098/rspa.2003.1160.

This paper is important background, but it is a distinct mathematical problem: it packs N=1,...,8 rigid regular tetrahedral quartets, i.e. 4N equal spherical circles, and studies contact graphs, symmetry, optimization, and Danzerian rigidity. Its N=2 case has eight circles, but the paper's general N-quartet packing family must not automatically be identified with the 2023 Wolfram illustration or with the eight-section candidate below.

## 2. Exact similarity derivation from Kabai's supplied Wolfram code extract

Let v1=(1,1,1), v2=(1,-1,-1), v3=(-1,1,-1), v4=(-1,-1,1). Then |vi|^2=3, vi·vj=-1 for i≠j, and sum_i vi=0. These are the four vertices of a regular tetrahedron, scaled to squared norm 3. The four face planes of this tetrahedron are v_i dot x=-1; the opposite tetrahedron has face planes v_i dot x=+1. Thus the eight plane-normal directions ±v_i are the vertices of a cube (up to orientation and scale).

For each tetrahedral normal and each sign define Ci^eps = {x : |x|^2=3 and vi·x=eps}, eps in {-1,+1}. This gives exactly eight plane/sphere sections. Each plane has squared distance 1/3 from the origin, and every section has squared radius r^2=8/3. On the unit-normalized ambient sphere the squared radius is 8/9. None is a great circle.

### Incidence

For a tetrahedron vertex vj, the inner products are 3 for i=j and -1 for the other three indices. Hence each vj lies on exactly the three face circles Ci^- with i≠j. Its antipode lies on the corresponding three positive-offset circles.

### Circle-intersection graph

For i≠j, the Gram matrix of the two plane normals is [[3,-1],[-1,3]]. The minimum squared distance from the origin to the line of intersection of v_i dot x=eps and v_j dot x=eta is (3+eps*eta)/4, hence either 1 or 1/2. Both are strictly below the sphere radius squared 3, so every such pair intersects in exactly two points on the sphere. The two circles with the same i and opposite offsets are parallel and disjoint. Therefore the intersection graph is exactly K_{2,2,2,2}: 4 disjoint opposite pairs and 24 intersecting pairs, each meeting in two points.

### Coordinate derivation from the supplied Wolfram excerpt

The excerpt sets r=1/Sqrt[3], so the base equilateral triangle has side length 1 and circumradius 1/Sqrt[3]. The rotation angle is alpha=-Pi/2+ArcSec[3]/2. Since cos(ArcSec[3])=1/3, exact half-angle identities give cos(alpha)=1/Sqrt[3] and sin(alpha)=-Sqrt[2/3].

After translating the triangle by {0,r/2,0}, rotating around X by alpha, and then applying the stated z-translation 1/(2 Sqrt[2]), one face has vertices A=(0,1/2,-1/(2 Sqrt[2])), B=(1/2,0,1/(2 Sqrt[2])), C=(-1/2,0,1/(2 Sqrt[2])). Their pairwise distances are exactly 1 and their squared norms are 3/8. Hence the tetrahedron circumsphere has R^2=3/8. The face circumcircle has r_f^2=1/3, while the face-plane distance squared is R^2/9=1/24. Thus r_f^2/R^2=8/9.

Scaling all coordinates by 2 Sqrt[2] sends R^2 to 3, the face-circle radius squared to 8/3, and the face-plane distance squared to 1/3. If u_i=v_i/Sqrt[3] are unit face normals, the four face planes of one tetrahedron are u_i dot x=1/Sqrt[3], equivalently v_i dot x=1. The opposite tetrahedron contributes v_i dot x=-1. This is precisely the eight-section family defined above.

The source geometry therefore consists of small circles (face circumcircles on the common circumsphere), not great circles: their plane distance from the sphere centre is nonzero. The phrase “large circles” in informal descriptions must not be read as the technical term “great circles”.

### Rendering torus versus exact circle

Wolfram's built-in short form `Torus[{r_inner,r_outer}]` uses inner and outer radii at the origin. Thus `Torus[{r,r+0.03}]` is a thin toroidal rendering shell of radial thickness 0.03; its centreline radius is r+0.015. The exact geometric face circumcircle remains the triangle's circumcircle of radius r=1/Sqrt[3]. The torus is a rendering device and should not be substituted for the exact circle equation.

The displayed fragment through `tet1={t3,t4}` contains four Torus primitives: t3 contains two copies and t4 transforms those two copies. It does not, by itself, show all eight circle primitives claimed for the complete construction. The omitted notebook definitions must supply the remaining group or explain the full assembly; this is why the complete final graphics source remains a verification item. See the Wolfram built-in documentation: https://reference.wolfram.com/language/ref/Torus.html.

**Source-extract boundary:** the supplied snippet constructs tet1={t3,t4} but does not include all later notebook definitions. The metric/similarity derivation above certifies the face-circle geometry; an independent audit of the complete eight-object graphics assembly still requires the full .nb/.wl source.

## 3. Exact S4 action and the T306 bridge

Every permutation sigma in S4 of the tetrahedron vertices determines a unique linear map Q_sigma with Q_sigma vi=v_sigma(i). The Gram matrix is invariant under every permutation, so Q_sigma^T Q_sigma=I and det(Q_sigma)=sgn(sigma). Consequently rho(sigma)=sgn(sigma)Q_sigma belongs to SO(3) and is a proper-rotation representation of S4.

It preserves the eight-section family, exchanging the two offsets when the permutation is odd. This is the exact algebraic bridge to the local S4 -> SO(3) construction recorded in T306. It does not yet identify Kabai's actual notebook frames with the T306 frames.

The audit checks all 24 permutations and all 576 representation products using rational arithmetic.

## 4. How this connects to In2Infinity

- T154 records the In2Infinity five-form sequence O -> I -> C -> S -> RC.
- T257-GEO and T301 extend that static polyhedral atlas.
- T306 constructs the local S4 -> SO(3) action.
- T1658 independently constructs a Jessen-vertex-centred equal-sphere intersection (a Vesica); that is a different sphere-pair construction.

The tetrahedral eight-circle model is an incidence-and-section layer beside the polyhedral atlas. It is not one of the five named solids and does not prove that the Extended Jitterbug passes through this circle arrangement. The section circles must not be conflated with the IN/MID/OUT concentric spheres.

## 5. Q6, Vesica, and Dirichlet boundaries

The local S4 representation is a candidate interface to the two independently tagged Fano channels in Q6. This record does not prove:
- a global GL(3,2) action by spatial rotations;
- a Q6 two-channel intertwiner;
- Anti-Twin/Möbius/600-cell equivariance;
- a continuous Jitterbug or Vesica realization;
- a Dirichlet solution or FEM convergence from circle samples.

For Dirichlet, the circles can provide geometric sampling/section constraints, but a 3D harmonic extension still needs complete boundary data and radial/transverse information. The circle family alone is not a PDE solver.

## 6. Reproduction

Run:
    python3 scripts/audit_t308_kabai_eight_circles.py --output research/T308_KABAI_EIGHT_CIRCLES.json
    python3 -m unittest tests.test_t308_kabai_eight_circles -v

The implementation uses only the Python standard library and exact Fraction arithmetic.

## 7. Epistemic ledger

| Claim | Status |
|---|---|
| Kabai published *Eight circles of the sphere* (2023) | SOURCE-VERIFIED |
| Tarnai–Fowler–Kabai (2003) study tetrahedral quartets of spherical circles | SOURCE-VERIFIED |
| Tetrahedron Gram matrix and four antipodal vertices | EXACT_CERTIFICATE |
| Eight exact plane/sphere sections and r^2=8/3 | EXACT_CERTIFICATE |
| Similarity factor 2 Sqrt[2] from the supplied Kabai face construction to T308 scale | EXACT_CERTIFICATE |
| Three-circle incidence at each tetra vertex and antipode | EXACT_CERTIFICATE |
| Circle-intersection graph K_{2,2,2,2} and two intersection points per adjacent pair | EXACT_CERTIFICATE |
| All 24 S4 actions and 576 representation products | EXACT_CERTIFICATE |
| Exact similarity of the supplied Wolfram face construction with the T308 equations | EXACT_CERTIFICATE from supplied extract |
| Independent identity of the complete Cloud notebook's final eight-object assembly | CONDITIONAL / OPEN pending full source |
| Identification with the actual T306 moving frames | CONDITIONAL |
| Continuous Extended Jitterbug realization | OPEN |
| Q6 two-channel / Anti-Twin / 600-cell global bridge | OPEN |
| Dirichlet/FEM convergence from circle sampling | OPEN |

No full physical interpretation is asserted.
