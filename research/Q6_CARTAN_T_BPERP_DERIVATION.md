# Cartan torsion from the full coframe and the T·B_⊥ variational term

**Issue:** fabianleonaressi95/theorem#400
**Baseline:** `main` @ `7dfc17ea` (post PR #742)
**Related:** issue #399 (Ehresmann law, merged identity), PR #638 (numerical
kernels, merged), `audits/mixed_frame_cartan.py`,
`audits/cartan_torsion_decomposition_audit.py` (new, this document),
`tests/test_cartan_torsion_decomposition_audit.py`.

**Epistemic tags used below:** DERIVED (analytic step shown),
NUMERICALLY VERIFIED (finite-difference audit, tolerances ~1e-9),
PROPOSED (convention chosen here, not forced by the geometry),
OPEN (requires external input, e.g. Pellis/#398/#401).

---

## 0. Setting and conventions

Total space `P → B` with local coordinates `X^M = (x^μ, y^m)`,
`μ = 1..nb`, `m = 1..nf`, `N = nb + nf`. Fields:

- `e^a_μ(X)` — base coframe, `a = 1..nb`, `det e ≠ 0`;
- `A_a^m(X)` — Ehresmann connection coefficients;
- `φ^i_m(X)` — internal coframe, `i,m = 1..nf`, `det φ ≠ 0`.

Coframe 1-forms on `P`:

```
E^a   = e^a_μ dx^μ
θ^m   = dy^m − A_a^m e^a          (Ehresmann horizontal form)
E^i   = φ^i_m θ^m                 (internal coframe)
```

The pair `{e^a, θ^m}` is an adapted coframe on `P`; `{e^a, E^i}` is the
full Cartan coframe. The dual frames are:

```
H_a = e_a^μ ∂_μ + A_a^n ∂_{y^n}     horizontal lift (θ^m(H_a)=0, e^b(H_a)=δ)
w_n = ∂_{y^n}                        vertical coordinate field
v_i = (φ^{-1})^m_i w_m               internal frame (E^j(v_i)=δ, e^a(v_i)=0)
```

Note `{H_a, v_i}` is the frame dual to the full coframe `{e^a, E^i}`:
`e^a(H_b)=δ`, `E^i(v_j)=δ`, mixed pairings vanish.

Useful derived objects:

```
Ā^m_λ := A_b^m e^b_λ                     (A with base index lowered)
H_a(f)  := e_a^μ ∂_μ f + A_a^n ∂_n f      (derivative along horizontal lift)
δ_n A_a^m := ∂_n A_a^m + A_b^m e_a^λ ∂_n e^b_λ
            = ∂_n A_a^m − Ā^m_λ ∂_n e_a^λ   (fibre covariant derivative)
```

`δ_n` reduces to `∂_n` whenever `∂_n e = 0`. It is *defined* here by the
commutator identity of §2 and verified numerically; it is not yet derived
from a principal-bundle principle — that is part of issue #399.

---

## 1. Exterior derivatives of the full coframe (issue item 1)

Cartan torsion: `T^A = dE^A + ω^A_B ∧ E^B`. In the Weitzenböck gauge
`ω = 0`, `T^A = dE^A`. All formulas below are for `ω = 0`; §3 discusses
what is lost by this truncation.

### 1.1 `dE^a = de^a`

`E^a = e^a_μ dx^μ` has no `dy` components, but `e` may depend on `y`.
Evaluating on the adapted frame:

```
de^a(H_b,H_c) = −e^a([H_b,H_c]) = −C^a_bc          (anholonomy)
de^a(H_b,w_n) = −e_b^μ ∂_n e^a_μ =: M^a_bn          (mixed term)
de^a(w_m,w_n) = 0
```

Hence, exactly (DERIVED; mixed term NUMERICALLY VERIFIED),

```
T^a = de^a = −½ C^a_bc e^b∧e^c + M^a_bn e^b∧θ^n ,
C^a_bc := e^a([H_b,H_c]),   M^a_bn := −e_b^μ ∂_n e^a_μ .
```

`M^a_bn = 0` iff `e` is fibre-independent. The issue's baseline implicitly
assumes the pure-anholonomy form; the `M` term is the correction when
`e = e(x,y)`.

### 1.2 `dθ^m`

`dθ^m = −d(A_a^m e^a) = −dA_a^m ∧ e^a − A_a^m de^a`. Splitting `dy^n`
into `θ^n + A_b^n e^b` and using §1.1:

```
dθ^m = −½ F^m_ab e^a∧e^b + (δ_n A_a^m) e^a∧θ^n          (∗)
```

with the Ehresmann curvature of issue #399,

```
F^m_ab = e_a(A_b^m) − e_b(A_a^m)
       + A_a^n ∂_n A_b^m − A_b^n ∂_n A_a^m
       − C^c_ab A_c^m ,
```

and `δ_n A_a^m` the fibre covariant derivative defined in §0. The mixed
coefficient `δ_nA_a^m = ∂_nA_a^m + G^m_{an}` contains the correction
`G^m_{an} = Σ_c A_c^m e_a^μ ∂_n e^c_μ`, which vanishes iff `∂_n e = 0`.

**Finding (documented discrepancy, not an error):** the baseline identity
in issue #400,
`dθ^m = −½F_ab^m e^a∧e^b + (∂_nA_a^m)e^a∧θ^n`, is exact only under the
hypothesis `∂_n e = 0` (or `A ⊥ ∂_n e`). For general `e(x,y)` the
`δ_nA` correction is required. Both forms were checked numerically
(§6).

### 1.3 `dE^i = d(φ^i_m θ^m)`

`dφ^i_m = H_a(φ^i_m) e^a + (∂_nφ^i_m) θ^n` (the `θ^n` component arises
because `dy^n = θ^n + A_b^n e^b`). Combining with (∗):

```
dE^i = H_a(φ^i_m) e^a∧θ^m
     + (∂_n φ^i_m) θ^n∧θ^m
     − ½ φ^i_m F^m_ab e^a∧e^b
     + φ^i_m (δ_n A_a^m) e^a∧θ^n .                    (∗∗)
```

For `∂_n e = 0` this is exactly the four-term identity stated in the
issue body. For general `e` the last term carries `δ_n` instead of
`∂_n`. NUMERICALLY VERIFIED for `nb ∈ {2,3,4}`, `nf = 2`, with and
without fibre dependence of `e`.

---

## 2. Adapted frame, structure functions, torsion components (item 2)

All commutators below were computed numerically from the frame fields and
decomposed in `{H_c, w_m}` / `{v_j}`; residuals ≤ ~1e-9.

```
[H_a, H_b] = C^c_ab H_c + F^m_ab w_m                    (verified)
[H_a, w_n] = (e_a^λ ∂_n e^c_λ) H_c − (δ_n A_a^m) w_m    (verified)
[w_m, w_n] = 0
[v_j, v_k] = internal anholonomy of φ (fibre only)
```

The first line is precisely the identity quoted in issue #399 — the
vertical part of `[H_a,H_b]` *is* `F_ab^m`, confirming that Ehresmann
curvature is the vertical structure function, not Cartan torsion.

Torsion components `T^A_{BC} = dE^A(B,C) = −E^A([B,C])` in the dual
frame `{H_a, v_i}` (Weitzenböck):

| component | value | geometric content |
|---|---|---|
| `T^a_bc` | `−C^a_bc` | base anholonomy of `e` |
| `T^a_bn` | `M^a_bn` | `e`-fibre coupling (vanishes if `∂_n e=0`) |
| `T^a_mn` | `0` | — |
| `T^i_ab` | `−φ^i_m F^m_ab` | **Ehresmann curvature = internal torsion on horizontal pairs** |
| `T^i_an` | `H_a(φ^i_n) + φ^i_m δ_nA_a^m` | mixed transport/derivative term |
| `T^i_jk` | `−φ^i_m [v_j,v_k]^{y^m}` | **pure internal (fibre) torsion** |

The last row is the key structural fact, verified independently
(`internal_torsion_eA_independence = 0.0` exactly): **`T^i_{jk}` depends
only on `φ`**, not on `e` or `A`. Internal torsion is the anholonomy of
the internal frame `v_j = (φ^{-1})^n_j w_n`.

Separation requested by item 2: anholonomy (`C`, `M`), Ehresmann
curvature (`F` entering `T^i_ab`), spin-connection terms (absent at
`ω=0`), and genuine torsion (`T^i_jk`, plus the mixed `T^i_an`).

---

## 3. Covariance and Bianchi identities (item 3)

- **Internal `GL(nf)` / frame covariance.** Under `E^i → Λ^i_j E^j`,
  `dE^i → Λ^i_j dE^j + dΛ^i_j ∧ E^j`: `T^i = dE^i` is *not* covariant by
  itself. Covariance requires the internal spin connection,
  `T^i = dE^i + ω^i_j ∧ E^j` (+ `ω^i_a ∧ e^a` terms). The Weitzenböck
  gauge `ω=0` is therefore a *truncation*, not a covariant sector; any
  `T·B_⊥` action built at `ω=0` must state this.
- **Base diffeomorphisms / local Lorentz.** `e`, `A`, `φ` transform as
  coframe / Ehresmann connection / internal coframe; `F^m_ab` and
  `δ_nA_a^m` inherit the connection transformation law of issue #399.
  NUMERICALLY VERIFIED at the kernel level by `mixed_frame_cartan`
  (PR #638 fixtures).
- **First Bianchi identity.** `D_A T^A = R^A_B ∧ E^B`, i.e.
  `dT^A + ω^A_B ∧ T^B = R^A_B ∧ E^B`. At `ω=0`: `T=dE ⇒ dT=d²E=0` and
  `R=0`, so both sides vanish identically — **the Bianchi identities are
  vacuous in the Weitzenböck truncation**. They become the first Cartan
  structure equation only when `ω` is an independent field.
- **Second Bianchi** `dR + ω∧R − R∧ω = 0`: trivially `0=0` at `ω=0`.

---

## 4. Definition of `B_⊥` (item 4) — PROPOSED

The issue requires "a specific internal bivector/tensor field:
representation, index type, transformation law, normalization and
orthogonality projector". The following is the minimal consistent choice;
alternatives are flagged as conventions, not derivations.

**Primary proposal (nf = 2).** Let `⋆` be the Hodge dual on `(P,g)` with
`g = η_AB E^A ⊗ E^B` (any constant internal metric `η_AB`; the result is
insensitive to the choice at the level of index structure). Define

```
B_{⊥i} := u_i · ⋆(E^1 ∧ E^2)
```

- `u_i` — an internal covector field (the "polarization"; may be taken
  constant in the internal frame, `u_i = δ_i^1`, or promoted to a
  dynamical field — convention, OPEN).
- `E^1 ∧ E^2` — the internal area 2-form; `⋆(E^1∧E^2)` is an `(N−2)`-form
  supported on the orthogonal complement of the internal plane — this is
  the "perpendicular" content: `B_⊥` has *no* leg along the internal
  directions it measures.
- Index type: `(N−2)`-form valued in the internal coframe index `i`
  (equivalently, via `⋆`, an internal bivector `B_⊥^{ij}` Hodge-dualized
  on `P`).
- Transformation: internal `i` as covector; `(N−2)`-form part as a form;
  the internal 2-plane choice breaks `GL(nf)` to `GL(2)×GL(nf−2)` — for
  `nf=2` no residual ambiguity.
- Normalization: fixed by `⋆` and `vol_P = E^1∧…∧E^N`; `vol_P =
  det(e) det(φ) dx^1∧…∧dx^{nb}∧dy^1∧…∧dy^{nf}` — **`A` drops out of
  the volume**, though it enters `⋆` through `E^i`'s `x`-components.

For `nf > 2` the construction requires a choice of internal 2-plane
(e.g. an almost complex structure on the fibre) — OPEN, tied to the
quaternionic structure of the programme.

---

## 5. The candidate density `T·B_⊥` (item 5)

```
S_TB = κ ∫_P T^i ∧ B_{⊥i}
     = κ ∫_P u_i · T^i ∧ ⋆(E^1 ∧ E^2)
     = κ ∫_P u_i ⟨T^i, E^1∧E^2⟩_g · vol_P .
```

`κ` is a coupling constant. In frame components this is

```
𝓛 = κ · u_i T^i_{jk} B^{jk} ,   B^{jk} = ε^{jk} (nf = 2),
```

i.e. the contraction of the **internal torsion** `T^i_{jk}` (the only
part of `T` supported on the internal plane, by §2) with the internal
bivector. Dimensions: `[κ] = [T]^{-1}[L]^{-(N-2)}` in units where the
coframe is dimensionless — to be fixed when `e,φ` carry dimensions.

Equivalent component form avoiding `⋆`:
`𝓛 = κ u_i T^i_{MN} B_⊥^{i MN} vol_P` with `B_⊥^{i MN}` the coordinate
bivector of §4.

**Alternative candidate (flagged, not pursued here):** a base-space
density `S_B = ∫_B T^i_{ab} B_{⊥i}^{ab} vol_b` on a 4-dimensional base,
where `T^i_{ab} = −φ^i_m F^m_ab` is internal-vector-valued and
`B_{⊥i}^{ab}` an internal-covector-valued base bivector — a
BF/Palatini-type coupling of Ehresmann curvature to `B_⊥`. This couples
sectors that the internal choice does not; whether it is the intended
"`T B_perp`" is a CONVENTION question for Pellis (see §8).

---

## 6. Numerical verification

`audits/cartan_torsion_decomposition_audit.py` evaluates all identities
on random smooth fields (`nb ∈ {2,3,4}`, `nf = 2`, `e` with and without
fibre dependence), central differences `h = 1e-6`:

| check | result |
|---|---|
| `F` closed formula vs `−dθ^m(H_a,H_b)` | ≤ 5e-10 |
| `[H_a,H_b] = C^cH_c + F^m w_m` | ≤ 5e-10 |
| `[H_a,w_n]` decomposition and `Q = −δ_nA` | ≤ 6e-9 / ≤ 3e-11 |
| `dθ^m` full reconstruction (∗) | ≤ 3e-16 |
| `dE^i` full reconstruction (∗∗) | ≤ 2e-11 |
| mixed anholonomy `G` vs predicted | ≤ 9e-11 (norm up to 0.23) |
| `T^i_{jk}` independence of `e,A` | **exactly 0.0** |

Command: `python3 audits/cartan_torsion_decomposition_audit.py`;
pytest: `tests/test_cartan_torsion_decomposition_audit.py`.

---

## 7. Independent variations, EL equations, classification (items 6–7)

For the §5 candidate `S_TB = κ∫ u_i T^i ∧ ⋆(E^1∧E^2)`:

- **Vary `B_⊥` (`u_i`, or the 2-plane):** `δS/δu_i = κ T^i ∧ ⋆(E^1∧E^2)`
  ⇒ algebraic EL: `T^i_{12} = 0` (internal torsion must vanish on shell).
- **Vary `φ`:** `T^i_{jk}` contains only *first* `y`-derivatives of `φ`
  ⇒ the Lagrangian is linear in derivatives ⇒ EL is a **first-order**
  system in `φ` (Chern–Simons/Poisson-sigma type), not a wave operator.
- **Vary `e`:** `T^i_{jk}` is `e`-independent (§2) and `⋆,vol` depend on
  `e` only algebraically ⇒ `e`-EL is algebraic, `∝ 𝓛 · δvol/δe`; `e` is
  non-dynamical in this truncation.
- **Vary `A`:** `T^i_{jk}` is `A`-independent; `A` enters only through
  `⋆(E^1∧E^2)` algebraically ⇒ `A`-EL is algebraic (a constraint, no
  `A`-derivatives appear).
- **Vary `ω` before gauge fixing:** because `T^i=dE^i+ω^i{}_A∧E^A`, the action does contain the spin connection. Its exact first variation is derived in §11 below. The earlier statement that the `ω` variation is undefined was incorrect and is superseded.
- **Boundary terms:** since `L` is first-order in `φ`,
  `δS|_∂ = κ∫_{∂P} u_i (∂𝓛/∂(∂_nφ^i_m)) δφ^i_m vol_{∂}` — a standard
  Gibbons–Hawking-type boundary term exists and is computable once `u_i`
  is fixed.

**Classification.** `S_TB` is *linear in torsion contracted with an
independent bivector* — structurally a BF/Palatini-type term, not the
teleparallel torsion scalar (which is quadratic,
`T^ρ_{μν}T_ρ^{μν} − 2T^ρ_{μν}T^{νμ}_ρ + …`, cf. Krššák et al. 2019).
It is **not** a total derivative (`T^i_{jk}` is anholonomy, not exact),
**not** topological in the Chern–Simons sense (depends on `φ`
pointwise), and **dynamical only in `φ`** at first order.

**Vanishing statement (conditional result).** With `B_⊥` an independent
field and no other terms, the `B_⊥`-EL forces `T^i_{12} = 0`: the
`T·B_⊥` term *alone cannot source nonzero internal torsion* — it either
vanishes (when `φ` is integrable) or constrains `T` to zero on shell.
Nonzero torsion requires either a `B_⊥` potential/kinetic term, a
quadratic torsion term, or matter coupling — none of which is derived
yet. This is a proof-of-vanishing *within the stated truncation*, not a
statement about the full theory.

---

## 8. Reduction and the Jitterbug/64-TG link (item 8)

- `φ = I`, `e = dx`, `A = const` or exact `A = df`: then `θ^m = dy^m`,
  `E^i = dy^i`, all structure functions vanish ⇒ `T = 0` ⇒ `S_TB = 0`.
  Consistent with the issue warning; the term is *not* automatically
  nonzero.
- Nonzero `T^i_{jk}` requires `φ` to be a **non-integrable internal
  coframe in the fibre directions** — i.e. `φ(y)` with fibre
  anholonomy. Whether the Jitterbug panel frames / Vesica phases supply
  such a `φ` is exactly the content of issues #398 → #399 → #401 and
  remains OPEN.
- The mixed torsion `T^i_an` and the `M^a_bn` term are the channels
  through which base/fibre coupling could enter; they vanish in the
  product/`∂_n e = 0` reduction.

---

## 9. Status register

| statement | status |
|---|---|
| `dθ^m`, `dE^i` decomposition incl. `δ_nA` correction | DERIVED + NUMERICALLY VERIFIED |
| baseline `∂_nA` form of issue #400 | exact only if `∂_n e = 0` — documented |
| `[H_a,H_b] = C H + F w`, `F` formula | DERIVED + NUMERICALLY VERIFIED (matches #399) |
| `[H_a,w_n]` decomposition, `δ_nA` | DERIVED + NUMERICALLY VERIFIED |
| `T^i_{jk}` depends only on `φ` | NUMERICALLY VERIFIED (exact) |
| `B_⊥ = u_i ⋆(E^1∧E^2)` | PROPOSED (convention; nf=2) |
| `S_TB` density, index structure, dimensions | PROPOSED — κ and `u_i` unfixed |
| EL equations / boundary terms | structure derived; `u_i`-dependent pieces OPEN |
| classification (BF-type, first-order, φ-dynamical) | DERIVED within truncation |
| vanishing of `T·B_⊥`-only torsion sourcing | CONDITIONAL result (§7) |
| `ω`-sector, `nf>2` B_⊥, Jitterbug `φ` | OPEN |

## 10. What would close the issue

1. Fix `u_i` (or promote `B_⊥` to a dynamical field) and `κ`;
   recompute EL + boundary terms explicitly.
2. Decide between the internal (`⋆(E^1∧E^2)`) and base-space
   (`T^i_{ab}B_i^{ab}`) readings of "`T B_perp`" — needs Pellis input.
3. Restore `ω` as independent field and redo variations (items 3, 6).
4. Connect `φ` to the #398 Vesica→panel map; test whether Jitterbug
   kinematics gives `∂_nφ`-anholonomy (item 8).
5. Compare on-shell with teleparallel torsion-scalar actions once a
   quadratic term is added.


---

## 11. Correction: independent spin-connection variation (2026-12-03)

This section supersedes the last bullet of §7. The action must be varied **before** imposing the Weitzenböck gauge. Setting \(\omega=0\) in the Lagrangian and then varying it would discard the connection equation.

Write
\[
Q:=E^1\wedge E^2,\qquad
S_{TB}=\kappa\int_P u_i T^i\wedge\star Q,
\qquad
T^i=dE^i+\omega^i{}_A\wedge E^A.
\]
Here \(\star\) is the Hodge operator of the metric defined by the full coframe. Hold the coframe, \(u_i\), and metric fixed when taking the partial variation with respect to the connection. Then
\[
\delta_\omega T^i=\delta\omega^i{}_A\wedge E^A,
\qquad
\boxed{\delta_\omega S_{TB}
=\kappa\int_P u_i\,\delta\omega^i{}_A\wedge E^A\wedge\star Q.}
\]
There is no integration-by-parts boundary term in this partial variation: the connection enters algebraically, not through its exterior derivative.

### 11.1 Unconstrained linear connection

If every component \(\omega^i{}_A\) is independently varied as an arbitrary 1-form, the connection Euler–Lagrange equation is
\[
\boxed{u_i E^A\wedge\star Q=0
\quad\text{for every varied pair }(i,A).}
\]
For a nonzero fixed \(u_i\), this is generically an overconstraining condition, not a propagating equation for \(\omega\). In an orthonormal coframe with \(Q=E^1\wedge E^2\), the forms \(E^1\wedge\star Q\) and \(E^2\wedge\star Q\) are nonzero; for frame directions outside the selected 1–2 plane, the wedge vanishes because of a repeated basis form. Thus the unrestricted connection equation is not identically satisfied. The proposed action alone does not furnish a generic unconstrained-connection solution for nonzero \(u\) and \(\kappa\).

### 11.2 Metric-compatible connection

If the connection is metric-compatible, the allowed variations obey
\[
\delta\omega_{AB}=-\delta\omega_{BA}.
\]
The equation is then the antisymmetric projection of the connection source, not the unrestricted equation in §11.1. Its explicit components depend on (i) the internal/base block structure of \(\omega^A{}_B\), (ii) the signature and metric used to raise/lower frame indices, and (iii) whether mixed blocks \(\omega^i{}_a\) are allowed. Those data were not fixed in the proposal, so a unique reduced equation cannot be asserted yet. They must be fixed before claiming a locally Lorentz-covariant variational theory.

### 11.3 Coframe and polarization variations

For completeness, before integrating by parts the full first variation contains
\[
\begin{aligned}
\delta S_{TB}=\kappa\int_P&
\delta u_i\,T^i\wedge\star Q
+u_i\bigl(d\delta E^i+\omega^i{}_A\wedge\delta E^A
+\delta\omega^i{}_A\wedge E^A\bigr)\wedge\star Q\\
&+u_iT^i\wedge\delta(\star Q).
\end{aligned}
\]
The last term includes both the variation of \(Q=E^1\wedge E^2\) and the metric dependence of the Hodge star. The polarization equation for unconstrained \(u_i\) remains
\[
T^i\wedge\star Q=0,
\]
which is the projection of torsion onto the selected internal 2-plane; it does **not** imply that every component of torsion vanishes. The coframe equation requires a declared metric signature, dimension, index-block convention, and whether \(u_i\) is fixed, constrained, or dynamical. No fully expanded coframe Euler–Lagrange equation is claimed before those choices are fixed.

### 11.4 Corrected status and consequence

| Claim | Correct status |
|---|---|
| The displayed \(T\cdot B_\perp\) action contains no spin connection | **FALSE** for the issue's fixed definition of Cartan torsion |
| Independent unrestricted \(\omega\) variation | **DERIVED**; gives the algebraic constraint in §11.1 |
| Metric-compatible \(\omega\) variation | **PARTIAL**; requires the precise allowed connection blocks and metric |
| Weitzenböck-gauge action varied after setting \(\omega=0\) | Not an admissible substitute for the independent-connection variation |
| Full local-frame covariance | Requires transforming \(\omega\), \(u\), and the selected 2-plane together |
| Existence of a nontrivial stationary solution | **OPEN** until the connection class and coframe/polarization constraints are fixed |

**Practical conclusion.** The current \(S_{TB}\) proposal is not yet a completed Cartan/Palatini model. The unrestricted connection equation can obstruct nonzero \(u\), while a metric-compatible or block-restricted connection changes the equation. This is a genuine model-selection decision, not a free coefficient to be fitted. The former §7 statement that the spin-connection variation was undefined is withdrawn.


### 11.2.1 Explicit two-dimensional internal metric-compatible block

For the proposed case \(n_f=2\), choose an orthonormal coframe with
\(Q=E^1\wedge E^2\), and allow the internal metric-compatible
connection \(\omega_{ij}=-\omega_{ji}\). There is one independent
internal component, \(\delta\omega_{12}=-\delta\omega_{21}\).
Its coefficient in the first variation is, up to the overall sign
convention for lowering the second index,
\[
\kappa\,(u_1E^2-u_2E^1)\wedge\star(E^1\wedge E^2).
\]
The two \((N-1)\)-forms \(E^1\wedge\star Q\) and
\(E^2\wedge\star Q\) are linearly independent. Therefore the
internal connection equation forces
\[
u_1=u_2=0
\]
for a freely varied internal \(SO(2)\) connection. If mixed
internal/base connection components are also varied, their direct
coefficients vanish in this orthonormal adapted frame because
\(E^a\wedge\star Q=0\) for base directions \(a\) orthogonal to the
selected internal 2-plane. This does not rescue a nonzero internal
polarization.

Thus, for the literal \(n_f=2\) proposal with an independent
metric-compatible internal spin connection, the action has no
nonzero fixed-polarization stationary point: its connection equation
sets the proposed polarization to zero. A nontrivial model would need
to change the field content (for example, a different representation
for \(B_\perp\), a constrained connection, or additional terms whose
connection variation balances this source). Such additions are new
model assumptions and are not inferred by this calculation.
