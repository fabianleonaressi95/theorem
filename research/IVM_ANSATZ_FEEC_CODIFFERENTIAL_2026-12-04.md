# IVM 12+24 vector ansatz: FEEC codifferential feasibility audit

**Status: finite-level Q6 baseline verified by the existing FEEC audit; IVM coefficient feasibility remains OPEN.**

## Question

For the Q6 square-stratum refinement 1 -> 2, test R = delta_f I1 - I0 delta_c and determine whether the cellwise ansatz V_tau = sum(alpha_tau,a u_a) + sum(beta_tau,b w_b) contains a nonzero field whose induced Q6 1-cochain lies in ker(R).

## Existing finite-level result

The repository already defines the Q6 2-skeleton, its 1 -> 2 cubical subdivision, lowest-order FEEC inclusions I_k=P_k/4, and intrinsic square-stratum masses. Its existing pullback audit constructs delta=M0^{-1} d0^T M1.

- The strong identity delta_f I1 = I0 delta_c fails on the full fine 0-form space; the existing test requires relative defect > 1.
- The M0-orthogonally projected identity onto im(I0) holds to numerical tolerance; the existing test requires defect < 1e-8.
- The missing fine-scale codifferential component is nonzero and its Gram matrix is the positive-semidefinite excess in pulled-back exact Hodge energy, within floating-point tolerance.

This does not contradict the exact cochain identities d0_f I0=I1 d0_c and d1_f I1=I2 d1_c.

## Coefficient-level feasibility criterion

The coefficients do not enter R directly. An explicit linear map B from stacked cellwise IVM coefficients to the coarse Q6 1-cochain is required. B depends on the tetrahedron-to-Q6 incidence, the 36 direction coordinates in a declared frame, orientations, and the rule converting cellwise vectors/face fluxes into edge cochain values.

Once B is supplied, solve RB c=0 with Bc nonzero. The implemented rank criterion is dim ker(RB) > dim ker(B). It excludes coefficient redundancies that map to the zero cochain.

## Why the IVM yes/no question remains open

The source audit says the 12 radial and 24 edge direction coordinates are not supplied by the counts alone. The 64 tetrahedra are not the 64 Q6 vertices, and there is no validated tetrahedron-to-Q6 chain map inducing B. Equal cardinality is not a map. Inventing B would manufacture the result.

Therefore: (1) strong R is nonzero on the full fine space at 1 -> 2; (2) projected R vanishes to numerical tolerance; (3) whether the specific IVM ansatz has a nonzero solution is OPEN pending source-backed directions and an explicit map B.

No Haramein field equation is inferred. The ansatz remains a proposed parameterization, not an equation attributed to Haramein.

## Reproduction

    python -m pytest -q tests/test_ivm_ansatz_feec_codifferential.py
    python scripts/audit_ivm_ansatz_feec_codifferential.py

**Epistemic label:** finite-dimensional numerical baseline + rank criterion; IVM coefficient feasibility OPEN.