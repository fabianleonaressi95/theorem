# T306 — Fano point-stabilizer cocycle and local SO(3) frames

## Result

T305 established that the full group \(GL(3,2)\), of order 168, cannot
embed faithfully in \(SO(3)\). T306 does not weaken that obstruction.
Instead it constructs an exact state-dependent \(SO(3)\)-valued cocycle
over all eight vectors of \(\mathbb F_2^3\): the origin has a trivial fibre,
and the seven nonzero vectors carry the induced local cocycle.

## 1. The local stabilizer

Let \(G=GL(3,2)\), acting on the seven nonzero column vectors, and let
\(e_1=(1,0,0)^T\). Its point stabilizer is
\[
H=\operatorname{Stab}_G(e_1)
=\left\{\begin{pmatrix}1&x\\0&A\end{pmatrix}:
x\in\mathbb F_2^{1\times2},\ A\in GL(2,2)\right\}.
\]
It has order \(4\cdot6=24\) and is
\(2^2\rtimes GL(2,2)\cong AGL(2,2)\cong S_4\).
This identification and the transitive seven-point action are explicitly
recorded in Barbara Ilse Mahler, *Bismash Products and Group Algebras*,
University of Oxford MSc dissertation (2013), Chapter 9, pp. 47–48.
Source: https://ora.ox.ac.uk/objects/uuid:88cc35c1-4177-4269-b62f-20151ccc5b48/files/d37720d28k (PDF, Chapter 9).

## 2. A faithful proper-rotation representation of the local S4

The code realizes \(H\cong AGL(2,2)\) as permutations of the four affine
points \(\mathbb F_2^2\). It then identifies those four points with the
vertices
\[
(1,1,1),\ (1,-1,-1),\ (-1,1,-1),\ (-1,-1,1)
\]
of a regular tetrahedron.

If \(Q_\sigma\in O(3)\) is the orthogonal transformation inducing a
permutation \(\sigma\in S_4\) of these vertices, then
\(\det Q_\sigma=\operatorname{sgn}(\sigma)\). Therefore
\[
\rho(\sigma)=\operatorname{sgn}(\sigma)\,Q_\sigma
\]
has determinant \(+1\), is orthogonal, and is still faithful. Thus
\[
\rho:H\cong S_4\hookrightarrow SO(3)
\]
is an exact 24-element proper-rotation representation (the octahedral
rotation group, abstractly \(S_4\)). This is a local representation of a
point stabilizer, not a representation of all of \(GL(3,2)\).

## 3. Induced cocycle on the seven Fano points

Set \(c(g,0)=I\). On the seven-point orbit, choose a section \(s:\mathbb F_2^3\setminus\{0\}\to G\) such that
\(s(u)e_1=u\), with \(s(e_1)=I\). For \(g\in G\) and \(u\ne0\), define
\[
h(g,u)=s(gu)^{-1}g\,s(u)\in H,
\qquad
c(g,u)=\rho(h(g,u))\in SO(3).
\]
The membership \(h(g,u)\in H\) follows directly:
\[
h(g,u)e_1=s(gu)^{-1}g u=e_1.
\]
For \(g_1,g_2\in G\),
\[
h(g_1g_2,u)=h(g_1,g_2u)h(g_2,u),
\]
and hence
\[
\boxed{c(g_1g_2,u)=c(g_1,g_2u)c(g_2,u).}
\]
The audit checks this identity exhaustively for
\(168^2\cdot8=225,792\) triples, including the trivial fibre at the origin.
The two-channel exchange test also covers \(168^2\cdot8^2=1,806,336\)
base-state/group-pair cases.

This is the standard section/isotropy construction for a transitive
group action, here made completely explicit and finite.

## 4. Two channels and complementary frames

Use an independent copy of the same construction on the second Fano
factor. The two base factors include zero, so their product is the full
64-state Q6 base. The lifted action on paired frame fibres is
\[
(g_L,g_R):(u,v;R_L,R_R)\mapsto
(g_Lu,g_Rv;\
c(g_L,u)R_L,\ c(g_R,v)R_R).
\]
Since the same section and local representation are used in both
channels, the exchange
\[
\tau(u,v;R_L,R_R)=(v,u;R_R,R_L)
\]
is equivariant and conjugates the two factors as in T303h.

The T303g/T304 complementary-frame relation is
\[
R_-=R_+H_0,\qquad H_0=\operatorname{diag}(-1,-1,1).
\]
Because the cocycle acts on the left and the complement acts on the
right,
\[
c(R_+H_0)=(cR_+)H_0.
\]
The audit also checks that \(H_0\) belongs to the local 24-element
rotation image.

## 5. What this does and does not prove

- **EXACT_FINITE_CERTIFICATE:** each Fano point stabilizer has order 24
  and is isomorphic to \(S_4\).
- **EXACT_FINITE_CERTIFICATE:** a faithful \(S_4\to SO(3)\) representation
  is explicitly constructed and verified.
- **EXACT_FINITE_CERTIFICATE:** the induced cocycle identity holds for
  all \(225,792\) group-pair/state triples.
- **EXACT_FINITE_CERTIFICATE:** the complementary half-turn relation is
  compatible with left cocycle transport.
- **NOT CLAIMED:** a faithful global homomorphism \(GL(3,2)\to SO(3)\);
  T305 proves this is impossible.
- **OPEN:** identifying these abstract local frames with actual
  Jitterbug panel frames along a continuous motion.
- **OPEN:** a Spin(3) lift tied to the physical actuator path.

## Reproduction

\`\`\`bash
python scripts/audit_t306_fano_stabilizer_frame_cocycle.py
python -m unittest tests.test_t306_fano_stabilizer_frame_cocycle -v
\`\`\`
