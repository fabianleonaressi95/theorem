# T257-GEO — Geometric Transformation Atlas (first module)

**Status:** first integrated module for the Extended Jitterbug sequence; static endpoint solids, dual counts, incidence and angle-convention controls are certified. Continuous motion, rotation axes, Q6/Vesica transport criterion and 600-cell global equivariance remain open.

## Scope

This atlas connects the In2Infinity Extended Jitterbug sequence to the existing T257-BG/M4/QH programme without treating figures, vertex counts or names as proofs. Every claim below is tied to a repository audit or is explicitly labelled open.

Source sequence recorded by T154: `O -> I -> C -> S -> RC`, where `S` is the snub cube and `RC` the rhombic cuboctahedron.

## Consumed assets

- `theorems/T154-in2infinity-extended-jitterbug-audit.md`
- `scripts/audit_t154_in2infinity_geometry.py`
- `scripts/audit_t156_jitterbug_incidence.py`
- `scripts/audit_t170_extended_jitterbug_barycentric_gradient.py`
- `theorems/T160-standard-snub-cube-twist-angle.md`
- T257-BG gradient/barycentre audit on `research/devin-t257-bg-audit`
- T257 #1591/#1593 signed cocycle and SU(2) comparison as conditional inputs only

## Certified controls

| Control | Result | Label |
|---|---|---|
| Five-solid counts and Euler | O(6,12,8), I(12,30,20), C(12,24,14), S(24,60,38), RC(24,48,26); all Euler = 2 | EXACT_CERTIFICATE |
| Cuboctahedron–rhombic dodecahedron duality | polar dual vertices give V=14, E=24, F=12, Euler=2 | EXACT_CERTIFICATE |
| RC→S incidence split | two complementary incidence-isomorphism patterns = two chiral assignments | EXACT_CERTIFICATE |
| Standard snub twist angle | `atan((t-1)/(t+1)) = 16.46756040038636°`, `t` Tribonacci | EXACT_CERTIFICATE |
| 22.5° claim | differs by `6.03243959961364°`; not proved to be the same convention | CONDITIONAL |
| Vertex correspondence | no direct O→I→C vertex bijection; C/S/RC are incidence problems | CONDITIONAL |
| Rotation axes / moving panels | not reconstructed from source text | OPEN |
| Edge conservation, planarity, intersections | static faces are supporting planes; continuous motion open | CONDITIONAL/OPEN |
| Antipodal-pair selection from Vesica/Gray/Jitterbug | no proved criterion; #1593 remains gauge-dependent | OPEN |

## Reproduction

```bash
python3 scripts/audit_t257_geo_extended_jitterbug.py
python3 -m unittest tests.test_t257_geo_extended_jitterbug -v
```

Outputs: `audits/T257_GEO_EXTENDED_JITTERBUG.json` and `research/T257_GEOMETRIC_TRANSFORMATION_ATLAS.json`.

## Not claimed

No continuous Extended Jitterbug motion, no physical atomic/nuclear interpretation, no Lorentz invariance from spatial decompositions, and no identification of the 22.5° statement with the standard snub-cube twist angle.
