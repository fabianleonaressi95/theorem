# SO(3) lift of the soccer-ball Regge holonomy

## Face-dual connection

The truncated icosahedron has 32 polygonal faces and 90 shared edges. Its
face-dual graph therefore has 32 nodes and 90 links. Associate to each face
its outward unit normal (n_f\in S^2\).

For adjacent faces (f,g), define (U_{g\leftarrow f}\in SO(3)) as the
shortest rotation carrying (n_f\) to (n_g\). The reverse link is its
transpose. This gives a concrete SO(3) connection on the face-dual graph.

At a primal vertex (v), exactly three faces meet. Order their normals
cyclically around the radial direction and multiply the three transports
around the corresponding dual triangular loop:
[
H_v=U_{f_0\leftarrow f_2}
U_{f_2\leftarrow f_1}
U_{f_1\leftarrow f_0}.
]
The product fixes the initial face normal. Its rotation angle is the
spherical excess of the triangle of face normals, which equals the
intrinsic angle defect of the polyhedral vertex. For the regular soccer
ball this is (delta_v=\pi/15=12^\circ\).

## Relation to SO(2)

An oriented tangent-plane rotation (R(\delta)\in SO(2)) lifts to the
SO(3) rotation about the chosen oriented normal axis:
[
\rho(R(\delta))=
\begin{pmatrix}
\cos\delta&-\sin\delta&0\\
\sin\delta&\cos\delta&0\\
0&0&1
\end{pmatrix}.
]
This is an injective group homomorphism (SO(2)\hookrightarrow SO(3)).
The dual-graph construction realizes the same conjugacy class of local
holonomy using the actual face normals rather than an arbitrary fixed axis.

## What this achieves

- It constructs explicit SO(3) link transports on the soccer-ball face-dual graph.
- It computes one dual triangular holonomy around each of the 60 primal
  vertices and tests its rotation angle against (\pi/15\).
- It gives a natural candidate for transporting the intrinsic Regge
  holonomy through the already constructed surface embedding.

## What it does not yet achieve

The connection is defined on the soccer-ball face-dual graph, not on every
edge of the ambient six-dimensional Freudenthal refinement. It is therefore
not yet the Q6 ambient gauge field used by the discrete Weitzenboeck audit.
Extending it to the ambient refined complex while preserving the surface
holonomies is the next task. No equality with the strict-interior Q6
Weitzenboeck residual is claimed.

## Epistemic status

- SO(2) to SO(3) group embedding: exact.
- Face-dual link matrices and holonomy angle checks: NUMERIC.
- Ambient Q6 connection extension and operator comparison: OPEN.
