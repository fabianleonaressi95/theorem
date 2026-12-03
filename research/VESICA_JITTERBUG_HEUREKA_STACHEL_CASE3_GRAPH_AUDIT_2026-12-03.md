# Stachel HEUREKA Case 3: spherical graph reconstruction and Jacobian

**Date:** 3 December 2026  
**Status:** spherical Case 3 graph reconstructed and numerically verified; rigid-panel lift remains open.  
**Baseline:** PR #716 merge commit `8ba6f6ac532873abedcb9f6a34ffb2c1fe64a9c0`.

## 1. Source reading and figure correction

H. Stachel, “The HEUREKA-Polyhedron,” *Colloquia Mathematica Societatis János Bolyai* 63, *Intuitive Geometry* (1994), pp. 447–459.

- pp. 452–453, Fig. 5: the spherical component is an eight-knot, twelve-bar graph on the unit sphere; its six quadrangles are the faces of the cube graph.
- p. 458, Fig. 9: **Figure 9 depicts Case 2**, not Case 3. It supplies the knot-label convention used in the discussion, but it is not itself a picture of the Case 3 quotient.
- p. 458, Case 3 prose: `K145=K123`, completion gives `Q2=Q4`, hence `K236=K456`; `Q6` collapses and `Q3=Q5`.

The earlier audit's broad reference to Fig. 9 as a Case 3 figure was imprecise. This revision corrects that point.

## 2. Reconstructing the quotient graph

A cube vertex `K_ijk` is incident to the three spherical quadrangles `Q_i,Q_j,Q_k`. The six cube faces therefore have these cyclic knot boundaries:

| Face | Cyclic boundary |
|---|---|
| Q1 | K123, K124, K145, K135 |
| Q6 | K236, K246, K456, K356 |
| Q2 | K123, K124, K246, K236 |
| Q4 | K124, K145, K456, K246 |
| Q3 | K123, K135, K356, K236 |
| Q5 | K135, K145, K456, K356 |

The two Case 3 identifications are:

- `K123 ~ K145 = A`
- `K236 ~ K456 = B`

Write `C=K124`, `D=K246`, `E=K135`, and `F=K356`. The quotient has **six vertices and seven distinct bars**:

`A-C, C-D, D-B, B-A, A-E, E-F, F-B`.

The two surviving quadrangles are:

- `Q2=Q4: A-C-D-B-A`
- `Q3=Q5: A-E-F-B-A`

The remaining quadrangles collapse to the dyads `A-C-A-E` and `B-D-B-F`. The two surviving quadrangles share the edge `A-B`.

The implementation generates the full cube incidence from these labelled face boundaries, applies the two equivalence relations, and verifies all four face identities.

## 3. Spherical bar length

Stachel gives the dihedral angle `phi` with `cos(phi)=-1/3`, and the spherical bars have length `alpha=pi-phi`. Therefore:

`cos(alpha)=1/3`, and `alpha=arccos(1/3) approximately 70.528779 degrees`.

For unit normal vectors `n_i`, every quotient edge imposes:

`n_i dot n_j = 1/3`.

## 4. Explicit two-parameter realization

Fix two adjacent framework nodes `A,B` on the unit sphere at distance `alpha`. Each surviving quadrangle is a spherical four-bar loop with the same side length `alpha`. The first loop `A-C-D-B-A` flexes through one parameter `theta_C`; independently, the second loop `A-E-F-B-A` flexes through `theta_D`.

The implementation constructs both loops directly on the unit sphere. Thus it gives an explicit two-parameter family, not just a count based on the number of bars.

## 5. Jacobian result

At the non-symmetric sample `(theta_C,theta_D)=(0.7,1.3)`, the tangent-coordinate constraint Jacobian is `7 x 12`.

| Quantity | Result |
|---|---:|
| Distinct spherical nodes | 6 |
| Distinct equal-length bars | 7 |
| Jacobian rank | 7 |
| Tangent nullity before rotations | 5 |
| Global SO(3) modes | 3 |
| Internal spherical-framework dimension | **2** |
| Rank of the two explicit parameter tangents | 2 |

The seven singular values are approximately:

`(1.96373380, 1.66224457, 1.53448349, 1.28445491, 0.94705095, 0.87053180, 0.40735968)`.

The maximum edge-dot-product residual is below `6e-17`; the two finite-difference parameter tangents lie in the Jacobian kernel with residual about `5.5e-11`.

Since the Jacobian has full row rank at this realization, the local spherical configuration manifold has dimension `12-7=5`. Quotienting the free global rotation action removes three dimensions, leaving two internal dimensions. This is a local regular-framework result, not a rank-drop artifact.

## 6. What this does and does not establish

**NUMERICALLY VERIFIED:** Stachel's Case 3 quotient graph has a two-dimensional local spherical-framework motion. The two degrees of freedom are the independent flexes of the two surviving spherical quadrilaterals.

**NOT ESTABLISHED:** a corresponding two-parameter motion of the HEUREKA polyhedron. The spherical normals do not uniquely supply the eight rigid-panel poses, DAP attachment frames, or the full 20-body configuration. Stachel explicitly notes that no corresponding polyhedron motion had been found and conjectures that `M_O` and `M_T` may be the only realizable motions.

The next mechanical test must construct a compatible lift and evaluate the full 20-body / 24-revolute-joint Jacobian, followed by second-order compatibility and finite continuation. No mechanical DOF is inferred here.

## 7. Reproduction

```bash
python scripts/audit_vesica_jitterbug_stachel_case3_graph.py
python -m unittest tests.test_vesica_jitterbug_stachel_case3_graph -v
```
