# Q6 Weitzenboeck residual: independent operator and admissibility contract

**Status: RESEARCH SPECIFICATION + NUMERIC CONTRACT TEST UTILITY.** This document does not claim that the current finite Q6 split is an exact Weitzenboeck theorem.

## 1. The non-tautology rule

For a fixed degree-one Hilbert complex with weighted inner product, write

\[
L_F = \delta_F^*\delta_F + \delta_{F,1}\delta_{F,1}^*
\]

(or the repository's declared degree-one weighted Hodge operator). The proposed split is

\[
L_F = B_F + \mathcal R_F + E_F, \qquad
E_F := L_F-B_F-\mathcal R_F.
\]

Defining the residual by subtraction is legitimate. It is not evidence for the split. Once the independent builders of \(B_F\) and \(\mathcal R_F\) are frozen, \(E_F\) is determined; it is not a tunable correction.

**Forbidden construction:** choose or optimize \(B_F\), \(\mathcal R_F\), a coefficient, or a curvature counterterm to minimize \(\|E_F\|\) on the same target operator and then present the resulting identity as explanatory.

## 2. Independent specification of the connection and rough operator

The connection must be fixed before computing \(E_F\). On an oriented cubical edge \(e\), let \(U_e\in O(r)\) be the declared fibre transport, with reverse transport \(U_{e^{-1}}=U_e^{-1}=U_e^*\). The source of each transport, its target, orientation, quadrature rule, and gauge convention must be recorded.

For degree-one cochains, the candidate covariant derivative compares parallel edge-direction components across an adjacent transverse cell step. In the present finite implementation this is represented by differences of the form

\[
(\nabla_F a)_{e\to e'} =
a_{e'}-\mathsf T_{e'\leftarrow e}a_e,
\]

where \(\mathsf T\) is composed solely from the already declared link transports. The rough energy is assembled as a sum of positive weighted squares,

\[
q_B(a)=\sum_{(e,e')} w_{ee'}
\left\|a_{e'}-\mathsf T_{e'\leftarrow e}a_e\right\|^2,
\qquad
B_F=M_1^{-1}\nabla_F^*W\nabla_F
\]

with adjoints taken in the declared fibre and cell mass metrics. This identifies the existing transported graph-energy builder as a **candidate** \(\nabla_F^*\nabla_F\); a proof that its exact stencil and boundary convention realize the intended covariant derivative remains an obligation, not an assumed fact.

Required independent inputs:
- link transports fixed from the connection model or calibrated observations, not from \(L_F\) or \(E_F\);
- positive edge/cell weights fixed by the declared metric and Hodge-star convention;
- a complete boundary rule (including omitted-neighbour terms) fixed before the residual is inspected;
- an explicit adjoint calculation in the same mass metric used for \(L_F\).

## 3. Independent specification of curvature

Curvature is computed from oriented plaquette holonomy, not from the residual. For an oriented square \(p\),

\[
H_p=U_{e_4}U_{e_3}U_{e_2}U_{e_1},
\qquad
\Omega_p=\frac{1}{A_p}\operatorname{Log}(H_p),
\]

with path ordering and matrix multiplication convention stated in code. The candidate curvature endomorphism \(\mathcal R_F\) must specify, independently:
- how \(\Omega_p\) acts on the degree-one fibre and direction indices;
- the incidence/averaging map from plaquettes to edge cochains;
- area and Hodge weights;
- sign convention and any Ricci-type contraction;
- treatment of branch cuts of the matrix logarithm and degenerate holonomies.

The current plaquette-log curvature action in PR #1480 is an independent discretization proposal. It is not yet proved to be the discrete analogue of the classical Weitzenboeck curvature endomorphism. In particular, a plaquette curvature matrix is not automatically a Ricci endomorphism on one-forms.

## 4. Residual properties: required versus conditional

The residual is assessed only after the operators above are frozen.

| Property | Contract |
|---|---|
| Exact bookkeeping identity | Must hold by construction, with \(E_F=L_F-B_F-\mathcal R_F\). This alone is tautological. |
| Finite entries / declared domain | Required; reject NaN/Inf and dimension or metric mismatches. |
| Self-adjointness | Required when all three operators are intended as self-adjoint operators in the same declared inner product. Check the mass-symmetrized representation. |
| Gauge covariance | Required if the connection and all three operators are claimed gauge-covariant. Under block-orthogonal \(G\), verify \(E_F' = G E_F G^*\). |
| Locality | Required with a declared cell adjacency and a predeclared support radius or decay bound. Do not select the radius after seeing the residual. |
| Symmetry equivariance | Required only for symmetries claimed by the model; test the actual representation action, not labels of sectors alone. |
| Refinement stability | Required before any continuum interpretation. Compare normalized residuals, support, and spectra across compatible refinements. |
| Positivity | **Not universal.** Do not impose \(E_F\succeq0\) without a separate theorem. Report its inertia or minimum eigenvalue where feasible. |
| Vanishing in a null model | Required where the chosen model mathematically predicts an exact split; otherwise state the predicted baseline explicitly. |
| Predictive value | A separate held-out test is needed before calling the residual explanatory for binocular errors. |

A nonzero symmetric residual is not automatically pathological. It may be indefinite. A nonlocal residual may diagnose a mismatch between the proposed stencil and the target operator, but the acceptable locality class must be specified before evaluation.

## 5. Provenance is not numerically certifiable

No matrix-only test can prove that a connection or curvature operator was selected independently. The audit therefore requires a provenance record declaring:

1. connection builder and input source;
2. rough/covariant-derivative builder and weights;
3. curvature builder and plaquette convention;
4. confirmation that both were assembled before the target residual was computed;
5. confirmation that no coefficient or operator was fitted to the target Hodge operator or residual.

The new utility `src/q6_weitzenboeck_residual_contract.py` checks these declarations and finite-matrix consequences. Its provenance flags are review attestations, not cryptographic or mathematical proofs of independence.

## 6. Relationship to existing Q6 work

- **PR #1480** supplies a controlled SO(3) curvature-amplitude experiment and independently assembled weighted Hodge, transported rough, and plaquette-log curvature matrices. It remains NUMERIC and OPEN as to exact identity and convergence.
- **The degree-zero block Bochner–Forman result** in `docs/Q6_D6_BOCHNER_WEITZENBOECK.md` is a different decomposition. Its \(F=0\) conclusion for an orthogonal connection Laplacian must not be conflated with a degree-one Weitzenboeck curvature endomorphism.
- The current strict-interior K3 block is a finite diagnostic. It does not by itself establish a continuum interior operator or remove boundary effects from the global complex.

## 7. Required next validation sequence

1. Freeze the connection, \(\nabla_F\), weights, and boundary convention in a versioned operator specification.
2. Derive \(B_F=\nabla_F^*\nabla_F\) from the declared inner product, rather than naming a graph energy a Bochner operator by analogy.
3. Derive the curvature action from the same connection and state the direction/fibre contraction explicitly.
4. Run flat, constant-curvature, and non-Abelian manufactured controls with analytically known limits.
5. Check self-adjointness, gauge covariance, locality, symmetry equivariance, and refinement stability using thresholds fixed in advance.
6. Only then compute and interpret \(E_F\); keep the held-out binocular prediction test separate.

## Epistemic status

- Residual definition and bookkeeping: EXACT_IDENTITY by definition.
- Contract-checking utility and its synthetic tests: software-level finite checks.
- PR #1480's finite-matrix response: NUMERIC.
- Exact discrete Weitzenboeck identity for the present Q6 degree-one construction: OPEN.
- Identification of the plaquette-log action with the appropriate curvature endomorphism: OPEN.
- Operator convergence and binocular/physiological interpretation: OPEN.
