# T316 — multiplicity of the sign representation in Q6 two-skeleton homology

**Status:** `EXACT_CERTIFICATE` over \\(\\mathbb Q\\), using exact integer character traces.
**Target:** the standard cubical 2-skeleton \\(Q_6^{(2)}\\), with the six coordinate axes labelled by the pairs \\(01,02,03,12,13,23\\), and the induced coordinate-permutation action of \\(S_4\\).

## Result

\\[
\\boxed{\\dim_{\\mathbb Q}
\\operatorname{Hom}_{S_4}(\\operatorname{sgn},
H_2(Q_6^{(2)};\\mathbb Q))=7.}
\\]

Thus the sign-isotypic component has dimension 7: it consists of seven copies of the one-dimensional sign representation over \\(\\mathbb Q\\). The chain map constructed in the preceding T316 audit supplies one explicit nonzero sign line among these seven.

## Character calculation

The cubical chain dimensions are
\\[
\\dim C_0=64,\\qquad \\dim C_1=192,\\qquad
\\dim C_2=240.
\\]
The 2-skeleton is connected and simply connected: its 1-skeleton is connected, and its 2-cells kill all 1-cycles of the full contractible cube. Hence, in the rational representation ring,
\\[
[H_2]=[C_2]-[C_1]+[C_0]-[\\mathbf1].
\\]
For each \\(g\\in S_4\\), the script computes the trace on \\(C_k\\) by summing over fixed cubical k-cells, including the orientation sign induced on their free coordinate axes. The fixed 0/1 labels on the remaining axes are counted by cycles of the induced coordinate permutation.

| Cycle type | Class size | \\(\\chi_{C_0}\\) | \\(\\chi_{C_1}\\) | \\(\\chi_{C_2}\\) | \\(\\chi_{H_2}\\) | Sign |
|---|---:|---:|---:|---:|---:|---:|
| \\(1^4\\) | 1 | 64 | 192 | 240 | 111 | +1 |
| \\(2,1,1\\) | 6 | 16 | 16 | -12 | -13 | -1 |
| \\(3,1\\) | 8 | 4 | 0 | 0 | 3 | +1 |
| \\(2,2\\) | 3 | 16 | 16 | -12 | -13 | +1 |
| \\(4\\) | 6 | 4 | 0 | -2 | 1 | -1 |

The inner product with the sign character is therefore
\\[
\\begin{aligned}
\\langle\\chi_{H_2},\\operatorname{sgn}\\rangle
&=\\frac1{24}\\left(
111+6(13)+8(3)+3(-13)+6(-1)
\\right)\\\\
&=\\frac{168}{24}=7.
\\end{aligned}
\\]

All 24 group elements are enumerated by the script; the class table above is checked against every element, not merely assumed.

## Interpretation and limits

- The previously constructed tetrahedral-boundary chain map gives one explicit nonzero sign copy.
- The full sign-isotypic component has multiplicity seven, so that map does not exhaust the sign sector.
- This is a rational representation multiplicity. It does not by itself identify a preferred integral direct-sum decomposition of the integral homology lattice.
- No new \\(\\partial^2=0\\) audit is performed; the calculation uses the already established cubical chain complex and its exactness in degrees 0 and 1.

## Reproducibility

```bash
python3 scripts/audits/t316_q6_sign_isotypic_multiplicity.py
python3 -m unittest discover -s tests -p "test_t316_q6_sign_isotypic_multiplicity.py" -v
```
The audit uses only Python's standard library.
