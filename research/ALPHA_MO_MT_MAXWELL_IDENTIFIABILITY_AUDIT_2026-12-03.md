# M_O/M_T to Maxwell coupling: identifiability audit

**Date:** 2026-12-03  
**Status:** EXACT NORMALIZATION ALGEBRA; GEOMETRIC COUPLING DERIVATION OPEN  
**Relation:** follow-up to PR #743; uses the kinematic status recorded in PRs #739 and #741.

## Executive result

The existing M_O and M_T records do not determine a Maxwell coefficient or an electric charge. This is not merely a missing numerical calculation: the map from the present mechanical data to the electromagnetic coupling is **non-identifiable** until a discrete gauge field, its action, and a matter representation are specified.

The audit establishes:

1. M_O has a numerical 48 x 42 screw-constraint Jacobian of rank 41 at nine samples, conditional on the adopted two-axis HEUREKA joint model. These are kinematic constraints, not a gauge-field kinetic operator.
2. M_T has an exact source-level angle/plane-algebra audit, but no independently reconstructed panel Jacobian. It therefore supplies even less information for an induced-action calculation.
3. For the Maxwell action
   \[
   S[A]= -\frac{C}{4}\int F(A)_{\mu\nu}F(A)^{\mu\nu}\,d^4x
   +S_{\rm matter}[\psi,A;q],
   \qquad D_\mu=\partial_\mu+iqA_\mu,
   \]
   canonical normalization gives \(\alpha=q^2/(4\pi C)\) in rationalized natural units.
4. Under a field rescaling \(A'=sA\), the coefficients transform as \(C'=C/s^2\) and \(q'=q/s\), leaving \(q'^2/C'=q^2/C\) invariant. Thus a convention-dependent split between \(q\) and \(C\) cannot be read from geometry without a fixed field/charge convention.
5. More importantly, the present mechanical inputs contain neither a gauge representation nor a matter charge. Holding all M_O/M_T kinematics fixed while varying q changes alpha continuously. Therefore alpha is not identifiable from those inputs alone.

## Branch-by-branch audit

| Input | What is actually available | What it does not provide |
|---|---|---|
| M_O | Eight rigid triangular panels; twelve special joints; numerical 48 x 42 constraint Jacobian; rank 41/nullity 1 at nine samples; explicit tangent residual under the stated joint model | A gauge connection, curvature 2-form, discrete Hodge star, action, matter representation, charge normalization, or energy scale |
| M_T | Stachel's second-solution affine identities; exact tetrahedral dihedral cosine 1/3; opposite-plane pairing and orientation pattern; endpoint/intermediate landmarks | Reconstructed panel frames, a screw Jacobian, a branch-induced quadratic form, a gauge connection, or matter coupling |
| Q3/Q6 incidence | Exact combinatorial panel graph embedding | A canonical physical unit, gauge group representation, or coupling constant |

A kinematic Jacobian \(J(q)\) constrains allowed panel velocities through \(J(q)\dot q=0\). Its rank and nullspace are invariant mechanical information. They are not the Hessian of a specified gauge action. Identifying them with a Maxwell operator would be an additional model assumption, not a consequence of the present audits.

## Exact no-go / identifiability statement

Let \(K\) denote all currently recorded mechanical data: panel incidence, rigid-panel geometry, joint constraints, branch parameters, and their kinematic Jacobians. None of the definitions of \(K\) contains a matter charge \(q\), a gauge potential \(A\), or a Maxwell coefficient \(C\).

For any fixed positive \(C\), every nonzero real \(q\) is compatible with the same \(K\), while
\[
\alpha(q,C)=\frac{q^2}{4\pi C}
\]
takes different values as q varies. Hence there is no function \(f(K)\) uniquely determined by the current data such that \(f(K)=\alpha\) for all compatible gauge/matter extensions.

This is an identifiability obstruction, not a proof that a future extension is impossible. A future model could define a gauge bundle over the discrete complex, choose a representation and matter sector, and derive both the gauge quadratic form and charge normalization from a common action. None of those structures is currently specified by the M_O/M_T mechanical audits.

## What must be added before calculating C_eff

A legitimate next construction needs, in order:

1. **Base complex:** specify the cells on which the gauge field lives (edges for a 1-cochain, faces for curvature), including orientations and boundary conditions.
2. **Gauge group and representation:** specify U(1) or a larger group, the representation carried by matter, and the normalization of its generators.
3. **Discrete connection:** define edge transports \(U_e\), with a stated transformation law under vertex gauge transformations.
4. **Curvature:** define face holonomy \(U_f\) and its small-field limit.
5. **Quadratic action:** specify a discrete action, e.g. a justified Wilson/FEEC-type quadratic limit with an explicit discrete Hodge star and cell weights. The weights must be derived from the chosen geometry, not inserted as the cube's 2/3 by fiat.
6. **Matter coupling:** specify the covariant difference operator and the representation charge.
7. **Continuum and scale matching:** prove or numerically establish the continuum limit and identify the renormalization scheme and scale \(\mu\).

Only after these choices can one compute a branch-dependent \(C_{\rm eff}^{(M_O)}\) or \(C_{\rm eff}^{(M_T)}\), then compare them. M_T first needs its independent panel-level reconstruction. A combination of the branches must be derived from a common action or a proved gluing rule; averaging or multiplying their coefficients is not justified.

## Falsifiable next milestones

- **M_O:** construct an oriented discrete cell complex from the eight panels and twelve joints; define a gauge cochain independently of the screw variables; derive its quadratic action and compare its weights against the geometric 2/3 split.
- **M_T:** reconstruct the eight panel frames and twelve joint axes from Stachel's construction before attempting the same discrete gauge/action construction.
- **Cross-branch:** prove an explicit map between the two discrete complexes/actions or show that their induced quadratic forms agree under a specified identification.
- **Charge:** derive the representation normalization from matter fields and gauge transformations; do not set q by fitting alpha.
- **Scale:** establish the low-energy matching needed to compare with CODATA.

## Epistemic verdict

| Claim | Status |
|---|---|
| Maxwell field-rescaling invariance of q^2/C | EXACT ALGEBRA |
| Current M_O data determine C_eff | NOT IDENTIFIABLE / OPEN |
| Current M_O data determine q_eff | NOT IDENTIFIABLE / OPEN |
| Current M_T data determine C_eff or q_eff | NOT IDENTIFIABLE / OPEN |
| The cube fraction 2/3 is a Maxwell weight in either branch | OPEN; NOT INSERTED |
| M_O/M_T currently derive alpha | NO |
| A future discrete gauge/matter action could make the question testable | RESEARCH PROGRAM |

No alpha-target fitting, arbitrary powers of 2/3, or branch averaging is performed.
