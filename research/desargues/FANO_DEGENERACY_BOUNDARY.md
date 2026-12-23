# Fano plane: boundary of strict Pappus and Desargues configurations

## Result

The Fano plane is PG(2,2), hence a projective plane over F2. It is
Desarguesian. However, the finite plane is too small to contain either of
the strict configurations used by the AFP Hessenberg transfer:

- Two distinct lines meet in one point, so their union has exactly five
  points. There cannot be six pairwise distinct carrier points on those two
  lines. Thus the repository's six-distinct-point Pappus input has no
  instances in PG(2,2).
- For a fixed center O, the three lines through O pair the other six points
  into three rays. Exhausting every assignment of the rays to A,B,C and every
  choice of one endpoint per ray gives no assignment for which both triangles
  ABC and A'B'C' are noncollinear. Therefore the seven-distinct-point AFP
  Desargues configuration also has no instances in the Fano plane.

This does not mean that the Fano plane fails Pappus or Desargues. Both
theorems hold in PG(2,2), as in every projective plane over a field. It means
only that these particular strict nondegenerate input records are empty in
this smallest plane. The Pappus property in the six-distinct-point
formulation is vacuous there, and the AFP theorem statement has no
nondegenerate seven-point instance there.

## Exact exhaustive certificate

Run:

    python scripts/audits/audit_fano_desargues_degeneracy.py
    python -m unittest discover -s tests -p 'test_fano_desargues_degeneracy.py'

The audit uses the seven nonzero vectors of F2^3, with join
{p,q,p+q}, and checks all seven lines, all 42 ordered pairs of distinct
lines, and all 336 center/ray/endpoint assignments. No floating point,
random sampling, or external algebra package is used.

Expected exact counts:

| Quantity | Count |
|---|---:|
| Fano points / lines | 7 / 7 |
| Ordered distinct line pairs | 42 |
| Union size of two distinct lines | 5 |
| Six-distinct-point Pappus inputs | 0 |
| Center/ray/endpoint assignments | 336 |
| Assignments with both triangles noncollinear | 0 |
| Strict seven-distinct-point Desargues inputs | 0 |

## Consequence for the Hessenberg project

The Fano certificate remains an exact finite incidence certificate, not a
nontrivial test of the six-call Hessenberg proof transfer. The field-coordinate
Desargues proof in README.md is a separate theorem in PG(2,K). Neither finite
Fano enumeration nor the field-coordinate argument proves Pappus implies
Desargues for arbitrary abstract projective planes. That general implication
remains OPEN until the synthetic transfer obligations in
HESSENBERG_PROOF_TRANSFER.md are discharged.
