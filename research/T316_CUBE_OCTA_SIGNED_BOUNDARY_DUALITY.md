# T316 — Signed cube/octahedron boundary duality

## Orientation convention

Orient each cube edge from coordinate \(-1\) to \(+1\). Orient each square face outward: if \(n\) is its outward normal, choose its ordered tangent basis \((u,v)\) so that \(n\cdot(u\times v)>0\). The ambient orientation on the cube boundary is the one induced by the standard orientation of \(\mathbb R^3\).

For every primal cell \(\sigma\), orient its dual cell \(\sigma^*\) by the convention
\[
\operatorname{or}(\sigma)\wedge\operatorname{or}(\sigma^*)
=\operatorname{or}(S^2).
\]
This is the standard complementary-orientation convention for cellular Poincaré duality.

## Signed matrices

Write \(B_0:C_1(C_3)\to C_0(C_3)\) and \(B_1:C_2(C_3)\to C_1(C_3)\), with columns indexed by source cells. The dual octahedral cells have reversed dimensions. With the convention above, the signed dual boundary matrices are
\[
\boxed{D_2=-B_0^{\mathsf T}},\qquad
\boxed{D_1=+B_1^{\mathsf T}}.
\]
Here \(D_2:C_2(O_3)\to C_1(O_3)\) and \(D_1:C_1(O_3)\to C_0(O_3)\). The signs are degree-dependent; they are not an arbitrary unsigned identification.

The script constructs the oriented cube matrices geometrically, checks every signed entry in the two transpose identities, and reports the resulting signed incidence counts. It also checks the dual matrices' dimensions and their consistency.

## Classification

**EXACT_CERTIFICATE:** signed local incidence duality under the stated orientation convention.

The calculation is local to the boundary of one 3-cube. It does not assert that all 64 Q6 states form an octahedron, nor a global Q6 chain equivalence. The factorwise Q6 lift still requires a separately specified product orientation and tensor/Koszul sign audit. This does not repeat the prior homology computation; the zero composition is included only as a consistency check on the newly constructed signed matrices.

## Reproduction

```bash
python scripts/audits/t316_cube_octa_signed_boundary_duality.py
python -m unittest tests.test_t316_cube_octa_signed_boundary_duality -v
```
