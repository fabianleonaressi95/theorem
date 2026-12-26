# Fano–Frolov–Q6: discrete–continuous bridge

**Status: CONDITIONAL / OPEN.** This document fixes the definitions and separates exact finite combinatorics from geometric hypotheses and research conjectures. It does not claim that a universal representation theorem has been proved.

## 1. Scope and terminology

The proposed architecture has four distinct layers:

1. **Fano incidence:** the finite projective plane (PG(2,2)), with seven points and seven lines.
2. **Q6 state space:** (V_6=\\mathbb F_2^3\\oplus\\mathbb F_2^3\\cong\\mathbb F_2^6), with 64 states. One copy of \\(\\mathbb F_2^3\\) contains a canonical copy of the seven nonzero Fano points.
3. **Frolov-type two-sheet geometry:** a continuous family of spherical sections with a throat, described here only through an explicitly stated warped-product spatial ansatz.
4. **Triangle/spiral dynamics:** labelled triangles, vector increments, and optional Tree Grid / Kristall propagation rules. These require additional definitions before any global theorem can be claimed.

The phrase “Fano triangle” below means a 3-element **incidence block**. It does not mean that a Fano line is literally a Euclidean straight line or a geodesic segment on a sphere.

## 2. Exact finite Fano plane

Let \\(W=\\mathbb F_2^3\\). The point set is
\\[
P=W\\setminus\\{0\\},\\qquad |P|=7.
\\]
For distinct nonzero \\(p,q\\in W\\), define
\\[
L(p,q)=\\{p,q,p+q\\}.
\\]
Since the field has characteristic two, this is a 3-element set. The seven distinct blocks form \\(PG(2,2)\\). Its exact incidence properties are:

- seven points and seven lines;
- three points on every line;
- three lines through every point;
- every pair of distinct points lies on exactly one line.

The standalone Lean file in `formalization/FanoFrolov/FanoIncidence.lean` encodes the seven blocks explicitly and asks Lean to decide these finite assertions.

## 3. Canonical Fano subspace inside Q6

Write
\\[
V_6=\\mathbb F_2^3\\oplus\\mathbb F_2^3.
\\]
The left coordinate subspace
\\[
U_L=\\mathbb F_2^3\\oplus\\{0\\}
\\]
has eight elements. Its seven nonzero elements are exactly a copy of the Fano point set. The Fano blocks are triples \\(p,q,p+q\\) inside this subspace.

This is an exact algebraic inclusion. It does **not** identify Fano lines with 1-cells, square faces, or 2-cells of the cubical 2-skeleton of Q6. The Fano incidence structure is a separate hypergraph carried by a subset of Q6's vertices.

## 4. Continuous two-sheet model

For the bridge, assume a spatial warped-product manifold
\\[
M=\\mathbb R_l\\times S^2,\\qquad
h=dl^2+r(l)^2g_{S^2},
\\]
where \\(r:\\mathbb R\\to(0,\\infty)\\) is smooth and even. If \\(l=0\\) is a throat, additionally assume it is a minimum of \\(r\\); evenness gives \\(r'(0)=0\\). The throat radius is \\(b=r(0)>0\\).

This is a **spatial ansatz**, not a claim that it is the full Lorentzian Frolov spacetime metric. A specific Frolov solution must supply its lapse, matter content, field equations, and its own function \\(r(l)\\). Those data are not inferred here.

Choose seven distinct directions \\(n_p\\in S^2\\), one for each Fano point. On the two labelled sheets define
\\[
X_{\\varepsilon,p}(l)=\\varepsilon r(l)n_p,
\\qquad \\varepsilon\\in\\{+1,-1\\}.
\\]
The sheet-exchange/antipodal involution is
\\[
J(l,\\varepsilon,p)=(-l,-\\varepsilon,p).
\\]
Because \\(r\\) is even,
\\[
X_{-\\varepsilon,p}(-l)=-X_{\\varepsilon,p}(l).
\\]
Thus the involution is represented by the antipodal map on each spherical section while exchanging the sheet label.

For a Fano block \\(B=\\{p,q,s\\}\\), define its geometric realization as the **labelled geodesic triangle** with vertices \\(X_{\\varepsilon,p},X_{\\varepsilon,q},X_{\\varepsilon,s}\\), whenever the three directions are pairwise non-antipodal and not on one great circle. Its sides are the shorter great-circle arcs. This realization is allowed to have intersections with other triangles. No claim of a non-overlapping spherical tessellation is made.

For directions with angular separation \\(\\theta_{pq}=\\arccos(n_p\\cdot n_q)\\in(0,\\pi)\\), the section length is
\\[
d_{pq}(l)=r(l)\\theta_{pq}.
\\]
The area of a fixed geodesic triangle scales as
\\[
A_B(l)=r(l)^2 A_B(1),
\\]
where \\(A_B(1)\\) is its unit-sphere area. The antipodal map preserves lengths and areas but reverses the orientation of \\(S^2\\) (its degree is \\(-1\\)). Therefore the induced oriented triangle is sent to the oppositely oriented triangle.

### Realization caveat

The seven directions \\(n_p\\) are choices, not canonical data supplied by the abstract Fano plane. There is no faithful realization of the Fano projective plane as an ordinary real projective plane with seven points and seven straight lines. Here only the **incidence labels** are Fano; the spherical triangles are a geometric realization of a labelled 3-uniform hypergraph. The icosahedron's 12 vertices and 20 faces are a different structure. A map between the icosahedral triangulation and the seven Fano blocks must be separately defined and checked; it must not be assumed from matching pictures.

## 5. Conditional compatibility theorem

**Theorem (two-sheet scaling and incidence compatibility).** Assume:

1. \\(r\\) is smooth, positive, and even;
2. \\(n:P\\to S^2\\) is injective;
3. every Fano block maps to three pairwise non-antipodal directions not lying on a common great circle.

Then the labelled Fano incidence hypergraph has a two-sheet family of nondegenerate spherical geodesic-triangle realizations. The sheet-exchange map \\(J(l,\\varepsilon,p)=(-l,-\\varepsilon,p)\\) maps each labelled triangle to its antipodal image, preserves its side lengths and area, and reverses its orientation. On each fixed sheet, side lengths scale linearly with \\(r(l)\\), and triangle areas scale quadratically with \\(r(l)\\).

**Proof sketch.** The finite incidence assertions follow from the Fano block system. Injectivity and the nondegeneracy assumption give seven well-defined labelled vertices and nondegenerate geodesic triangles. The induced metric on a spherical section is \\(r(l)^2g_{S^2}\\), so lengths and areas scale by \\(r(l)\\) and \\(r(l)^2\\), respectively. Evenness of \\(r\\) gives the displayed antipodal identity. The antipodal map of \\(S^2\\) has degree \\(-1\\), hence reverses orientation. \\(\\square\\)

The theorem is conditional on a chosen direction map. It does not establish a canonical Fano embedding, a Frolov field-equation solution, or a universal representation theorem.

## 6. Triangles, vectors, and spirals

For any ordered sequence of points \\(Y_k\\) in a common Euclidean chart, define
\\[
v_k=Y_{k+1}-Y_k,\\qquad
\\rho_k=\\frac{\\|v_{k+1}\\|}{\\|v_k\\|}
\\quad (v_k\\ne0).
\\]
This gives a vector sequence and scale ratios. It is a definition, not yet a dynamical law. On a sphere, differences of embedded position vectors are chord vectors; intrinsic alternatives are tangent vectors obtained with the logarithm map or parallel transport. A future specification must choose one convention and state how it behaves under sheet exchange.

The classical Theodorus construction is a special right-triangle chain: starting with a unit segment, each new right triangle has one leg of length 1 and the preceding hypotenuse as its other leg. The successive hypotenuse lengths are \\(\\sqrt{2},\\sqrt{3},\\ldots\\). More general choices of leg lengths and angles produce other chains, but do not automatically inherit the Theodorus square-root law.

“Tree Grid” and “Kristall spiral” remain programme names until their vertices, adjacency rules, transition maps, and invariants are specified. The intended research question is whether they can be modelled as different propagation rules on the same labelled triangle data.

## 7. Rotational representation: the discrete–continuous bridge

The basic exact fact is that every nonzero vector in Euclidean three-space separates into a radial magnitude and a direction:
\\[
v\\in\\mathbb R^3\\setminus\\{0\\}
\\quad\\Longrightarrow\\quad
v=\\rho n,\\qquad \\rho=\\|v\\|>0,\\quad n=\\frac{v}{\\|v\\|}\\in S^2.
\\]
The zero vector is treated separately. Thus \\(\\mathbb R^3\\) is the cone on the direction sphere, with the origin as its cone point.

The rotation group \\(SO(3)\\) acts transitively on \\(S^2\\): for every unit direction \\(n\\), there exists a rotation \\(R\\in SO(3)\\) such that
\\[
n=R e_3.
\\]
The stabilizer of \\(e_3\\) is isomorphic to \\(SO(2)\\). Consequently:

- a circle is an orbit of a fixed vector under a one-parameter planar rotation subgroup;
- the sphere is the orbit of a fixed unit vector under all of \\(SO(3)\\);
- a nonzero vector is specified by its radius together with a point of the sphere;
- a finite vector configuration can be encoded by radial data and directions, while its mutual geometry is additionally determined by relations such as dot products and orientation.

For a finite family, write
\\[
v_i=\\rho_i R_i e_3,\\qquad \\rho_i>0,\\quad R_i\\in SO(3).
\\]
For a parameterized family, the analogous description is a radial function and a direction map, for example
\\[
\\gamma(t)=\\rho(t)n(t),\\qquad n(t)\\in S^2.
\\]
A surface can similarly be described by \\(X(s,t)=\\rho(s,t)n(s,t)\\), wherever the chosen coordinates and radial representation are valid.

**Important distinction.** Independent rotations \\(R_i\\) encode individual directions but do not preserve the mutual angles of an original configuration. A single common rotation preserves all dot products and orientation. Therefore the representation of vectors by rotations is exact, whereas preservation of a configuration's relational geometry requires explicit constraints on the family of rotations and radial factors.

### Discrete–continuous principle (research formulation)

A finite incidence structure such as Fano or a finite state structure such as Q6 supplies discrete labels and relations. A realization map assigns directions, radii, or points in a continuous geometric space to those labels. Varying the realization map can generate different metric triangles and spiral trajectories while leaving the abstract incidence data unchanged.

The intended diagram is
\\[
\\text{Fano / Q6 labels}
\\longrightarrow
\\text{realization in }\\mathbb R^3
\\longleftrightarrow
\\text{directions }S^2\\text{ and rotations }SO(3)
\\longrightarrow
\\text{triangles, spirals, Tree Grid / Kristall}.
\\]
This is a framework for constructing and comparing realizations, not a theorem that every mathematical object embeds faithfully in a sphere or in Q6. A universal representation claim would require specifying the category of objects, the allowed maps, and the structure that must be preserved (incidence, metric, topology, orientation, or some declared combination).

**Proposed theorem target.** Fix a finite labelled incidence structure (K), a target geometric space (M), and a class of admissible realization maps (f:K\to M). Prove that (i) each admissible map induces a geometric realization of the labelled data; (ii) a specified deformation family (f_t) preserves the chosen combinatorial invariants; and (iii) the induced vector/triangle/spiral data vary continuously with (t). The theorem's hypotheses must state which metric or topological invariants, if any, are preserved.

## 8. Orientation, chains, and Hodge operators

If the labelled triangles are made into an abstract simplicial or cellular complex, their oriented boundaries must be defined before constructing boundary matrices. For an oriented triangle \\([a,b,c]\\),
\\[
\\partial_2[a,b,c]=[b,c]-[a,c]+[a,b].
\\]
The identity \\(\\partial_1\\partial_2=0\\) is then a chain-complex property. The Fano blocks by themselves form a hypergraph, not automatically a simplicial complex with all the required faces and a chosen orientation. A future chain model must explicitly include its vertices, edges, 2-cells, orientations, and any identifications.

Only after those data are fixed should one define incidence matrices, adjoints, Laplacians, Hodge decomposition, or a discrete Weitzenböck identity. The sign reversal under antipodality must be implemented as a chain map or chain anti-map according to the chosen orientation convention; this is not silently assumed.

## 9. Epistemic ledger

| Claim | Status |
|---|---|
| Fano has 7 points, 7 blocks, 3 points per block, unique block through each pair | **PROVED** by finite incidence construction; Lean file provided |
| Seven nonzero vectors in \\(\\mathbb F_2^3\\) sit in the left 3-dimensional subspace of Q6 | **PROVED** algebraically |
| Length/area scaling in the warped spherical ansatz | **PROVED** under the stated assumptions |
| Antipodal sheet exchange for even \\(r\\) | **PROVED** under the stated definitions |
| Every nonzero vector in a real normed space has radial-direction decomposition | **PROVED**; standalone Lean file added (execution pending) |
| \\(SO(3)\\) acts transitively on \\(S^2\\) | **PROVED** |
| A specific Frolov spacetime realizes the ansatz | **OPEN** until its exact metric and hypotheses are fixed |
| Canonical Fano-to-icosahedron correspondence | **OPEN** |
| Tree Grid / Kristall are equivalent propagation laws | **OPEN** |
| Universal representation of arbitrary mathematical objects | **OPEN** and requires a precise category of objects and a faithful encoding theorem |

## 10. Lean radial decomposition

The standalone file `formalization/FanoFrolov/RadialDirection.lean` proves, for every nonzero vector in a real normed space, the exact decomposition
\\[
v=\\|v\\|\\,n(v),\\qquad n(v)=\\|v\\|^{-1}v,\\qquad \\|n(v)\\|=1.
\\]
It also proves positivity of the radial factor. The result is stronger than the three-dimensional instance and gives the algebraic core of the direction-sphere picture. The zero vector is excluded from the direction map and handled separately. The file does not yet formalize the transitive action of \\(SO(3)\\) on \\(S^2\\), nor a faithful embedding theorem for arbitrary discrete structures.

## 11. Verification protocol

From the repository root:

```sh
lake env lean formalization/FanoFrolov/FanoIncidence.lean
lake env lean formalization/FanoFrolov/RadialDirection.lean
```

Both Lean files are intended to be self-contained relative to Mathlib and contain no project-local imports and no `sorry`. The new radial-decomposition file has been committed, but no successful Lean run or CI result is claimed until the commands are actually executed in the target environment.
