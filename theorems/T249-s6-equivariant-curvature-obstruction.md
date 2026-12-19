# T249 — S6 equivariance obstruction for the T248 Möbius curvature

**Classification:** EXACT_CERTIFICATE for the finite-group stabilizer calculations and the no-go statement for a fully S6-invariant curvature 2-cochain paired with the fixed T247 filling. **OPEN** for an equivariant family of fillings and for any coordinate-level Extended Jitterbug realization.

**Depends on:** T117, T247, T248.

**Audit:** `scripts/audits/q6_s6_equivariant_curvature_t249.py`  
**Tests:** `tests/test_q6_s6_equivariant_curvature_t249.py`

## 1. Fixed data

Let (X=\Delta(B_6^\circ)\cong S^4), with the T247 filling (C_{24}) of the T117 cycle (Z_{12}). T248 supplies an explicit edge-sign extension (omega), its curvature (F=\delta\omega), and
\[
\langle F,C_{24}\rangle=1\pmod 2.
\]
The T248 representative has 14 negative-curvature triangles. This number is the support size of that representative, not a proven minimum.

## 2. Full S6 no-go for the fixed filling

The natural (S_6)-action permutes the six Boolean coordinates and hence acts on the order complex. Every flag in the selected (C_{24}) has rank pattern
\[
|A|=1,\quad |B|=2,\quad |C|=3.
\]
There are exactly 24 such flags in (C_{24}). The (S_6)-action is transitive on all flags of this rank pattern. Therefore any (S_6)-invariant 2-cochain (G) takes a constant value (g\in\mathbb F_2) on all 24 triangles of (C_{24}), and
\[
\langle G,C_{24}\rangle=24g=0\pmod2.
\]
Consequently,
\[
\boxed{\text{No fully }S_6\text{-invariant 2-cochain can have odd pairing with this fixed }C_{24}.}
\]
In particular, no fully (S_6)-invariant curvature can reproduce the odd T248 Stokes pairing on this fixed filling. This does not rule out an (S_6)-equivariant *family* of fillings/curvatures, a symmetry-breaking representative, or a different base/filling.

## 3. Exact stabilizers

Brute-force enumeration of all (6!=720) coordinate permutations gives:

| Object | Stabilizer order in (S_6) | Orbit size |
|---|---:|---:|
| T117 boundary cycle (Z_{12}) | 12 | 60 |
| Selected filling (C_{24}) | 2 | 360 |
| T248 14-triangle curvature support | 24 | 30 |

The boundary stabilizer is the dihedral symmetry group of the six-step cycle. The filling has only an order-two stabilizer, so the chosen filling breaks most of the boundary's dihedral symmetry. The T248 support has a larger partial stabilizer, but is not fully (S_6)-invariant.

## 4. Extended Jitterbug interface

The existing Extended Jitterbug sequence is recorded as
\[
\text{Octahedron}\to\text{Icosahedron}\to\text{Cuboctahedron}
\to\text{Snub Cube}\to\text{Rhombic Cuboctahedron}.
\]
T249 does not identify these polyhedra with the Boolean order complex, nor does it assert a coordinate-level map. The exact combinatorial conclusion is a constraint on any future realization: it must either represent the symmetry reduction of the selected filling, or move through the (S_6)-orbit of fillings while transporting the curvature data equivariantly.

A coordinate realization, induced group homomorphisms, and compatibility with the 14-triangle support remain OPEN.

## 5. References added by the T250 bibliography audit

The following sources contextualize the Möbius terminology but do not prove the T249 orbit-counting result:

- G. Pradisi and A. Sagnotti, “Open string orbifolds,” *Physics Letters B* 216 (1989), 59–67, DOI: [10.1016/0370-2693(89)91369-5](https://doi.org/10.1016/0370-2693(89)91369-5).
- M. Bianchi and A. Sagnotti, “On the systematics of open-string theories,” *Physics Letters B* 247 (1990), 517–524, DOI: [10.1016/0370-2693(90)91894-H](https://doi.org/10.1016/0370-2693(90)91894-H).
- M. Bianchi and A. Sagnotti, “Twist symmetry and open-string Wilson lines,” *Nuclear Physics B* 361 (1991), 519–538, DOI: [10.1016/0550-3213(91)90271-X](https://doi.org/10.1016/0550-3213(91)90271-X).
- A. Sagnotti, “Anomaly Cancellations and Open-String Theories,” arXiv:hep-th/9302099 (1993).
- C. Angelantonj and A. Sagnotti, “Open strings,” *Physics Reports* 371 (2002), 1–150, DOI: [10.1016/S0370-1573(02)00273-9](https://doi.org/10.1016/S0370-1573(02)00273-9).

See `references/q6_mobius_defect.bib` and T250 for the precise scope distinction between cycle holonomy, simplicial curvature, and world-sheet Möbius/crosscap data.

## 6. Status

- **EXACT_CERTIFICATE:** full-(S6) invariant-pairing obstruction and the three stabilizer orders.
- **OPEN:** equivariant family of fillings/curvatures, subgroup-constrained support minimization, and Extended Jitterbug coordinate realization.

This result preserves the T247 obstruction and T248 curvature construction. It does not erase the Möbius monodromy or force a polyhedral identification.
