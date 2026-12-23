# T316 — S4-equivariant chain map from the tetrahedral boundary to Q6

**Status:** `EXACT_CERTIFICATE` over \\(\\mathbb Z\\); executable standard-library Python audit.
**Scope:** the oriented boundary complex of a tetrahedron (a triangulated \\(S^2\\)) maps to the standard cubical 2-skeleton of \\(Q_6\\). This is not a map from the filled 3-simplex.

## Coordinate action

Label the six coordinate axes of \\(Q_6\\) by the six pairs
\\[
01,\;02,\;03,\;12,\;13,\;23.
\\]
The group \\(S_4\\) acts on these axes by permuting the labels. This induces an action on Q6 vertices, oriented edges, and oriented squares.

Let \\(e_m=(-1)^m[0,\ldots,\\widehat m,\ldots,3]\\) be the four oriented triangular faces in the boundary of the positively oriented tetrahedron. The induced action is
\\[
g e_m=\\operatorname{sgn}(g)e_{g(m)}.
\\]

## Reference 2-cycle

Take the 3-cube of Q6 with free coordinates
\\[
03,\;13,\;23
\\]
and all other coordinates fixed to zero. Let \\(z\\) be its oriented cubical boundary, a sum of six Q6 squares. By the cubical boundary identity, \\(\\partial_2z=0\\).

The stabilizer of the omitted vertex 3 is the subgroup \\(S_3\\) permuting 0,1,2. It permutes the three free coordinates of the reference cube, so its action on the oriented 3-cube — and hence on its boundary — is its permutation sign:
\\[
h z=\\operatorname{sgn}(h)z,\\qquad h\\in S_3.
\\]
This is exactly the stabilizer character required by the oriented face module.

## Chain map

Set \\(F_0=0\\), \\(F_1=0\\), and define \\(F_2(e_3)=z\\). Extend by equivariance:
\\[
F_2(e_{g(3)})=\\operatorname{sgn}(g)\\,g z.
\\]
The stabilizer identity above makes this definition independent of the choice of \\(g\\). Equivalently, for \\(m<3\\), \\(F_2(e_m)=-(3\;m)z\\).

Every face image is a 2-cycle. Therefore
\\[
\\partial_2^{Q_6}F_2=0=F_1\\partial_2^{\\partial\\Delta^3},
\\qquad
\\partial_1^{Q_6}F_1=0=F_0\\partial_1^{\\partial\\Delta^3}.
\\]
The audit checks equivariance for all 24 elements of \\(S_4\\), with integral coefficients.

## Nonzero induced map on H2

The fundamental cycle of the tetrahedral boundary is \\(\\sum_{m=0}^3e_m\\). Its image is a nonzero integral 2-cycle supported on 24 Q6 squares (the audit verifies the exact support and coefficients). The target is the 2-skeleton, so it has no 3-chains: a nonzero 2-cycle cannot be a 2-boundary there. Hence the induced map
\\[
H_2(\\partial\\Delta^3;\\mathbb Z)\\longrightarrow
H_2(Q_6^{(2)};\\mathbb Z)
\\]
is nonzero and S4-equivariant. In particular, the tetrahedral orientation/sign representation is genuinely present in the Q6 2-skeleton homology.

## Important limitation

This chain map is defined on the **tetrahedral boundary** only. It does not extend to the filled tetrahedron with a zero 3-chain in the target: the fundamental 2-cycle has nonzero image, while the target has no 3-cells. This is expected and is precisely what allows a nonzero map on \\(H_2\\).

This construction supplies the chain-level realization missing from the transported Ext comparison. It does not identify the entire cube-face module with the Q6 six-pair module, and it does not assert a chain equivalence or a PSU/Anti-Twin identification.

## Reproducibility

Run:
```bash
python3 scripts/audits/t316_equivariant_tetra_q6_chain_map.py
```
The audit uses only the Python standard library and exact integer arithmetic.
