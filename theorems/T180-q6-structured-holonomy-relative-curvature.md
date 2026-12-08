# T180 — Structured SU(2)/U(1) holonomy and relative curvature on Q6

**Status:** NUMERICALLY VERIFIED (exact phase arithmetic; residuals below 1e-15). This audits the *structured* connection of the PSU/Anti-Twin two-sheet model (PR #1114), not the Haar-random benchmark of T179.

**Scope:** The 64-vertex, 192-edge, 240-face cubical two-skeleton of Q6 at refinement n=1, equipped with the link-phase connection

    phases[a,v] = 0.13 * sin((a+1)*(v+2))   for bit_a(v) = 0
    U_link(v -> v^2^a) = exp(i * phases[a,v])        (U(1) phase)

PSU sheet uses +phases; Anti-Twin uses -phases (conjugate links). The vertex spinor maps S_i in the relative link W_ij = U+_ij S_j (U-_ij)† S_i† are NOT fixed in the repository, so all relative quantities below are computed with S_i = I — flagged OPEN, not assumed.

## 1. What is certified

`scripts/audit_q6_structured_holonomy.py`; data `audits/Q6_STRUCTURED_HOLONOMY.json`.

- **Sheet conjugation is exact:** the Anti-Twin plaquette phase equals minus the PSU phase on every face (max error 0.0). The two sheets carry complex-conjugate connections, as designed in PR #1114.
- **U(1) gauge covariance is exact:** adding a vertex potential chi (phases -> phases + chi[w]-chi[v]) leaves all 240 plaquette phases invariant to ~9e-16 — discrete Stokes theorem holds for this connection.
- All 192 edges carry a stored phase; orientation conventions match the GAP pi_1 presentation (PR #1123).

## 2. Curvature of the structured connection

Plaquette angle Phi_f = oriented sum of the four link phases, wrapped to [-pi, pi]:

| Sheet | Flat plaquettes | Angle min | Angle max | Angle mean | Wilson-like sum |
|---|---|---|---|---|---|
| PSU (+phases) | 0 / 240 | 0.0015 | 0.461 | 0.156 | 4.497 |
| Anti-Twin (-phases) | 0 / 240 | identical | identical | identical | identical |
| Relative W_f = exp(2i Phi_f) | 0 / 240 | 0.0030 | 0.922 | 0.312 | 17.556 |

Comparison with the T179 Haar SU(2) benchmark (mean plaquette angle ~1.5 rad, Wilson action ~227-246): the structured connection is curved on **every** plaquette but roughly **ten times weaker** and highly non-generic — angles cluster in [0, 0.46] rad with a smooth sinusoidal law, versus Haar angles spread over [0, pi].

## 3. Interpretation boundary

- The connection is genuinely curved (no flat plaquette) yet admits exact U(1) gauge covariance — consistent with T174.
- PSU and Anti-Twin curvatures are exact conjugates; the *relative* curvature W_f has doubled angle and ~4x the Wilson-like action — the two-sheet mismatch is a real, computable geometric quantity.
- Because pi_1(Q6^(2)) = 1 (T179 certificate), these plaquette phases do not assemble into a holonomy representation of a fundamental group; they are curvature data of a specified connection on a contractible cellulation.
- Whether S_i != I (spinor identification at vertices) modifies W_f is OPEN — with general S_i the relative link is no longer a pure phase and Tr/spectrum analysis is required.

## 4. Open items

- Fix the vertex spinor maps S_i from the PSU program and recompute W_f = W_12 W_23 W_34 W_41 in SU(2), reporting Tr, spec, theta_f per face.
- Cycle holonomies of the structured connection (129 fundamental cycles) — expected to be exact phases; the pi_1-triviality means they carry no group representation, but their distribution may still characterize the connection.
- Whether the relative curvature W_f correlates with the polar-cap kernel W* or the E7 obstruction sector — cross-audit pending.

## References

- `scripts/audit_q6_structured_holonomy.py`, `audits/Q6_STRUCTURED_HOLONOMY.json`
- `scripts/audit_psu_q6_two_sheet_throat.py` (PR #1114, link-phase law)
- `scripts/audit_q6_clifford_graph_dirac.py` (gauged_graph_dirac conventions)
- T179 (pi_1 certificate + Haar benchmark), T174 (gauge covariance)
