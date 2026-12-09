# Q6 Cartan layer — unified mathematical status

**Date:** 3 December 2026
**Baseline:** `theorem` `origin/main` @ `f90cde93`
**Scope:** the complete chain *Q6 incidence → discrete gradients → coframe → link connection → face holonomy → curvature/torsion → independent variations → field equations*, as actually implemented after PRs #688, #691, #693, #695. Levi-Civita compatibility is **not** imposed anywhere and is not assumed below.

This document consolidates `collaborations/pellis/12_UNIFIED_TWO_REPOSITORY_AUDIT.md` §6.4/§1.1, `docs/RGS_Q6_LINK_CARTAN_FEEC_PROGRAM.md`, `docs/RGS_Q6_EXACT_LINK_VARIATION_AND_CARTAN_EQUATIONS.md`, `docs/RGS_Q6_ANALYTIC_CARTAN_VARIATION_IMPLEMENTATION.md`, `docs/RGS_Q6_LINK_EL_VS_FACE_TORSION_TYPE_AUDIT.md`, `docs/RGS_Q6_CUBICAL_WHITNEY_CARTAN_3COCHAIN.md`, `docs/RGS_Q6_CUBICAL_CARTAN_ADJOINT.md`, `docs/RGS_Q6_CUBICAL_CARTAN_4D_PAIRING.md`, `docs/RGS_Q6_CUBICAL_CARTAN_2_2_PAIRING.md` and the code itself.

## 1. The implemented chain, stage by stage

| Stage | Object | Implementation | Status |
|---|---|---|---|
| 1. Incidence | Q6 cubical complex: 64 vertices, 192 canonical edges, 240 square faces, 160 oriented 3-cells `C(6,3)·2³`, 60 4-cells | `q6_edges()`, `q6_faces()` in `audits/rgs_q6_link_cartan_feec.py`; `q6_three_cells()` in `rgs_q6_cubical_cartan_3cochain.py`; `four_cell_boundary_faces()`, `boundary_3_chain()` in `rgs_q6_cubical_cartan_4d_pairing.py`; counts certified by `rgs_ideal_q6_cubical_chain.py` | **PROVED/EXACT** finite counts; cell complex structure verified |
| 2. Discrete gradients | Cubical coboundary/incidence, Whitney edge basis, partition of unity, FEEC identities `d²=0` | `q4_*` functions in `rgs_q6_link_cartan_feec.py`; rgs-side `q6_barycentric_fem.py`, `q6_whitney_hodge.py`, `q6_geometric_hodge.py` | **PROVED formulas + NUMERICALLY VERIFIED** |
| 3. Coframe | Independent edge coframe 1-cochain `E_e∈R^{1,3}` per canonical edge, based at the target vertex; Hermitian-matrix realization `hermitian_vector`/`spin_action` | `make_edge_coframes()`, `edge_coframe()`, `EDGE_COFRAMES` in `rgs_q6_link_cartan_feec.py`; transported versions `cell_coframe_and_derivative` in `rgs_q6_cartan_analytic_variation.py` | **NUMERICALLY VERIFIED** prototype field; not derived from a metric |
| 4. Link connection | Independent `U_e∈SL(2,ℂ)` per canonical edge; convention `U_e(t)=e^{tX}U_e`, `U_e(t)⁻¹` derivative `−U_e⁻¹X` | `make_links()`, `LINKS`, `link()`, `link_and_derivative()` | **NUMERICALLY VERIFIED**; gauge law `U'_{uv}=g_u U_{uv} g_v⁻¹` tested |
| 5. Face holonomy & curvature | Ordered plaquette product `H_f`, near-identity logarithm `F_f=log H_f` via the **80-term polynomial** `sl2_log_near_identity` (terms=80) | `face_holonomy()`, `face_holonomy_and_derivative()`, `log_series_and_derivative()`, `cell_face_curvature_and_derivative()` | **NUMERICALLY VERIFIED**; **scope caveat:** derivative is exact for the truncated polynomial, not yet proved equal to `d log` of the untruncated principal logarithm |
| 6. Torsion/closure defect | Transported coframe closure defect `T_f = E_{01}+Ad_{U_{01}}E_{12}+Ad_{U_{01}U_{12}}E_{23}+Ad_{U_{01}U_{12}U_{23}}E_{30}` on each square face | `face_torsion()` | **NUMERICALLY VERIFIED** diagnostic; a **2-cochain on faces**, not an EL residual |
| 7. Cartan-side 3-object | Cubical Whitney product `(E∧_hE)^{{ab}}_f = ¼ Σ_{s,t}(A_s^a B_t^b − B_t^a A_s^b)` on 240 faces; covariant coboundary `D_A(E∧_hE)∈C³(Q6;Λ²R^{1,3})` on 160 cells with transported upper faces; weighted adjoint `D_A*:C³→C²` | `face_wedge_coframe()`, `all_face_wedge_coframes()`, `covariant_coboundary_2_to_3()`, `all_covariant_three_cell_residuals()` (`rgs_q6_cubical_cartan_3cochain.py`); `covariant_coboundary_adjoint_3_to_2()`, `adjoint_identity_residual()` (`rgs_q6_cubical_cartan_adjoint.py`) | **NUMERICALLY VERIFIED** constructions: gauge covariance of product and 3-cochain PASS; weighted adjoint pairing identity PASS; `max|D_A(E∧_hE)|=0.04658` nonzero torsion-side residual |
| 8. Palatini action | `S_h(E,U)=Σ_{60 cells}∫_C ε_{abcd} e^a∧e^b∧F^{cd}` — one-point cell contraction | `link_palatiniaction`-family functions in `rgs_q6_link_cartan_feec.py`; `action_value_on_cells()` in `rgs_q6_cartan_analytic_variation.py` | **NUMERICALLY VERIFIED** prototype: finite, gauge invariant, nonzero variation |
| 9. Independent variations | Analytic forward-mode directional derivatives through the whole chain: links+inverses → ordered holonomies → transports → transported coframes → log series → curvature → action contraction | `action_directional_derivative()`, `full_coframe_gradient()`, `full_link_gradient()`, `infinitesimal_gauge_orbit_derivative()` | **NUMERICALLY VERIFIED** on one representative 4-cell: directional derivative 0.5207, gauge-covariance residual 1.3e-15; **all-60-cell exhaustive check OPEN**; replaces finite differences |
| 10. Pairings to a link covector | Cubical 3+1 pairing `P₄(C,δA)` inducing `K_e^{pair}`; cubical 2+2 Alexander–Whitney pairing `P_{22}(B,δF)` | `pairing_3_1()`, `link_covector_from_3cochain()`, `four_cell_boundary_faces()`/`boundary_3_chain()` (`rgs_q6_cubical_cartan_4d_pairing.py`); `pairing_2_2()`, `pairing_2_2_cellwise()` (`rgs_q6_cubical_cartan_2_2_pairing.py`) | 3+1 **NUMERICALLY REFUTED as the complete Palatini transpose on the U1 representative cell** (support mismatch + nonzero Palatini derivative); 2+2 and global comparison **OPEN**; covariant-Stokes/boundary identity **not proved** |
| 11. Field equations | Link EL covector `K_e[X]=d/dt S_h|_{U_e(t)=e^{tX}U_e}` | `action_directional_derivative` per edge direction | **NUMERICALLY VERIFIED** as a covector on `𝔰𝔩(2,ℂ)` per edge; **not yet identified** with any torsion/curvature equation |

## 2. The decisive open problem: `K_e^{pair}` vs `K_e^{Palatini}`

Two candidate link covectors exist. The first local comparison has now been performed (full numerical record: `research/Q6_CARTAN_U1_LOCAL_PAIRING_COMPARISON.md`):

- `K_e^{Palatini}` — the analytic gradient of the implemented logarithmic Palatini action (stage 9), a linear functional on `X∈𝔰𝔩(2,ℂ)` attached to each of the 192 edges.
- `K_e^{pair}` — the link covector induced by pairing the Cartan 3-cochain `C=D_A(E∧_hE)` against link variations `δA` through the cubical 3+1 pairing (stage 10), or the curvature side through the 2+2 pairing.

The decisive U1 test on `free=(0,1,2,3)`, `base=0` finds `K^{pair}_{(0,1)}[X_0]=0` exactly, while the Palatini directional derivative is `0.508134719` numerically stable for `h=10^{-4}…10^{-7}`. The same support mismatch holds for all six origin links in the full 3+1 construction. Therefore the current 3+1 pairing is **not** the complete transpose of the implemented Palatini variation. This is a local counterexample for the default field and 80-term log action, not a theorem about every possible pairing.

The remaining computation is:

```
K_e^{pair}  ?=  K_e^{Palatini}      for all 192 edges, all cells,
```

Possible outcomes and their meaning:

1. The current 3+1 formula already fails locally; multiplying it by a normalization cannot repair a zero-versus-nonzero support mismatch.
2. A different pairing may still work, but it must include the missing link dependencies from the Palatini variation and be derived from the action, not fitted.
3. The 2+2 pairing and a covariant discrete Stokes/integration-by-parts identity remain untested against the full link gradient.

Additional caveats already documented in the sources:

- The 3+1 doc explicitly warns that permutation-averaging the 3-cell would cancel alternating signs and degenerate the flat-transport pairing; the implemented convention chooses each missing axis once.
- `D_A*` outputs must be projected onto antisymmetric bivectors (`antisymmetrize_bivector`); the unprojected version failed an earlier test (job 144322200663) — fixed in #693.
- Transport conventions differ between modules (forward path-transport in pairing modules vs cell-based transport in the 3-cochain module); any comparison must fix one convention and prove compatibility.

## 3. Edge covectors vs face cochains — the type distinction

`RGS_Q6_LINK_EL_VS_FACE_TORSION_TYPE_AUDIT.md` establishes, and this status confirms:

- `K_e[X]` lives on **edges** (192), valued in `𝔰𝔩(2,ℂ)` (real dim 6) — a connection covector.
- `T_f` lives on **faces** (240), valued in `R^{1,3}`-type vector data — a 2-cochain torsion defect.
- `D_A(E∧_hE)` lives on **3-cells** (160), valued in `Λ²R^{1,3}` — a bivector 3-cochain.

These are different degrees *and* different representations; **no pointwise identification is defined**. The only mathematically meaningful comparisons are through pairings that land in a common degree (the 3+1 pairing lands on 4-cells/edge covectors; the 2+2 pairing lands on face pairings), or through adjoints `D_A*:C³→C²`. This is why the `K_e^{pair}=?K_e^{Palatini}` test must be run *after* fixing pairing conventions — it cannot be read off the cochains directly.

## 4. Gauge covariance and Noether status

| Check | Scope | Result |
|---|---|---|
| Gauge covariance of `E∧_hE` product on faces | all 240 faces | PASS (test suite) |
| Gauge covariance of `D_A(E∧_hE)` 3-cochain | all 160 cells | PASS |
| Gauge covariance of weighted adjoint pairing identity | representative data | PASS |
| Gauge covariance of analytic action directional derivative | one representative 4-cell | residual 1.33e-15 — PASS |
| Vertex Noether identity (infinitesimal gauge orbit contraction, incoming+outgoing edges, `δU_{uv}=ε_uU_{uv}−U_{uv}ε_v`, `δE_{uv}=ε_uE_{uv}+E_{uv}ε_u†`) | one representative 4-cell | PASS |
| Same checks on **all 60 cells / full 192-edge gradient arrays** | — | **OPEN** |

The representative-cell evidence is strong but not exhaustive; the full-array verification is the cheapest high-value next computation.

## 5. What is proved, what is numerical, what is open

**PROVED/EXACT (finite):**
- Cell counts and complex structure; `d²=0`-type incidence identities used throughout.
- Cubical adjoint pairing identity `<D_A B, C>₃ = <B, D_A* C>₂` for the declared weighted inner products (exact up to roundoff, incl. non-uniform weights).
- Gauge-covariance identities listed above on their tested domains.

**NUMERICALLY VERIFIED (finite, not theorems):**
- All action values, directional derivatives, covectors, residuals quoted above.
- `max|D_A(E∧_hE)| = 0.04658` — nonzero torsion-side residual on the *default* fields; interpretation pending the pairing comparison.

**OPEN:**
- `K_e^{pair} =? K_e^{Palatini}` (both pairings).
- Covariant discrete Stokes identity for the chosen 3+1 pairing (boundary terms implemented, identity unproved).
- Exhaustive 60-cell gradient/gauge/Noether verification.
- Uniform equivalence of the 80-term log derivative with `d log` of the principal logarithm.
- Relation to the three other discrete-gravity prototypes (rgs metric-compatible `discrete_cartan_geometry`; rgs Euclidean `unified_discrete_action`; theorem's own action) — no proved map between any pair.
- 6D→4D cut-and-project data: unspecified on both sides.

**REFUTED/OBSTRUCTED:**
- Direct identification of link EL covector with face torsion 2-cochain — **type mismatch proved** (they are not the same object; the correct Cartan object is the 3-cochain, now built).

## 6. Continuum limit: available or conjectural?

**Conjectural.** What exists:

- Flat periodic P1 Mosco convergence in rgs (`docs/FLAT_TORUS_G6_P1_MOSCO_PROOF.md`) — scalar, flat, **proved under stated hypotheses**, for a *different* (flat-torus) discretization.
- Cubical refinement modules (rgs `src/q6_dyadic_refinement.py`, `src/rgs_q6_cubical_refinement.py`) — machinery without a spectral/Mosco theorem for the Q6 spine **with links, coframes or sheets**.
- No spinorial or Lorentzian continuum limit anywhere in either audited tree.

What is missing for any Cartan continuum claim: a refinement family of the *linked* complex, self-adjoint domain control for the connection Laplacian, resolvent/Mosco estimates, and a signature-recovery argument. None exists. Any continuum statement today is a **HYPOTHESIS**, not a result.

## 7. Minimal honest statement of the current mathematical object

> On the fixed Q6 cubical complex with independent `E_e∈R^{1,3}` and `U_e∈SL(2,ℂ)`, there is a computable chain: edge coframes and links → face holonomies `H_f`, logarithmic curvature `F_f`, face torsion defect `T_f` → cubical Whitney bivector `E∧_hE` → covariant 3-cochain `D_A(E∧_hE)` → weighted adjoint `D_A*` → two candidate link covectors (`K_e^{Palatini}` from the analytic action gradient; `K_e^{pair}` from 3+1/2+2 pairings). Gauge covariance is verified on representative cells. **No field equation has been derived**: the equality of the two link covectors — the discrete Cartan equation — is the single decisive open computation, preceded by a covariant discrete Stokes identity and exhaustive cell checks.

## 8. Recommended next computations (ordered by cost/benefit)

1. Compare `K_e^{pair}` vs `K_e^{Palatini}` on the representative 4-cell under each pairing convention — one afternoon of compute, decisive for the programme's direction.
2. Prove or refute the covariant discrete Stokes identity for the 3+1 pairing (boundary functions already implemented).
3. Run gauge covariance + Noether + gradient comparison on **all 60 cells** (vectorize the existing representative-cell code).
4. Resolve the 80-term log scope: compare `log_series_and_derivative` against a high-precision reference `logm` on random near-identity `H_f`.
5. Only then: coframe EL equation, `D_A(E∧E)` vs `ε e∧T` Cartan correspondence, and any continuum programme.


## U1 update — 3 December 2026

The representative-cell comparison is now recorded in `research/Q6_CARTAN_U1_LOCAL_PAIRING_COMPARISON.md`. The implemented 3+1 pairing omits all links leaving the origin because its complementary edge always starts at the top vertex of a 3-face. On the cell `(0,1,2,3)` at base `0`, the Palatini derivative for link `(0,1)` and the first boost generator is `0.508134719` (central-difference stable over four step sizes), whereas the 3+1 pairing covector is exactly zero. Thus U1 is **partially resolved negatively**: the present 3+1 formula is not the complete Palatini transpose. The full transpose, 2+2 comparison, covariant Stokes identity, and 60-cell verification remain open.
