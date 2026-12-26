# Six-dimensional extensions and antipodal odd-sector audit

**Status: OPEN — executable audit added, not yet run.** This note records the exact lift from a cocycle to a six-dimensional extension and the checks encoded in the updated script. It does not claim that the extension enumeration has passed.

## From cocycles to extensions

Let (A_g\in GL(5,\mathbb F_2)) be the quotient action on (E_i), and let
(z_g\in E_i^*\) be a left 1-cocycle for the contragredient action
(D_g=A_g^{-T}):
\[
z_{gh}=z_g+A_g^{-T}z_h.
\]
Writing vectors in row convention, set
\[
b_g=z_g^T A_g.
\]
Then
\[
b_{gh}=b_h+b_gA_h,
\]
so the block matrices
\[
R_g=\begin{pmatrix}1&b_g\\0&A_g\end{pmatrix}
\]
satisfy (R_{gh}=R_gR_h). They define the extension
\[
0\longrightarrow\mathbf1\longrightarrow V_z
\longrightarrow E_i\longrightarrow0.
\]

## Odd-sector fixed points

For a covector (c=(1,x)), with (x\in\mathbb F_2^5), fixedness under (R_g) is
\[
b_g+xA_g=x.
\]
The script enumerates the 32 possible (x) and computes
\[
\Theta_z(g)=\#\{x\in\mathbb F_2^5:b_g+xA_g=x\}.
\]
It generates the group from the lifted matrices, checks the ((2,3,5)) relators and order 60, reconstructs conjugacy classes, and records the class-size/order/(\Theta) data for every cohomology class.

For the two ordinary 3-dimensional icosahedral characters, simultaneous vanishing is tested by the exact integer conditions
\[
\Theta(5A)=\Theta(5B),\qquad
96-15\Theta(2A)+12\Theta(5A)=0.
\]
The order-3 value is retained in the output as an independent audit datum.

## Reproduction

\`\`\`sh
python3 scripts/audits/q6_a5_h1_5d.py
\`\`\`

The updated script performs the extension lift and enumeration after computing (Z^1/B^1). Its assertions are intended to fail closed if a relator, group-order, class-size, or extension-count check fails.

## Epistemic status

- **PROVED algebraically, conditional on the cocycle representatives:** the block-lift identity above.
- **OPEN:** actual execution of the expanded script; the resulting six-dimensional character table; which extension classes have (m_3=m_{3'}=0); classification up to isomorphism after quotient-automorphism orbits.
- No CI success is claimed. No merge is performed.
