# Q6 coframe prescription comparison — 2026-11-30

## Purpose

Two finite coframe prescriptions are applied to the same hash-checked RGS carrier, the same 192 Q6 edges, the same 240 coordinate squares, and the same shortest-radial SO(3) connection:

- **A — site-SPD:** theta_gh = E_g (X_h-X_g), where E_g is the principal SPD square root of the local covariance matrix.
- **B — radial chord average:** express the carrier chord in radial local frames and average the source chord with the transported target chord.

They are distinct cochains, even though both are gauge-covariant.

## Results

| Quantity | A: site-SPD | B: radial chord average |
|---|---:|---:|
| Mean face-torsion norm | 1.85258 | 1.32234 |
| RMS face-torsion norm | 2.36480 | 1.90642 |
| 95th percentile | 5.09505 | 3.22023 |
| Maximum | 5.95771 | 7.74030 |
| Faces with nonzero torsion | 240 | 240 |

Both use the same connection, so their curvature holonomies and curvature-angle statistics are identical. The mean curvature angle is 0.66924744 rad.

After converting B's base-fibre vectors into the common ambient frame, the norm correlation is 0.78337 and the mean directional cosine is 0.62493. The coframes therefore produce related but materially different finite torsion observables.

The B construction passes direct edge reversal, the coframe norm upper bound, 1,000 independent local-frame gauge changes, and 100 common ambient rotations with frames transported along with the carrier.

## Interpretation and limitations

This comparison does **not** select a physical coframe. It shows that a nonzero, gauge-covariant face closure observable is not sufficient to determine the coframe prescription. A variational principle, a continuum reconstruction criterion, or independent geometric data must select between them.

The calculation uses the reconstructed shortest-radial SO(3) connection. It does **not** load or replay the raw A13 NPZ arrays. The archived-link comparison remains a separate gate.

No continuum Cartan limit, torsion Bianchi field equation, deWit-Nye density, Burgers vector, or physical field equation is claimed.

## Reproduction

From the repository root:

    python scripts/compare_q6_coframe_torsion_prescriptions.py

The script writes audits/Q6_COFRAME_PRESCRIPTION_COMPARISON_2026-11-30.json.
