# T172 — Bell twins, the octahedral sign quotient, and the Q6 configuration graph

**Status:** the finite combinatorial correspondence, local tetrahedron, and three-vector quantum elliptope are proved below. The Q6 counts and the coupled-transition quotient are exact. Identification with the *physical* Jitterbug configuration space, and any equality between its mechanical connection and the octahedral normal connection, remain **OPEN**.

**Scope warning:** this theorem formalizes the breakfast–lunch–dinner twin scenario of Giacosa (arXiv:2609.14436). It does not claim that a Bell scenario is itself a six-qubit quantum system, nor that all 64 deterministic assignments are quantum states. The 64 vertices are classical deterministic assignments in a six-bit configuration graph.

## 1. Three questions and two twins

Let the three questions be indexed by \(i=1,2,3\) (breakfast, lunch, dinner). A deterministic response profile is
\[
c=(c_1,c_2,c_3)\in\{\pm1\}^3.
\]
For perfectly correlated twins, both parties return the same answer to the same question:
\[
A_i=B_i=c_i.
\]
The three mixed moments for a deterministic profile are
\[
\pi(c)=(X,Y,Z)=(c_1c_2,c_1c_3,c_2c_3).
\]
They obey
\[
XYZ=c_1^2c_2^2c_3^2=1.
\]
Thus the image consists of precisely four points:
\[
v_1=(1,1,1),\quad v_2=(1,-1,-1),\quad
v_3=(-1,1,-1),\quad v_4=(-1,-1,1).
\]
Each point has exactly two preimages, \(c\) and \(-c\), because \(\pi(c)=\pi(-c)\). Conversely, if \(\pi(c)=\pi(d)\), then \(d=\pm c\): from \(c_1c_2=d_1d_2\) and \(c_1c_3=d_1d_3\), set \(\epsilon=d_1/c_1\in\{\pm1\}\), obtaining \(d_2=\epsilon c_2\) and \(d_3=\epsilon c_3\).

The local deterministic correlation set is therefore the convex hull of these four points, a regular tetrahedron.

## 2. Stochastic local twins: the four Bell inequalities

For a fixed hidden-variable value \(\lambda\), let \(m_i(\lambda)\in[-1,1]\) be the common conditional mean response to question \(i\). Under local factorization, the mixed moments at that \(\lambda\) are
\[
x=m_1m_2,\qquad y=m_1m_3,\qquad z=m_2m_3.
\]
The elementary identity
\[
2(1+uv+uw+vw)
=(1+u)(1+v)(1+w)+(1-u)(1-v)(1-w)\geq0
\]
for \(u,v,w\in[-1,1]\) proves \(uv+uw+vw\geq-1\). Applying it to
\((u,v,w)=(m_1,m_2,m_3)\) and to the four sign-flipped triples with sign product \(+1\) gives
\[
\begin{aligned}
x+y+z&\geq-1,\\
x-y-z&\geq-1,\\
-x+y-z&\geq-1,\\
-x-y+z&\geq-1.
\end{aligned}
\]
Averaging over \(\lambda\) preserves all four inequalities. Hence every symmetric stochastic local twin model lies in the tetrahedron. Since all four deterministic vertices are attainable, the stochastic local region is exactly that tetrahedron, not merely a subset.

Equivalently, for averaged moments \((X,Y,Z)\),
\[
\boxed{\mathcal L_{\rm twin}=
\operatorname{conv}\{(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)\}.}
\]
This supplies the elementary stochastic step rather than outsourcing it to a reference.

## 3. Quantum twin elliptope

For a quantum realization with perfect same-question correlations, choose three unit vectors \(u_1,u_2,u_3\) and qubit observables
\[
A_i=u_i\cdot\sigma,\qquad B_i=A_i^T,
\]
on the maximally entangled state \(|\Phi^+\rangle\). Then
\[
\langle\Phi^+|A_i\otimes B_j|\Phi^+\rangle
=\tfrac12\operatorname{Tr}(A_iA_j)=u_i\cdot u_j.
\]
In particular, the same-question correlations are \(1\), and the mixed moments are
\[
X=u_1\cdot u_2,\quad Y=u_1\cdot u_3,\quad Z=u_2\cdot u_3.
\]
Their Gram matrix
\[
G(X,Y,Z)=
\begin{pmatrix}1&X&Y\\X&1&Z\\Y&Z&1\end{pmatrix}
\]
is positive semidefinite. Conversely, every positive-semidefinite \(3\times3\) matrix with unit diagonal is the Gram matrix of three unit vectors in \(\mathbb R^3\), and the qubit construction above realizes it. Thus the quantum set in this symmetric three-question scenario is exactly
\[
\boxed{\mathcal Q_{\rm twin}=
\{(X,Y,Z):G(X,Y,Z)\succeq0\}.}
\]
For a \(3\times3\) unit-diagonal Gram matrix, this is equivalent to
\[
|X|,|Y|,|Z|\leq1,\qquad
\boxed{1+2XYZ-X^2-Y^2-Z^2\geq0.}
\]
The tetrahedron is contained in this elliptope. The no-signalling region in the three mixed-moment coordinates is the cube \([-1,1]^3\). Therefore
\[
\mathcal L_{\rm twin}\subsetneq\mathcal Q_{\rm twin}
\subsetneq[-1,1]^3.
\]
For strictness of the first inclusion, \((0,0,1)\) lies in the elliptope but violates one tetrahedral facet. For strictness of the second, \((1,1,-1)\) is in the cube but has Gram determinant \(-4\).

## 4. Octahedral face signs and the tetrahedral quotient

Index the eight triangular faces of a regular octahedron by
\[
s=(s_1,s_2,s_3)\in\{\pm1\}^3,\qquad
n_s=\frac1{\sqrt3}(s_1,s_2,s_3).
\]
The face opposite \(s\) is indexed by \(-s\). The correlation map is
\[
\pi(s)=(s_1s_2,s_1s_3,s_2s_3).
\]
It is invariant under the antipodal involution \(s\mapsto-s\), and induces a bijection
\[
\{\pm1\}^3/(s\sim-s)\longrightarrow
\{(X,Y,Z)\in\{\pm1\}^3:XYZ=1\}.
\]
The four antipodal face-pairs are therefore in bijection with the four vertices of the local Bell tetrahedron.

The tetrahedron is regular: its four vertices have pairwise Euclidean distance \(2\sqrt2\). The four representative sign triples can be chosen as those with \(s_1s_2s_3=1\); their corresponding octahedral normals have pairwise dot product \(-1/3\), the standard regular-tetrahedron relation. Notice that the correlation vertices \(\pi(s)\) are not the same coordinates as the normal vectors \(n_s\); the map between them is the explicit quadratic sign map above.

## 5. The six-sign assignment space and Q6

A deterministic bipartite assignment is
\[
(a_1,a_2,a_3,b_1,b_2,b_3)\in\{\pm1\}^6.
\]
Its 64 assignments are the vertices of the six-dimensional hypercube graph \(Q_6\). Exactly,
\[
|V(Q_6)|=2^6=64,\quad |E(Q_6)|=6\,2^5=192,\quad
|F_2(Q_6)|=\binom62 2^4=240.
\]
Here \(F_2\) denotes the set of elementary square 2-faces.

The perfect-twin subset is the diagonal
\[
D=\{(c,c):c\in\{\pm1\}^3\},
\]
with eight vertices. The subgraph induced from the ordinary Q6 edges on \(D\) has **no edges**: changing one Q6 bit breaks \(a=b\). A physical twin-preserving elementary move must flip the same question at both parties:
\[
(c,c)\longrightarrow(c^{(i)},c^{(i)}),
\]
where \(c^{(i)}\) differs from \(c\) only in coordinate \(i\). This is a length-two path in Q6 (Hamming distance two), not a Q6 edge. The graph of these paired moves is exactly \(Q_3\), with 8 vertices and 12 edges.

Under \(c\sim-c\), the eight diagonal profiles become four correlation classes. Every two distinct classes are adjacent in the quotient of the paired-move graph, so the simple quotient graph is \(K_4\), the edge graph of the Bell tetrahedron. Each tetrahedral edge is covered by two Q3 edges before antipodal identification.

This is the exact combinatorial bridge:
\[
Q_6\supset D\cong Q_3
\longrightarrow Q_3/(c\sim-c)\cong K_4.
\]
It is not a claim that the 64 assignments are 64 quantum states, or that all Q6 edges preserve the twin constraint.

## 6. Anti-twins

If the same-question responses are perfectly opposite, \(b_i=-a_i\), the diagonal is replaced by the anti-diagonal
\[
D_-=\{(c,-c):c\in\{\pm1\}^3\}.
\]
The corresponding mixed moments acquire an overall minus sign:
\[
(X,Y,Z)=-(c_1c_2,c_1c_3,c_2c_3),
\]
so the four vertices satisfy \(XYZ=-1\). This is the centrally reflected tetrahedron. The twin and anti-twin sectors are distinct eight-vertex subsets of the 64-vertex Q6 assignment space.

## 7. The induced SO(3) connection on the Bell tetrahedron

Let \(S_+=\{s\in\{\pm1\}^3:s_1s_2s_3=1\}\), one chosen representative from each antipodal class. For distinct \(s,t\in S_+\), one has \(s\cdot t=-1\), hence
\[
n_s\cdot n_{-t}=\frac13.
\]
The octahedral faces indexed by \(s\) and \(-t\) are adjacent. Let \(U(p,q)\in SO(3)\) denote the minimal Rodrigues rotation taking \(n_p\) to \(n_q\). Define the quotient-edge transport
\[
\boxed{\overline U_{[s][t]}:=U(s,-t),\qquad s,t\in S_+,\ s\ne t.}
\]
The two lifts of this quotient edge are \((s,-t)\) and \((-s,t)\). Since simultaneous antipodal reversal leaves the Rodrigues matrix unchanged, \(U(-s,t)=U(s,-t)\). Thus the edge transport is independent of which of the two lifted adjacent-face edges is used. Reversing the quotient edge gives the inverse transport. This is an \(SO(3)\) connection on the complete graph \(K_4\), the one-skeleton of the Bell tetrahedron. It is a connection on the ambient three-dimensional vector fibres; it is not the same as requiring the chosen normal vector \(n_s\) to map to \(n_t\), because the lift terminates at \(-t\).

For a triangular face with vertices \([s],[t],[u]\), its holonomy is
\[
\overline H_{stu}
=U(u,-s)\,U(t,-u)\,U(s,-t).
\]
Using \(n_s=s/\sqrt3\), the Rodrigues formula reduces exactly to rational matrices because
\[
n_s\cdot n_{-t}=\frac13,\qquad
n_s\times n_{-t}=\frac{s\times(-t)}3,
\qquad
U(s,-t)=I+K+\frac34K^2,
\]
where \(K=[s\times(-t)/3]_\times\). Exact rational multiplication over the four triangular faces gives
\[
\boxed{\operatorname{tr}(\overline H_{stu})=-1,\quad
\det(\overline H_{stu})=1,\quad
\overline H_{stu}^2=I.}
\]
Consequently each of the four quotient-triangle holonomies is a rotation by exactly \(\pi\) (180 degrees). The companion audit checks all four matrices using rational arithmetic, not floating-point angle fitting.

This quotient-triangle holonomy must not be conflated with the 120-degree holonomy of a square loop in the original face-adjacency cube under the original adjacent-face normal connection. They are loops in different cell structures and use different edge lifts.

The normal connection is now mathematically descended to the Bell tetrahedron. It is still not automatically the physical relative-body connection of the extended Jitterbug: a face normal does not determine the in-plane orientation of its rigid body.

The following remain **OPEN**:
1. extract the actual relative body rotations from the audited Jitterbug kinematic branch and compare their holonomies with both the original octahedral connection and the descended tetrahedral connection;
2. define a map from physical Jitterbug configurations to the 64 six-sign assignments that preserves the relevant transitions;
3. identify any of the 240 Q6 square cells with physical mechanical loops or Bell-context loops;
4. derive, rather than postulate, any relation between Bell correlators, Q6 plaquette holonomy, and the previously studied \(Q_6\) gauge functional.

No Bell-inequality violation, quantum dynamics, physical curvature, or Jitterbug mechanism theorem follows from the combinatorial correspondence alone.

## 8. Reproducibility

Run:
\`\`\`bash
python scripts/audit_t172_bell_twins_q6_geometry.py
python -m unittest tests.test_t172_bell_twins_q6_geometry -v
\`\`\`
The audit uses exact integer sign enumeration and rational arithmetic for the stochastic local inequalities; floating-point arithmetic is used only for the Gram-determinant examples.

## References

1. F. Giacosa, “From breakfast, lunch, and dinner to the Bell-inequality tetrahedron,” arXiv:2609.14436 (2026), https://arxiv.org/abs/2609.14436.
2. M. Gazdzicki, F. Giacosa, P. Piesowicz, “Symmetric Locality as a Tetrahedron,” arXiv:2605.03104 (2026), https://arxiv.org/abs/2605.03104.
3. N. Brunner, D. Cavalcanti, S. Pironio, V. Scarani, S. Wehner, “Bell nonlocality,” *Rev. Mod. Phys.* 86, 419 (2014), https://doi.org/10.1103/RevModPhys.86.419.
