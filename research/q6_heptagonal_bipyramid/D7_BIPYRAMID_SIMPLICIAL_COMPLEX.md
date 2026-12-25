# D7-equivariant simplicial chain complex of the heptagonal bipyramid

Status: **EXACT_DEFINITION**. The formulas below define a finite simplicial complex and a group action. The companion audit script is supplied as a reproducible check; this PR does not claim that CI or the script has run.

## 1. Abstract complex

Let the vertex set be
\[
V=\{N,S,v_0,v_1,\ldots,v_6\},\qquad i\in\mathbb Z/7.
\]
The facets are
\[
F_i^N=[N,v_i,v_{i+1}],\qquad
F_i^S=[S,v_{i+1},v_i].
\]
All indices are modulo 7. The complex consists of these 14 triangles and all their faces. Thus it has 9 vertices, 21 edges and 14 two-simplices. Its underlying space is a 2-sphere.

For chain bases, use the fixed total vertex order
\[
N<S<v_0<v_1<\cdots<v_6.
\]
An oriented simplex is represented by an ordered tuple; sorting a tuple into this order multiplies it by the sign of the sorting permutation.

## 2. Boundary maps

For an oriented edge and triangle,
\[
\partial_1[a,b]=[b]-[a],
\]
\[
\partial_2[a,b,c]=[b,c]-[a,c]+[a,b].
\]
These formulas give \(\partial_1\partial_2=0\) on every facet. The alternating orientation in the southern facets is deliberate: it gives the usual coherent orientation of the sphere.

The expected ranks over \(\mathbb Q\) are
\[
\operatorname{rank}\partial_1=8,\qquad
\operatorname{rank}\partial_2=13,
\]
so \(\widetilde H_0=0\), \(H_1=0\), and \(H_2\cong\mathbb Z\). These rank statements are mathematical consequences of the boundary matrices and should be confirmed by the audit before being promoted to a machine-verified certificate.

## 3. Dihedral action

Let \(D_7=\langle r,s\mid r^7=s^2=1,\ srs=r^{-1}\rangle\), acting by
\[
r(N)=N,\quad r(S)=S,\quad r(v_i)=v_{i+1},
\]
\[
s(N)=N,\quad s(S)=S,\quad s(v_i)=v_{-i}.
\]
This action permutes the facets and hence induces signed permutation representations \(\rho_k\) on oriented simplicial chains \(C_k\), for \(k=0,1,2\).

The chain-equivariance identities to check are
\[
\partial_k\rho_k(g)=\rho_{k-1}(g)\partial_k
\quad (g=r,s;\ k=1,2).
\]
Because the action is simplicial, these identities follow from naturality of the simplicial boundary; the script checks them as integer matrix identities, including orientation signs.

## 4. Scope and non-claims

This construction is the intrinsic simplicial chain complex of the heptagonal bipyramid. It is **not** yet a simplicial map from the cubical complex \(Q_6\), nor a cellular quotient of its 2-skeleton.

The previously recorded equivariant map from the 63 nonzero vectors of \(\mathbb F_2^3\oplus\mathbb F_2^3\) to the nine bipyramid vertices is only a set map. It does not by itself preserve edges, triangles, or incidence. In particular, a linear automorphism over \(\mathbb F_2\) need not preserve Hamming adjacency in the standard 6-cube.

A comparison with \(Q_6\) therefore requires a separately defined chain map and explicit verification of
\[
\partial^{\mathrm{BP}}_k\,f_k
=f_{k-1}\,\partial^{Q_6}_k.
\]
No such chain map is asserted in this PR.

## 5. Verification status

- **EXACT_DEFINITION:** vertices, facets, boundary conventions and \(D_7\)-action are specified above.
- **OPEN / TO RUN:** execute `python scripts/audits/q6_bipyramid_chain_audit.py` and attach the output to CI or the PR.
- **OPEN:** construct (or prove impossible under a specified equivariance requirement) a chain map relating the bipyramid to the standard cubical 2-skeleton of \(Q_6\).
