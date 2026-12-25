# Integrated dossier: vesica, cube, Fano–Singer, heptagonal bipyramid, and Q6

**Purpose.** This document ties together the mathematical developments recorded in notes 01–07. It is an entry point and synthesis, not a claim that all proposed bridges have been proved. Exact identities, chosen conventions, and open conjectural extensions are kept separate.

## 1. The continuous family of vesicas inside a sphere

A classical planar vesica is formed by two Euclidean circles of radius (r), with centers at distance (r). In coordinates in their common plane,
[
O_-=(-r/2,0),qquad O_+=(r/2,0),
]
and their two intersections are
[
P_\pm=(0,\pm\sqrt3r/2).
]
Thus the common chord has length
[
|P_+-P_-|=\sqrt3r.
]
The lens is invariant under translation, rotation, and uniform scaling. Consequently it belongs to a continuous family, not to one distinguished placement.

There are two distinct meanings of “a sphere contains infinitely many vesicas”:

1. **A solid Euclidean ball.** A ball contains infinitely many planar vesica configurations: vary the plane, the midpoint of the two circle centers, the in-plane direction, and the scale, keeping the whole pair inside the ball. For example, with the midpoint at the ball center, any scale (r<2R/\sqrt5) places both circumferences inside a ball of radius (R), since their farthest points from the midpoint are at distance (\sqrt5r/2). This already gives infinitely many placements and scales.
2. **The spherical surface itself.** Two distinct ordinary Euclidean circles cannot both be separate coplanar circles lying on the same sphere surface: a plane intersects a sphere in at most one circle. An intrinsic analogue is obtained from two geodesic disks on (S_R^2), with equal geodesic radius (\rho) and center separation (\rho). For instance (\rho=\pi R/3) gives two boundary geodesic circles meeting at two points. Ordered center pairs at fixed nonzero separation form a three-dimensional rotation family (isomorphic to (SO(3))); this is a spherical-geometric analogue, not literally the classical planar vesica.

The distinction between solid ball, spherical surface, and planar sections is essential. The general plane-section and two-secant-plane criteria, and the octant-count analysis, are developed in note 02.

## 2. The exact \(\sqrt3\) identity and scale conventions

For the classical vesica with circle radius (a),
[
|P_+-P_-|=\sqrt3a.
]
For a cube of side (s), the space diagonal is (s\sqrt3). Therefore the equality with the vesica chord holds when the cube side is (s=a).

A separate but useful sign-cube convention represents the eight trigrams by
[
\Phi(t)=a((-1)^{t_1},(-1)^{t_2},(-1)^{t_3}),\qquad t\in\mathbb F_2^3.
]
These are vertices of a cube of side (2a), not side (a). Its circumradius is (\sqrt3a), while its full space diagonal is (2\sqrt3a). Hence
[
R_{\rm circ}=\sqrt3a=|P_+-P_-|,
\qquad D_{\rm space}=2\sqrt3a.
]
This distinction corrects a frequent factor-of-two ambiguity: the vesica chord equals the sign-cube circumradius, and equals the space diagonal of a cube whose side is (a), but not the space diagonal of the sign cube whose side is (2a).

For trigrams (t,s\in\mathbb F_2^3),
[
\|\Phi(t)-\Phi(s)\|^2=4a^2d_H(t,s),
\qquad \|\Phi(t)\|^2=3a^2.
]
For hexagrams (h=(t_-,t_+)\in\mathbb F_2^3\times\mathbb F_2^3), define
[
\Psi(h)=(\Phi(t_-),\Phi(t_+))\in\mathbb R^6.
]
Then the 64 images are vertices of a 6-cube of side (2a), lie on the sphere of radius (\sqrt6a), and satisfy
[
\|\Psi(h)-\Psi(k)\|^2=4a^2d_H^{(6)}(h,k).
]
This is the Cartesian Hamming realization; it is not by itself a Fano-equivariant Euclidean realization.

## 3. Fano incidence and its invariant metric

The Fano plane (PG(2,2)) has seven nonzero vectors of \(\mathbb F_2^3\) as points and seven lines, each line a triple \(\{u,v,u+v\}\). Its point-line incidence matrix (B\) obeys
[
BB^{\mathsf T}=2I_7+J_7.
]
Thus its Gram spectrum is (9^{(1)},2^{(6)}). On the augmentation subspace
[
W=\{x\in\mathbb R^7:\mathbf1^{\mathsf T}x=0\},
]
the Gram operator is (2I); on the constant line it is (9I).

The permutation action of (GL(3,2)\cong PSL(2,7)) on seven points preserves the standard inner product. The centered simplex vectors
[
r_p=e_p-\tfrac17\mathbf1
]
satisfy \(\|r_p\|^2=6/7\) and \(\langle r_p,r_q\rangle=-1/7\) for distinct points. This is a regular 6-simplex model, not a planar realization of the Fano incidence geometry.

A Singer subgroup (C_7\) acts regularly on the seven points. Over the reals,
[
W=V_1\oplus V_2\oplus V_3,
]
three two-dimensional rotation planes with angles (2\pi/7,4\pi/7,6\pi/7). Projecting onto one plane gives a regular heptagon and a (C_7)-equivariant map to a Euclidean plane. It does not give a (GL(3,2))-equivariant planar isometry. Singer alone does not canonically select one of the three planes.

The coordinate cube and the Fano metric therefore encode different symmetry groups: the fixed-basis Hamming metric is not preserved by every element of (GL(3,2)). The explicit Singer/Fourier construction and its barycenter placement are in note 03.

## 4. Eight trigram states and the 64-state product operator

Adjoin a distinguished zero trigram (Z) to the seven Fano points and set
[
K_8=\operatorname{diag}(0,2I_7+J_7).
]
Then
[
\mathbb R^8=Z\oplus C\oplus W,
\qquad \operatorname{Spec}(K_8)=\{0^{(1)},2^{(6)},9^{(1)}\}.
]
For ordered pairs of trigrams define
[
K_{64}=K_8\otimes K_8.
]
Its exact spectrum is
[
\operatorname{Spec}(K_{64})
=\{81^{(1)},18^{(12)},4^{(36)},0^{(15)}\},
]
with rank 49, trace 441, and trace-square 9261. The full decomposition is
[
64=1+6+6+36+15.
]
The 15-dimensional kernel consists of states with at least one zero-trigram factor. The mixed sector (W\otimes W) splits into nine Singer blocks (V_i\otimes V_j), each of real dimension four. Exchange of the two trigram factors splits the full 64-dimensional space into symmetric and antisymmetric sectors of dimensions 36 and 28.

This product-incidence Gram is not the graph Laplacian of the 6-cube, nor the 1-form or cellular Laplacian of the Q6 complex. Note 04 records the double-Singer Fourier map on all 64 states and distinguishes its rank-4 image/kernel-60 from the 15-dimensional zero eigenspace of (K_{64}).

## 5. Cartesian octants, spherical sections, and incidence geometry

The eight sign vectors of \(\mathbb F_2^3\) label the eight Cartesian octants. A hexagram is an ordered pair of octants, equivalently an orthant label in \(\mathbb R^6\). This is an exact combinatorial encoding.

For a sphere of radius (R), a plane with unit normal (n) and offset (c) cuts the sphere in a circle precisely when \(|c|<R\). For two planes with unit normals (n_1,n_2), offsets (c_1,c_2), and (d=n_1\cdot n_2), their common line meets the sphere iff
[
c_1^2-2dc_1c_2+c_2^2\le R^2(1-d^2).
]
The strict inequality gives two intersection points; equality gives tangency. The octant-intersection counts and their (d)-dimensional generalization are recorded in note 02, with the sampling law stated explicitly.

The seven nonzero Fano points are not the eight octants: the zero trigram is a separate eighth state. Nor should Cartesian coordinate geometry be conflated with Desargues' theorem. The Fano plane is Desarguesian as (PG(2,2)), while generic Pappus configurations require a larger field/nondegenerate configuration; any specialization must be explicitly constructed.

## 6. Neusis heptagon and vesica bipyramid

A regular heptagon is not straightedge-and-compass constructible: (x=2\cos(2\pi/7)) has irreducible cubic
[
x^3+x^2-2x-1=0.
]
A marked ruler (Neusis) construction permits an exact heptagon. The exact construction and the distinction from a near-\(\sqrt3\) approximation are in note 05.

Use the vesica intersections as the two apices:
[
N=(0,0,\sqrt3a/2),\qquad S=(0,0,-\sqrt3a/2),
]
and place the regular heptagon of circumradius (a) in the plane (z=0):
[
V_k=(a\cos(2\pi k/7),a\sin(2\pi k/7),0).
]
This gives a 9-vertex, 21-edge, 14-face heptagonal bipyramid, with
[
NS=\sqrt3a,quad
|V_kV_{k+1}|=2a\sin(\pi/7),quad
|NV_k|=|SV_k|=\frac{\sqrt7}{2}a.
]
Its Euler characteristic is 2. The vertex centroid is the origin. The 21 edges split into seven equatorial, seven upper, and seven lower edges.

The 21 Fano flags split into three Singer orbits. With a compatible cyclic labeling, the map
[
F_{k,0}\mapsto V_kV_{k+1},\quad
F_{k,1}\mapsto NV_k,\quad
F_{k,3}\mapsto SV_k
]
is a Singer-equivariant bijection of 21-element sets. It is not a Fano/bipyramid incidence isomorphism and does not identify the Heawood graph with the bipyramid graph.

For the unsigned vertex-edge incidence matrix (A\in\{0,1\}^{9\times21}), the bipyramid Gram (AA^{\mathsf T}) has characteristic polynomial
[
(x-7)(x^2-13x+28)
\left((x-4)^3+(x-4)^2-2(x-4)-1\right)^2.
]
Its spectrum is
[
7^{(1)},\quad
\left(\frac{13\pm\sqrt{57}}2\right)^{(1)},\quad
\left(4+2\cos\frac{2\pi m}{7}\right)^{(2)}
\quad(m=1,2,3).
]
The explicit flag-edge transport and this spectrum are derived in note 06.

## 7. Weighted chain complex and Hodge operators on the bipyramid

Orient edges by
[
e_k=[V_k,V_{k+1}],\quad n_k=[N,V_k],\quad s_k=[S,V_k].
]
Orient faces by
[
U_k=[N,V_k,V_{k+1}],\quad D_k=[S,V_{k+1},V_k].
]
Then
[
\partial_2U_k=e_k-n_{k+1}+n_k,
\qquad
\partial_2D_k=-e_k+s_k-s_{k+1},
]
and \(\partial_1\partial_2=0\). The ranks are 8 and 13, with Betti numbers \((1,0,1)\).

The diagonal edge metric is
[
G_1=\operatorname{diag}\left(
4a^2\sin^2(\pi/7)I_7,
\tfrac{7a^2}{4}I_7,
\tfrac{7a^2}{4}I_7
\right).
]
The conductance-weighted graph Laplacian is
[
L_0=\partial_1G_1^{-1}\partial_1^{\mathsf T}.
]
Writing \(c_E=(4a^2\sin^2(\pi/7))^{-1}\) and \(c_N=4/(7a^2)\), its spectrum is
[
0^{(1)},\quad (4/a^2)^{(1)},\quad (36/(7a^2))^{(1)},
]
and
[
\lambda_m^{(2)},\qquad
\lambda_m=\frac1{a^2}\left[
\frac{\sin^2(m\pi/7)}{\sin^2(\pi/7)}+\frac87
\right],\quad m=1,2,3.
]
This is a weighted graph Laplacian from edge-length conductances, not automatically the intrinsic finite-element Laplace--Beltrami operator.

For a fully specified cochain Hodge model choose
[
H_0=I_9,\quad H_1=G_1^{-1},\quad H_2=I_{14},
quad d_0=\partial_1^{\mathsf T},\quad d_1=\partial_2^{\mathsf T}.
]
Then
[
d_0^*=\partial_1G_1^{-1},\quad d_1^*=G_1\partial_2,
]
and
[
\Delta_1=
\partial_1^{\mathsf T}\partial_1G_1^{-1}
+G_1\partial_2\partial_2^{\mathsf T}.
]
Its harmonic kernel has dimension \(b_1=0\); no full list of its 21 eigenvalues is claimed. An intrinsic piecewise-flat Hodge star requires an additional dual-cell or finite-element prescription.

The north-south involution preserves the metric and exchanges the two apex edge families. An exchange-odd torsion condition is a target for a subsequently defined discrete connection; torsion and curvature have not yet been constructed or proved. Note 07 contains the full weighted chain/cochain specification and a reproducibility checklist.

## 8. Relation to Q6 and epistemic boundaries

The bipyramid is a two-dimensional triangulated sphere with 9 vertices, 21 edges, and 14 faces. Q6 in the broader program is a different complex: the 2-skeleton of the 6-cube, with 64 vertices, 192 edges, 240 squares, and 160 cubes in its cubical cell structure. The bipyramid is therefore a finite geometric/combinatorial comparison object, not a subcomplex or a replacement for Q6.

The following operators must remain distinct:
- the Fano product-incidence Gram (K_{64});
- the unsigned bipyramid incidence Gram (AA^{\mathsf T});
- the weighted bipyramid graph Laplacian (L_0);
- the bipyramid cochain Hodge Laplacians (\Delta_k);
- the Q6 graph Laplacian, Q6 1-form Laplacian, and higher cellular Laplacians.

A valid bridge requires an explicit chain map/intertwiner and compatibility with boundary, metric, and the relevant group actions. Matching dimensions, eigenvalue patterns, or geometric illustrations is not sufficient. In particular, the Singer flag-edge map is only a (C_7)-equivariant set bijection.

## 9. Document map

- [01 — Exact Fano product-incidence spectrum](01_exact_product_incidence_spectrum.md): Fano Gram, zero-trigram extension, 64-state spectrum and exchange decomposition.
- [02 — Cartesian sphere, octants, and hexagram bridge](02_cartesian_sphere_octant_hexagram_bridge.md): spherical sections, secant planes, octant counts, Pappus/Desargues distinctions, hinged cuts.
- [03 — Singer Fourier intertwiner and vesica](03_singer_fourier_intertwiner_vesica.md): real Singer planes, planar projection, barycenter and vesica placement.
- [04 — Double Singer Fourier map](04_double_singer_fourier_64_states.md): tensor Fourier map, nine mixed blocks, rank and exchange symmetry.
- [05 — Neusis heptagon and vesica bipyramid](05_neusis_heptagonal_bipyramid_vesica.md): exact heptagon construction, vesica apices, 9/21/14 combinatorics.
- [06 — Fano flag to bipyramid edge transport](06_fano_flag_bipyramid_edge_transport.md): explicit Singer bijection and bipyramid incidence Gram spectrum.
- [07 — Weighted Hodge model of the bipyramid](07_heptagonal_bipyramid_weighted_hodge_singer.md): oriented boundaries, edge metric, weighted graph Laplacian and cochain Hodge structure.

## 10. Verification status

**Exact by derivation from stated definitions:** vesica chord; cubical norms and Hamming distances; Fano incidence Gram; product spectrum; Singer orbit decomposition; Neusis algebraic obstruction; bipyramid coordinates, edge lengths, Euler characteristic and flag-edge set bijection; bipyramid unsigned incidence Gram spectrum; weighted chain boundaries and weighted graph-Laplacian spectrum.

**Not claimed as independently certified in this dossier:** Lean compilation, CI, an independent numerical matrix audit, the full spectrum of the weighted 1-form Hodge Laplacian, a canonical full \(GL(3,2)\)-equivariant planar vesica realization, or a discrete connection with exchange-odd torsion and curvature.

The next computational audit should build the explicit matrices and check boundary composition, ranks, Singer commutation, the stated spectra, weighted self-adjointness, and Hodge kernel dimensions before any “verified” label is applied.
