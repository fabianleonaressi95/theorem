# Track B: executable prefixwise audit for anisotropic RGS sectors

**Status: audit engine and regression tests added; actual métro inputs OPEN.**

The fixed archive-defined source frame is
\[
Y=[Y_A\;Y_B]=[Q_{\rm tangent}J_A\;Q_{\rm tangent}J_B]
\in\mathbb R^{192\times6}.
\]
The engine accepts one transfer \(I_1:C^1(Q6)\to C^1(T_U)\) and all 305
restriction matrices \(\rho_{1,r}:C^1(T_U)\to C^1(N_r)\). It computes
\[
Y_r=\rho_{1,r}I_1Y,\quad G_{s,r}=Y_{s,r}^{T}M_{1,r}Y_{s,r},
\quad Z_{s,r}=Y_{s,r}G_{s,r}^{-1/2}.
\]
For jointly active prefixes it records the complete whitened Hodge block,
the two anisotropy invariants, Gram eigenvalues, and metric/Hodge cross-block
singular values. Rank loss is explicitly labelled SECTOR_DEGENERATE.

The optional cochain gate checks
\[
\rho_{1,r}d_U^0=d_{N_r}^0\rho_{0,r},\qquad
\rho_{2,r}d_U^1=d_{N_r}^1\rho_{1,r}.
\]
If matrices are absent, the result is OPEN; missing maps are never treated
as commuting.

## Input boundary

The caller must supply actual matrices from one and the same relative
triangulation and filtration. The engine does not construct \(T_U\),
\(N_r\), \(I_1\), or \(\rho_{k,r}\). Ambient link screens are not valid
substitutes. Synthetic fixtures are used only for software regression tests,
never as evidence of geometric preservation.

## Scope

**Implemented:** fail-closed numerical audit of the two fixed six-column
cochain sectors once actual relative-metro matrices are supplied.

**Still OPEN:** common relative triangulation; actual prefix restrictions and
Hodge matrices; PL ball/sphere recognition; induced \(H^0,H^1\) inclusion
certificates; geometry-to-cochain derivative from the gradient–barycenter
susceptibility. No preservation theorem or proof of Adiprasito 9.2 is claimed.
