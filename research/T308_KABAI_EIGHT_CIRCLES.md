# T308 — Kabai's eight circles, tetrahedral sections, and the In2Infinity / S4 bridge

**Status:** exact certificate for an explicit tetrahedral candidate model; identification with Kabai's Wolfram notebook remains **CONDITIONAL**. No continuous Jitterbug motion or physical interpretation is claimed.

## 1. Source and motivation

Sándor Kabai's Wolfram Community post *Eight circles of the sphere* (20 September 2023) contains four renderings and a Wolfram Cloud notebook link. The third rendering visibly emphasizes four red points and a family of eight circular curves. Gianluca Gorni correctly notes that the displayed circles are not necessarily great circles.

Sources:
- https://community.wolfram.com/t/eight-circles-of-the-sphere/22848
- https://www.wolframcloud.com/obj/c9fd2b1f-6e82-4045-a4cb-d76873860326

The Cloud page is not exposing its source code in the accessible text. Accordingly, this record does **not** claim that the coordinates below have been extracted from Kabai's notebook. It formalizes a clean exact candidate compatible with a tetrahedral four-point incidence pattern and eight sphere sections.

## 2. Exact candidate geometry

Let
\[
v_1=(1,1,1),\quad v_2=(1,-1,-1),\quad
v_3=(-1,1,-1),\quad v_4=(-1,-1,1).
\]
Then
\[
\|v_i\|^2=3,\qquad v_i\cdot v_j=-1\;(i\ne j),
\qquad \sum_i v_i=0.
\]
These are the vertices of a regular tetrahedron on the sphere
\[
S^2_{\sqrt3}=\{x\in\mathbb R^3:\|x\|^2=3\}.
\]

For each of the four normals and each sign define
\[
C_i^\varepsilon
=\{x:\|x\|^2=3,\;v_i\cdot x=\varepsilon\},
\qquad \varepsilon\in\{-1,+1\}.
\]
This gives exactly eight plane/sphere sections. Since \(\|v_i\|=\sqrt3\), the squared distance of each plane from the origin is
\[
d^2=\frac{1}{3}.
\]
The squared radius of every circle is therefore
\[
r^2=3-\frac13=\boxed{\frac83}.
\]
After normalizing the ambient sphere to unit radius, the circle-radius square becomes \(8/9\). None of these eight circles is a great circle: their planes do not pass through the origin.

### Incidence

For a tetrahedron vertex \(v_j\), the inner products are 3 for \(i=j\) and -1 for the other three indices. Hence each \(v_j\) lies on exactly the three circles
\[
C_i^{-},\quad i\ne j.
\]
Likewise, each antipodal vertex \(-v_j\) lies on exactly the three circles \(C_i^{+}\), for \(i\ne j\).

Thus the eight curves split into four face circles and their four antipodal partners. This is a particularly economical exact model for the four highlighted nodes and the eight curves in the Wolfram rendering, but visual compatibility is not a source-coordinate proof.

## 3. Exact S4 action and the T306 bridge

Every permutation \(\sigma\in S_4\) of the tetrahedron vertices determines a unique linear map \(Q_\sigma\) with
\[
Q_\sigma v_i=v_{\sigma(i)}.
\]
The Gram matrix is invariant under every permutation, so
\[
Q_\sigma^TQ_\sigma=I,\qquad
\det Q_\sigma=\operatorname{sgn}(\sigma).
\]
Consequently the sign-twisted map
\[
\boxed{\rho(\sigma)=\operatorname{sgn}(\sigma)Q_\sigma\in SO(3)}
\]
is a proper-rotation representation of \(S_4\).

It preserves the eight-circle family: \(\rho(\sigma)v_i=
\operatorname{sgn}(\sigma)v_{\sigma(i)}\), and both offsets \(+1\) and \(-1\) occur for every normal. The sign twist therefore only exchanges the two members of each antipodal pair.

This is the precise algebraic bridge to the local \(S_4\to SO(3)\) construction recorded in T306. It does **not** yet identify the Wolfram notebook's actual moving frames with the T306 frames. That requires matching the original curve coordinates and reference frames.

The audit exhausts all 24 permutations using rational arithmetic and checks orthogonality, determinant, the sign-twisted proper rotation, and closure of the circle family.

## 4. How this connects to In2Infinity

The connection is structural and deliberately bounded:

- T154 records the In2Infinity five-form sequence \(O\to I\to C\to S\to RC\), its coordinate audits, and the IN/MID/OUT sphere conventions.
- T257-GEO and T301 extend that static polyhedral atlas and keep the continuous five-stage motion open.
- T306 constructs the local \(S_4\to SO(3)\) action used here.
- T1658 independently constructs a Jessen-vertex-centred equal-sphere intersection (a Vesica) with radius \(\sqrt{15}/2\); that is a different sphere-pair construction and is not identified with the eight circles here.

The tetrahedral eight-circle model is an **incidence-and-section layer** that can sit beside the In2Infinity polyhedral atlas. It is not one of the five named solids and does not prove that the Extended Jitterbug passes through this circle arrangement. In particular, the eight section circles must not be conflated with the IN/MID/OUT spheres: the former are 2D sections of one sphere; the latter are concentric sphere levels associated with a polyhedron.

## 5. Q6, Vesica, and Dirichlet boundaries

The local \(S_4\) representation is a candidate interface to the two independently tagged Fano channels in Q6. The current record proves only the local finite-dimensional \(S_4\) action. It does not prove:
- a global \(GL(3,2)\) action by spatial rotations;
- a Q6 two-channel intertwiner;
- an Anti-Twin/Möbius/600-cell equivariance;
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
| Tetrahedron Gram matrix and four antipodal vertices | EXACT_CERTIFICATE |
| Eight exact plane/sphere sections and r^2=8/3 | EXACT_CERTIFICATE |
| Three-circle incidence at each tetra vertex and antipode | EXACT_CERTIFICATE |
| All 24 S4 actions, Q_sigma in O(3), rho_sigma in SO(3) | EXACT_CERTIFICATE |
| Invariance of the eight-circle family under the T306-style sign-twisted action | EXACT_CERTIFICATE |
| Identification with Kabai's exact notebook coordinates | CONDITIONAL |
| Identification with the actual T306 moving frames | CONDITIONAL |
| Continuous Extended Jitterbug realization | OPEN |
| Q6 two-channel / Anti-Twin / 600-cell global bridge | OPEN |
| Dirichlet/FEM convergence from circle sampling | OPEN |

No item is promoted to PROVED in this module.
