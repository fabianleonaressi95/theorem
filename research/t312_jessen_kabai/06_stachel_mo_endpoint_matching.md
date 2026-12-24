# T312 — Stachel M_O endpoint matching under the octahedral C3 symmetry

## Question

Can the two ends of the octahedral Stachel segment be identified after a global proper rotation and a permutation of the eight panels and twelve DAP sectors?

## Result

Using the coordinate cycle \(G:(x,y,z)\mapsto(z,x,y)\), equivalent to \(x\to y\to z\to x\), the limits \(t\to0^+\) and \(t\to1^-\) have:

- all eight panel origins and material frames matching after the explicit face permutation;
- all twelve DAP material frames matching after an explicit permutation of the octahedron-edge sectors;
- every DAP origin still displaced by exactly one unit.

The endpoint panel permutation is \((s_x,s_y,s_z)\mapsto(s_z,s_x,s_y)\). The DAP edge permutation is recorded in the JSON report produced by the script.

Thus the octahedral segment closes on the panel subsystem and on the DAP orientation subsystem, modulo the global C3 symmetry and body relabelling, but it does **not** close as a pose path of the complete labelled 20-body mechanism: the DAP origins have a unit translation mismatch.

## Why this matters for M_T

This gives a concrete boundary condition for the tetrahedral continuation. An M_T splice must match the eight panel poses and twelve DAP orientations under the same endpoint symmetry while accounting for the unit DAP-origin displacement and preserving all 24 revolute incidences. Until that is reconstructed, a global closed-loop \(SU(2)\) holonomy remains OPEN.

## Reproduction and epistemic status

Run `python3 scripts/audits/t312_stachel_mo_endpoint_matching.py`.

Status: `NUMERIC_ENDPOINT_LIMIT_AUDIT`. The endpoint limit is evaluated at \(\varepsilon=10^{-7}\) in floating point. This is not an M_T pose reconstruction, not a proof of a smooth branch splice, and not a global Spin holonomy.
