# GEOM-NARESSI-07 — Singer equivariant structures on the BGTD graph connection

## 1. Question

GEOM-NARESSI-06 identifies the real tangent character of the fixed conic point with the first Singer Fourier sector W1. We now ask whether the existing B7 BGTD graph connection itself selects that character.

The answer is: the connection and its gauge equivalence determine a C7 action on the dual graph cochain complex, but they do not select one of the seven possible character twists. The conic tangent datum selects the twist m=1 externally.

## 2. Gauge-conjugated cyclic action

Let P0 and P1 be the cyclic permutations of the 14 dual vertices and 21 oriented dual edges. Let G0 and G1 be the block-diagonal SO(2) gauge matrices produced by the existing B7 edgewise gauge audit, with
\[
D_{0,\mathrm{BGTD}}G_0=G_1D_{0,\mathrm{fit}}.
\]
The fitted connection is constant on C7 edge orbits, so its graph coboundary is equivariant:
\[
D_{0,\mathrm{fit}}P_0=P_1D_{0,\mathrm{fit}}.
\]
Consequently the BGTD-frame cyclic operators
\[
\rho_0=G_0P_0G_0^{-1},\qquad
\rho_1=G_1P_1G_1^{-1}
\]
satisfy
\[
\rho_0^7=I,\quad \rho_1^7=I,\qquad
D_{0,\mathrm{BGTD}}\rho_0=\rho_1D_{0,\mathrm{BGTD}}.
\]
This is an induced C7-equivariant structure on the rank-two graph complex, not yet a statement about the primal weighted sheaf.

## 3. Seven character twists

For m in Z/7, let R_m=R(2 pi m/7) and let T0,m and T1,m be the constant block-diagonal rotations by R_m on every vertex and edge stalk. Since every edge transport lies in SO(2), all these rotations commute with the BGTD connection blocks. Therefore
\[
\rho_{0,m}=T_{0,m}\rho_0,\qquad
\rho_{1,m}=T_{1,m}\rho_1
\]
again satisfy
\[
\rho_{0,m}^7=I,\quad \rho_{1,m}^7=I,qquad
D_{0,\mathrm{BGTD}}\rho_{0,m}=\rho_{1,m}D_{0,\mathrm{BGTD}}.
\]
The seven twists are distinct as C7 characters on each orbit. The B7 graph connection alone therefore does not distinguish m=0,...,6.

The conic tangent representation supplies the external geometric selection m=1, because its local derivative is multiplication by zeta. In the chosen real basis this is R(2 pi/7), the character of W1.

## 4. What is now established and what remains

- **NUMERIC_MATRIX_IDENTITY_VERIFIED:** the gauge-conjugated C7 action intertwines the BGTD dual-graph D0.
- **PROVED (centrality argument):** all seven constant character twists remain equivariant for an SO(2) connection.
- **EXACT_CONIC_SELECTION:** the conic tangent chooses m=1 among these seven twists.
- **OPEN:** a canonical geometric map from the conic tangent fibre to the BGTD stalk; extension of the chosen equivariant structure to the complete dual D1 complex with the specified face-stalk frames; naturality for the primal weighted BGTD sheaf; compatibility with Fano incidence maps and BBGN Majorana/torsion K_T.

The key distinction is that the B7 transport gives a family of compatible equivariant structures, while the conic chooses one member of that family. The choice is geometrically motivated but is not derived from the B7 connection alone.

## 5. Reproducibility

Run:
\`\`\`bash
python scripts/audit_naressi_07_bgtd_singer_twists.py
\`\`\`
The audit imports the existing B7 gauge data, constructs the 14-vertex/21-edge rank-two graph coboundary, verifies the gauge-conjugated cyclic action, and checks all seven character twists numerically.
