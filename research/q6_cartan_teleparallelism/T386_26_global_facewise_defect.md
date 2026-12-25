# T386.26 — Global facewise incidence/holonomy block match

**Status:** pending CI. This audit connects the local fibre calculation to the assembled global sparse cellular operators.

## Construction

Import the T386.14 global covariant Dirac assembly and extract
\\[
d_0^\\nabla=D[4096:16384,0:4096],\\qquad
d_1^\\nabla=D[16384:,4096:16384].
\\]
Form the actual global composition \\(C_{glob}=d_1^\\nabla d_0^\\nabla\\). For every oriented square \\(f=(x;i,j)\\), the script checks its 64-row block against the local commutator
\\[
C_f=W_iW_j-W_jW_i.
\\]
It also checks that this row block has no support on any vertex fibre except the opposite corner \\(x+e_i+e_j\\), where the commutator block must occur.

## Checks

- all 240 global face-row blocks inspected;
- 96 same-block faces have nonzero commutator blocks;
- 144 mixed-block faces have zero commutator blocks;
- each global block matches its local fibre commutator within sparse assembly tolerance \\(10^{-12}\\);
- no off-target vertex-fibre support is allowed.

This is a numerical sparse global assembly check built from exact rational local fibre matrices; it is not an exact rational certificate for the entire 31,744-dimensional global matrix. It does not establish a smooth Bochner–Weitzenböck identity or a continuum limit.

## Reproducibility

```bash
python -m pip install sympy numpy scipy
python scripts/audits/q6_bgn_global_facewise_defect.py
```
