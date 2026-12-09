# T191 — Defect identities on Q6: cap holonomy = cube 3-fold symmetry; Burgers status qualified; exact polar duality

**Status:** NUMERICALLY VERIFIED with one qualified negative. The polar-cap holonomy is **exactly** the cube's own 2π/3 threefold rotation about body-diagonal axes — a property of the seed radial directions alone (coframe-independent to machine precision). The face torsion is gauge-covariant but **not** a strict base-point-independent Burgers vector. The local PSU↔Anti-Twin cap duality is **exact** on curvature (6/6 pairs, identical axis and angle) and uniformly broken on torsion.

Script `scripts/audit_q6_cartan_identities.py`; data `audits/Q6_CARTAN_IDENTITIES.json`.

## A. Cap quantization — origin identified

For each of the 12 polar ss-faces (shells 0 and 7):

- **Angle**: exactly `2π/3` on all 12 (already T190).
- **Axis**: the six distinct axes are the **body diagonals** `(±1,±1,±1)/√3` — the directions of the cap cube's own vertices. The holonomy around each face is a rotation by 120° about a 3-fold axis of the cube: it is literally an element of the cubic rotation group, the symmetry of the 8-vertex cap configuration. The composed `minimal_rotation` links between radial directions of cube-vertex sites reproduce the cube's rotational symmetry — the quantization is geometric, not numerical accident.
- **Coframe independence**: perturbing `E` by 5% noise changes `H` by **exactly 0.0** (links depend only on `X` radial directions) while `T` moves by ~0.96. Curvature is a pure function of the seed embedding; torsion is the coframe-dependent part — the (R,T) split is structurally clean.
- **SU(2) lift**: `Tr(SU(2))/2 = 0.5` exactly → SU(2) rotation angle `π/3 = θ/2`, the standard double-cover relation. Both lifts `±` are consistent; no additional sign ambiguity detected.

## B. Burgers circuits — qualified result

The face torsion `T_f` (developed boundary closure defect) was tested as a candidate discrete Burgers vector:

- **Gauge covariance**: inherited from `audit_q6_discrete_cartan` (SO(3) covariance audited, residuals < 1e-10).
- **Base-point dependence**: traversing the same face from its 4 vertices gives **equal norms on most faces** but a structured two-value split on 8 faces (norms {1.59, 1.59, 1.15, 1.15}) — the defect is path/development-dependent at O(curvature), as expected for a loop-based observable on a curved connection. It is *not* a strict base-point scalar.
- **Orientation reversal**: does **not** yield `T → −T` (residual ~9 vs |T|~2–4). The developed defect is not an oriented-loop integral in the naive sense.
- **Verdict**: `T_f` is a well-defined gauge-covariant *development-dependent* defect density. The 8 T-only faces (all `sr`, rep pairs `{0,4}`/`{5,7}`) carry `|T| ≈ 3.8–4.5` — genuine nonzero translational defects — but strict Burgers-vector status (base independence, orientation oddness, Bianchi compatibility) is **OPEN**, not established.

## C. Polar duality — exact on curvature

Local map ψ: shell-0 vertex `s` ↔ shell-7 vertex `s` (same sign index, caps share the rep sign structure). All 6 intra-shell face pairs:

- holonomy **angle**: identical to machine precision (diff = 0.0);
- holonomy **axis**: identical (max diff = 0.0);
- torsion norm: uniformly `1.308` (PSU) vs `2.326` (Anti-Twin) — ratio ≈ 1.78 constant across all 6 pairs.

So the two caps carry **exactly the same rotational holonomy** — same axis, same angle — while their translational content differs by a uniform factor. This is the cleanest form of the T190 observation: `R_PSU = R_AT` exactly, `T_PSU ≠ T_AT` uniformly. Unlike the global complement map (T190: not a symmetry), this local same-sign duality IS an exact curvature isometry of the carrier.

## 4. Interpretation

- The cap holonomy being the cube's own 3-fold symmetry suggests the caps behave as **defect cores with quantized rotational charge** — the discrete analog of a disclination with Frank angle 2π/3 (or its supplement, depending on convention).
- The uniform torsion ratio (~1.78) between caps is a candidate order parameter distinguishing the two sectors: same curvature charge, different Burgers content.
- Vesica connection (user's remark): 2π/3 = 120° is the vesica's characteristic angle; the trifase reading {0, 2π/3, 4π/3} would require the three ss planes to carry phases differing by 2π/3 — **not yet tested** (the three planes' holonomies are currently all equal 2π/3, not phase-shifted). Marked OPEN.

## 5. Caveats

- Burgers-vector strictness unresolved (B above).
- The 49-sector correspondence (faces ↔ 1+7+7+49 vertex sectors) not constructed — OPEN.
- Chiral right/left decomposition deferred to T192 per plan.
- The exact 2π/3 could still be an artifact of the cubic rep symmetry of the caps specifically; whether OTHER shells' holonomies have similar group-theoretic meaning is unexplored (shells 1–3 show 0.87–1.73, shells 4–6 show 0.24–3.02 — no quantization there).

## References

- `scripts/audit_q6_cartan_identities.py`, `audits/Q6_CARTAN_IDENTITIES.json`
- T190 (sector (R,T)), T188 (sectors), `audit_q6_discrete_cartan.py` (canonical construction)
