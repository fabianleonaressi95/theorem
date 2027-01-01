# GEOM-BB-35 — A4 descent and the unique (up to sign) Majorana channel intertwiner

## 1. Representation-theoretic opening

GEOM-BB-34 established V8 restricted to S4 is 2 + 3 + 3', and showed that binocular eye exchange is a double transposition. The obstruction to exchanging the two triplets over all S4 is Schur-theoretic: 3 and 3' are inequivalent S4 irreducibles.

The geometrically proper tetrahedral subgroup is A4 normal in S4, with index two. The representation 3' is the sign twist of 3. Since sign is trivial on A4, their restrictions to A4 are equivalent. The eye-swap double transposition belongs to A4. This is the symmetry reduction dictated by the oriented tetrahedral geometry.

## 2. Exact construction

Let B3 and B3' be rational column bases of the two exact GEOM-BB-34 isotypic projectors in the 14-dimensional incidence module W. The audit restricts the 24-element point stabilizer to its 12 even elements, using the cycle action on the four lines not containing the fixed Fano point.

In these bases it computes the 3-dimensional matrices R3(a), R3'(a), for all a in A4, and solves
R3'(a) X = X R3(a), for every a in A4.
The exact rational nullspace has dimension one. Thus there is a nonzero intertwiner X, unique up to scalar. It is invertible, and the induced metrics satisfy
X^T G3' X = c G3, with c a positive rational.
After normalization by c^(-1/2), X gives an orthogonal intertwiner. The only remaining orthogonal ambiguity is its overall sign.

The audit checks all 12 A4 intertwining identities exactly, computes X and its determinant, and verifies that a representative odd S4 element does not intertwine. Thus the reduction to A4 is essential.

## 3. Order-four channel exchange

Write M: V3 -> V3' for the normalized orthogonal map. In the ordered sum V3 direct-sum V3', define
E_A4(x,y) = (M^(-1)y, -Mx).
Then E_A4 squared is -I6 and E_A4 is orthogonal. Because M intertwines A4, this exchange commutes with the diagonal A4 action. The binocular eye-swap element r=(13)(24) in A4 is therefore compatible with this channel exchange.

This constructs the order-four exchange on the two Fano triplet sectors at the representation level. It is not an ordinary order-two swap: its square is the central minus identity on the six-dimensional Majorana space.

## 4. What this does and does not derive

Derived: the proper tetrahedral symmetry reduction makes the two inequivalent S4 triplets equivalent; the A4 intertwiner is one-dimensional and becomes an isometry after positive metric normalization; the resulting channel exchange squares to -I6.

Not yet derived: the specific binocular matrix M from ocular baseline coordinates, the sign of the intertwiner, a canonical identification of the Fano point stabilizer with the binocular tetrahedral frame, and the full Q6 transport. The remaining sign is the expected lift ambiguity, but its physical choice must be fixed by an orientation or Spin-lift convention. This diagonal A4 statement does not prove arbitrary independent left/right transport.

## 5. Exact audit and epistemic status

- PROVED: A4 is the even subgroup of the selected S4 point stabilizer; the eye-swap double transposition lies in A4.
- PROVED: 3 restricted to A4 is equivalent to 3' restricted to A4, because sign is trivial on A4.
- EXACT_CERTIFICATE: rational intertwiner nullspace dimension one; all 12 exact A4 identities; positive rational metric scale; nonzero odd-S4 obstruction; eye-swap compatibility.
- PROVED: after metric normalization, the channel exchange E_A4 is orthogonal and squares to -I6.
- OPEN: geometric baseline-to-intertwiner identification, sign selection, canonical Fano/binocular stabilizer identification, full Q6/Fano cocycle, BBGN coupling, CSS preservation, Lorentz/continuum extension.

## Reproducibility

Run scripts/audit_geom_bb_35_a4_majorana_intertwiner.py
Run python -m unittest discover -s tests -p 'test_geom_bb_35_a4_majorana_intertwiner.py' -v
