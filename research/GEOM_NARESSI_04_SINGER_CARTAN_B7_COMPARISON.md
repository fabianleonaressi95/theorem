# GEOM-NARESSI-04 — Singer/Fano versus Cartan–BGTD transport on B7

## 1. Question

Compare the equivariant Fano fibre from GEOM-NARESSI-03 with the rank-two real BGTD connection on the common dual cellulation of the heptagonal bipyramid B7. The goal is not to identify objects merely because both contain a cyclic group of order seven.

## 2. Two distinct actions

### 2.1 Fano fibre

Let
\[
G=GL(3,\mathbb F_2),\qquad |G|=(8-1)(8-2)(8-4)=168.
\]
The Singer subgroup \(C_7=\langle S\rangle\) acts on the seven nonzero vectors of \(\mathbb F_2^3\), regularly. The Fano point and line sets are the two seven-element transitive G-sets \(G/H_P\) and \(G/H_L\), where the stabilizers have order 24 and are isomorphic to \(S_4\).

### 2.2 B7 Cartan/BGTD connection

The BGTD construction is a rank-two real connection with edge transports in \(SO(2)\), on the dual graph with 14 vertices and 21 edges. The existing B7 audits construct a C7-invariant inverse fit
\[
\alpha(e_i)=x_e,\quad \alpha(a_i)=x_a,\quad
\alpha(b_i)=x_b,
\]
whose nine dual-face holonomies reproduce the nine BGTD Levi-Civita holonomy classes. A further spanning-tree calculation supplies 14 vertex phases and checks the gauge equation on all 21 edges.

The recorded numerical target values are approximately
\[
h_A=h_B=1.029843300773,\qquad h_v=-1.500954858973
\]
(radians), with a constructive branch
\[
x_e=0,\qquad x_a=(h_A-2\pi)/7,\qquad
x_b=(h_B-2\pi)/7.
\]
These are numerical connection data, not exact algebraic constants.

## 3. What is already established

The B7 audit chain establishes, at numerical tolerance:
1. the C7-invariant SO(2) edge assignment matches all nine BGTD dual-face holonomies;
2. a vertex gauge on the 14 dual vertices intertwines the fitted and BGTD transports edge by edge on all 21 edges;
3. separate later audits construct matrix intertwiners for the dual cellular coboundaries \(D_0\) and \(D_1\), and a weighted primal/dual Hodge identification.

The scope is limited: the graph-connection gauge equivalence does not by itself identify the weighted primal BGTD sheaf with the Fano fibre, nor the complete BBGN Majorana/torsion model.

## 4. Exact obstruction to a faithful rank-two realization of the full Fano group

Every subgroup of \(SO(2)\) is abelian. The group \(GL(3,\mathbb F_2)\) is nonabelian: for example, elementary transvections in different matrix positions do not commute. Therefore there is no faithful group homomorphism
\[
GL(3,\mathbb F_2)\hookrightarrow SO(2).
\]
The same obstruction applies to any proposed realization of the full Fano collineation group by orientation-preserving rank-two Cartan rotations.

This does **not** obstruct the restriction to the Singer subgroup: \(C_7\) is cyclic and admits order-seven rotations in \(SO(2)\). But the B7 edge connection is a graph connection with curvature/face holonomy, not automatically a representation \(C_7\to SO(2)\). Its nontrivial face holonomies must not be confused with the image of the identity relation \(S^7=I\) under a group representation.

## 5. Correct bridge architecture

The compatible architecture must keep three layers separate:
- **Base symmetry:** the cyclic Singer action on the conic and on the B7 dual cellulation;
- **Fano fibre:** the seven points/seven lines with their full \(GL(3,2)\) incidence action, or the associated permutation representation;
- **Cartan transport:** a rank-two real local system/connection on the B7 dual graph, with its own edgewise gauge data.

A bridge would require explicit maps between these layers, for example an equivariant map from the Fano permutation module (or a selected quotient/submodule) to a real stalk bundle, together with commuting transport diagrams. A two-dimensional quotient cannot be assumed: it must be constructed and checked for invariance, kernel, and compatibility with incidence.

## 6. Next falsifiable tests

1. Construct the real permutation module \(\mathbb R^7\) of the Fano point set and its invariant decomposition under the Singer cycle.
2. Determine whether a canonical two-dimensional real subquotient exists for the selected Singer action and whether it is preserved by the full Fano group. Do not assume it is.
3. Compare the induced C7 action on that subquotient with the B7 rank-two stalk transport, separating group action from connection parallel transport.
4. Only then test compatibility with the BGTD coboundaries and the BBGN exterior-algebra torsion operator.

## 7. Epistemic status

- **PROVED (group-theoretic):** no faithful homomorphism from the nonabelian Fano collineation group \(GL(3,2)\) into the abelian group \(SO(2)\).
- **EXACT_CERTIFICATE (existing finite Fano data):** Singer order seven, Fano incidence and stabilizer counts, as recorded in GEOM-NARESSI-02/03.
- **NUMERIC (existing B7 data):** C7-invariant SO(2) inverse fit and edgewise gauge intertwining on the 14-vertex/21-edge dual graph; see the B7 audits cited below.
- **OPEN:** an equivariant Fano-to-Cartan fibre map, a full weighted-sheaf intertwiner, and compatibility with the BBGN Majorana/torsion model.

## 8. Reproducible source audits

The B7 numerical statements refer to the existing repository audits:
- `scripts/audits/q6_b7_c7_equivariant_inverse_audit.py`
- `scripts/audits/q6_b7_c7_gauge_intertwining_audit.py`
- `scripts/audits/q6_b7_dual_graph_d0_gauge_audit.py`
- `scripts/audits/q6_b7_dual_graph_d1_gauge_audit.py`
- `scripts/audits/q6_b7_primal_dual_hodge_star_audit.py`
- `scripts/audits/q6_b7_primal_dual_curvature_laplacian_audit.py`

These audits are distinct from the new exact finite-group obstruction check. Their numerical outputs should be cited from their own CI artifacts/runs, not relabelled as exact symbolic certificates.
