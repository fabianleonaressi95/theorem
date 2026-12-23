# Q6 36D tensor carrier as an S4 x S4-equivariant octahedral product

**Status: EXACT_CERTIFICATE for the finite cellular model and its rational homology.**
**Parent:** PR #1681 (binary polyhedral / Klein S4 stabilizer bridge).

## 1. Geometric realization of the six-point factor

The S4 stabilizer in GL(3,2) acts on its six non-fixed nonzero vectors. PR #1681 identifies this six-point action with the action of S4 on the six 2-subsets of {0,1,2,3}. Pairing each 2-subset with its complement gives three opposite pairs. These six points are therefore the vertices of an octahedron.

Take the simplicial boundary of this octahedron:
- 6 vertices;
- 12 edges (all pairs except the 3 opposite pairs);
- 8 triangular faces (one choice from each opposite pair).

It is a triangulated 2-sphere. The S4 action preserves this complex. It is the full octahedral action on the six vertices; its orientation character on H2(S2) is the sign character of S4. This point matters: the action is not assumed to be orientation-preserving.

## 2. Product construction

Take the product CW complex
\[
X = \partial O \times \partial O \cong S^2\times S^2.
\]
The product cellular boundary is
\[
\partial(a\times b)=\partial a\times b
+(-1)^{\dim a}a\times\partial b.
\]
The exact cell counts are:

| Dimension | Cells |
|---:|---:|
| 0 | 36 |
| 1 | 144 |
| 2 | 240 |
| 3 | 192 |
| 4 | 64 |

The group S4 x S4 acts cellularly, independently on the two factors. The 36 vertices form one orbit, with stabilizer order 576/36=16.

## 3. Exact chain and homology certificate

The audit constructs all oriented cellular boundary matrices over Z, verifies ∂²=0, and checks equivariance of every boundary under all 24 x 24 = 576 group elements. Exact Gaussian elimination over Q gives

\[
(\operatorname{rank}\partial_1,\ldots,\operatorname{rank}\partial_4)
=(35,109,129,63).
\]

Hence
\[
\boxed{(b_0,b_1,b_2,b_3,b_4)=(1,0,2,0,1),\quad \chi(X)=4.}
\]
This is the expected homology of S2 x S2. The action on homology is also recorded exactly:
- H0: trivial;
- H2: sign-left plus sign-right;
- H4: sign-left tensor sign-right.

## 4. Reconciliation with the Q6/GAP module

The 6D S4 permutation module on the six 2-subsets is the restriction of the 6D augmentation module identified in PR #1681. The 36 vertices of X carry the tensor product of the two six-point permutation modules. Thus the 36D tensor carrier in
\[
60=6+6+6+6+36
\]
has an explicit S4 x S4-equivariant topological realization as the vertex permutation module of X.

This is a realization of the **36D representation carrier**, not an identification of X with the original 64-vertex Q6 cube or its cubical skeleton.

## 5. Critical non-identifications

Three complexes remain distinct:

1. The Q6 cubical 2-skeleton has f-vector (64,192,240) and Betti numbers (1,0,111).
2. The Q6 cubical 4-skeleton has H4 of rank 11 (T170), so it cannot be homotopy equivalent to a connected compact 4-manifold.
3. The octahedral product X has f-vector (36,144,240,192,64) and is S2 x S2.

The shared count of 240 two-cells is only a numerical coincidence at this stage. No chain map, quotient map, or cellwise identification between the Q6 cubical complex and X is claimed.

Likewise, the appearance of an S4 subgroup inside PSL(2,7), the automorphism group of the Klein quartic, does not make X the Klein quartic. X is a four-dimensional product manifold, whereas the Klein quartic is a genus-three surface. An S4-equivariant map or quotient connecting these objects remains OPEN.

## 6. Reproduction

~~~bash
python audits/q6_s4_octahedral_product_bridge.py
python -m pytest -q tests/test_q6_s4_octahedral_product_bridge.py
~~~

The implementation uses only the Python standard library and exact rational arithmetic.
