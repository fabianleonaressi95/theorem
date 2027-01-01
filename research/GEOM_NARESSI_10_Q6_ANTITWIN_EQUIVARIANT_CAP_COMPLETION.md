# GEOM-NARESSI-10 — Q6 Anti-Twin equivariant cap completion

## Status and scope

This dossier connects the three cap levels already used in the Q6 construction:
1. PL link-caps (2-dimensional local completions);
2. railway terminal caps (3-balls attached along a disk);
3. tetrahedral Q6 handle caps.

They are stages of one construction, not three unrelated subjects. The question is whether the Q6 involution extends through every stage and is compatible with every attaching map.

**Epistemic status:** the vertex-level involution and its simplicial action on the cubical Q6 are exact. Equivariant extension across the actual three cap systems is **OPEN** until their attaching maps and triangulations are checked. No claim is made here that the involution is already an anti-twin in either the ordinary-graph or signed-graph literature sense.

## 1. Fixed convention: the Q6 involution

Write the Q6 vertices as
\[
V(Q_6)=\mathbb F_2^6,
\]
and use the previously fixed convention
\[
J(g)=g\oplus 7=g+(1,1,1,0,0,0).
\]
Then
\[
J^2=1,\qquad J(g)\ne g,
\]
so the 64 vertices form exactly 32 two-element orbits. This is the chosen three-coordinate flip; it is **not** the all-ones antipodal map \(g\mapsto g\oplus63\).

Since translation by a fixed vector preserves Hamming distance, J is an automorphism of the 1-skeleton and of the full cubical complex. It has no fixed vertices. A cube with free-coordinate set I is setwise preserved exactly when the support {1,2,3} of the flip is contained in I; such cells do occur (for example, the 3-cube in the first three coordinates with the other coordinates fixed). On the geometric realization, J acts by reflecting each of those three free coordinates, so the center of that 3-cube is fixed. Thus the action is **not free on the geometric cubical complex**, despite being free on vertices. This is a genuine obstruction to treating the quotient as an ordinary free two-sheeted covering without further subdivision or a different action. Any cap extension must account for these fixed cells and their fixed-point strata.

## 2. What “anti-twin” may and may not mean here

For an ordinary simple graph, the standard anti-twin condition on distinct vertices u,v is:
\[
\forall w\notin\{u,v\},\quad
\mathbf1_{uw\in E}+\mathbf1_{vw\in E}=1.
\]
The Q6 pair (g,Jg) does **not** satisfy this condition: each vertex has only six neighbours among the other 62 vertices, so there are many w adjacent to neither. Thus the Q6 involution is not an ordinary-graph anti-twin pairing.

A signed-graph anti-twin construction is different: it uses a signed adjacency convention and a two-sheeted vertex doubling in which the positive and negative neighbourhoods are exchanged. To claim that interpretation for Q6, one must first specify a signed edge function
\[
s:E(Q_6)\to\{+1,-1\}
\]
and verify the signed anti-twin equations under J. No such sign function is silently assumed in this dossier.

Accordingly, “Anti-Twin” here is a **candidate signed/two-sheeted interpretation**, not an established ordinary-graph property.

## 3. The three cap levels as one equivariant extension problem

Let X be the partially constructed PL space, with involution J_X, and let each cap be attached by a map a: A -> X from its attaching locus A. An extension over a cap C requires:
\[
J_X\circ a = a\circ J_A
\]
on the attaching locus, together with a PL involution J_C satisfying the same boundary compatibility. If caps are exchanged, the extension on C ⊔ J(C) is defined by swapping the two copies; this is the natural route to a free extension. If a cap is setwise fixed, its internal action must be specified and its fixed-point set computed. It is not enough to observe that the attaching boundary is paired.

### 3.1 Link-caps

For each defective vertex/link, record the link L and the proposed PL disk cap D². The audit must check:
- the attaching map ∂D² -> L is a PL embedding or the prescribed PL map;
- J maps the entire attaching datum to the datum of the partner link;
- paired caps are attached in exchanged pairs, or a fixed cap is supplied with an explicit PL involution;
- the resulting vertex links have the required PL sphere/ball type (interior/boundary distinction).

A disk filling a link defect is not automatically a valid manifold cap: the completed link must be checked at every new simplex.

### 3.2 Railway terminal caps

For each terminal cap B³ attached along a disk D², retain the attaching disk, its parameterization, and the induced boundary map. The equivariance square must commute:
\[
\begin{array}{ccc}
D^2 &\xrightarrow{a}& X\\
\downarrow J_{D^2}&&\downarrow J_X\\
D^2&\xrightarrow{a}&X.
\end{array}
\]
The terminal caps should be paired and exchanged whenever the terminal data are paired. If a terminal cap is fixed, determine whether the chosen extension on B³ creates fixed points and whether those are allowed by the intended quotient.

### 3.3 Q6 tetrahedral handle-caps

For each tetrahedral cap, store its ordered vertices, face identifications, and attaching map. J must induce a simplicial bijection of the tetrahedral cap system, preserving face incidence and reversing no orientation unless the orientation convention explicitly allows it. The audit must verify:
- cap-to-cap partner map squares to identity;
- every triangular attaching face is paired consistently;
- the induced boundary map agrees with the already-defined action on the Q6 boundary;
- no unpaired cap or face is left over.

This is the stage at which a genuine simplicial/PL extension can be certified.

## 4. Global double and the dimension warning

Do not identify the double of the 3-dimensional handlebody of genus 129 with the Q6 6-ball or its double. These are different constructions and dimensions. The intended Q6 claim must be stated for the actual 6-dimensional PL object, with its own boundary and cap attachments. A double is meaningful only after the manifold-with-boundary property and the boundary involution have been established.

The target associated with a 6-ball is its double S⁶; this conclusion is conditional on proving that the capped Q6 object is in fact PL-homeomorphic to B⁶. The count 64 vertices / 192 edges / 240 squares / 160 cubes by itself does not prove that topological identification.

## 5. Exact audit obligations

The implementation should export a machine-readable cap ledger with one record per cap:
- cap_id, cap_level, source simplex/link, partner cap_id;
- attaching simplex set and attaching map;
- induced J action on each attaching simplex;
- whether the cap is exchanged or setwise fixed;
- local link type before and after attachment;
- orientation sign and any fixed-point data.

The audit must fail closed if any cap lacks a partner or explicit fixed-cap action. Required exact checks:
1. J²=1 on vertices, edges, squares, cubes, and every cap record.
2. J preserves incidence and every attaching map.
3. Partnering of caps is an involution.
4. The completed links have the prescribed PL types.
5. Compute the full fixed-point set, including fixed cells and cap interiors. The present cubical action already has fixed points, so a free quotient claim is currently ruled out for this action.
6. The quotient is a PL complex/manifold of the claimed type.
7. Only then compute the double and its PL type.

## 6. Relation to the Adiprasito target

Theorem 9.2 of Adiprasito remains the topological target to compare against. This dossier does not claim that its hypotheses or conclusion are satisfied by the current Q6 cap data. The correct comparison is made after the cap ledger and local-link verification exist, not by analogy with the theorem's conclusion.

## 7. Current conclusion

- **EXACT:** J(g)=g⊕7 is a fixed-point-free involution on the 64 Q6 vertices and a cubical automorphism.
- **EXACT NEGATIVE:** the induced geometric cubical action is not free: cubes with the first three coordinates free are setwise invariant and contain fixed centers.
- **EXACT NEGATIVE:** the pairs (g,Jg) are not anti-twins in the ordinary simple-graph definition.
- **OPEN:** a signed-graph anti-twin interpretation, because no signed adjacency function has yet been specified and checked.
- **OPEN:** extension across link-caps, railway terminal caps, and tetrahedral handle-caps; the actual attaching maps and cap ledger are required.
- **OPEN:** freeness on the completed PL complex, manifold status, quotient type, and the 6-dimensional double.

The next computational step is not to invent an involution on abstract disks or balls. It is to import the actual three-level cap incidence/attaching data from the Q6 construction into the ledger and test the equivariance squares exactly.
