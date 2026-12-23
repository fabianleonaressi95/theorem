# T333 — Third-order compatibility at the M_T endpoint

**Epistemic status: OPEN pending CI.** The audit is conditional on the ideal endpoint hinge model used in T329–T332.

## Question

T332 leaves one real internal projective direction, represented by \([1:1:1]\). T333 asks whether it survives the third derivative of all 24 revolute constraints.

## Method

1. Reconstruct the exact rational endpoint Jacobian \(J\), the candidate velocity \(v\), and the complete affine family of accelerations \(a\) satisfying \(Ja=-Q(v)\).
2. Differentiate the three point-coincidence equations a third time. For a body-fixed hinge point with body-frame offset \(r\), the rotational part is
   \[
   \beta\times r+2\alpha\times(\omega\times r)
   +\omega\times(\alpha\times r)
   +\omega\times(\omega\times(\omega\times r)).
   \]
3. Differentiate twice the co-rotating angular equations \(q(t)\cdot(\omega_p-\omega_d)=0\), including both \(q''\cdot(\omega_p-\omega_d)\) and \(2q'\cdot(\alpha_p-\alpha_d)\).
4. Project the resulting third-order forcing to \(\ker(J^\mathsf T)\), eliminating the unknown jerk. Compute the exact polynomial ideal over \(\mathbb Q\) in all acceleration-family parameters.

A unit ideal would exclude a \(C^3\) configuration curve with this tangent in the specified model. A proper ideal would show only third-order compatibility.

## Limits

Neither outcome proves fourth-order compatibility or a finite configuration-space path. The audit concerns the T332 continuation matching (mask 0), not the other 63 combinatorial pairings.
