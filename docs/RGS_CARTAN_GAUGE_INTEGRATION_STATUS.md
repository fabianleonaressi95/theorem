# RGS quaternionic–Cartan integration status

This branch now contains three connected finite audits:

1. `audits/rgs_quaternionic_tetrad_bridge.py`: SU(3), SU(2), U(1)_Y on the 32-state Fock space; Lie brackets, commuting factors, hypercharge, parity and quadratic Casimirs; complex structure, quaternionic links and tetrad metric reconstruction.
2. `audits/rgs_cartan_lorentz_two_sheet.py`: SL(2,C) Lorentz spinors, rotations and boosts, Q6 face holonomies, independent coframe/connection, transported closure as a discrete torsion diagnostic, and a two-sheet exchange/mixing operator.
3. Existing Q6 double-cover and Bagua/Clifford audits.

The mathematical status and limitations are documented in:
- `docs/RGS_QUATERNIONIC_TETRAD_GAUGE_AUDIT.md`
- `docs/RGS_DISCRETE_CARTAN_LORENTZ_TWO_SHEET.md`

The intended GitHub Actions workflow is `.github/workflows/rgs-two-sheet-exact-checks.yml`; it runs all four audit scripts. The latest workflow file is repaired to include the Lorentzian Cartan audit. Do not infer physical validation from finite tests: the covariant discrete Cartan action, field equations, physical Q6-to-4D projection and continuum limit remain open.


## First-order discrete Cartan action

A constant-field Palatini/Cartan functional on the 60 four-dimensional subcubes of Q6 has been added, with independent coframe and Lorentz-connection variables and a two-sheet exchange-even locking ansatz. The implementation and its numerical directional-variation audit are documented in [RGS_DISCRETE_CARTAN_ACTION_VARIATION.md](RGS_DISCRETE_CARTAN_ACTION_VARIATION.md), with executable checks in `audits/rgs_discrete_cartan_action.py`. This is a finite truncation: derivative curvature, exact lattice Euler–Lagrange equations, matter spin current and continuum convergence remain open.
