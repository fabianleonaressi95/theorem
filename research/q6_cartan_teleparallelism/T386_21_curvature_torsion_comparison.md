# T386.21 — Local curvature commutators versus the torsion operator

## Question

T386.20 retained the off-diagonal block
\[
C=d_1^\nabla d_0^\nabla,\qquad C_{(x,i,j)}=W_iW_j-W_jW_i.
\]
T386.10 defines the local self-adjoint torsion operator
\[
K_T=\varepsilon(H)+\varepsilon(H)^*,\qquad H=e^{012}-e^{345}.
\]
This stage tests whether the curvature commutator on the exterior fibre can be identified with, or approximated by, the single operator \(K_T\).

## Method

For all 15 coordinate pairs, the audit constructs the two local transport families for \(\tau=+1\) and \(\tau=-1\), in the same degree-then-lexicographic exterior basis used by T386.14–20. For each pair it computes
\[
C_{ij}^{\pm}=W_i^{\pm}W_j^{\pm}-W_j^{\pm}W_i^{\pm}.
\]
For each active commutator it reports the Frobenius projection coefficient
\[
a_{ij}^{\pm}=\frac{\langle C_{ij}^{\pm},K_T^{\pm}\rangle_F}{\lVert K_T^{\pm}\rVert_F^2}
\]
and relative residual
\[
\frac{\lVert C_{ij}^{\pm}-a_{ij}^{\pm}K_T^{\pm}\rVert_F}{\lVert C_{ij}^{\pm}\rVert_F}.
\]
It also reports numerical ranks and checks signed block-exchange covariance of all 15 pair commutators.

## Interpretation and limitations

The comparison is diagnostic. A small projection residual would support proportionality on this fibre; a nonzero residual means the curvature commutator contains endomorphism components not captured by \(K_T\) alone. Even proportionality would not by itself establish a Bochner–Weitzenböck identity: that requires the complete degree-coupled square, its connection conventions, and a derived curvature/torsion decomposition.

The audit is a floating-point local matrix comparison, not an exact symbolic identity and not a global spectral or cohomological result. It does not assert that the affine teleparallel translation connection and the metric Cartan lift are the same geometric connection.

## Reproducibility

Run: python scripts/audits/q6_bgn_curvature_torsion_comparison.py

Classification: **NUMERIC_LOCAL_OPERATOR_COMPARISON**.


## CI results

Workflow #51798959418 completed successfully on 25 December 2026
(commit 7669d8048b88a9b659da41dc4c349507cf77e350). The 15 coordinate-pair
audit found:

- 6 nonzero commutators, precisely the pairs internal to the two 3-coordinate blocks;
- 9 mixed-block commutators are zero;
- every active commutator has numerical rank 32, while \(K_T\) has rank 28;
- for all six active pairs, in both \(\tau=+1\) and \(\tau=-1\) backgrounds,
  the Frobenius projection coefficient onto \(K_T\) is exactly 0 in the
  reported floating-point calculation, and the relative residual is 1;
- all-pair signed exchange covariance has maximum error 0.

Thus the local curvature commutators are **Frobenius-orthogonal** to this
particular torsion endomorphism \(K_T\), and cannot be scalar multiples of it.
This is a useful negative result: the curvature defect and the algebraic
torsion action are distinct fibre endomorphisms in the present construction.
A Bochner–Weitzenböck formula must retain an independent curvature term; it
cannot be obtained by replacing the curvature commutator with a multiple of
\(K_T\).

The numerical ranks and projection diagnostics remain floating-point results;
the covariance check is a signed-permutation comparison in the finite matrix
model. Classification remains **NUMERIC_LOCAL_OPERATOR_COMPARISON**.
