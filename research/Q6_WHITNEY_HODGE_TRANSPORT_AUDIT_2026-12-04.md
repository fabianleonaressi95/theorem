# Q6 Whitney prolongation and Hodge transport audit — 2026-12-04

## Scope

This audit constructs the actual lowest-order tensor-product cubical FEEC
injections from the unit-square Q6 2-skeleton at refinement n=1 to n=2.
It does not infer a continuum limit or a smooth 4D geometry.

## Prolongation construction

For degree zero, I0 evaluates the coarse bilinear Q1 nodal basis at fine
vertices. Shared-face candidates are checked to have identical traces.

For degree one, I1 integrates the pulled-back coarse Qminus1 Lambda1 basis on
every fine edge. The tangential traces from every coarse face containing a
shared edge are compared before assembly.

For degree two, I2 assigns 1/n^2 of the parent coarse face integral to each
fine subface. Summing the n^2 children recovers the coarse integral.

The resulting maps have shapes 496x64, 1344x192, and 960x240, respectively.

## Measured identities at n=1 -> n=2

The implementation audits

\[
d_f^0 I_0=I_1d_c^0,\qquad d_f^1I_1=I_2d_c^1,
\]

and all three L2 isometries

\[
I_k^T M_{k,f} I_k=M_{k,c},\quad k=0,1,2.
\]

It then computes the codifferential defect

\[
R=\delta_f I_1-I_0\delta_c.
\]

The measured result is important: R is nonzero, while

\[
I_0^T M_{0,f}R=0.
\]

Thus the fine codifferential does not intertwine pointwise with the coarse
codifferential, but its defect is orthogonal to the embedded coarse
0-cochains. The projected identity

\[
I_0^T M_{0,f}\delta_f I_1=M_{0,c}\delta_c
\]

holds to floating-point assembly accuracy.

Finally, the complete pulled-back degree-one Hodge stiffness is checked
against

\[
I_1^T A_{1,f}I_1-A_{1,c}=R^T M_{0,f}R.
\]

This is the positive remainder identity under the verified degree-zero
isometry and projected codifferential relation. It is not replaced by the
incorrect claim R=0.

## Hodge-2 solver performance

The previous coexact audit used single-vector ARPACK eigsh(which="SM")
on a 15,360-dimensional matrix-free Hodge-2 operator. That route was observed
to exceed eight minutes at n=8.

The revised audit uses constrained block LOBPCG with the exact 111-dimensional
Hodge-2 harmonic kernel as a constraint. Its SPD preconditioner is

\[
P_{H_2}=n^2D_1\operatorname{diag}(M_1)^{-1}D_1^T+0.2I.
\]

The approximation preserves ker(D1^T), and the positive shift makes the
sparse preconditioner invertible. The exact Hodge-2 action still uses the
factorized M1, so the preconditioner changes convergence, not the operator
being solved. The regression test requires five orthonormal positive modes
and independently checks the Hodge-2, lifted Hodge-1, and co-closed residuals.

The test deliberately does not assert persistent eigenvalue multiplicities:
single-start Lanczos can miss parts of highly degenerate eigenspaces. The
five-mode computation is a finite numerical audit, not a complete coexact
spectrum.

## Epistemic boundary

**Finite algebraic construction:** nested FEEC injections and their commuting
identities.

**Numerically verified:** all three mass isometries, nonzero codifferential
defect, projected orthogonality, Hodge-energy remainder identity, and five
low coexact modes at n=1,2,4,8.

**Still open:** uniform boundedness of the FEEC projections, discrete
compactness, Mosco liminf/recovery, norm-resolvent convergence, the complete
coexact spectrum, and a continuum Maxwell limit.
