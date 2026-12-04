# Q6 Maxwell: 4D FEEC refinement bridge — first validation protocol

**Status: protocol and CI experiment added; no convergence theorem claimed.**

## 1. Why a separate 4D continuum benchmark is necessary

The finite Maxwell kernel on the Q6 cubical 2-skeleton is
`K_Q6 = D1^T W D1`, with 64 vertices, 192 edges and 240 square faces.
Its exact chain identity and quotient/Schur statements are finite-dimensional
results. The existing intrinsic Q6 refinement subdivides those square
strata. It does not create 3- or 4-cells, and the original 2-skeleton is
singular as a six-dimensional space (an edge is incident to five square
faces). Consequently it cannot, by itself, be treated as a conforming
4D cubical manifold mesh or inserted directly into the standard smooth
4D FEEC convergence theorem.

This increment therefore adds an independent, standard 4D cubical FEEC
benchmark on the reference domain [0,1]^4. It tests the analytic machinery
needed for a 4D Maxwell limit before attempting the still-open geometric
identification of a 4D sector inside Q6.

## 2. Discrete 4D de Rham complex and Maxwell operator

For a cubical mesh of size h=1/N, use the full tensor-product cubical
complex
`C_h^0 --D_0--> C_h^1 --D_1--> C_h^2 --D_2--> C_h^3 --D_3--> C_h^4`.
Incidence is integer-valued and satisfies `D_{k+1}D_k=0` exactly.
The lowest-order tensor-product FEEC spaces are the cubical analogues of
Whitney/de Rham spaces. Their degrees of freedom are oriented integrals
over k-faces.

With consistent Gram matrices M_k, the degree-one Hodge stiffness is
`A_1 = M_1 D_0 M_0^{-1} D_0^T M_1 + D_1^T M_2 D_1`.
The generalized problem is
`A_1 x = lambda M_1 x`.
The second term is the Maxwell curvature energy. The first is the
co-differential contribution to the full Hodge Laplacian; for the
source-free gauge-reduced Maxwell sector, report co-closed modes
separately rather than mixing them with exact/gauge modes.

The 4D Euclidean benchmark is not a Lorentzian time-evolution solver.
It checks elliptic Hodge spectral convergence and gauge-complex stability.
Lorentzian hyperbolic evolution and the Q6-to-4D cut-and-project map remain
separate obligations.

## 3. Refinement maps and acceptance conditions

For nested cubical meshes, construct degree-wise prolongations P_k and
verify:

1. Exact chain commutation: `D_k^fine P_k = P_{k+1} D_k^coarse`.
2. Consistent-mass stability/isometry on coarse FEEC subspaces:
   `P_k^T M_k^fine P_k -> M_k^coarse` (exact equality is expected for
   affine nested lowest-order spaces when maps and quadrature are aligned).
3. Interpolation consistency: `d_h pi_h = pi_h d` to quadrature tolerance.
4. Uniform positive metric bounds and bounded mass condition numbers.
5. Gauge/exact sector and harmonic dimensions agree with the topology.
6. Generalized eigenpairs have small residuals; low-lying eigenvalues and
   spectral subspaces are tracked across levels, including multiplicity.

A decreasing sequence of a few eigenvalues is only a numerical diagnostic.
A convergence claim requires a family of uniformly bounded commuting
cochain projections, approximation estimates, discrete compactness (or an
equivalent Hilbert-complex argument), and control of the geometric
variational crime. The FEEC literature establishes this framework under
its stated hypotheses; those hypotheses must be checked for the actual
mesh family rather than inferred from a plot.

## 4. Added executable baseline

Configuration:
`projects/de_rham_benchmark/configs/q6_maxwell_4d_feec.json`

It runs affine Euclidean 4D and a small smooth boundary-preserving curved
map at N=1,2,3. Spectral output is enabled only where the largest degree
space is at most 250 DOFs; larger levels still run geometry, commuting
projection and mass diagnostics. **Consequently `spectral=False` at N=3
means that the dense spectral audit is deliberately skipped by the DOF
cap; it is not a failed eigensolver or evidence of spectral instability.**
The workflow asserts positive Jacobians, face conformity and the discrete
commutator tolerance, and stores the full JSON output as a CI artifact.

Two diagnostic defects were isolated from the workflow logs. First,
the report stores the case identifier under `case`, while the original
wrapper attempted to read `name`; this caused a `KeyError` before the
residual list could be printed. The wrapper now reads `case` with a
fallback. Second, the old workflow gated on `rel_inf_residual` alone.
For compact bump forms on the coarsest N=1 grid, all sampled cochain
degrees of freedom vanish at boundary vertices/faces; the numerator and
denominator are then both roundoff-sized, producing a meaningless ratio
of 1. The workflow now gates on the absolute cochain defect
`inf_residual < 1e-8`, while the diagnostic normalization uses
`max(||c_u||_inf, ||pi_h du||_inf, 1)` on this unit reference domain and
records the scale and near-zero-cochain flag. No operator, mass matrix,
or acceptance tolerance has been changed. The logged N=1 defects were
between approximately 1e-18 and 1e-16, consistent with floating-point
roundoff; the corrected run must still verify all later bridge and
regression steps.

This is deliberately a baseline, not a calibration to the Q6 integer
spectrum {4,6,8,10,12}. Those unweighted eigenvalues are tied to the
single coarse combinatorial complex and are not expected to remain fixed
under metric-aware refinement.

## 5. Next bridge back to Q6

After the 4D FEEC baseline passes:

- define the candidate 4D subcomplex/cut-and-project map from the Q6
  six-dimensional data, including explicit cell images and orientations;
- prove it is a chain map and quantify distortion/Jacobian bounds;
- build commuting transfer maps between the Q6-derived complexes and
  the 4D FEEC family;
- compare pulled-back metric masses and Maxwell curvature energies;
- test whether the Q6 finite quadratic form converges, after a stated
  normalization, to the 4D FEEC Maxwell form.

Without this chain of maps and uniform estimates, the 4D benchmark is
independent validation, not a derivation from Q6.

## 6. Epistemic ledger

| Claim | Status |
|---|---|
| Q6 finite kernel `D1^T D1`, gauge nullity and finite Schur identities | Exact finite-dimensional results already audited |
| Existing Q6 square-stratum prolongation commutes | Exact integer identities on the 2-skeleton |
| Standard 4D cubical de Rham incidence complex | Exact by construction; checked in CI |
| 4D FEEC commuting projection and mass/spectral diagnostics at N=1,2,3 | Numerical, pending clean diagnostic rerun |
| Uniform boundedness of projections / discrete compactness in 4D | Open |
| Mosco or norm-resolvent convergence of the 4D Maxwell operator | Open |
| Q6-to-4D cut-and-project chain map and metric control | Open |
| Lorentzian 4D Maxwell dynamics derived from Q6 | Open |
| Physical coupling alpha or Wyler/Pellis normalization | Not addressed |

## References

- D. N. Arnold, R. S. Falk, R. Winther, *Finite Element Exterior
  Calculus: from Hodge Theory to Numerical Stability*,
  https://doi.org/10.1017/S0962492910000010
- D. Arnold and J. Guzmán, *Local L2-bounded commuting projections
  in FEEC*, https://doi.org/10.1051/m2an/2021054

## 7. Exact coordinate 4-face bridge now implemented

The first nontrivial bridge is the coordinate 4-face of the six-cube:
`x_4=x_5=0`, with coordinates `x_0,...,x_3` free. In bit encoding
the inclusion is `v_4 -> (v_4 << 2)`. The module
`projects/de_rham_benchmark/ddr/q6_feec_bridge.py` constructs the
integer injection matrices

- `P0: C0(Q4) -> C0(Q6)`, dimensions 64 x 16;
- `P1: C1(Q4) -> C1(Q6)`, dimensions 192 x 32;
- `P2: C2(Q4) -> C2(Q6)`, dimensions 240 x 24.

It verifies over integers:
`D0_Q6 P0 = P1 D0_Q4` and
`D1_Q6 P1 = P2 D1_Q4`.
For unit face weights it also verifies the exact quadratic-form identity
`P1.T K_Q6 P1 = K_Q4`, where both kernels are `D1.T D1`.
This is an exact chain inclusion and restriction identity, not a generic
orthogonal cut-and-project and not a derivation of the complete Q6
six-dimensional Maxwell operator's low-energy sector.

The same module builds tensor-product lowest-order cubical Whitney
prolongations from the unit Q4 cell to uniform N=2 and N=4 refinements.
For each degree k=0,...,4 it verifies the cochain commuting square
`D_k^fine P_k = P_{k+1} D_k^coarse` to floating-point roundoff.
The prolongation is the standard tensor-product multilinear/Whitney
extension: a fine k-face receives the factor N^{-k} times the product of
the endpoint hat functions in its fixed coordinates.

**Important boundary of the result:** the stored Q6 object is only its
2-skeleton. Thus the Q6 inclusion is certified only in degrees 0,1,2.
The Q4 3- and 4-cell incidence operators are supplied by the canonical
cubical completion in the FEEC mesh generator; they are not claimed to
come from stored Q6 3- or 4-cells. The coordinate 4-face is a controlled
first bridge, not yet the desired irrational cut-and-project or a
Lorentzian construction.

A 4D test-form grading defect in the pre-existing FEEC study was also
fixed: degree 3 now contains genuine 3-forms, and degree 4 contains the
top forms. Regression tests guard against silently placing a 4-form in
the degree-3 slot.
