# T386.25 — All-face finite holonomy factorization on Q6

**Status:** `EXACT_RATIONAL_ALL_240_FACE_CERTIFICATE`.

## Scope

This audit extends the local coordinate-pair calculation of T386.24 to every oriented square of the 2-skeleton of the 6-cube. A face is indexed by \((x;i,j)\), with \(i<j\), \(x_i=x_j=0\), and there are exactly 240 such faces.

For each face, the exact SymPy rational matrices satisfy
\[
C_{ij}(x)=W_iW_j-W_jW_i
=(H_{ij}^{\Lambda}-I)W_jW_i,
\qquad
H_{ij}^{\Lambda}=W_iW_jW_i^{-1}W_j^{-1}.
\]
The transports in this finite model are position-independent, so the same coordinate-pair fibre identity occurs at each of the 16 admissible base vertices. The script nevertheless enumerates all 240 faces and checks the classification face by face.

## Certified counts

- 240/240 oriented squares checked;
- 15 coordinate pairs, with 16 faces per pair;
- 96 same-block faces: nonzero incidence defect and nontrivial finite holonomy;
- 144 mixed-block faces: zero incidence defect and identity finite holonomy;
- orientation reversal checked for all 15 coordinate pairs;
- 22 admissible face-base vertices occur (those with at least two zero coordinates); vertices with fewer than two zero coordinates cannot base a coordinate square.

The classification follows the two 3-coordinate blocks \(\{0,1,2\}\) and \(\{3,4,5\}\).

## Interpretation

This is an exact rational finite-holonomy factorization on the specified exterior fibre representation. It gives a facewise account of the nonzero composition defect in the cellular Dirac square. It does not identify the finite defect with the infinitesimal Cartan curvature: T386.22 addresses the latter through the quadratic Taylor coefficient of the group-valued holonomy.

Nor does this alone establish a global geometric Bochner–Weitzenböck theorem, a smooth limit, or the full spectrum/kernel.

## Reproducibility

```bash
python -m pip install sympy numpy scipy
python scripts/audits/q6_bgn_all_face_holonomy_factorization.py
```
