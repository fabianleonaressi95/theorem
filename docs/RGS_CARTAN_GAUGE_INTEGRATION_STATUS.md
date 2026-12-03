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


## Q6 link-based Cartan and cubical FEEC foundation

Added `audits/rgs_q6_link_cartan_feec.py` and `docs/RGS_Q6_LINK_CARTAN_FEEC_PROGRAM.md`. The new audit constructs distinct SL(2,C) variables on the 192 oriented Q6 edges, computes based holonomies on all 240 square faces, checks the face-log conjugation law and transported coframe-closure covariance, and verifies Q4 tensor-product shape gradients plus the cubical (d_h^1d_h^0=0) identity. This is the kinematic foundation only: a link-based Palatini functional, its complete independent gradients, and emergence of discrete Cartan equations remain OPEN. The earlier constant-field commutator action is retained as a prototype and is not to be mistaken for the link-based variational model.


### Link-based Palatini layer (incremental implementation)

The Q6 link audit now also contains a first gauge-covariant link-based Palatini cell functional: independent edge coframes are averaged after parallel transport to a cell basepoint, and face curvature is obtained from transported \\log(H_f) averages. The action is evaluated over the 60 coordinate 4-cells. It passes a local vertex-gauge invariance test and independent edge-coframe/link directional-variation tests. `full_coframe_gradient` exposes all 192×4 coframe components; `full_link_gradient` exposes all 192×6 left-trivialized Lorentz directions. The former differentiates a quadratic functional by central differences; the latter is a numerical group-direction gradient and needs step-size convergence checks. This is a one-point quadrature ansatz, not yet a full Whitney 2-form FEEC integral. Exact discrete Euler–Lagrange identities, gauge covariance of the full gradients, derivation of the discrete Cartan equations and continuum recovery remain OPEN.
