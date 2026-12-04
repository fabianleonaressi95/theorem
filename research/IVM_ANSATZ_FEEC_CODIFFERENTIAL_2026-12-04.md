# IVM 12+24 vector ansatz: FEEC codifferential feasibility audit

**Status:** finite-level Q6 FEEC baseline is independently implemented; existing Hodge energy operator and RGS-to-edge bridge have been identified; the specific 12+24 coefficient feasibility remains OPEN.

## 1. Question

For the Q6 square-stratum refinement 1 -> 2, test
`R = delta_f I1 - I0 delta_c`
and determine whether the proposed cellwise ansatz
`V_tau = sum(alpha_tau,a u_a) + sum(beta_tau,b w_b)`
contains a nonzero field whose induced Q6 1-cochain lies in `ker(R)`.

## 2. Existing Q6 FEEC objects (already in the repository)

The coarse Q6 2-skeleton has 64 vertices, 192 edges and 240 square faces. Its oriented coboundary matrices are `D0: 192 x 64` and `D1: 240 x 192`, with `D1 D0 = 0`.

On the 1 -> 2 square-stratum refinement, the repository constructs tensor-product Whitney/FEEC prolongations `P0,P1,P2`; the injections are `I_k = P_k/4`. In particular, `I0: 729 x 64` and `I1: 2916 x 192`. The consistent masses are `M0,M1,M2`, assembled on the intrinsic square strata.

The codifferential is `delta_1 = M0^{-1} D0^T M1` (and analogously on the fine complex). The existing audit constructs
`R = delta_f I1 - I0 delta_c`,
which has shape `729 x 192`.

The exact cochain identities `D0_f I0 = I1 D0_c` and `D1_f I1 = I2 D1_c` hold. The strong codifferential identity does not hold on the entire fine 0-form space; the M0-orthogonally projected identity onto `im(I0)` holds to numerical tolerance. The orthogonal fine-scale remainder has Gram matrix equal to the positive-semidefinite excess in pulled-back exact Hodge energy.

## 3. The existing B that was overlooked: Hodge energy operator

The repository's `projects/de_rham_benchmark/ddr/hodge.py` explicitly defines
`B_k := M_k Delta_k`,
the symmetric Hodge energy-form matrix. For degree one:
```
B1 = M1 D0 M0^{-1} D0^T M1 + D1^T M2 D1.
```
It is symmetric, and the generalized Hodge eigenproblem is `B1 x = lambda M1 x`. This is a real, existing operator and should have been included in the audit from the start.

**Important distinction:** this `B1` is the Hodge energy operator on Q6 edge cochains. It is not, by itself, the linear map from the 12+24 IVM direction coefficients to a Q6 edge cochain. The latter is the map needed to restrict `R` to the proposed ansatz. The two objects must not be conflated.

## 4. Other existing coefficient-to-edge maps

The repository also contains a concrete RGS-to-Q6 edge-cochain bridge in `scripts/audit_rgs_q6_anisotropic_triplets.py`:
```
Q_tangent : R^188 -> R^192
J_A, J_B : R^3 -> R^188
Y_A = Q_tangent J_A,  Y_B = Q_tangent J_B
```
Thus `Q_tangent [J_A | J_B]` is an existing `192 x 6` map from the archived six triplet coefficients to Q6 edge cochains. The companion formalism preserves A/B anisotropy, uses the FEEC M1 metric, and measures cross-coupling; it must not be replaced by an isotropic average.

This is relevant existing machinery, but it is **not automatically** the 36-direction (12 radial + 24 edge) cellwise IVM map. It maps the archived RGS six-dimensional coefficient space, not 36 independent IVM direction coefficients per tetrahedral cell. Reusing it for the IVM ansatz would require a separately justified identification.

The T129/T146 signed-vector map `F(b)=sum_i (-1)^{b_i} n_i` exactly maps the 64 Q6 states to the golden 3D projected points. T146 explicitly distinguishes those points from the 64 tetrahedron cells. T161 also records the IVM/FCC 12-vector convention as six antipodal axes with `N N^T = 2 I_3`, while warning that these axes are not automatically the golden icosahedral generators. Neither construction, on its own, supplies a tetrahedron-cell-to-Q6-edge map for the 12+24 ansatz.

## 5. Coefficient-level feasibility criterion

Let `C` denote a candidate linear map from the stacked 12+24 cellwise coefficients to the coarse Q6 1-cochain. The feasibility problem is
`R C c = 0` with `C c != 0`.
A nonzero induced cochain exists exactly when
`dim ker(R C) > dim ker(C)`.
The implementation uses this rank/nullity criterion and synthetic fixtures to check that coefficient redundancies mapping to the zero cochain are not counted as physical solutions.

The code parameter is called `coefficient_to_cochain`; the local matrix is denoted `C` here to avoid overloading the repository's established `B_k) Hodge-energy notation.

## 6. What remains open (precisely)

The repository contains:
- the Hodge energy operator `B1);
- exact Q6 incidence matrices `D0,D1);
- the FEEC injections `I0,I1,I2) and consistent masses;
- the RGS tangent-to-edge map `Q_tangent) and the anisotropic triplet maps `Q_tangent J_A), `Q_tangent J_B);
- the T129/T146 golden signed-axis map;
- a separate FCC/D3 coordinate reconstruction of a 64-tetrahedron grid.

What is not established is a single, source-justified map from the **12+24 cellwise IVM coefficient space** to Q6 edge cochains that respects the actual tetrahedral incidence, orientations and declared vector-to-edge integration rule. The 64-TG reconstruction is a distinct 63-vertex/240-edge tetrahedral framework; equality of cell counts does not identify it with Q6. The 64 Q6 golden points are also not the 64 tetrahedron cells.

Therefore the strong/projected Q6 codifferential conclusions are finite-level results, while the yes/no feasibility of the specific 12+24 ansatz remains OPEN. This is not a claim that the repository lacks B altogether: it contains the established Hodge operator B1 and several other maps, each with a different domain and codomain.

No Haramein field equation is inferred. The ansatz remains a proposed parameterization, not an equation attributed to Haramein.

## Reproduction

```bash
python -m pytest -q tests/test_ivm_ansatz_feec_codifferential.py
python scripts/audit_ivm_ansatz_feec_codifferential.py
```

**Epistemic label:** exact incidence/prolongation identities; finite-level numerical Hodge-energy audit; IVM 12+24 coefficient feasibility OPEN.
