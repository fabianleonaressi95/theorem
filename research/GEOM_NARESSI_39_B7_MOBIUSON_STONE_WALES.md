# GEOM-NARESSI-39 — B7, Möbiuson and Stone–Wales: the punctured-equator bridge

**Status:** exact finite/topological model; identification with the Cartan/BGTD connection remains OPEN.

## 1. Why the earlier Stone–Wales identification must be corrected

The repository's fullerene operation is the pyracylene **SW_5|6** dual-edge flip:
\[
5/6/6/5\longrightarrow 6/5/5/6.
\]
It is the 90-degree C60 reconnection, not the graphenic SW_6|6 move producing a 5–7–7–5 patch. The C60 audit preserves (V,E,F)=(60,90,32), the 12 pentagons and 20 hexagons, and has exact chain-map certificates (PRs #449 and #557). The later curvature/spectral and electronic pilots are recorded in #679. None of these operations is a local move on B7, and none identifies C60 with B7.

Accordingly, Stone–Wales is retained as a **separate local reconnection model**. The possible bridge is only at the level of defect bookkeeping and transport, and must be proved by an explicit map before any identification is claimed.

## 2. B7 equator and the flat-extension obstruction

B7 is the heptagonal bipyramid: its equator is a cycle C7, and its two apices cap that cycle by two disks (seven triangles per cap). The full B7 surface is S², so
\[
H^1(S^2;\mathbb F_2)=0.
\]
Therefore a flat rank-one sign local system on the *whole* B7 cannot have Wilson sign -1 around the equator: the equator bounds either cap. This is the same general obstruction pattern recorded in the Q6 Möbius work (T250), and it prevents us from assigning a Möbius sign to the unpunctured B7 while claiming flatness.

There is, however, a precise topological setting in which the sign is allowed: remove both apices (equivalently, remove the interiors of both polar caps). The remaining base is a cylinder
\[
S^2\setminus\{N,S\}\simeq S^1\times\mathbb R,
\qquad \pi_1\cong\mathbb Z.
\]
The equator is now a generator. A flat sign local system may assign it holonomy -1. This is the correct base for a B7 **Möbiuson** candidate: not a nonorientable B7 surface, but a nontrivial line/fibre transport over the punctured equatorial cylinder.

## 3. Seven-step Spin/Majorana lift

Use the cyclic double-cover group C28 -> C14. One discrete edge step is the generator r of C28; its vector projection is one step in C14. Seven edges give
\[
r^7,\qquad (r^7)^2=r^{14}=-1.
\]
The projected vector transport is the half-turn -I on the real two-plane, while its Spin lift has square -1. In the fixed logical convention of PR #2013 / GEOM-NARESSI-29–34, represent the lift by
\[
U=iZ_M=\begin{pmatrix}i&0\\0&-i\end{pmatrix},
\qquad U^2=-I.
\]
The B7 half-turn reverses the equatorial generator. Its logical reflection is
\[
X_M=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad X_MUX_M^{-1}=U^{-1}.
\]
These are exact finite-group identities. They are consistent with the earlier Möbiuson classification, the punctured-cylinder model (GEOM-NARESSI-29), and the projective Spin seam (GEOM-NARESSI-32–34).

This is a **constructed representation model**, not yet a derivation of the seven edge transports from the B7 Cartan coframe or the BGTD-twisted sheaf operator. In particular, the direct ambient coframe map Q=F_t^T R F_s from GEOM-NARESSI-38 does not by itself supply the missing fibre local system.

## 4. Relation to Stone–Wales

The two constructions now have distinct roles:

- **Stone–Wales C60:** local 90-degree reconnection; preserves atom count and spherical topology, changes the local face/curvature pattern and graph spectrum.
- **B7 Möbiuson candidate:** remove the two polar cores, retain the equatorial C7 generator, and equip its fibre with sign/Spin monodromy.
- **Potential common language:** defect cores, boundary/cycle data, local transports, and induced action on a fibre.

A valid Stone–Wales-to-B7 bridge would still need an explicit cellular map or common refinement, a chain map, and an equivariant transport intertwiner. The old C60→Kathara→Q6 chain maps do not automatically provide these. The parity obstruction to a single-edge C60→Q6 graph map also remains in force.

## 5. Acceptance gates

1. **EXACT_CERTIFICATE (this dossier):** the C7 cylinder generator, the C28→C14 double-cover bookkeeping, seven-step Spin sign, and the Majorana reflection relation.
2. **PROVED (topological obstruction):** a flat sign local system on the complete B7 sphere has trivial equatorial holonomy.
3. **OPEN:** derive the edge transports from the B7 coframes and the BGTD connection; prove covariance under the geometric half-turn; identify the puncture/core with a geometrically specified defect.
4. **OPEN:** construct a C60 SW_5|6 ↔ B7/Kathara/Q6 chain-level bridge. Do not identify SW_5|6 with graphenic 5–7–7–5.
5. **OPEN:** derive, rather than prescribe, the physical Majorana connection and its gap/parity protection.

## 6. Prior-work links

- C60 SW_5|6 and exact chain maps: PR #449, strengthened H2 test PR #557.
- C60 curvature/spectral and DFT pilot: PR #679.
- Q6 Möbius sign local system and flat-extension obstruction: T250 / PR #1571.
- Q6 punctured logical cylinder and reflection-twisted holonomy: GEOM-NARESSI-29–34, collected in PR #2030.
- Current B7 half-loop and coframe lift: GEOM-NARESSI-37–38, PR #2030.

**No physical or molecular equivalence is asserted. PR #2030 remains draft/open/unmerged.**
