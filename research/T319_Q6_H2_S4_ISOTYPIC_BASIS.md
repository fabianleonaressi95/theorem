# T319 — explicit rational S4-isotypic basis of cubical Q6 homology

**Target:** the standard cubical 2-skeleton on six coordinate axes, with axes labelled by the six 2-subsets of {0,1,2,3}.  
**Status intended by the audit:** `EXACT_CERTIFICATE`, conditional on the Python 3.11 workflow passing.

## What is constructed

The script builds the oriented square boundary map
\[
\partial_2:C_2(\mathbb Q)\cong\mathbb Q^{240}\longrightarrow
C_1(\mathbb Q)\cong\mathbb Q^{192}
\]
from the cubical incidence formula, computes an exact rational nullspace basis, and obtains
\[
\dim H_2=\dim\ker\partial_2=240-129=111.
\]
It then constructs the induced action of all 24 elements of the coordinate-permutation subgroup \(S_4\) on this concrete kernel basis. The action includes the orientation sign on each ordered square.

For each rational irreducible character \(\chi\) of \(S_4\), it forms the central idempotent
\[
e_\chi=\frac{\chi(1)}{24}\sum_{g\in S_4}\chi(g^{-1})\rho(g)
\]
and extracts an explicit basis of its image. Concatenating the five image bases gives an explicit rational invertible 111 by 111 basis-change matrix \(T\). The script checks the representation law for all 576 pairs and verifies that every conjugated action matrix \(T^{-1}\rho(g)T\) is block diagonal for the five isotypic blocks.

## Expected block dimensions

\[
\begin{array}{c|ccccc}
\text{isotypic type}&\mathbf1&\mathrm{sgn}&V_2&V_3&V_3\otimes\mathrm{sgn}\\
\hline
\text{dimension}&1&7&10&36&57
\end{array}
\]
Thus
\[
H_2\cong\mathbf1\oplus7\,\mathrm{sgn}\oplus5V_2
\oplus12V_3\oplus19(V_3\otimes\mathrm{sgn})
\]
as a rational \(S_4\)-module.

## Scope boundary

This is an explicit basis change for the actual cubical \(H_2\) representation restricted to \(S_4\). It does **not** construct a cubical action of \(GL(3,2)\), which is ruled out by the independent automorphism obstruction, and it does not construct the continuous 20-body/24-hinge HEUREKA motion. Nor does it yet give a basis change to the full restricted \(GL(3,2)\)-module direct sum from T316/T318. That latter stronger bridge remains open.

## Reproduction

```bash
python3 scripts/audits/t319_q6_h2_s4_isotypic_basis.py
```
