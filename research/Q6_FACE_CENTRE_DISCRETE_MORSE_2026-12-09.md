# Q6 face-centre republic: exact discrete Morse matching

**Status: PASS — one critical vertex, no critical edges, 111 critical triangles.**
**Scope: combinatorial certificate only; not a métro certificate.**

Let \(\Gamma\) be the face-centre republic with
\[
f(\Gamma)=(304,1152,960).
\]
Its vertices are the 64 cube vertices and the 240 square centres. Each square is triangulated by its four-triangle fan.

## 1. A fixed spanning tree

Take the 63 edges of the binary-reflected Gray Hamilton path on the 64 cube vertices. For each square centre, add the radial edge to the Gray-earliest corner of that square. These 240 leaf edges give a spanning tree
\[
T\subseteq\Gamma^{(1)},\qquad |T|=63+240=303.
\]
Root the tree at the first Gray vertex and match each non-root vertex with its parent edge. This gives one critical vertex and no critical 1-cell from the 0/1-dimensional matching.

## 2. Matching the remaining edges to triangles

There are
\[
1152-303=849
\]
non-tree edges. The deterministic greedy procedure repeatedly chooses the lexicographically first pair \((e,\tau)\), where:
- \(e\) is an unmatched non-tree edge;
- \(\tau\) is an unused triangle containing \(e\);
- the other two edges of \(\tau\) have already been processed.

It then matches \(e\) with \(\tau\). The procedure matches all 849 non-tree edges to 849 distinct triangles. The remaining 111 triangles are unmatched.

The strict processing order is an acyclicity certificate: every matched edge occurs after the other two edges of its matched triangle. Thus there is no closed gradient path in dimension one. The rooted tree matching is acyclic in dimension zero.

Consequently the discrete Morse vector is
\[
(c_0,c_1,c_2)=(1,0,111).
\]
The resulting homotopy type is a wedge of 111 two-spheres, in agreement with
\[
\chi(\Gamma)=304-1152+960=112.
\]

## 3. Reproducibility

- `scripts/audits/q6_face_centre_discrete_morse.py`
- `tests/test_q6_face_centre_discrete_morse.py`
- `.github/workflows/q6-face-centre-discrete-morse.yml`

The audit reconstructs the republic, builds the spanning tree, runs the deterministic matching, verifies that every non-tree edge is matched exactly once, checks the 111 critical triangles, and checks the strict acyclicity order.

## 4. What this does and does not solve

This certificate is a new combinatorial handle on the republic: it gives an explicit Morse collapse to one 0-cell and 111 critical 2-cells. It can guide a future relative PL subdivision and the design of local star repairs.

It does **not** by itself give a vertex-prefix ordering of the tabula with all required connectedness properties. In particular, a cell-pair filtration can pass through an intermediate stage after adding an edge but before its paired triangle; that stage has a temporary 1-cycle. Nor does the matching show that the geometric unions of closed stars are PL manifolds with boundary.

Therefore Conditions (1)–(3), the actual geometric injections (5′)–(6′), and Theorem 9.2 remain open. No theorem status is upgraded.
