# PEL-05 radial ground-state benchmark

The detailed derivation, exact Dirichlet/Neumann shell-weight formulae, limitations, and status are maintained in [the PEL-05 state-selection note](../open-problems/PEL05_INDEPENDENT_SPECTRAL_STATE_SELECTION.md), §7.

- Dirichlet radial Laplacian: \(u_D(r)=(2\pi R)^{-1/2}\sin(\pi r/R)/r\).
- Neumann radial Laplacian: constant ground state.
- Golden shell readout: \(I_n=(R\varphi^{-(n+1)},R\varphi^{-n}]\).
- Dirichlet weights:
  \[
  w_n^D=x_n-x_{n+1}
  -\frac{\sin(2\pi x_n)-\sin(2\pi x_{n+1})}{2\pi},
  \quad x_n=\varphi^{-n}.
  \]
- Neumann weights:
  \[
  w_n^N=(1-\varphi^{-3})\varphi^{-3n}.
  \]

The two sequences differ because the boundary condition changes the selected ground state. This is a blind mathematical benchmark, not an identification of the physical GSR operator and not a derivation of the Pellis target coefficients. PEL-05 remains OPEN.

Reproduce with:

\`\`\`bash
python scripts/audit_pel05_radial_shell_weights.py
\`\`\`
