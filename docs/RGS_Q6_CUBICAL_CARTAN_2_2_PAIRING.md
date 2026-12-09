# Q6 cubical Cartan 2+2 pairing

## Definition

Let B=E wedge_h E and let delta F be a bivector-valued face 2-cochain
representing a variation of curvature. On an oriented coordinate 4-cell
with sorted axes (i,j,k,l) and lower base v, this module defines an
Alexander-Whitney-type 2+2 pairing.

For every choice I=(i,j) among the six 2-subsets, let J=(k,l) be the
sorted complement. Pair the lower I-face based at v, carrying B_ij,
with the upper complementary J-face based at v+e_i+e_j, carrying
delta F_kl. Transport the latter back to the cell base along the ordered
I-path. The cell contribution is

  P_22(B,deltaF) = sum_I epsilon(I,J) epsilon_abcd B_I^{ab}
                   (Ad_{P_I} deltaF_J)^{cd}.

The code uses the established forward path-transport convention for
endpoint-frame data. The internal epsilon contraction has no implicit
factorial normalization.

## What this establishes

- An executable 2+2 cup-type incidence convention on Q6.
- Complementary-face selection and path transport.
- An internal Lorentz pseudoscalar contraction for a Palatini-type B wedge F.
- Cellwise contributions for inspecting orientation and transport effects.

## What it does not establish

This is not yet a proof of equivalence with a tensor-product Whitney wedge,
nor that it is adjoint to the 3+1 pairing in PR #693. The covariant identity

  <D_A B, delta A>_(3,1) = <B, D_A delta A>_(2,2) + boundary

is not asserted. To prove or refute it, the next audit must:
1. define D_A delta A as the actual first variation of each face holonomy,
   including ordered prefix transports;
2. use the same local pairing conventions on both sides;
3. evaluate the discrepancy cellwise on flat and non-flat links;
4. compare the remaining terms with the oriented boundary 3-chain,
   without defining the boundary term as the residual.

This is a structural pairing and testable candidate, not an integration-
by-parts theorem and not an identification with the analytic gradient
of the truncated-log action.

## Reproducibility

Run:
python -m unittest tests.test_rgs_q6_cubical_cartan_2_2_pairing -v
