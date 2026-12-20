# T257-VM — Vesica–Minkowski Geometric Foundation

**Status:** foundation audit for the Bielek–Power presentation. The 2+1 Minkowski/Vesica model and the reflection-equivariant moment compression are exact finite-dimensional certificates; tetrad, quaternionic and GEO reopenings remain conditional/open.

## A. Recovered Vesica–Minkowski model

- Spacetime: Minkowski `R^{2,1}`, `ds^2 = -dt^2 + dx^2 + dy^2`.
- Two future null cones with vertices `(0,0,0)` and `(0,1,0)`; at `t=1` the facing arcs form the Vesica lens.
- Three paired channels `(-,0,+)` have midpoints all equal to the Vesica center `(1/2,0)`; endpoint distances are `sqrt(3)`, central distance `1`.
- Ambient Lorentz reflection `(t,x,y)->(t,x,-y)` induces channel permutation `P8: k -> 7-k` and is conjugate to `D=diag(1,1,-1)` on the reflection-adapted channel basis.

## Compression and nine-channel map

- `C: R^8 -> R^3` uses constant-even, centered-quadratic-even and linear-odd polynomial moments; rows are orthonormal.
- Exact identities verified: `C C^T = I3`, `C P8 = D C`.
- Paired map `K = C tensor C: R^64 -> R^9` has orthonormal rows, rank `9`, kernel dimension `55`, and all `64` hexagram feature vectors distinct at `1e-14`.
- Equivariance holds for the abstract `Z2 x Z2` factor action; only the diagonal generator is the single ambient spacetime reflection.

## Parity vs metric

`D=diag(1,1,-1)` is a channel-parity involution on the reflection-adapted basis. It is **not** the Minkowski metric `eta=diag(-1,1,1)` on `(t,x,y)`, and no identification between them is made.

## B. Tetrad bridge — CONDITIONAL

Local frames/coframes from Vesica `C6`/T160 and #1592 eight-panel data are inputs. The 2+1 cone model is not 3+1 Lorentzian tetrad geometry. Connection and curvature require a specified coframe `e^a_mu`, spin connection `omega`, and curvature `F=d omega + omega wedge omega` before any comparison with #1591/#1593.

## C. Quaternionic bridge — CONDITIONAL

Registered inputs include the 2I/A5 quaternionic assets, Lorentzian spin lift T165, and the T257 coframe/SU(2)-vs-`sigma` audit. #1591 `Hol(meridian)=-1` remains an exact cocycle certificate; #1593 SU(2) center matching remains numeric/gauge-dependent and is not promoted.

## D. GEO OPEN items reopened

| Item | Status |
|---|---|
| Rotation axes / moving panels | CONDITIONAL — needs tetrad/coframe plus #1592 |
| Continuous Extended Jitterbug | CONDITIONAL — needs parameterised path matching T154 endpoints |
| Antipodal Vesica/Gray/Jitterbug | OPEN — `K` rank 9/kernel 55 cannot reconstruct arbitrary 64-state fields |
| 600-cell compatibility | OPEN — consume #1552/T189/Q6 assets only |

## Reproduction

```bash
python3 scripts/audit_t257_vm_foundation.py
python3 -m unittest tests.test_t257_vm_foundation -v
```

Outputs: `research/T257_VM_FOUNDATION.json`.

## Not claimed

No physical atomic/nuclear interpretation, no Lorentzian 3+1 dynamics, no full RGS `K0/ZA/ZS` intertwiner, no canonical nine-to-three reduction, and no identification of channel parity `D` with spacetime metric `eta`.
