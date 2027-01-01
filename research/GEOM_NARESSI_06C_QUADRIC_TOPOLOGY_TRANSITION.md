# GEOM-NARESSI-06C — Topology change across the fixed conic at infinity

**Parent:** PR #2028, GEOM-NARESSI-06.  
**Family:** \(Q_u: XZ-Y^2-uW^2=0\subset\mathbb{RP}^3\).  
**Status:** exact classification of the smooth real fibres and the singular transition.

## 1. Adapted coordinates and fixed boundary

Put
\[
A=\frac{X+Z}{2},\qquad B=\frac{X-Z}{2}.
\]
Then \(XZ=A^2-B^2\), and
\[
Q_u:\quad A^2-B^2-Y^2-uW^2=0.
\]
The hyperplane section at infinity is independent of \(u\):
\[
C=Q_u\cap\{W=0\}:\quad A^2-B^2-Y^2=0.
\]
In particular, the projective boundary conic is fixed throughout the family.

The gradient of the defining polynomial is
\[
(2A,-2B,-2Y,-2uW).
\]
For \(u\ne0\), it has no projective zero on \(Q_u\), so \(Q_u\) is smooth. For \(u=0\), the unique singular point is
\[
P_0=[A:B:Y:W]=[0:0:0:1],
\]
an ordinary quadratic cone vertex. This is the only singular parameter.

## 2. Positive side: a sphere with two hemispheres

Suppose \(u>0\). On \(Q_u(\mathbb R)\), \(A\ne0\): if \(A=0\), then \(B=Y=W=0\), impossible in projective space. Thus every real projective point has a unique representative with \(A=1\). The equation becomes
\[
B^2+Y^2+uW^2=1.
\]
The map
\[
[A:B:Y:W]\longmapsto(B,Y,\sqrt u W)
\]
is a diffeomorphism
\[
Q_u(\mathbb R)\cong S^2.
\]
The fixed conic \(C\) becomes the equator \(z=0\), and its complement consists of exactly two open disks, distinguished by the globally well-defined sign of \(W\) in the normalization \(A=1\). Their closures are hemispheres with common boundary \(C\).

Consequently, on the positive side there is a genuine global decomposition into two sides of the boundary. The induced boundary orientations of the two closed hemispheres are opposite.

## 3. Negative side: a torus and a nonseparating boundary circle

Suppose \(u<0\), and write \(v=-u>0\). The equation becomes
\[
A^2+vW^2=B^2+Y^2.
\]
Normalize both nonzero pairs to unit length:
\[
(A,\sqrt v W)=(\cos\alpha,\sin\alpha),\qquad
(B,Y)=(\cos\beta,\sin\beta).
\]
The projective sign identifies
\[
(\alpha,\beta)\sim(\alpha+\pi,\beta+\pi).
\]
Hence
\[
Q_u(\mathbb R)\cong(S^1\times S^1)/\langle(\alpha,\beta)\mapsto(\alpha+\pi,\beta+\pi)\rangle\cong T^2.
\]
The fixed conic \(C\) is \(W=0\), equivalently \(\sin\alpha=0\). The two preimage circles \(\alpha=0\) and \(\alpha=\pi\) are identified by the projective sign relation, so \(C\) is one embedded circle in the torus.

Its complement is connected: in the covering torus, the two open bands \(0<\alpha<\pi\) and \(\pi<\alpha<2\pi\) are exchanged by the projective identification. Thus \(C\) is nonseparating. There is no global projectively well-defined sign of \(W\) on this fibre, because changing the homogeneous representative reverses that sign and no global normalization \(A=1\) exists.

## 4. The transition at zero

At \(u=0\),
\[
A^2=B^2+Y^2,
\]
independently of \(W\). This is the projective cone over \(C\), with vertex \(P_0\). The smooth real fibres therefore have different topological types:
\[
Q_u(\mathbb R)\cong
\begin{cases}
T^2,&u<0,\\
S^2,&u>0.
\end{cases}
\]
Their Euler characteristics are respectively \(0\) and \(2\). They cannot be diffeomorphic, and no smooth proper trivialization of the family can cross \(u=0\). The transition is a real nodal/conical surgery: the singular member is precisely where the topology can change.

This is consistent with the standard classification of smooth real quadrics: signature \((2,2)\) gives a torus, while signature \((3,1)\) (up to reversing all signs) gives a sphere. See the references below.

## 5. What transports, and what does not

There are three different statements, which must not be conflated.

1. **Boundary projective incidence transports exactly across all \(u\).** The conic \(C\), any six fixed points on it, their Pascal line, and the dual Brianchon configuration are independent of \(u\).
2. **The boundary chirotope transports exactly.** For fixed ordered representatives \(p_i=(A_i,B_i,Y_i)\) on \(C\), every determinant \(\det(p_i,p_j,p_k)\) is independent of \(u\). Its sign is unchanged unless the chosen representatives or ordering are changed.
3. **A global positive/negative side decomposition does not transport across zero.** For \(u>0\), \(C\) separates the sphere into two disks and \(W\) has a global sign after normalizing \(A=1\). For \(u<0\), \(C\) is nonseparating in the torus and there is no globally defined projective sign of \(W\). At \(u=0\), the fibre is singular.

On each of the intervals \((-∞,0)\) and \((0,+\u221e)\), the smooth projective family is proper and has no critical points, so its fibres are smoothly locally trivial. An orientation of one fibre can therefore be transported along either interval. There is no canonical transport *through* the singular member, and the two sides have different topology.

## 6. Relation to the two lifted celestial conic circles

The split lift \(\pi^{-1}(C)=C_+\sqcup C_-\subset S^2\) from dossier 06B is the antipodal double cover of the boundary conic in its three-dimensional direction space. It is not the same object as the two hemispherical regions of \(Q_u(\mathbb R)\) for \(u>0\).

- \(C_+\) and \(C_-\) are two disjoint lifted copies of the *boundary conic* in the celestial direction sphere.
- For \(u>0\), the *surface fibre* is one sphere, and the fixed boundary conic is one equator separating two hemispheres.
- For \(u<0\), the surface fibre is a torus and the same boundary conic is a nonseparating circle.

This distinction is essential: it prevents identifying the antipodal cover of directions with the two sides of a hypersurface in a quadric.

## 7. Epistemic register

- **PROVED:** smoothness for \(u\ne0\), unique cone vertex at \(u=0\), sphere/torus classifications, separating versus nonseparating character of \(C\), and fixedness of the boundary conic.
- **EXACT_CERTIFICATE:** companion rational/algebraic regression verifies the defining identities, the singular-point equations, the two parametrizations and the boundary restriction.
- **OPEN:** a canonical choice of orientation of the E–N–Z frame and its induced chirotope; a physically meaningful assignment of the sign of \(u\); any identification with positive/negative energy, time reversal, eye exchange, Q6 or Majorana sectors. None follows from the topology alone.

## 8. References

- F. Mangolte, *Real Algebraic Varieties*, Chapter 4, Proposition 4.4.10: real loci of the quadric sphere \(Q_{3,1}\) and quadric torus \(Q_{2,2}\).
- I. Cheltsov, F. Mangolte, E. Yasinsky, S. Zimmermann, *Real rational surfaces*, §2.B: signatures \((3,1)\) and \((2,2)\), and sphere/torus topology.
- R. Hartley and A. Zisserman, *Multiple View Geometry in Computer Vision*, classification of real projective quadrics by rank and signature.

The central conclusion is not that the boundary conic disappears or changes: it remains fixed. What changes is its embedding in the real quadric fibre — separating on the sphere, nonseparating on the torus. This is the precise topological obstruction to carrying a global two-side interpretation through the singular parameter.
