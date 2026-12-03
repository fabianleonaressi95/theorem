# Stachel HEUREKA Case 3: spherical graph reconstruction and Jacobian

**Date:** 3 December 2026  
**Status:** spherical Case 3 graph reconstructed and numerically verified; rigid-panel lift remains open.  
**Baseline:** PR #716 merge commit `8ba6f6ac532873abedcb9f6a34ffb2c1fe64a9c0`.

## 1. Source reading and figure correction

H. Stachel, “The HEUREKA-Polyhedron,” *Colloquia Mathematica Societatis János Bolyai* 63, *Intuitive Geometry* (1994), pp. 447–459.

- pp. 452–453, Fig. 5: the spherical component is an eight-knot, twelve-bar graph on the unit sphere; its six quadrangles are the faces of the cube graph.
- p. 458, Fig. 9: **Figure 9 depicts Case 2**, not Case 3. It supplies the knot-label convention used in the discussion, but it is not itself a picture of the Case 3 quotient.
- p. 458, Case 3 prose: (K_{145}=K_{123}), completion gives (Q_2=Q_4), hence (K_{236}=K_{456}); (Q_6) collapses and (Q_3=Q_5).

The earlier audit's broad reference to Fig. 9 as a Case 3 figure was imprecise. This revision corrects that point.

## 2. Reconstructing the quotient graph

Use a cube-symmetry representative with the following four named corners on (Q_1) and (Q_6):

| Cube corner | Stachel knot |
|---|---|
| ((+,-,-)) | (K_{123}) |
| ((-,+,-)) | (K_{145}) |
| ((+,+,-)) | (K_{124}) |
| ((-,-,-)) | (K_{246}) |
| ((+,-,+)) | (K_{236}) |
| ((-,+,+)) | (K_{456}) |

The two remaining cube corners are left explicitly unnamed. The Case 3 quotient identifies the two pairs
[
K_{123}sim K_{145},qquad K_{236}sim K_{456}.
]

The resulting quotient has **six vertices and seven distinct bars**. Its two non-degenerate quadrangles are:
[
Q_2=Q_4:quad A-C-E-B-A,
]
[
Q_3=Q_5:quad A-D-F-B-A,
]
where (A=[K_{123}]=[K_{145}]) and (B=[K_{236}]=[K_{456}]). The remaining two quadrangles (Q_1,Q_6) collapse to dyads. The two surviving quadrangles share the edge (A-B).

The complete cube incidence, quotient classes, and seven edge classes are generated in `scripts/audit_vesica_jitterbug_stachel_case3_graph.py`, rather than guessed from the Case 2 drawing.

## 3. Spherical bar length

Stachel gives the dihedral angle (arphi) with (cosarphi=-1/3), and the spherical bars have length (alpha=pi-arphi). Therefore
[
cosalpha=rac13,qquad
alpha=arccos(1/3)approx70.528779^circ.
]
For unit normal vectors (n_i), every quotient edge imposes
[
n_icdot n_j=rac13.
]

## 4. Explicit two-parameter realization

Fix two adjacent framework nodes (A,Bin S^2) at distance (alpha). Each surviving quadrangle is a spherical four-bar loop with the same side length (alpha). The first loop (A-C-E-B-A) can flex through one parameter (	heta_C); independently, the second loop (A-D-F-B-A) can flex through (	heta_D).

The implementation constructs both loops directly on the unit sphere. Thus it gives an explicit two-parameter family, not just a count based on the number of bars.

## 5. Jacobian result

At the non-symmetric sample ((	heta_C,	heta_D)=(0.7,1.3)), the tangent-coordinate constraint Jacobian is (7	imes12).

| Quantity | Result |
|---|---:|
| Distinct spherical nodes | 6 |
| Distinct equal-length bars | 7 |
| Jacobian rank | 7 |
| Tangent nullity before rotations | 5 |
| Global (SO(3)) modes | 3 |
| Internal spherical-framework dimension | **2** |
| Rank of the two explicit parameter tangents | 2 |

The seven singular values are approximately
[
(1.96373380, 1.66224457, 1.53448349, 1.28445491,0.94705095, 0.87053180, 0.40735968).
]
The maximum edge-dot-product residual is below (6	imes10^{-17}); the two finite-difference parameter tangents lie in the Jacobian kernel with residual about (5.5	imes10^{-11}).

Since the Jacobian has full row rank at this realization, the local spherical configuration manifold has dimension (12-7=5). Quotienting the free global rotation action removes three dimensions, leaving two internal dimensions. This is a local regular-framework result, not a rank-drop artifact.

## 6. What this does and does not establish

**NUMERICALLY VERIFIED:** Stachel's Case 3 quotient graph has a two-dimensional local spherical-framework motion. The two degrees of freedom are the independent flexes of the two surviving spherical quadrilaterals.

**NOT ESTABLISHED:** a corresponding two-parameter motion of the HEUREKA polyhedron. The spherical normals do not uniquely supply the eight rigid-panel poses, DAP attachment frames, or the full 20-body configuration. Stachel explicitly notes that no corresponding polyhedron motion had been found and conjectures that (M_O) and (M_T) may be the only realizable motions.

The next mechanical test must construct a compatible lift and evaluate the full 20-body / 24-revolute-joint Jacobian, followed by second-order compatibility and finite continuation. No mechanical DOF is inferred here.

## 7. Reproduction

```bash
python scripts/audit_vesica_jitterbug_stachel_case3_graph.py
python -m unittest tests.test_vesica_jitterbug_stachel_case3_graph -v
```
