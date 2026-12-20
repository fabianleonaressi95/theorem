# T249 research note — S6 symmetry and the T248 curvature defect

T249 asks whether the T248 curvature representative can retain the full coordinate-permutation symmetry of the Boolean order complex.

The answer for the **fixed** 24-triangle filling is an exact no-go. Each of its 24 flags has rank pattern (1,2,3). All flags of that rank pattern form one S6 orbit. An S6-invariant 2-cochain is constant on this orbit, so its evaluation on C24 is 24 times one bit, hence zero mod 2. This contradicts the required odd Stokes pairing.

Exact enumeration of all 720 coordinate permutations yields stabilizer orders:
- boundary cycle Z12: 12 (dihedral order 12);
- chosen filling C24: 2;
- T248's 14-triangle curvature support: 24.

Thus the boundary admits dihedral symmetry, while this particular filling breaks it down to order two. The curvature support has a different, nontrivial partial symmetry; it is not S6-invariant.

The Extended Jitterbug sequence (Octahedron → Icosahedron → Cuboctahedron → Snub Cube → Rhombic Cuboctahedron) is a possible geometric comparison, not yet a realization. A future model must provide explicit coordinate maps and induced group actions. It must not identify the polyhedral sequence with the Boolean order complex by visual analogy.

## Bibliography scope

The T250 audit adds the following literature:
- Pradisi–Sagnotti (1989), on open-string Z2 orbifolds.
- Bianchi–Sagnotti (1990), on the systematics of open-string theories.
- Bianchi–Sagnotti (1991), on Möbius twist symmetry and discrete Wilson-line choices.
- Sagnotti (1993), on anomaly cancellation in unoriented/open-string models and the interplay of Klein-bottle, annulus, and Möbius amplitudes.
- Angelantonj–Sagnotti (2002), review of open strings and orientifolds.

These are comparison references, not proofs of the T249 combinatorial obstruction. T250 makes the distinction explicit: the T117 sign holonomy cannot extend as a flat local system over the simply connected S4 ambient complex; T248 realizes a non-flat extension. This is not an identification of the simplicial curvature pairing with a string-theory crosscap or anomaly-cancellation condition.

Reproduce:
```bash
python -m pytest -q tests/test_q6_s6_equivariant_curvature_t249.py
python scripts/audits/q6_s6_equivariant_curvature_t249.py
```

**Status:** exact finite combinatorial obstruction; Extended Jitterbug geometry OPEN.
