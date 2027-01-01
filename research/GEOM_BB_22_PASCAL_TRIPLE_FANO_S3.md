# GEOM-BB-22 — Pascal triple, Fano line, and the local S3-to-S4 comparison

## 1. Aim and boundary

GEOM-BB-20 gives six distinct points on a fixed nonsingular complex conic and the three opposite-side intersections A, B, C on the Pascal line. GEOM-BB-21 proves that the six conic vertices cannot be injected into PG(2,2) as a 6-cap.

This dossier does not weaken that obstruction. It studies only the derived, already-collinear triple (A,B,C). The bridge below is a finite incidence model after choosing an ordering of the Pascal triple and a labelled Fano line. It is not a canonical map from the complex conic to the Fano plane.

## 2. Typed map to a Fano flag

Write the ordered Pascal triple as (A_1,A_2,A_3), where, for a labelled hexagon P_1,...,P_6, one may take
A_1=(P_1P_2)∩(P_4P_5),
A_2=(P_2P_3)∩(P_5P_6),
A_3=(P_3P_4)∩(P_6P_1).
Pascal's theorem says these three points lie on one projective line r_P.

In PG(2,2), use vector labels
p_1=(1,0,0), p_2=(0,1,0), p_3=(1,1,0).
They form the Fano line L={p_1,p_2,p_3}. Once an ordering of r_P and this labelled Fano line are chosen, define
phi(A_i)=p_i.
The image is the typed line datum (L; p_1,p_2,p_3), equivalently the three flags (p_i,L).

This is a bijection of the three marked points, not an incidence-preserving map of the six-vertex hexagon. It preserves exactly the incidence “all three derived points lie on one line”. It forgets the conic coordinates, cross-ratios/moduli, six original labels, and the other Pascal/Brianchon data.

## 3. Exact S3 action inside GL(3,2)

Every permutation sigma of {p_1,p_2,p_3} extends uniquely to a linear map on their 2-dimensional span, because p_3=p_1+p_2. Extend it to F_2^3 by fixing p_4=(0,0,1). This gives a subgroup
S3 = GL(2,2) -> GL(3,2)
preserving L pointwise as a set and fixing p_4.

The six matrices are distinct; they preserve the Fano line and compose according to S3. Thus the ordered Pascal triple carries the same S3 permutation action as the labelled Fano line. This is an exact finite equivariance statement relative to the chosen orderings.

The full setwise stabilizer of L in GL(3,2) has order 24 (isomorphic to S4); the displayed S3 is a chosen complement/section of the action on L, not the whole stabilizer. The section depends on the chosen complementary vector p_4.

## 4. Comparison with T306 and its local S4

T306 supplies a local S4 action from a chosen Fano point stabilizer and a section/orientation datum. Independently, the S3 above embeds abstractly into S4 as the subgroup fixing a fourth label. Under that chosen embedding, the sign character restricts as
sgn_{S4}|_{S3}=sgn_{S3}.
Consequently the determinant/orientation line used in GEOM-BB-19 restricts to the sign line of permutations of the ordered Pascal triple.

Important limitation: the S4 stabilizing the chosen Fano line and the S4 used by T306 (a chosen point stabilizer) are not identified canonically by this construction. An isomorphism between them, and a conjugacy/duality choice relating their actions on the relevant modules, is additional data. The equality of sign characters is an abstract subgroup statement; it does not yet prove that the T306 3D rotation matrices equal the Fano-line permutation representation.

## 5. Exact finite audit

The companion audit constructs all six S3 matrices over F_2, checks:
1. the six matrices are distinct and invertible;
2. each preserves L={1,2,3} and fixes p_4=4;
3. the action on L is the full symmetric group S3;
4. matrix composition agrees with permutation composition;
5. the ordered-triple map phi is equivariant;
6. the embedding S3 -> S4 fixing the fourth label is a homomorphism;
7. the S4 sign character restricts to the S3 sign character.

All calculations use exact integer/bit arithmetic. This certifies the finite representation model, not a geometric identification of the conic's moduli with Fano data.

## 6. Relation to Q6 and Majorana channels

At this stage the result is a local finite symmetry on a three-element incidence object. To act on the two Q6 Majorana triplets, one would still need:
- a specified pair of S3 actions (one per channel) or a diagonal action;
- an explicit map from the Fano-line frame to the T306 local S4 frames;
- the corresponding cocycle and transition functions on overlaps;
- verification that the resulting matrices preserve the relative complex structure J_Q from GEOM-BB-18;
- a separate check of the induced action on the CSS code space.

None of these follows merely from the abstract S3 embedding. No full GL(3,2) action on a generic complex Pascal hexagon is claimed.

## 7. Epistemic status

- **PROVED:** the Pascal-derived triple is collinear; after choosing ordered frames, its three labels are S3-equivariantly identified with the three points of a selected Fano line.
- **EXACT_CERTIFICATE:** six explicit F_2-linear maps form the S3 subgroup of GL(3,2); the ordered-triple action, S3->S4 embedding, and sign-character restriction are checked exhaustively.
- **CONDITIONAL:** interpreting the chosen orderings as geometric orientation data, or identifying the line-stabilizer S4 with T306's point-stabilizer S4.
- **OPEN:** a canonical choice of the Fano line/frame from the complex Pascal configuration; canonical line-stabilizer/point-stabilizer comparison; equality with T306's SO(3) matrices; Q6/Majorana bundle transport; CSS preservation; BBGN torsion compatibility.

No physical law, Lorentz boost, continuum limit, or BBGN torsion identity is asserted.

## 8. Reproducibility

```sh
python scripts/audit_geom_bb_22_pascal_triple_fano_s3.py
python -m unittest discover -s tests -p 'test_geom_bb_22_pascal_triple_fano_s3.py' -v
```
