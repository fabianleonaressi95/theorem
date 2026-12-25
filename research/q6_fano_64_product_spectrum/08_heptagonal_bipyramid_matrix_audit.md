# Heptagonal bipyramid matrix audit

**Scope:** executable check of the oriented chain complex and the declared weighted operators in the weighted-Hodge note.

## Reproduction

Run:

    python3 scripts/audits/heptagonal_bipyramid_hodge_audit.py

Dependency: Python 3 and NumPy. The script constructs the matrices from the oriented vertex, edge, and face lists; it does not import precomputed matrices.

## Results from the recorded run

Environment: Python 3.13.5, NumPy 2.3.5.

- PASS — \(\partial_1\partial_2=0\), exact integer arithmetic.
- PASS — \(\operatorname{rank}\partial_1=8\) and \(\operatorname{rank}\partial_2=13\), exact rational Gaussian elimination.
- PASS — the sum of all 14 oriented faces is a closed fundamental 2-cycle.
- PASS — every lower face has \(\partial_2D_k=-e_k-s_k+s_{k+1}\).
- PASS — Singer \(C_7\) equivariance of the boundary maps in dimensions 0, 1, and 2.
- PASS — north-south exchange is a signed chain map.
- PASS — weighted graph-Laplacian spectrum against the stated \(C_7\)-Fourier formula; maximum absolute eigenvalue discrepancy \(3.553\times10^{-15}\).
- PASS — unsigned vertex-edge incidence Gram spectrum; maximum absolute discrepancy \(5.329\times10^{-15}\).
- PASS — \(H_1\Delta_1=\Delta_1^{\mathsf T}H_1\); maximum absolute defect \(2.776\times10^{-17}\).
- PASS — numerical positive definiteness of \(\Delta_1\) at \(a=1\); smallest eigenvalue of the symmetric representative \(H_1\Delta_1\) is approximately \(0.753020396283\).

## Interpretation and limitations

The chain identities, ranks, and fundamental-cycle test are exact computations over integers/rationals. The two spectral comparisons and the weighted-Hodge positivity/self-adjointness checks are floating-point numerical audits at \(a=1\), with the displayed tolerances. They are not symbolic proofs for all scales.

The audit checks the numerical rank/positivity of the specified \(\Delta_1\), but does **not** claim a closed-form list of its 21 eigenvalues. It does not construct an intrinsic finite-element/cotangent Hodge star, nor a discrete connection, torsion, or curvature. It is not a Lean proof and does not report CI status.
