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
not the jump of its tangential trace along the primal seam. The resulting
2-vector is exported in the f:g key format accepted by the existing T097
SE(2) adapter.

Controls:
- (F_T=G_f+D_T) is checked numerically.
- At q=0 the planar fan is affine within each panel, so the residual vanishes.
- The bulged synthetic shell has a nonzero cellwise mismatch tensor (Frobenius norm about 1.355), but its edge-tangential mismatch cochain is zero to numerical precision (maximum edge norm about 3.1e-16) because seam landmarks are fixed and shared.
- The in-plane polar angles of the panel mean-gradient are also zero to numerical precision (maximum absolute angle below 1e-16): the chosen deformation is radial-only and has no in-plane panel rotation.
- Consequently the SE(2) adapter returns zero Burgers translation on this no-slip control. This is a meaningful null result, not a failed extraction and not evidence for a nonzero physical Burgers charge.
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
