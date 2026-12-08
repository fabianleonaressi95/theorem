# Q6 split-port local sphere template

**Status: local triangulated S² template PASS target; global Q6 gluing remains OPEN.**

## 1. Why change the port model?

The preceding obstruction is valid for the specific star-adapted construction in which each port disk is the full closed star of its core-port vertex. In that construction, any common neighbour of two port vertices lies in both full-star ports.

It is not a general obstruction to disjoint attaching disks. An attaching disk can instead be a proper corner subdisk of the link sphere. The port vertex then lies on the boundary of that disk, while its other incident sectors remain outside the port. A common connector can therefore join two port-vertex stars outside the attaching disks.

## 2. Explicit local S²

Start with the suspension of the 12-cycle

\[
u_0,x_0,u_1,x_1,\ldots,u_5,x_5.
\]

The suspension vertices are P and Q. The six u_i are pairwise nonadjacent, while x_i is a common neighbour of u_i and u_(i+1).

In each top triangle (P,u_i,x_i), insert a_i on edge P-u_i and an interior vertex c_i. Replace that triangle by

\[
(u_i,a_i,c_i),\quad(a_i,P,c_i),\quad(P,x_i,c_i),\quad(x_i,u_i,c_i).
\]

Declare the corner triangle (u_i,a_i,c_i) to be attaching port D_i. The six D_i are pairwise vertex-disjoint. Connector x_i is outside D_i and D_(i+1), but remains adjacent to both u_i and u_(i+1). There is no edge u_i-u_(i+1). The resulting link is still a triangulated 2-sphere.

## 3. Exact audit

The script checks every edge has two incident triangles, every vertex link is a connected circle, Euler characteristic is 2, the six port disks are pairwise vertex-disjoint, the port vertices are independent, and every consecutive pair has a common connector outside both ports.

Files:
- scripts/audits/q6_split_port_local_template.py
- .github/workflows/q6-split-port-local-template.yml
- CI artifact q6-split-port-local-template

## 4. Scope and next global gate

This is a constructive local replacement template, not yet the 64-link global construction. The remaining work is to assign the template to all 64 Q6 vertex blocks, define orientation-compatible attaching maps for all 192 handles, triangulate the handles, and verify that the resulting complex is a PL 3-manifold. The local S² checks do not imply global manifoldness after gluing.

The core Q6 must be represented by block-apex vertices and the 192 handle core paths; the local port vertices are endpoints of those paths in the vertex-link model. A full construction must explicitly triangulate these paths and preserve the induced core subdivision.

Only after the global audit can we test Gray-prefix star unions, Adiprasito Conditions (1)-(3), the §9.3 H0 injections, and the exact equality

\[
\mathcal A^2(U)=\mathcal A^2(\Delta).
\]

**No global railway or Theorem 9.2 application is claimed.**
