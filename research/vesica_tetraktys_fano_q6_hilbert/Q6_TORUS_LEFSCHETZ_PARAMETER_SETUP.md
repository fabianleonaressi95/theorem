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
the Artinian reduction modulo the interior socle, denoted B in the paper;
it is not enough to stop at A. The next computation must determine the
interior socle in the precise convention of Section 3, form B, and then
compute the multiplication maps. We do not identify B with A or infer
its Hilbert function from the h-vector.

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
Their dimensions and ranks have not yet been computed here.

**Geometric hypothesis caveat.** The combinatorial triangulation and
the l.s.o.p. check do not by themselves certify every realization
hypothesis in Adiprasito's rational-manifold theorem. A rational
realization of the Csaszar torus in the required ambient setting must
be supplied or separately verified before claiming a direct application.

The script at scripts/audits/q6_torus_lefschetz_parameter_audit.py
checks all 14 Vandermonde determinants exactly using the Python
standard library and writes audits/Q6_TORUS_LEFSCHETZ_PARAMETER_AUDIT.json.
