# T319 — Exact rational rank of the Stachel HEUREKA M_O Jacobian

## Result

At the reference configuration \(t=1/2\), the complete 20-body, 24-revolute-incidence instantaneous constraint Jacobian is a \(120\times120\) matrix with

\[
\boxed{\operatorname{rank}_{\mathbb Q}J=113,\qquad
\dim\ker J=7.}
\]

This is an exact rational result, not a floating-point SVD estimate.

## Model and matrix convention

The mechanism has eight triangular panel bodies and twelve binary DAP bodies. Each of the 24 panel–DAP revolute incidences contributes five scalar instantaneous constraints: three point-velocity coincidence equations and two independent angular equations perpendicular to the hinge axis. There are 120 body-twist coordinates and 120 scalar rows.

At \(t=1/2\), use the face labels \(s=(s_x,s_y,s_z)\in\{\pm1\}^3\). In coordinates multiplied by \(\sqrt2\), panel origins are

\[
o_s=\frac23(s_x,s_y,s_z),
\]

and each DAP origin on the octahedron edge indexed by \((i,s_i),(j,s_j)\) is the integer vector with those two signed coordinates and the remaining coordinate zero. Panel-normal directions are proportional to \(s\).

The matrix is made integer by multiplying spatial coordinates by \(\sqrt2\), multiplying translational twist coordinates by \(\sqrt2\), and multiplying every five-row hinge block by 3. These are invertible row/column changes and preserve rank. The angular constraint basis is replaced by an exact integer basis of the plane perpendicular to the corresponding signed face normal.

## Exact certificate

The standard-library audit constructs the full matrix and performs exact Gaussian elimination over \(\mathbb Q\). It also extracts a nonsingular \(113\times113\) minor and verifies seven independent kernel directions: six global \(SE(3)\) rigid-body modes and the exact derivative of the Stachel \(M_O\) branch at \(t=1/2\).

The seventh direction is not a global rigid motion: the six rigid modes together with the branch tangent have exact rank 7. The nonzero minor gives rank at least 113; the seven independent kernel vectors give the matching upper bound.

## Reproduction

Run:

    python3 scripts/audits/t319_stachel_exact_jacobian_rank.py

The script uses only the Python standard library: fractions, itertools, and json. It requires no NumPy, SymPy, Lean, or external package.

## Epistemic boundary

- **EXACT_RATIONAL_CERTIFICATE:** rank 113 and nullity 7 at \(t=1/2\), with an exact nonzero minor and seven exact independent kernel directions.
- **EXACT_LOCAL_KINEMATICS:** the seventh kernel direction is the derivative of the stated \(M_O\) pose branch at the reference configuration.
- **OPEN:** a symbolic rank proof for every parameter \(t\) on the full open \(M_O\) interval; nonlinear continuation through all singular strata; a physical \(M_O\to M_T\) reconfiguration; CAD tolerances and dynamics.

This result upgrades the earlier numerical rank-113 report at sampled configurations to an exact certificate at the symmetric reference configuration. It does not by itself prove global finite mobility or a complete path joining \(M_O\) and \(M_T\).
