# Explicit parameter system for the Csaszar torus

Let Delta be the 7-vertex Csaszar triangulation with facets the mod-7
translates of {0,1,3} and {0,2,3}. Work over Q and put
\[
R=\mathbb Q[\Delta]=\mathbb Q[x_0,\ldots,x_6]/I_\Delta.
\]
Choose
\[
\theta_0=\sum_{i=0}^6x_i,\quad
\theta_1=\sum_{i=0}^6i\,x_i,\quad
\theta_2=\sum_{i=0}^6i^2x_i.
\]
For every facet {i,j,k}, the restriction matrix is
\[
\begin{pmatrix}1&1&1\\i&j&k\\i^2&j^2&k^2\end{pmatrix}
\]
and its determinant is (j-i)(k-i)(k-j), nonzero because the three
vertices are distinct integers. Thus the restrictions are invertible on
all 14 facets. This is an explicit linear system of parameters (l.s.o.p.)
for the 3-dimensional face ring.

Set A=R/(theta_0,theta_1,theta_2). Adiprasito's manifold theorem uses
the Artinian reduction modulo the interior socle, denoted B in the paper.
The homological formulas now determine the graded dimensions of A and B;
the explicit socle subspace and multiplication matrices for this fixed
parameter matrix remain to be computed.


## Interior socle and graded dimensions

For the Csaszar torus over Q, the reduced Betti numbers are
\(\widetilde\beta_0=0\), \(\widetilde\beta_1=2\), and
\(\widetilde\beta_2=1\). Schenzel's formula for a Buchsbaum
complex and any l.s.o.p. gives
\[
\dim A_j=h_j+\binom{3}{j}\sum_{i=0}^{j-1}(-1)^{j-i-1}
\widetilde\beta_{i-1},\qquad \widetilde\beta_{-1}=0.
\]
With \(h=(1,4,10,-1)\), this yields
\(\operatorname{Hilb}(A;t)=1+4t+10t^2+t^3\).

Adiprasito Proposition 3.9 identifies the degree-k interior-socle
piece below the top degree with \(\binom{3}{k}\) copies of reduced
homology in degree k-1. Thus its degree-1 dimension is 0 and its
degree-2 dimension is \(\binom32\cdot2=6\). The degree-3
fundamental class is retained. Therefore
\[
\boxed{\operatorname{Hilb}(B;t)=1+4t+4t^2+t^3.}
\]
The two Lefschetz maps consequently have shapes 1x1 and 4x4.

These are theoretical graded-dimension consequences, not a computed
basis of the six-dimensional interior socle or explicit multiplication
matrices. The displayed Vandermonde l.s.o.p. is exact, but its membership
in the open-dense set of reductions in Theorem 9.2 is not established.


## Exact computation added (execution pending)

The repository now contains
`scripts/audits/q6_torus_lefschetz_exact_witness.py`. It builds the
degree-1, degree-2 and degree-3 face-monomial bases, forms the exact
relation matrices for the fixed Vandermonde l.s.o.p., computes the
pairing \(A^1\times A^2\to A^3\), identifies the degree-2 interior
socle as its right kernel, and searches for a rational linear form
\(\ell\) with both \(\det Q_\ell\ne0\) and
\(\deg(\ell^3)\ne0\). Here \(Q_\ell=(\deg(x_i x_j\ell))\)
is the 4-by-4 matrix representing \(\ell:B^1\to B^2\) under the
perfect pairing.

The script writes
`audits/Q6_TORUS_LEFSCHETZ_EXACT_WITNESS.json` with the exact socle
basis, witness coefficients, matrix and determinants. A dedicated
GitHub Actions workflow installs SymPy and runs the script. At this
revision the workflow execution has not yet been observed; therefore
the matrix, witness and determinant are **NOT YET CERTIFIED**. The
script's assertions encode the expected dimensions as checks, not as
already obtained results.

A candidate Lefschetz class is a generic linear form
\[
\ell=\sum_{i=0}^6 t_i x_i.
\]
The theorem is a generic/open-dense statement, not a claim that one
arbitrary coefficient choice works. For d=3 the maps to investigate are
\[
\ell^3:B^0(\Delta)\longrightarrow B^3(\Delta),\qquad
\ell:B^1(\Delta)\longrightarrow B^2(\Delta).
\]
The source/target dimensions are 1→1 and 4→4. An exact-rational computation script and CI workflow have now been added; their execution result is pending.

**Geometric hypothesis caveat.** The combinatorial triangulation and
the l.s.o.p. check do not by themselves certify every realization
hypothesis in Adiprasito's rational-manifold theorem. A rational
realization of the Csaszar torus in the required ambient setting must
be supplied or separately verified before claiming a direct application.

References: Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, Sections 3.7–3.8, Propositions 3.8–3.9 and Theorem 9.2, https://arxiv.org/abs/1812.10454; Schenzel's formula for the Hilbert function of Buchsbaum face-ring Artinian reductions.

The script at scripts/audits/q6_torus_lefschetz_parameter_audit.py
checks all 14 Vandermonde determinants exactly using the Python
standard library and writes audits/Q6_TORUS_LEFSCHETZ_PARAMETER_AUDIT.json.
