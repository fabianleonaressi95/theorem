# Independent metric identification: Jitterbug icosahedron and 600-cell link

## Question

Can the icosahedral checkpoint in the Jitterbug and the vertex link of the
regular 600-cell be constructed independently and then identified metrically?

## Independent constructions

1. **Jitterbug-side reference.** Use the standard 12-vertex regular
   icosahedron in Euclidean three-space, normalized to unit circumradius:
   cyclic coordinate family ((0,\pm1,\pm\varphi)), with cyclic
   permutations, divided by \(\sqrt{1+\varphi^2}\).
   This is the ideal regular icosahedral metric at the Jitterbug checkpoint.
2. **600-cell-side construction.** Generate the 120 unit quaternion vertices
   of the regular 600-cell. Fix one vertex \(q_0\), take its 12 nearest
   neighbours \(q_i\), and project them to the tangent space at \(q_0\):
   \[
   u_i=\frac{q_i-cq_0}{\sqrt{1-c^2}},\qquad c=\frac{\varphi}{2}.
   \]

For adjacent link vertices, \(q_i\cdot q_j=c\), hence
\[
u_i\cdot u_j=\frac{c-c^2}{1-c^2}
=\frac{c}{1+c}=\frac1{\sqrt5}.
\]
The projected vectors have unit norm. Their edge chord on the unit tangent
sphere is therefore
\[
a_0=\sqrt{2-\frac2{\sqrt5}}.
\]

## Metric comparison

The audit constructs both adjacency graphs independently, finds a graph
isomorphism by combinatorial backtracking, and then compares the **full**
12-by-12 Gram matrices under that correspondence. A full Gram match, rather
than matching only edge lengths, is the criterion for congruence up to an
orthogonal transformation. The audit reports the maximum absolute residual.

The standard unit-circumradius icosahedron has edge chord
\[
a_{\rm J}=\sqrt{2-\frac2{\sqrt5}},
\]
so a Jitterbug icosahedron with circumradius \(R_{\rm J}\) has edge length
\[
a_{\rm J}=R_{\rm J}\sqrt{2-\frac2{\sqrt5}}.
\]
The 600-cell tangent-link construction has unit-sphere radius one; the
physical scale remains independent.

## Minkowski/Frolov bridge: deliberately separate

Metric congruence is a Euclidean angular result. It does **not** by itself
produce a spacetime embedding. A possible next step is to place the common
angular metric in the static spherically symmetric Frolov form
\[
ds^2=-\alpha(l)^2c^2dt^2+dl^2+r(l)^2d\Omega_2^2.
\]
For a shell at \(l\), the angular edge length becomes
\[
a(l)=r(l)\sqrt{2-\frac2{\sqrt5}}.
\]
Minkowski space is the flat reference case (\(\alpha=1\), with the usual
spherical radial coordinate and \(r(l)=l\) on a radial half-line).
A wormhole throat requires a separately specified profile, for example
\(r(0)=b\), \(r'(0)=0\), \(r''(0)>0\), and a lapse \(\alpha(l)>0\).
No Jitterbug parameter-to-radial map \(\gamma\mapsto l\), no area function
\(A(\gamma)\), and no physical PSU throat are established here.

## Epistemic status

- **EXACT_GEOMETRIC_IDENTITY (conditional on regular-icosahedron definitions):**
  the standard icosahedron has adjacent unit-vertex dot product
  \(1/\sqrt5\); the tangent-link formula reduces algebraically to the same.
- **NUMERIC_GRAM_CERTIFICATE:** the independently generated coordinate sets
  have a graph-isomorphism correspondence and matching full Gram matrices
  to the reported floating-point tolerance.
- **OPEN:** an exact symbolic permutation-level Gram certificate, the actual
  rigid-body pose/hinge correspondence for Gray's moving Jitterbug, a
  continuous Jitterbug area/radius law, and a Minkowski/Frolov/PSU embedding.

The result identifies the **ideal regular icosahedral metric**, not the whole
Jitterbug mechanism with the 600-cell and not a physical wormhole.
