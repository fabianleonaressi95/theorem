# T097 kinematic pair on the inflated soccer-ball shell

For each fan triangle (T) in panel (f), this audit defines
[
F_T=G_f+D_T.
]
(F_T) is the affine macroscopic gradient from the three material landmarks.
(G_f) is the least-squares affine gradient fitted to the reference seam
vertices and the current bulged panel-centre landmark. (D_T=F_T-G_f) is
the within-panel structured mismatch.

This is an explicit modelling convention, not a uniquely implied physical
gradient. Each reference panel has an oriented 2-D chart. Its projected
2-by-2 gradient is polar-decomposed; the reported Frank angle is relative to
that panel chart, not the full 3-D Levi-Civita holonomy.

Across each shared material edge, the dual path runs from triangle centroid
f to the primal-edge midpoint and then to triangle centroid g. Integrate the
piecewise-constant mismatch tensor on the two half-segments in their respective
panel charts, sum the 3-D contributions, and project into the target triangle
tangent frame. This is a genuine discrete line integral of D along a dual edge,
not the jump of its tangential trace along the primal seam. The resulting 3-D vector is recorded without silently identifying it with
a synthetic 2-D target frame. The adapter conversion is conditional on an
explicit validated frame transport.

Controls:
- (F_T=G_f+D_T) is checked numerically.
- At q=0 the planar fan is affine within each panel, so the residual vanishes.
- The bulged synthetic shell has a nonzero cellwise mismatch tensor (Frobenius norm about 1.355) and nonzero centroid–midpoint–centroid dual-path integrals (maximum norm about 0.012687).
- The in-plane polar angles of the panel mean-gradient are also zero to numerical precision (maximum absolute angle below 1e-16): the chosen deformation is radial-only and has no in-plane panel rotation.
- The synthetic SE(2) adapter receives nonzero dual mismatch inputs. This is a numerical consequence of the declared synthetic (G_f), not a measured physical Burgers charge.
- Physical Burgers interpretation remains CONDITIONAL on validating the
  structured-gradient convention, material frame, orientation and loop rule.

This is a synthetic sagitta model, not measured ball data or an elasticity
solution. It does not infer pressure mechanics, human binocular physiology,
teleparallel field equations, or a Q6 transfer.

Reproduce with:
`python -m src.soccerball_t097_kinematic_extraction`
and
`python -m unittest tests.test_soccerball_t097_kinematic_extraction -v`

Status: NUMERIC synthetic kinematic extraction; physical Frank/Burgers charges OPEN.
