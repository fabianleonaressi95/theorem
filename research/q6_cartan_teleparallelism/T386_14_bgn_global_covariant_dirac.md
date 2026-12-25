# T386.14 — Global sparse BGN covariant Dirac assembly

## Scope

This stage assembles the exterior-valued covariant cellular operators on the
full 2-skeleton of Q6. The coefficient fibre is
\[
\mathscr S=\Lambda^*(\mathbb R^6)^*,\qquad \dim\mathscr S=64.
\]
There are 64 vertices, 192 positive edges and 240 positive coordinate
squares, hence the total global dimension is
\[
64(64+192+240)=31744.
\]

The local Cayley transports and exterior representations are constructed
from exact SymPy rational matrices. Global sparse assembly uses SciPy and
therefore converts the assembled blocks to floating point. This audit is
a sparse assembly/structural check, not an exact rational rank computation
or a global spectral certificate.

## Incidence convention

For a positive edge (x,k), its fibre value is based at x. The covariant
vertex-edge map is
\[
(d_0^\nabla\psi)(x;k)=W_k\psi(x+e_k)-\psi(x),
\qquad W_k=\Lambda^*U_k.
\]
For a positive square (x;i,j), i<j, the oriented face map is
\[
(d_1^\nabla f)(x;i,j)=
f_i(x)+W_i f_j(x+e_i)-W_j f_i(x+e_j)-f_j(x).
\]
Consequently,
\[
(d_1^\nabla d_0^\nabla\psi)(x;i,j)
=(W_iW_j-W_jW_i)\psi(x+e_i+e_j).
\]
This convention makes the curvature obstruction explicit.

## Global Dirac

The self-adjoint cellular Dirac is
\[
D_\nabla=
\begin{pmatrix}
0&(d_0^\nabla)^*&0\\
d_0^\nabla&0&(d_1^\nabla)^*\\
0&d_1^\nabla&0
\end{pmatrix}.
\]
The torsion operator on the full graded cochain space is
\[
G_T=\operatorname{diag}(K_T,-K_T,K_T),
\]
where the signs are the cellular grading. Since the induced edge
transports commute with K_T, the sparse audit checks
\[
D_\nabla G_T+G_TD_\nabla=0.
\]
Thus for real mu the deformed Dirac is symmetric and its square has
cancelling mixed terms:
\[
(D_\nabla+\mu G_T)^2=D_\nabla^2+\mu^2G_T^2.
\]
The square D_nabla^2 still contains the nonzero curvature blocks between
cellular degrees zero and two.

## Audit results

The script checks:
- the cell counts and global dimension 31744;
- the shapes of d0 and d1;
- nonzero curvature obstruction on 96 same-block squares and zero
  obstruction on 144 mixed-block squares;
- symmetry of the global sparse Dirac;
- vanishing of the graded torsion cross term;
- nonvanishing of the degree-zero/degree-two curvature block.

The audit deliberately does **not** claim a global spectrum or kernel.
A subsequent stage must use a reproducible sparse eigensolver, report
tolerances/residuals, and compare exchange-parity sectors. Exact global
spectral certification remains OPEN.

## Epistemic status

- **EXACT_CERTIFICATE (local):** rational Cayley transports and local
  exterior-fibre torsion data inherited from T386.12–T386.13.
- **NUMERIC_SPARSE_ASSEMBLY:** global incidence matrices and structural
  operator checks in floating-point sparse arithmetic.
- **OPEN:** global spectrum/kernel, exact global ranks, comparison with
  the original B7 sheaf, and smooth Riemann–Cartan Weitzenböck limit.

This is the first explicit full-space assembly of the curved BGN cellular
Dirac on the Q6 2-skeleton. It does not identify the Cartan lift with the
original teleparallel affine gauge.
