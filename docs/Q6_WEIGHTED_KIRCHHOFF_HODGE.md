# Q6: weighted Kirchhoff and Hodge operators on the oriented square subdivision

**Status: NUMERIC_WITH_EXACT_INTEGER_CHAIN_IDENTITY**

This note continues the oriented subdivision of the 240 square faces of the
6-cube. Each square is split into two oriented triangles. The 64 vertices,
192 original cubical edges, 240 added diagonals, 432 total edges and 480
triangles are retained as distinct cell classes.

## 1. Chain complex

Let
\[
D_1:C_1\to C_0,\qquad D_2:C_2\to C_1.
\]
The integer incidence matrices have shapes 64×432 and 432×480, and the
identity \(D_1D_2=0\) is checked with integer arithmetic. The numerical
ranks are \(\operatorname{rank}D_1=63\) and
\(\operatorname{rank}D_2=369\). Consequently
\[
\beta_1=432-63-369=0,\qquad
\beta_2=480-369=111.
\]
The ranks and Betti numbers in this audit are numerical diagnostics, not
presented as exact integer certificates. The chain identity is exact.

## 2. Kirchhoff operator

Give every original cubical edge length 1 and every face diagonal length
\(\sqrt2\). For this network model, choose conductance
\(c_e=1/\ell_e\), and set
\[
W_1=\operatorname{diag}(\ell_e),\qquad
L_0=D_1W_1^{-1}D_1^{\mathsf T}.
\]
This is a weighted graph Laplacian on the 64 vertices. It is symmetric,
annihilates constants, and has one zero mode because the graph is connected.
The convention treats the diagonal as a conducting link with its own
conductance; it is a modeling choice, not a consequence of orientation alone.

For a square with vertices \(v_{00},v_{10},v_{11},v_{01}\), the diagonal
\(v_{00}v_{11}\) is shared by the two triangles with opposite incidence
signs. Thus internal diagonal flux cancels when the two oriented triangle
boundaries are added. This is the discrete local Kirchhoff cancellation.

## 3. Edge Hodge operator

For a declared lumped metric convention, assign inverse area weight 2 to
each right triangle (area 1/2), and define the symmetric edge operator
\[
H_1=W_1^{-1/2}
\left(D_1^{\mathsf T}D_1+D_2W_2D_2^{\mathsf T}\right)
W_1^{-1/2},\qquad W_2=2I_{480}.
\]
The computed smallest eigenvalue is positive, consistent with \(\beta_1=0\).
This is a transparent weighted combinatorial Hodge model. It is not claimed
to be the unique discrete exterior calculus/Whitney Hodge star: a geometric
DEC construction would require a specified dual cell complex and its
orientation/metric data.

## 4. What this does and does not establish

- **Established exactly:** integer incidence construction and \(D_1D_2=0\).
- **Numerically checked:** matrix ranks, Betti diagnostics, Kirchhoff spectrum,
  and positivity of the selected edge Hodge matrix.
- **Not established:** a unique physical conductance law, continuum convergence,
  a Frolov–Zelnikov nonlocal field equation, or PSU/Anti-Twin charge dynamics.

The 240 diagonals must not be silently identified with the 192 original
cubical edges. Any later quotient, two-sheet construction, or physical
transport model must specify its own attaching maps and edge weights.
