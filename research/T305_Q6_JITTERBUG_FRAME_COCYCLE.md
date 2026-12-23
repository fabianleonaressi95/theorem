# T305 — Q6 frame cocycle: obstruction to a global SO(3) representation

## Aim

T303h certifies the abstract action
[
Q_6=\mathbb F_2^3\times\mathbb F_2^3,qquad
(u,v)\mapsto(g_Lu,g_Rv),
]
with independent (GL(3,2)) factors. T303g/T304 record the exact
complementary-frame half-turn
[
R_{-\epsilon}=R_\epsilon\,\operatorname{diag}(-1,-1,1).
]
T305 asks whether each entire (GL(3,2)) factor can act faithfully as
ordinary rotations of one three-dimensional frame.

## Exact finite-group certificate

The audit enumerates all 168 invertible (3\times3) matrices over
\(\mathbb F_2\). Its conjugacy classes have sizes
[
1,\ 21,\ 24,\ 24,\ 42,\ 56.
]
Every normal subgroup is a union of conjugacy classes containing the
identity. Requiring its order to divide 168 leaves only orders 1 and 168.
An explicit noncommuting pair shows the group is nonabelian. Thus
(GL(3,2)) is nonabelian simple.

## Geometric obstruction

The classification theorem for finite subgroups of (SO(3)) says that
each such subgroup is cyclic, dihedral, tetrahedral (A_4), octahedral
(S_4), or icosahedral (A_5). The exceptional polyhedral orders are
12, 24, and 60. A cyclic group is abelian; a nonabelian dihedral group
has a proper nontrivial cyclic normal subgroup. None can be isomorphic
to the nonabelian simple group (GL(3,2)) of order 168.

Consequently there is no faithful homomorphism
[
GL(3,2)\hookrightarrow SO(3).
]
In particular, no construction can realize each full channel factor
as a single global 3D frame-rotation subgroup. This is a genuine
representation-theoretic obstruction, not a numerical failure.

Reference for the classification: Artin, *Algebra*, 2nd ed., section
6.12, Theorem 6.12.1; an accessible copy is
https://www.cse.iitb.ac.in/~sohoni/CS782/ArtinAlgebra.pdf
(see the classification of finite rotation subgroups). A second
mathematical exposition is
https://math.uchicago.edu/~may/REU2020/REUPapers/Bui%2CAn.pdf.

## Corrected architecture: a state-dependent frame cocycle

The obstruction rules out a global representation on one (SO(3)) fibre;
it does not rule out a state-dependent transport law. The appropriate
candidate is a groupoid/cocycle over the discrete base (Q_6):
[
c_L(g_L,u)\in SO(3),\qquad c_R(g_R,v)\in SO(3),
]
with composition laws
[
c_L(g_1g_2,u)=c_L(g_1,g_2u)c_L(g_2,u),
quad
c_R(h_1h_2,v)=c_R(h_1,h_2v)c_R(h_2,v).
]
The lifted action on a pair of frame fibres is then
[
(g_L,g_R):(u,v;R_L,R_R)\mapsto
(g_Lu,g_Rv;c_L(g_L,u)R_L,c_R(g_R,v)R_R).
]
The cocycle depends on the state, so it is not a homomorphism
(GL(3,2)\to SO(3)). Channel exchange must act separately by
[
\tau(u,v;R_L,R_R)=(v,u;R_R,R_L),
]
with the compatibility condition
[
c_L(g,u)=c_R(g,u)
]
after identifying the two channel frame conventions. The complementary
half-turn is a separate constraint on paired complementary labels,
not a replacement for the cocycle law.

This is a **proposed mathematical architecture**, not yet a constructed
Jitterbug motion. In particular, existence of cocycles satisfying the
required stabilizer and continuous-path conditions is still OPEN.

## Epistemic status

- **EXACT_FINITE_CERTIFICATE:** (GL(3,2)) has order 168 and conjugacy
  class sizes (1,21,24,24,42,56).
- **EXACT_GROUP_THEOREM:** (GL(3,2)) is nonabelian simple.
- **EXACT_OBSTRUCTION:** no faithful embedding (GL(3,2)\hookrightarrow SO(3)).
- **INHERITED_EXACT_CERTIFICATE:** independent action on all 64 Q6 states
  and channel-exchange semidirect relation from T303h.
- **INHERITED_EXACT_CERTIFICATE:** complementary ordered-frame half-turn
  from T303g/T304.
- **PROPOSED / OPEN:** state-dependent frame cocycles on the two channels.
- **OPEN:** continuous realization by the Jitterbug panel-frame field.
- **OPEN:** spinor/actuator interpretation.

## Reproduction

```bash
python scripts/audit_t305_q6_jitterbug_frame_cocycle.py
python -m unittest tests.test_t305_q6_jitterbug_frame_cocycle -v
```
