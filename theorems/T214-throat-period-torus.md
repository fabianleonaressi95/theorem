# T214 — Period of the descended throat class on T^6

Continuation of T213.  Computation in the exterior algebra
H*(T^6)=Lambda*R^6, exact integer arithmetic.

## Powers of the descended class

wT = 6 * omega_all,  omega_all = sum_{i<j} a_i^a_j.

```
omega_all^1 = 1 * sum_{|S|=2}  a_S          (15 terms)
omega_all^2 = 2 * sum_{|S|=4}  a_S          (15 terms)
omega_all^3 = 6 * a_1^...^a_6             (volume)
wT^k        = 6^k * omega_all^k
=> wT^2 = 72 * sum_{|S|=4} a_S   (all 15 coeffs = 72)
=> wT^3 = 1296 * vol
```

Coefficients 1,2,6 = factorials: omega_all^k is UNIFORM on
k-subsets -- the class is maximally symmetric, as expected
from the orbit average.

## Period candidates vs continuum

| quantity | value |
|---|---|
| <wT, coordinate 2-torus T^2_ij> | 6 (each of 15 pairs) |
| <wT^2, coordinate 4-torus> | 72 |
| symplectic volume int wT^3/3! | 216 |
| continuum throat period 4 pi r0^2 (r0=1.3) | 21.237 |
| ball-side pairing T206-W2 | 4.118 |

Ratios: 21.24/6 = 3.54; 21.24/72 = 0.295; 21.24/216 = 0.098.
NO clean identification -- the geometric normalization
remains open, exactly as flagged in T206-W/T213.

## Status

- The class descends and is nonzero: PROVED (T213).
- Hard Lefschetz with omega_all: PROVED (T213/T212).
- Period normalization: OPEN.  Requires the geometric map
  F: S^2 -> |K| or its torus analog to fix units; r0 is a
  free parameter of the Ellis baseline anyway.

## Remark

The factorial coefficients (1,2,6) and the uniformity of
omega_all^k are characteristic of the "complete graph"
symplectic form -- the torus analogue of the fact that the
wall class is the orbit-average of ALL 2-faces.  This
suggests omega_all is the canonical G0-invariant class in
H^2(T^6), not an accident of the wall construction.
