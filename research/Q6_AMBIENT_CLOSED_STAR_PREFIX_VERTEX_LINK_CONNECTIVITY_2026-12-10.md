# Q6 ambient closed-star prefix vertex-link connectivity screen

Date: 2026-12-10

## Object under test

Keep the explicit face-centred combinatorial sphere \(M\cong S^6\), the induced
republic \(\Gamma\), and the frozen ordering
\(v_1,\ldots,v_{304}\).  For each prefix
\(W_r=\{v_1,\ldots,v_r\}\), the naive ambient candidate is
\[
A_r=\bigcup_{w\in W_r}\operatorname{st}_M(w).
\]
An ambient 6-facet \(F\) belongs to this union exactly when its three
\(\Gamma\)-vertices meet \(W_r\).  If
\(m(F)=\min\{\operatorname{rank}(v):v\in F\cap V(\Gamma)\}\),
then this is equivalent to \(m(F)<r\).

## Vertex links and the necessary condition

For an ambient vertex \(x\), the facets of its link in \(A_r\) are
\[
\mathcal L_r(x)=
\{F\setminus\{x\}:x\in F,\ m(F)<r\}.
\]
If \(A_r\) is a PL 6-manifold with boundary, every vertex link is a PL
5-ball or PL 5-sphere.  In particular its 5-facet dual graph (facets
adjacent when they share a 4-face) is connected.  This gives a necessary
condition independent of any ball/sphere recognition theorem.

The audit activates link facets incrementally in increasing order of \(m(F)\).
For each active 5-simplex it inserts its six 4-faces into an incidence map
and unions it with previously active facets sharing such a face.  Thus it
checks all 538 vertex links at every prefix \(r=1,\ldots,304\), including
the terminal prefix, without rebuilding the links from scratch.

## Interpretation and limits

- A disconnected vertex link is a conclusive obstruction to the candidate
  \(A_r\) being a PL 6-manifold with boundary.
- Connected vertex links pass only this necessary connectivity condition.
- The previous audit found no codimension-one incidence greater than two in
  the vertex links.  Together, the two screens still do **not** recognize a
  PL 5-ball or 5-sphere.
- Lower-dimensional links and explicit PL ball/sphere recognition remain
  open.  The literal identity with a single relative triangulation's ordinary
  vertex stars, boundary trace, terminal-link, and \(H_0/H_1\) obligations
  also remain open.
- No conclusion is made about a different codimension-zero \(U\).

Status: **DIAGNOSTIC / NECESSARY CONDITION ONLY**, not an exact manifold
certificate and not a proof of the métro.
