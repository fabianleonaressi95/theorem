# THEOREM consolidated warning register (issue #402, item 7)

Consolidates warnings scattered across issues, theorem cards and audit
docs. Severity: **BLOCKER** (invalidates a claim), **MAJOR** (claim
needs qualification), **MINOR** (convention/metadata).

| ID | Severity | Affected claim | Source | Test status | Closure criterion |
|---|---|---|---|---|---|
| W-001 | MAJOR | `dθ^m = −½F e∧e + (∂_nA)e∧θ` baseline of issue #400 | issue #400 body | corrected in `Q6_CARTAN_T_BPERP_DERIVATION.md`; needs `δ_nA` when `∂_n e ≠ 0` | issue author accepts corrected identity |
| W-002 | MAJOR | Bianchi identities in Weitzenböck gauge | #400 derivation §3 | analytic | vacuous at ω=0; restore ω for content |
| W-003 | MAJOR | `K_e^{pair}=K_e^{Palatini}` | PRs #734/#752 follow-up | cell-level identity only | face-local cochain pairing or proof of obstruction |
| W-004 | MINOR | `verify.py` hash drift (Aquarius release 4c56f6b) | `AQUARIUS_V1_8_INDEPENDENT_AUDIT.md` | EXACT_CERTIFICATE caveat recorded | regenerate `lean_receipt.json` upstream |
| W-005 | MAJOR | bootstrap plateau CI = CI for η_∞ | `Q6_FOUR_SUITE_MATHEMATICAL_AUDIT` §II | documented limitation | redefined estimator + justification |
| W-006 | MAJOR | MON alignment checks lengths not timestamps | same, §IV.6 | documented gap | timestamp/window-id contract |
| W-007 | MINOR | `UNIFIED_THEOREM_EDGES.json` invalid since PR #579 | this audit | fixed in PR #757 | merged |
| W-008 | MAJOR | rank-34 Krylov baseline (PR #708) | PR #708 correction | PROVED rational rank 34 | — (closed by correction) |
| W-009 | MINOR | issue #400 B_⊥ is PROPOSED not derived | `Q6_CARTAN_T_BPERP_DERIVATION.md` | convention flagged | Pellis decision on reading |
| W-010 | MAJOR | T·B_⊥ alone cannot source torsion | same §7 | conditional result | add B_⊥ dynamics or quadratic term |

Open items not listed here remain in their own issue threads; this
register tracks cross-cutting warnings only.
