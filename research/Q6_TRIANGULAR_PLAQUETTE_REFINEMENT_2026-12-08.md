# Q6: diagonal triangulation of the cubical plaquettes

**Status:** exact finite-combinatorial refinement of the Q6 square 2-skeleton. It is not yet a new dynamical model, a continuum limit, a horizon model, or a PSU/Weitzenbock coupling.

## 1. Geometric refinement

The cubical Q6 complex has 64 vertices, 192 edges, 240 square faces and 160 elementary 3-cubes. Each square is split along one of its two diagonals into two triangles:
\[
N_2^{\triangle}=2(240)=480,\qquad
N_1^{\rm refined}=192+240=432.
\]
For a Euclidean square of side \(a\), the diagonal length is
\[
d=a\sqrt{2},\qquad
A_{\square}=a^2=2\left(\frac{a^2}{2}\right).
\]
This metric identity assumes a square with equal perpendicular sides. The combinatorial Q6 complex alone does not assign physical lengths or a metric.

## 2. Incidence matrices and exact ranks

Let \(\partial_2^\triangle\) be the triangle-to-edge boundary matrix (480 by 432), and let \(\partial_3^\triangle\) encode each original cube boundary as its twelve boundary triangles (160 by 480). Over GF(2), the implementation verifies
\[
\partial_3^\triangle\partial_2^\triangle=0,
\]
and
\[
\operatorname{rank}\partial_2^\triangle=369,\qquad
\operatorname{rank}\partial_3^\triangle=111.
\]
Consequently,
\[
\dim\ker\partial_3^\triangle=480-111=369
=\operatorname{rank}\partial_2^\triangle,
\]
so \(\operatorname{im}\partial_2^\triangle=\ker\partial_3^\triangle\) for this finite complex.

The rank 369 is larger than the cubical rank 129 because each of the 240 new diagonals adds one edge and one independent triangle-boundary degree of freedom. These are subdivision variables, not 240 additional physical Z2 bits.

## 3. Diagonal independence and holonomy reconstruction

Each square can choose either diagonal. The implementation tests both uniform choices and a mixed choice on all 240 faces. The two triangles share their diagonal; in the product of their Z2 holonomies that diagonal occurs twice and cancels:
\[
W_f=W_{f,1}W_{f,2}.
\]
The diagonal link is *derived* as the product along a boundary two-edge path. Therefore the triangle holonomies reconstruct the original square holonomy exactly. No independent diagonal degree of freedom is introduced.

This establishes combinatorial/rank invariance under the tested diagonal assignments. It does not establish invariance of a metric action or a continuum observable: those require lengths, orientations, weights and a specified transport/connection.

## 4. Scope and next steps

**Exact:** counts 240→480, 192→432 edges, GF(2) chain identity, ranks 369 and 111, and reconstruction of all 240 square holonomies for either/mixed diagonal choices.

**Not established:** a unique metric on Q6, a physical meaning for \(\sqrt2\) beyond the Euclidean square diagonal, a triangle-level Ising action, a Bekenstein-Hawking area law, or a map to Weitzenbock torsion.

Next, define a diagonal-independent triangle action by requiring its two-triangle composition to equal the square plaquette observable, then test whether the action and correlation functions are invariant under local diagonal flips. Only after that should a continuum tetrad/teleparallel comparison be attempted.
