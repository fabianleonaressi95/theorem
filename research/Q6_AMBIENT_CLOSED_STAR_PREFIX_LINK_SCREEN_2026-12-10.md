# Q6 ambient closed-star prefix link screen

**Status:** exact necessary-condition audit added; not a métro construction and not a PL-manifold certificate.

## 1. The candidate being tested

Use the explicit combinatorial sphere \(M\cong S^6\) with 538 vertices and 46,080 six-simplices, and the frozen 304-vertex order \(v_1,\ldots,v_{304}\) of the face-centre republic \(\Gamma\). For a prefix \(W_r=\{v_1,\ldots,v_r\}\), the naive ambient candidate is
\[
A_r=\bigcup_{w\in W_r}\operatorname{st}_M(w).
\]
This is a diagnostic candidate inside all of \(M\). It is not the yet-to-be-constructed codimension-zero submanifold \(U\) required by the railway.

## 2. Vertex-link reduction

For a vertex \(x\notin W_r\), the link in the candidate is
\[
\operatorname{lk}_{A_r}(x)
=
\bigcup_{w\in W_r\cap V(\operatorname{lk}_M(x))}
\operatorname{st}_{\operatorname{lk}_M(x)}(w).
\tag{2.1}
\]
Equivalently, its top-dimensional 5-simplices are exactly the faces \(F\setminus\{x\}\), where \(F\) is an ambient 6-simplex containing \(x\) and at least one selected republic vertex. For \(x\in W_r\), the entire ambient link \(\operatorname{lk}_M(x)\cong S^5\) occurs.

A necessary condition for \(A_r\) to be a PL 6-manifold with boundary is that every codimension-one face of every vertex link belongs to one or two top-dimensional simplices. An incidence greater than two is an immediate obstruction. This is only a necessary screen: passing it does not certify that the vertex links are PL 5-balls or 5-spheres; all lower-dimensional links and the boundary conditions must still be checked.

## 3. Executable audit

The audit script at scripts/audits/q6_ambient_closed_star_prefix_pseudomanifold.py imports the frozen ambient facet model and order from scripts/audits/q6_ambient_link_prefix_suffix_h1.py. It scans prefix lengths \(r=1,\ldots,303\), builds the actual link facets of the naive ambient star union, and records the first codimension-one over-incidence if one occurs.

The output is deliberately scoped:
- a reported over-incidence disproves the naive ambient closed-star candidate at that prefix;
- no reported over-incidence is not a manifold proof;
- neither outcome rules out a different relative triangulation of a separately constructed codimension-zero \(U\).

## 4. Why this is the next useful test

The existing 111,990 ambient-link checks establish connectivity and vanishing \(H_1\) for induced prefix/suffix subcomplexes of the republic inside external links. Formula (2.1) concerns instead unions of closed stars in those links. These are different complexes. The new screen directly tests the local object appearing in the star-union definition and prevents the homology screen from being mistaken for a PL link certificate.

## 5. Remaining construction

If the naive ambient candidate fails, the repair must be made inside the relevant vertex links, compatibly across all prefixes, and then realized in one relative triangulation. If it passes this necessary screen, the next tests are the full recursive link conditions and recognition of each link as a PL ball or sphere. In either case, the literal simultaneous star identities, boundary trace, terminal-link equivalences, and actual \(H_0,H_1\) inclusion maps remain separate obligations.
