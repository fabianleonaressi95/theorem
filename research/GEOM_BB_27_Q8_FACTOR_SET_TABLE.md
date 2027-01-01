# GEOM-BB-27 — Canonical Q8-to-V4 factor-set table

Use the normalized section
`s(0)=1, s(1)=i, s(2)=j, s(3)=k`,
with V4 addition encoded by XOR. The factor set is
`alpha(a,b)=s(a)s(b)s(a XOR b)^(-1)`.

Rows are `a`, columns are `b`; entries are central signs.

| α(a,b) | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| **0** | +1 | +1 | +1 | +1 |
| **1** | +1 | -1 | +1 | -1 |
| **2** | +1 | -1 | -1 | +1 |
| **3** | +1 | +1 | -1 | -1 |

There are exactly six negative entries. The table satisfies the normalized 2-cocycle identity on all 64 triples. Changing the section by `s'(a)=lambda(a)s(a)`, with `lambda(0)=1`, changes the factor set by the coboundary
`alpha'(a,b)=lambda(a)lambda(b)lambda(a XOR b)^(-1)alpha(a,b)`.

This table is the explicit finite input used by the GEOM-BB-27 square-boundary audit.