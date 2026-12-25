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
