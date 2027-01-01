# GEOM-BB-24 — Explicit orthogonal intertwiner: Pascal S3 to the T306 tetrahedral action

## 1. Goal

GEOM-BB-22 constructs the Pascal-derived S3 action on a selected Fano line. GEOM-BB-23 uses the proper-rotation representation
R(sigma)=sgn(sigma) P_sigma
on each three-dimensional Majorana channel.

T306 defines the tetrahedral proper-rotation representation of S4 as the sign twist of the standard three-dimensional representation. Restrict S4 to the subgroup fixing the fourth vertex, identified with S3. This dossier constructs an explicit orthogonal intertwiner between these two S3 representations.

## 2. The two representations

Let V=R^3 with the Pascal/Majorana action
R(sigma)=sgn(sigma)P_sigma,
where P_sigma permutes the first three coordinates.

Let W be the standard S4 module
W={y in R^4 : y_1+y_2+y_3+y_4=0}.
For sigma in S3, embed it in S4 by fixing coordinate 4. The restricted T306 action is
rho(sigma)=sgn(sigma) P_4(sigma)|_W.
Both are orthogonal representations with determinant +1.

## 3. Explicit intertwiner

Define the 4x3 rational matrix
O = (1/6) [
  [ 5, -1, -1 ],
  [-1,  5, -1 ],
  [-1, -1,  5 ],
  [-3, -3, -3 ]
].

Its columns lie in W. Direct multiplication gives
O^T O = I_3,
so O is an isometric embedding V -> W. For every sigma in S3,
rho(sigma) O = O R(sigma).
Thus O is an explicit orthogonal intertwiner, not merely an abstract equivalence.

A useful factorization explains its construction. Let T(x_1,x_2,x_3)=(x_1,x_2,x_3,-x_1-x_2-x_3), so T maps into W and intertwines the permutation actions. Then
T^T T = I_3 + 11^T,
and
O = T (I_3 - (1/6)11^T).
The second factor is the inverse square root of T^T T: it acts by 1/2 on span(1,1,1) and by 1 on its orthogonal complement. Hence O is the polar-normalized intertwiner.

## 4. Exact finite certificate

The companion audit uses integer matrices, avoiding floating-point arithmetic. It verifies:
1. every column of 6O lies in W;
2. (6O)^T(6O)=36 I_3;
3. all six S3 matrices R(sigma) have determinant +1 and are orthogonal;
4. the induced rho(sigma) preserves W and has determinant +1 on W;
5. rho(sigma)(6O)=(6O)R(sigma) for all six permutations;
6. both representation laws hold for all 36 pairs.

The determinant of rho on W is +1 because det(P_4|W)=sgn(sigma), and the additional sign twist contributes another factor sgn(sigma).

## 5. Meaning for the two Majorana channels

The same O identifies the Pascal-derived proper-rotation representation with the restricted T306 tetrahedral representation on either Majorana triplet. Therefore the diagonal action on the two channels is intertwined by diag(O,O), and the independent left/right actions are intertwined by O on each side.

This is the missing explicit representation-level bridge from GEOM-BB-23 to the chosen T306 S4 model.

It does NOT yet construct a geometric transition cocycle, derive the choice of the fourth tetrahedral label from the binocular configuration, identify the Fano line stabilizer with the T306 point stabilizer canonically, or prove CSS-code preservation. Those remain additional tasks.

## 6. Epistemic status

- **PROVED:** O^T O=I and rho(sigma)O=OR(sigma) for every sigma in S3; explicit orthogonal equivalence of the restricted representations.
- **EXACT_CERTIFICATE:** exhaustive integer-matrix audit of all six elements and 36 group products.
- **CONDITIONAL:** interpreting the chosen S3 subgroup and fourth label as the geometrically preferred binocular/T306 frame.
- **OPEN:** canonical selection from Pascal/Vesica/Vieth-Muller data; gluing local intertwiners into a bundle cocycle; continuous spin-connection coupling in this identification; CSS preservation; BBGN torsion compatibility.

No full S4 or GL(3,2) representation on the six Majoranas is claimed, and no physical dynamics is inferred.

## 7. Reproducibility

```sh
python scripts/audit_geom_bb_24_explicit_s3_t306_intertwiner.py
python -m unittest discover -s tests -p 'test_geom_bb_24_explicit_s3_t306_intertwiner.py' -v
```


## 8. Terminological precision (clarification added in GEOM-BB-25)

The sign-twisted standard representation of S4 is an S4-to-SO(3) representation, but it is not the ordinary vertex-permutation representation of a regular tetrahedron. The latter has orientation-preserving subgroup A4. The image of the sign-twisted standard representation is the octahedral rotation group. Therefore “T306 tetrahedral action” is shorthand for the S4 sign-twisted standard model, not a claim that every element acts as a proper symmetry of one tetrahedron. See GEOM-BB-25 for the exact binocular eye-swap computation and the distinction.
