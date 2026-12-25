# T386.25 — All-face finite holonomy factorization on Q6

**Status:** pending CI; mathematical scope is an exact rational fibre identity plus exhaustive finite face enumeration.

## Scope

A coordinate square is indexed by \\( (x;i,j) \\), with \\(i<j\\) and \\(x_i=x_j=0\\). There are \\(15\\) coordinate pairs and \\(16\\) choices of the other four bits for each pair, hence \\(240\\) squares.

For each of the 15 coordinate pairs, the exact SymPy rational fibre matrices satisfy
\\[
C_{ij}=W_iW_j-W_jW_i
=(H_{ij}^{\\Lambda}-I)W_jW_i,
\\qquad
H_{ij}^{\\Lambda}=W_iW_jW_i^{-1}W_j^{-1}.
\\]
The transports in this finite model are position-independent. Thus the same exact fibre identity applies at each of the 16 base vertices for a given coordinate pair. The script verifies the 15 unique rational matrix identities and separately enumerates/classifies all 240 face incidences; it does not pretend to recompute 240 different fibre matrices.

## Certified combinatorial targets

- 240 coordinate squares in total;
- 15 coordinate pairs, with 16 faces per pair;
- 96 same-block faces: nonzero incidence defect and nontrivial finite holonomy;
- 144 mixed-block faces: zero incidence defect and identity finite holonomy;
- orientation reversal checked for all 15 coordinate pairs;
- 57 distinct vertices can base at least one coordinate square.

The last count is
\\[
\\sum_{k=2}^{6}\\binom{6}{k}
=64-\\binom60-\\binom61=57.
\\]
A vertex can base a square precisely when at least two of its six coordinates are zero. The number 22 is instead \\(\\binom60+\\binom61+\\binom62\\), the number of subsets of coordinates of size at most two; it is not the number of distinct base vertices.

The classification follows the two 3-coordinate blocks \\(\\{0,1,2\\}\\) and \\(\\{3,4,5\\}\\).

## Interpretation

This is an exact rational finite-holonomy factorization on the specified exterior fibre representation, combined with exhaustive face incidence counts. It does not identify the finite defect with infinitesimal Cartan curvature: T386.22 addresses the latter through the quadratic Taylor coefficient of the group-valued holonomy.

Nor does this alone establish a global geometric Bochner–Weitzenböck theorem, a smooth limit, or the full spectrum/kernel.

## Reproducibility

```bash
python -m pip install sympy numpy scipy
python scripts/audits/q6_bgn_all_face_holonomy_factorization.py
```
