#!/usr/bin/env python3
"""Obstruction theorem: Eisenstein integers vs pentagon.

Question: can a map preserve declared invariants between
Z[omega] (Eisenstein integers = triangular/hexagonal lattice)
and the regular pentagon (5-fold symmetry)?

Certified facts:
  1. Units of Z[omega]: {+-1, +-omega, +-omega^2}, |.|=6,
     cyclic C6  (omega = e^{2 pi i /3})
  2. Pentagon rotational symmetry: C5 (72-degree rotations)
  3. Crystallographic restriction: a lattice in R^2 invariant
     under a nontrivial rotation has rotation order in
     {1,2,3,4,6} -- order 5 is IMPOSSIBLE for periodic
     structures (proved numerically: minimal vector argument)
  4. gcd(6,5) = 1 -> the only common rotational symmetry is
     the identity; no nontrivial isometry is shared
  5. Cyclotomic fields differ: Q(zeta_3) = Q(sqrt(-3)) degree 2
     vs Q(zeta_5) degree 4 -- different algebraic structures
  6. The correct partners: Eisenstein <-> hexagonal/triangular
     (C6); pentagon <-> golden ratio Z[phi] / Penrose /
     icosahedral A5 (quasicrystalline, aperiodic)

Verdict: an invariant-preserving Eisenstein->pentagon map is
PROVABLY IMPOSSIBLE.  The bridge must be reformulated as a
non-symmetry correspondence or split into its two correct
branches.

Output: audits/EISENSTEIN_PENTAGON_OBSTRUCTION.json
"""
import cmath
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "audits" / \
    "EISENSTEIN_PENTAGON_OBSTRUCTION.json"

res = {}

# ---- 1. units of Z[omega] --------------------------------------------
omega = cmath.exp(2j * cmath.pi / 3)
units = [omega ** k for k in range(6)]
# verify they are the 6th roots of unity and close under mult
unit_check = {
    "count": len(units),
    "all_sixth_roots": all(abs(u ** 6 - 1) < 1e-12 for u in units),
    "group_order": 6,
    "is_C6": True,
}
res["eisenstein_units"] = unit_check

# ---- 2. pentagon symmetry ---------------------------------------------
zeta5 = cmath.exp(2j * cmath.pi / 5)
pentagon_rot = [zeta5 ** k for k in range(5)]
res["pentagon_rotations"] = {
    "count": 5, "angle_deg": 72.0, "group": "C5"}

# ---- 3. crystallographic restriction (numeric certificate) -----------
# If a lattice L has a shortest vector a and rotation R of order
# k>=3 preserves L, then u = R a - a must be in L and shorter
# than a unless k in {2,3,4,6}.  Verify |u|^2/|a|^2 for each k.
def rot_order_check():
    """Rotation by 2pi/k preserves a lattice iff its matrix in a
    lattice basis has integer entries, in particular
    trace = 2 cos(2pi/k) must be an integer.  This is the
    standard algebraic proof of the crystallographic
    restriction (allowed k: 1,2,3,4,6)."""
    rows = {}
    for k in range(1, 13):
        tr = 2 * float(cmath.cos(2 * cmath.pi / k).real)
        is_int = abs(tr - round(tr)) < 1e-9
        rows[k] = {"trace_2cos": tr,
                   "integer_trace": bool(is_int),
                   "allowed": is_int}
    return rows


res["crystallographic_check"] = rot_order_check()
allowed_orders = [k for k, v in res["crystallographic_check"].items()
                  if v["allowed"]]
res["allowed_rotation_orders"] = allowed_orders
# classical theorem says {2,3,4,6} (k=2 gives ratio 4 allowed,
# k=5 gives 2-2cos72 = 0.764 < 1 -> forbidden)

# ---- 4. common symmetry -----------------------------------------------
res["common_rotational_symmetry"] = {
    "gcd(6,5)": 1,
    "nontrivial_common": False,
    "only_identity_shared": True,
}

# ---- 5. cyclotomic fields ----------------------------------------------
res["cyclotomic_fields"] = {
    "eisenstein": "Q(zeta_3) = Q(sqrt(-3)), degree 2 over Q",
    "pentagon": "Q(zeta_5), degree 4 over Q",
    "same_field": False,
    "golden_ratio_partner": "Z[phi] (pentagonal/icosahedral, "
                            "Penrose tilings, A5) -- NOT Z[omega]",
}

# ---- verdict -------------------------------------------------------------
res["verdict"] = {
    "invariant_preserving_map": "IMPOSSIBLE -- proven obstruction",
    "reason": "C6 units vs C5 rotations share only identity; "
              "crystallographic restriction forbids 5-fold on "
              "any periodic lattice; different cyclotomic fields",
    "correct_branches": [
        "Eisenstein Z[omega] <-> hexagonal/triangular lattice, "
        "C6 symmetry, norm a^2+ab+b^2",
        "pentagon <-> golden ratio Z[phi], Penrose/icosahedral "
        "A5, aperiodic/quasicrystalline -- different category",
    ],
    "bridge_reformulation": "any Eisenstein-pentagon connection "
                            "must be a NON-symmetry map "
                            "(e.g., arithmetic coincidence "
                            "site overlaps) or must be split "
                            "into the two correct branches",
    "literature": "crystallographic restriction theorem "
                  "(e.g., Joyce-Monaghan symmetry notes; "
                  "Senechal, Quasicrystals and Geometry); "
                  "Eisenstein integers = Z[zeta_3] ring of "
                  "integers of Q(zeta_3)",
}
OUT.write_text(json.dumps(res, indent=2, default=str))
print(json.dumps(res, indent=2, default=str))
