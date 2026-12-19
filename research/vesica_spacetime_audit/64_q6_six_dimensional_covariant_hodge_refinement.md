# Q6 six-dimensional covariant Hodge refinement

## Objective

Connect the smooth local SO(3) Hodge/Weitzenböck experiment to an actual
six-dimensional cubical refinement without conflating the 3D continuum
test with Q6. The domain is the non-periodic cube \([0,1]^6\).

For \(K_n\), each coordinate has \(n\) intervals. Thus \(K_1\) is the
six-dimensional unit cube: 64 vertices, 192 edges, 240 square faces and
160 three-cells. \(K_2\) has 729 vertices, 2,916 edges and 4,860 squares.

## Smooth connection and links

A smooth spatially varying \(\mathfrak{so}(3)\)-valued connection
\(\omega_\mu(x)\), \(\mu=0,\ldots,5\), is sampled at edge midpoints.
Each positive edge receives the orthogonal link
\(U_{p,\mu}=\exp(h\,\omega_\mu(p+\tfrac h2 e_\mu))\).
The fiber is \(\mathbb R^3\), with the defining SO(3) representation.

## Discrete covariant operators

For a vertex field \(x\), the edge cochain is stored at the positive
endpoint:
\[
(D_0x)_{p,\mu}=x_{p+he_\mu}-U_{p,\mu}x_p.
\]
For each oriented square, \(D_1\) transports its four oriented edge values
back to the square basepoint before summing. The adjoints are taken with
respect to Euclidean counting inner products:
\[
\delta_0=D_0^*,\qquad \delta_1=D_1^*.
\]
The degree-one covariant Hodge operator is
\[
\Delta_1=D_0D_0^*+D_1^*D_1.
\]
It is symmetric positive semidefinite by construction.

## Curvature / failure of nilpotency

For a curved connection, \(D_1D_0\ne0\). Its face blocks are the
plaquette holonomy defects. The implementation independently computes
\(\|D_1D_0\|_F\) and the root-sum-square of
\(\|H_f-I\|_F\), and tests their equality. This is the discrete analogue
of the continuum relation \(d_\omega^2=F_\omega\wedge\cdot\), with
the sign/orientation convention fixed by the implementation.

The flat-link control has \(D_1D_0=0\).

## Spectral refinement

The report compares the six smallest numerical eigenvalues of \(\Delta_1\)
on \(K_1\) and \(K_2\), and also records the naive \(h^{-2}\)-scaled values.
This is a diagnostic only: boundary conditions, cochain inner-product
scaling, and stability of the discretization still need a separate analysis.
No convergence rate or spectral convergence theorem is claimed.

## Epistemic status

- Q6 and \(K_2\) cell counts: **EXACT combinatorial counts**.
- Matrix dimensions and adjoint Hodge formula: **EXACT finite-dimensional construction**.
- Curved-link holonomy obstruction: **EXACT finite-dimensional identity**, tested numerically.
- Eigenvalues and refinement comparison: **NUMERIC**.
- Independent discrete rough Laplacian plus curvature-action side of a full
  Weitzenböck identity: **OPEN / NOT IMPLEMENTED**.
- Operator-norm, strong-resolvent, Mosco, and spectral convergence: **OPEN**.
- Lorentzian signature, \(\mathrm{Spin}(1,3)\), and TEGR: **OPEN**.

## Reproduction

\`\`\`bash
python -m pytest -q tests/test_q6_six_dimensional_covariant.py
\`\`\`

## First reproducible numerical output (CI)

The smooth-link audit passed all five tests. The two refinement levels gave:

| Quantity | K1 (n=1) | K2 (n=2) |
|---|---:|---:|
| \(\|D_1D_0\|_F\) | 0.6645372536 | 3.5111692812 |
| independent plaquette defect | 0.6645372536 | 3.5111692812 |
| absolute matching error | \(1.33\times10^{-15}\) | \(6.62\times10^{-14}\) |
| lowest eigenvalue of counting-inner-product \(\Delta_1\) | 1.9588828066 | 0.9881573334 |
| naive \(h^{-2}\)-scaled lowest eigenvalue | 1.9588828066 | 3.9526293335 |

The six lowest unscaled eigenvalues are also emitted in the workflow log.
The near-exact match between the two curvature norms is strong evidence for
the assembled face-basepoint transport convention. The smallest eigenvalue
roughly halves from K1 to K2; the naive \(h^{-2}\) rescaling does not stabilize
between these two very coarse levels. This is a warning, not a convergence
claim: the counting inner product is not yet a geometrically normalized
discrete Hodge star, and two levels are insufficient for an asymptotic
spectral statement. A mass-matrix / discrete-Hodge-star normalization and
more refinement levels are required before interpreting continuum spectra.
