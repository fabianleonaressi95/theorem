# Explicit soccer-ball embedding into the continuous six-cube

## Construction

Let (P\subset\mathbb R^3) be the complete polyhedral boundary of the
regular truncated icosahedron. Let
[
R=\max\{|x|,|y|,|z|: (x,y,z)\in P\},\qquad
s=\frac{1}{2\sqrt2 R}.
]
Define
[
F(x,y,z)=\left(
\frac12+sx,\frac12+sy,\frac12+sz,
\frac12+sx,\frac12+sy,\frac12+sz
\right).
]
Every coordinate lies in ([0,1]). For any (p,q\in\mathbb R^3),
[
\|F(p)-F(q)\|^2
=2s^2\|p-q\|^2
=\frac{1}{4R^2}\|p-q\|^2.
]
Thus (F) is injective, has rank three, and is a similarity with length
scale (1/(2R)). It preserves all angles, including the intrinsic
(12^\circ=\pi/15) Regge defect at each soccer-ball vertex.

This gives an explicit embedding (and hence immersion) of the entire
pentagon-hexagon polyhedral sphere into the continuous ambient cube
([0,1]^6).

## Crucial distinction

The target is the continuous six-cube, which is the ambient space refined by
the nonperiodic cubical complexes (K_n). The image is **not** contained in
the finite Q6 graph (64 binary vertices), nor is it claimed to be a
subcomplex of the Q6 cubical 2-skeleton. In particular this is not yet a
cellular map into Q6 cells.

The construction resolves the topological/ambient-space embedding step
without pretending to solve the discrete cellular approximation or bundle
transport step.

## Next mathematical obligations

1. Construct a compatible cubical or simplicial approximation in a chosen
   (K_n), with explicit control of injectivity and face incidence.
2. Define a bundle map and a representation/transport rule from the
   surface's intrinsic SO(2) Levi-Civita/Regge connection to the Q6 SO(3)
   fibre connection.
3. Compare loop holonomies and curvature actions after fixing basepoints,
   orientation conventions, and face fillings.

## Epistemic status

- Explicit similarity into ([0,1]^6): exact mathematical construction.
- Coordinate bounds, edge ratios, and angle preservation in the implementation:
  NUMERIC checks.
- Cellular embedding into a finite (K_n): OPEN.
- SO(2)-to-Q6-SO(3) connection transfer: OPEN.
- Any explanation of the strict-interior Q6 Weitzenböck residual by the
  soccer-ball (12^\circ) defect: OPEN.
